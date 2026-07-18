#include <zephyr/kernel.h>
#include <zephyr/logging/log.h>
#include "motor_control.h"
#include "odometry.h"
#include "micro_ros.h"

LOG_MODULE_REGISTER(joint_vibes_main, LOG_LEVEL_INF);

void main(void)
{
    LOG_INF("JOINT VIBES firmware starting...");

    motor_control_init();
    odometry_init();
    micro_ros_init();

    while (1) {
        motor_control_update();
        odometry_update();
        micro_ros_spin();
        k_sleep(K_MSEC(10));
    }
}
