from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="genesis_core",
            executable="robot_lifecycle",
            name="robot_lifecycle",
            parameters=[{"robot_id": "joint_vibes_001"}],
            output="screen",
        ),
        Node(
            package="genesis_core",
            executable="system_monitor",
            name="system_monitor",
            output="log",
        ),
    ])
