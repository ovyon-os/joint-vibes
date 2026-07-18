#ifndef MICRO_ROS_H
#define MICRO_ROS_H

#include <rcl/rcl.h>
#include <rclc/rclc.h>
#include <rclc/executor.h>
#include <geometry_msgs/msg/twist.h>
#include <std_msgs/msg/string.h>
#include <nav_msgs/msg/odometry.h>

#define DOMAIN_ID 42

typedef struct {
    rcl_allocator_t allocator;
    rclc_support_t support;
    rcl_node_t node;
    rclc_executor_t executor;

    rcl_subscription_t cmd_vel_sub;
    geometry_msgs__msg__Twist cmd_vel_msg;

    rcl_publisher_t odom_pub;
    nav_msgs__msg__Odometry odom_msg;

    rcl_publisher_t status_pub;
    std_msgs__msg__String status_msg;
} uros_context_t;

bool uros_init(uros_context_t *ctx);
void uros_spin(uros_context_t *ctx, int timeout_ms);
void uros_publish_odometry(uros_context_t *ctx, float x, float y, float theta,
                           float v_x, float v_theta);
void uros_publish_status(uros_context_t *ctx, const char *status);
void uros_fini(uros_context_t *ctx);

#endif /* MICRO_ROS_H */
