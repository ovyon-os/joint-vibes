#ifndef MOTOR_CONTROL_H
#define MOTOR_CONTROL_H

#include <stdint.h>
#include <stdbool.h>

#define MOTOR_LEFT  0
#define MOTOR_RIGHT 1

#define PWM_PERIOD_NS 20000000U /* 50 Hz = 20 ms */
#define MAX_PWM_DUTY_NS 20000000U

typedef struct {
    float kp;
    float ki;
    float kd;
    float integral;
    float prev_error;
    float output_limit;
} pid_controller_t;

typedef struct {
    int motor_id;
    uint32_t pwm_channel;
    const struct device *pwm_dev;
    pid_controller_t pid;
    float target_rpm;
    float current_rpm;
    float pwm_duty;
    bool direction_forward;
} motor_t;

void motor_init(motor_t *motor, int motor_id);
void motor_set_target_rpm(motor_t *motor, float rpm);
void motor_update_pid(motor_t *motor, float measured_rpm, float dt);
void motor_apply_pwm(motor_t *motor);
void motor_stop(motor_t *motor);

#endif /* MOTOR_CONTROL_H */
