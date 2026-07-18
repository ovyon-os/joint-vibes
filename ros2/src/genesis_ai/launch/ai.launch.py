from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="genesis_ai",
            executable="perception_bridge",
            name="perception_bridge",
            output="screen",
            parameters=[{"use_sim_time": False}],
            respawn=True,
        ),
    ])
