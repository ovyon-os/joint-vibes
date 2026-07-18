#include "micro_ros.h"
#include <zephyr/logging/log.h>
#include <rmw_microros/rmw_microros.h>
#include <zephyr/usb/usb_device.h>
#include <uxr/client/profile/transport/custom/custom_transport.h>

LOG_MODULE_REGISTER(micro_ros, LOG_LEVEL_INF);

static bool transport_open(struct uxrCustomTransport *transport)
{
    ARG_UNUSED(transport);
    return true;
}

static bool transport_close(struct uxrCustomTransport *transport)
{
    ARG_UNUSED(transport);
    return true;
}

static size_t transport_write(struct uxrCustomTransport *transport, const uint8_t *buf, size_t len, uint8_t *err)
{
    ARG_UNUSED(transport);
    ARG_UNUSED(err);
    return printk("%.*s", len, (const char *)buf) ? len : 0;
}

static size_t transport_read(struct uxrCustomTransport *transport, uint8_t *buf, size_t len, int timeout, uint8_t *err)
{
    ARG_UNUSED(transport);
    ARG_UNUSED(timeout);
    ARG_UNUSED(err);
    return 0;
}

bool uros_init(uros_context_t *ctx)
{
    memset(ctx, 0, sizeof(*ctx));

    rmw_uros_set_custom_transport(
        true,
        (void *)"joint_vibes_transport",
        transport_open,
        transport_close,
        transport_write,
        transport_read
    );

    rcl_allocator_t allocator = rcl_get_default_allocator();
    ctx->allocator = allocator;

    rclc_support_init(&ctx->support, 0, NULL, &ctx->allocator);
    rclc_node_init_default(&ctx->node, "joint_vibes", "", &ctx->support);

    rclc_subscription_init_default(
        &ctx->cmd_vel_sub,
        &ctx->node,
        ROSIDL_GET_MSG_TYPE_SUPPORT(geometry_msgs, msg, Twist),
        "cmd_vel"
    );

    rclc_publisher_init_default(
        &ctx->odom_pub,
        &ctx->node,
        ROSIDL_GET_MSG_TYPE_SUPPORT(nav_msgs, msg, Odometry),
        "odom"
    );

    rclc_publisher_init_default(
        &ctx->status_pub,
        &ctx->node,
        ROSIDL_GET_MSG_TYPE_SUPPORT(std_msgs, msg, String),
        "robot/status"
    );

    rclc_executor_init(&ctx->executor, &ctx->support.context, 1, &ctx->allocator);
    rclc_executor_add_subscription(&ctx->executor, &ctx->cmd_vel_sub, &ctx->cmd_vel_msg,
                                     NULL, ON_NEW_DATA);

    LOG_INF("micro-ROS initialized");
    return true;
}

void uros_spin(uros_context_t *ctx, int timeout_ms)
{
    rclc_executor_spin_some(&ctx->executor, RCL_MS_TO_NS(timeout_ms));
}

void uros_publish_odometry(uros_context_t *ctx, float x, float y, float theta,
                           float v_x, float v_theta)
{
    nav_msgs__msg__Odometry *msg = &ctx->odom_msg;
    msg->header.frame_id = micro_ros_string_utilities_init("odom");
    msg->child_frame_id = micro_ros_string_utilities_init("base_link");

    msg->pose.pose.position.x = x;
    msg->pose.pose.position.y = y;
    msg->pose.pose.position.z = 0.0;
    msg->pose.pose.orientation.z = sinf(theta / 2.0f);
    msg->pose.pose.orientation.w = cosf(theta / 2.0f);

    msg->twist.twist.linear.x = v_x;
    msg->twist.twist.angular.z = v_theta;

    rcl_publish(&ctx->odom_pub, msg, NULL);
}

void uros_publish_status(uros_context_t *ctx, const char *status)
{
    std_msgs__msg__String *msg = &ctx->status_msg;
    msg->data = micro_ros_string_utilities_init(status);
    rcl_publish(&ctx->status_pub, msg, NULL);
}

void uros_fini(uros_context_t *ctx)
{
    rcl_publisher_fini(&ctx->status_pub, &ctx->node);
    rcl_publisher_fini(&ctx->odom_pub, &ctx->node);
    rcl_subscription_fini(&ctx->cmd_vel_sub, &ctx->node);
    rclc_executor_fini(&ctx->executor);
    rcl_node_fini(&ctx->node);
    rclc_support_fini(&ctx->support);
}
