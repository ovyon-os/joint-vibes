#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
#include <zephyr/drivers/sensor.h>
#include <zephyr/drivers/pwm.h>
#include <zephyr/logging/log.h>

#include "motor_control.h"
#include "odometry.h"
#include "micro_ros.h"

LOG_MODULE_REGISTER(joint_vibes, LOG_LEVEL_INF);

/* GPIO spec for encoders and bumper */
#define ENCODER_LEFT_NODE  DT_NODELABEL(encoder_left)
#define ENCODER_RIGHT_NODE DT_NODELABEL(encoder_right)
#define BUMPER_NODE        DT_NODELABEL(bumper)

static const struct gpio_dt_spec encoder_left = GPIO_DT_SPEC_GET(ENCODER_LEFT_NODE, gpios);
static const struct gpio_dt_spec encoder_right = GPIO_DT_SPEC_GET(ENCODER_RIGHT_NODE, gpios);
static const struct gpio_dt_spec bumper = GPIO_DT_SPEC_GET(BUMPER_NODE, gpios);

static volatile int32_t left_encoder_ticks = 0;
static volatile int32_t right_encoder_ticks = 0;
static bool bumper_pressed = false;

static motor_t motor_left;
static motor_t motor_right;
static odometry_t odom;
static uros_context_t uros_ctx;

/* 0.06m wheels, 0.24m wheelbase, 20 ticks per encoder revolution */
#define WHEEL_RADIUS_M 0.06f
#define WHEEL_BASE_M   0.24f
#define TICKS_PER_REV  20

void encoder_left_callback(const struct device *dev, struct gpio_callback *cb, uint32_t pins)
{
    left_encoder_ticks++;
}

void encoder_right_callback(const struct device *dev, struct gpio_callback *cb, uint32_t pins)
{
    right_encoder_ticks++;
}

void bumper_callback(const struct device *dev, struct gpio_callback *cb, uint32_t pins)
{
    bumper_pressed = true;
    LOG_WRN("Bumper pressed");
}

static int gpio_init(void)
{
    if (!gpio_is_ready_dt(&encoder_left) ||
        !gpio_is_ready_dt(&encoder_right) ||
        !gpio_is_ready_dt(&bumper)) {
        LOG_ERR("GPIO devices not ready");
        return -ENODEV;
    }

    gpio_pin_configure_dt(&encoder_left, GPIO_INPUT);
    gpio_pin_configure_dt(&encoder_right, GPIO_INPUT);
    gpio_pin_configure_dt(&bumper, GPIO_INPUT | GPIO_PULL_UP);

    static struct gpio_callback left_cb, right_cb, bumper_cb;

    gpio_pin_interrupt_configure_dt(&encoder_left, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&left_cb, encoder_left_callback, BIT(encoder_left.pin));
    gpio_add_callback(encoder_left.port, &left_cb);

    gpio_pin_interrupt_configure_dt(&encoder_right, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&right_cb, encoder_right_callback, BIT(encoder_right.pin));
    gpio_add_callback(encoder_right.port, &right_cb);

    gpio_pin_interrupt_configure_dt(&bumper, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&bumper_cb, bumper_callback, BIT(bumper.pin));
    gpio_add_callback(bumper.port, &bumper_cb);

    return 0;
}

static void compute_motor_commands(float linear_x, float angular_z,
                                   float *left_rpm, float *right_rpm)
{
    /* v = r * omega  ->  rpm = (v * 60) / (2 * pi * r) */
    const float rpm_per_ms = 60.0f / (2.0f * M_PIf * WHEEL_RADIUS_M);

    float left_v = linear_x - (angular_z * WHEEL_BASE_M / 2.0f);
    float right_v = linear_x + (angular_z * WHEEL_BASE_M / 2.0f);

    *left_rpm = left_v * rpm_per_ms;
    *right_rpm = right_v * rpm_per_ms;
}

int main(void)
{
    LOG_INF("Starting JOINT VIBES firmware");

    if (gpio_init() != 0) {
        LOG_ERR("GPIO init failed");
        return -1;
    }

    motor_init(&motor_left, MOTOR_LEFT);
    motor_init(&motor_right, MOTOR_RIGHT);
    odometry_init(&odom, WHEEL_RADIUS_M, WHEEL_BASE_M, TICKS_PER_REV);

    if (!uros_init(&uros_ctx)) {
        LOG_ERR("micro-ROS init failed");
    }

    uint32_t prev_ms = k_uptime_get_32();
    uint32_t last_odom_ms = prev_ms;
    uint32_t last_status_ms = prev_ms;

    while (1) {
        uint32_t now_ms = k_uptime_get_32();
        float dt = (float)(now_ms - prev_ms) / 1000.0f;
        prev_ms = now_ms;

        if (bumper_pressed) {
            motor_stop(&motor_left);
            motor_stop(&motor_right);
            motor_set_target_rpm(&motor_left, 0.0f);
            motor_set_target_rpm(&motor_right, 0.0f);
            uros_publish_status(&uros_ctx, "collision");
            bumper_pressed = false;
            k_sleep(K_MSEC(100));
            continue;
        }

        /* Update odometry from encoder interrupts */
        int32_t left_ticks = atomic_get(&left_encoder_ticks);
        int32_t right_ticks = atomic_get(&right_encoder_ticks);
        odometry_update(&odom, left_ticks, right_ticks);

        /* Read cmd_vel from micro-ROS and compute motor commands */
        float linear_x = uros_ctx.cmd_vel_msg.linear.x;
        float angular_z = uros_ctx.cmd_vel_msg.angular.z;

        float left_rpm, right_rpm;
        compute_motor_commands(linear_x, angular_z, &left_rpm, &right_rpm);

        motor_set_target_rpm(&motor_left, left_rpm);
        motor_set_target_rpm(&motor_right, right_rpm);

        /* Estimate motor RPM from encoder deltas */
        float left_motor_rpm = 0.0f;
        float right_motor_rpm = 0.0f;
        if (dt > 0.0f) {
            left_motor_rpm = ((float)(left_ticks - odom.prev_left_ticks) / dt)
                             * 60.0f / (float)TICKS_PER_REV;
            right_motor_rpm = ((float)(right_ticks - odom.prev_right_ticks) / dt)
                              * 60.0f / (float)TICKS_PER_REV;
        }

        motor_update_pid(&motor_left, left_motor_rpm, dt);
        motor_update_pid(&motor_right, right_motor_rpm, dt);
        motor_apply_pwm(&motor_left);
        motor_apply_pwm(&motor_right);

        /* Spin micro-ROS executor */
        uros_spin(&uros_ctx, 10);

        /* Publish odometry at 10 Hz */
        if (now_ms - last_odom_ms >= 100) {
            float v_x = odometry_get_linear_velocity(&odom, dt);
            float v_theta = odometry_get_angular_velocity(&odom, dt);
            uros_publish_odometry(&uros_ctx,
                                  odom.pose.x, odom.pose.y, odom.pose.theta,
                                  v_x, v_theta);
            last_odom_ms = now_ms;
        }

        /* Publish status at 1 Hz */
        if (now_ms - last_status_ms >= 1000) {
            uros_publish_status(&uros_ctx, "ok");
            last_status_ms = now_ms;
        }

        k_sleep(K_MSEC(10));
    }

    uros_fini(&uros_ctx);
    return 0;
}
