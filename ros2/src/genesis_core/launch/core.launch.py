from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import TimerAction


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="genesis_core",
            executable="robot_lifecycle",
            name="robot_lifecycle",
            output="screen",
            parameters=[{"use_sim_time": False}],
            respawn=True,
        ),
        TimerAction(
            period=2.0,
            actions=[
                Node(
                    package="genesis_core",
                    executable="system_monitor",
                    name="system_monitor",
                    output="log",
                    parameters=[{"use_sim_time": False}],
                    respawn=True,
                ),
            ],
        ),
    ])
