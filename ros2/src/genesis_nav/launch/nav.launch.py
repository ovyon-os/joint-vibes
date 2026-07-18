from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="genesis_nav",
            executable="nav_manager",
            name="nav_manager",
            output="screen",
        ),
        Node(
            package="genesis_nav",
            executable="room_reacher",
            name="room_reacher",
            output="log",
        ),
    ])
