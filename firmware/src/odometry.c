#include "odometry.h"
#include <math.h>

void odometry_init(odometry_t *odo, float wheel_radius_m, float wheel_base_m, uint32_t ticks_per_rev)
{
    odo->left_ticks = 0;
    odo->right_ticks = 0;
    odo->prev_left_ticks = 0;
    odo->prev_right_ticks = 0;
    odo->wheel_radius_m = wheel_radius_m;
    odo->wheel_base_m = wheel_base_m;
    odo->ticks_per_rev = ticks_per_rev;
    odo->pose.x = 0.0f;
    odo->pose.y = 0.0f;
    odo->pose.theta = 0.0f;
}

void odometry_update(odometry_t *odo, int32_t left_ticks, int32_t right_ticks)
{
    odo->left_ticks = left_ticks;
    odo->right_ticks = right_ticks;

    int32_t delta_left = left_ticks - odo->prev_left_ticks;
    int32_t delta_right = right_ticks - odo->prev_right_ticks;

    odo->prev_left_ticks = left_ticks;
    odo->prev_right_ticks = right_ticks;

    float meters_per_tick = (2.0f * M_PIf * odo->wheel_radius_m) / (float)odo->ticks_per_rev;
    float left_distance = (float)delta_left * meters_per_tick;
    float right_distance = (float)delta_right * meters_per_tick;

    float delta_center = (left_distance + right_distance) / 2.0f;
    float delta_theta = (right_distance - left_distance) / odo->wheel_base_m;

    odo->pose.theta += delta_theta;

    /* Normalize theta to [-pi, pi] */
    if (odo->pose.theta > M_PIf) {
        odo->pose.theta -= 2.0f * M_PIf;
    } else if (odo->pose.theta < -M_PIf) {
        odo->pose.theta += 2.0f * M_PIf;
    }

    odo->pose.x += delta_center * cosf(odo->pose.theta);
    odo->pose.y += delta_center * sinf(odo->pose.theta);
}

void odometry_reset(odometry_t *odo)
{
    odo->pose.x = 0.0f;
    odo->pose.y = 0.0f;
    odo->pose.theta = 0.0f;
    odo->prev_left_ticks = odo->left_ticks;
    odo->prev_right_ticks = odo->right_ticks;
}

float odometry_get_linear_velocity(const odometry_t *odo, float dt)
{
    if (dt <= 0.0f) {
        return 0.0f;
    }
    int32_t delta_left = odo->left_ticks - odo->prev_left_ticks;
    int32_t delta_right = odo->right_ticks - odo->prev_right_ticks;
    float meters_per_tick = (2.0f * M_PIf * odo->wheel_radius_m) / (float)odo->ticks_per_rev;
    float avg_distance = ((float)(delta_left + delta_right) / 2.0f) * meters_per_tick;
    return avg_distance / dt;
}

float odometry_get_angular_velocity(const odometry_t *odo, float dt)
{
    if (dt <= 0.0f) {
        return 0.0f;
    }
    int32_t delta_left = odo->left_ticks - odo->prev_left_ticks;
    int32_t delta_right = odo->right_ticks - odo->prev_right_ticks;
    float meters_per_tick = (2.0f * M_PIf * odo->wheel_radius_m) / (float)odo->ticks_per_rev;
    float left_distance = (float)delta_left * meters_per_tick;
    float right_distance = (float)delta_right * meters_per_tick;
    return (right_distance - left_distance) / (odo->wheel_base_m * dt);
}
