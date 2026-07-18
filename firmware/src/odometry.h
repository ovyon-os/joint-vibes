#ifndef ODOMETRY_H
#define ODOMETRY_H

#include <stdint.h>
#include <stdbool.h>

typedef struct {
    float x;
    float y;
    float theta;
} pose_t;

typedef struct {
    int32_t left_ticks;
    int32_t right_ticks;
    int32_t prev_left_ticks;
    int32_t prev_right_ticks;

    float wheel_radius_m;
    float wheel_base_m;
    int32_t ticks_per_rev;

    pose_t pose;
} odometry_t;

void odometry_init(odometry_t *odo, float wheel_radius_m, float wheel_base_m, uint32_t ticks_per_rev);
void odometry_update(odometry_t *odo, int32_t left_ticks, int32_t right_ticks);
void odometry_reset(odometry_t *odo);
float odometry_get_linear_velocity(const odometry_t *odo, float dt);
float odometry_get_angular_velocity(const odometry_t *odo, float dt);

#endif /* ODOMETRY_H */
