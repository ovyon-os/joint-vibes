import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from nav_msgs.msg import Odometry, OccupancyGrid
from geometry_msgs.msg import PoseStamped, Twist
from genesis_msgs.msg import NavGoal


class NavManager(Node):

    def __init__(self):
        super().__init__("nav_manager")
        self.cb_group = ReentrantCallbackGroup()

        self.nav_goal_sub = self.create_subscription(
            NavGoal,
            "/joint_vibes/navigation/goal",
            self.handle_nav_goal,
            10,
            callback_group=self.cb_group,
        )

        self.cmd_vel_pub = self.create_publisher(
            Twist, "/joint_vibes/actuators/cmd_vel", 10
        )

        self.get_logger().info("NavManager started")

    def handle_nav_goal(self, msg: NavGoal):
        self.get_logger().info(
            f"Navigation goal: {msg.goal_type} -> {msg.room_name or f'({msg.target_x}, {msg.target_y})'}"
        )


def main():
    rclpy.init()
    node = NavManager()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
