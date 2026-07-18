#include "motor_control.h"
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/pwm.h>
#include <zephyr/logging/log.h>

LOG_MODULE_REGISTER(motor_control, LOG_LEVEL_INF);

/* Board-specific PWM pins: M5Stack Atom Motion or custom H-bridge */
#define PWM_LEFT_NODE  DT_NODELABEL(pwm0)
#define PWM_RIGHT_NODE DT_NODELABEL(pwm1)

#define DIR_LEFT_FW  DT_GPIO_FLAGS_BY_IDX(PWM_LEFT_NODE, gpios, 0)
#define DIR_LEFT_BW  DT_GPIO_FLAGS_BY_IDX(PWM_LEFT_NODE, gpios, 1)

static const struct pwm_dt_spec pwm_left = PWM_DT_SPEC_GET(PWM_LEFT_NODE);
static const struct pwm_dt_spec pwm_right = PWM_DT_SPEC_GET(PWM_RIGHT_NODE);

void motor_init(motor_t *motor, int motor_id)
{
    motor->motor_id = motor_id;
    motor->target_rpm = 0.0f;
    motor->current_rpm = 0.0f;
    motor->pwm_duty = 0.0f;
    motor->direction_forward = true;

    /* Default PID tuned for small DC motors with encoder */
    motor->pid.kp = 0.8f;
    motor->pid.ki = 0.05f;
    motor->pid.kd = 0.01f;
    motor->pid.integral = 0.0f;
    motor->pid.prev_error = 0.0f;
    motor->pid.output_limit = 1.0f;

    if (motor_id == MOTOR_LEFT) {
        motor->pwm_dev = pwm_left.dev;
        motor->pwm_channel = pwm_left.channel;
    } else {
        motor->pwm_dev = pwm_right.dev;
        motor->pwm_channel = pwm_right.channel;
    }

    if (!device_is_ready(motor->pwm_dev)) {
        LOG_ERR("PWM device not ready for motor %d", motor_id);
    }

    motor_stop(motor);
}

void motor_set_target_rpm(motor_t *motor, float rpm)
{
    motor->target_rpm = rpm;
}

void motor_update_pid(motor_t *motor, float measured_rpm, float dt)
{
    if (dt <= 0.0f) {
        return;
    }

    motor->current_rpm = measured_rpm;

    float error = motor->target_rpm - measured_rpm;
    motor->pid.integral += error * dt;

    /* Anti-windup */
    float limit = motor->pid.output_limit;
    if (motor->pid.integral > limit) {
        motor->pid.integral = limit;
    } else if (motor->pid.integral < -limit) {
        motor->pid.integral = -limit;
    }

    float derivative = (error - motor->pid.prev_error) / dt;
    float output = motor->pid.kp * error
                 + motor->pid.ki * motor->pid.integral
                 + motor->pid.kd * derivative;

    if (output > limit) {
        output = limit;
    } else if (output < -limit) {
        output = -limit;
    }

    motor->pwm_duty = output;
    motor->pid.prev_error = error;
}

void motor_apply_pwm(motor_t *motor)
{
    uint32_t pulse_ns = (uint32_t)(fabsf(motor->pwm_duty) * (float)MAX_PWM_DUTY_NS);
    if (pulse_ns > MAX_PWM_DUTY_NS) {
        pulse_ns = MAX_PWM_DUTY_NS;
    }

    motor->direction_forward = (motor->pwm_duty >= 0.0f);

    /* In a real H-bridge, set direction GPIOs here */
    int ret = pwm_set_dt(motor->motor_id == MOTOR_LEFT ? &pwm_left : &pwm_right,
                         PWM_PERIOD_NS, pulse_ns, PWM_POLARITY_NORMAL);
    if (ret != 0) {
        LOG_ERR("PWM set failed for motor %d: %d", motor->motor_id, ret);
    }
}

void motor_stop(motor_t *motor)
{
    motor->target_rpm = 0.0f;
    motor->current_rpm = 0.0f;
    motor->pwm_duty = 0.0f;
    motor->pid.integral = 0.0f;
    motor->pid.prev_error = 0.0f;

    const struct pwm_dt_spec *spec = motor->motor_id == MOTOR_LEFT ? &pwm_left : &pwm_right;
    pwm_set_dt(spec, PWM_PERIOD_NS, 0U, PWM_POLARITY_NORMAL);
}
