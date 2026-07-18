import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped, PoseWithCovarianceStamped
from std_msgs.msg import String, Bool
from genesis_msgs.msg import OvyonCommand, RobotStatus, AnomalyAlert
import json
import math


ROOM_COORDS: dict[str, tuple[float, float]] = {
    "salon": (1.5, 0.0),
    "cuisine": (0.0, 3.0),
    "chambre": (4.0, 2.0),
    "buanderie": (3.0, 4.0),
}


class NavManager(Node):
    def __init__(self):
        super().__init__("nav_manager")
        self._action_client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.pub_cmd_result = self.create_publisher(String, "robot/nav_result", 10)
        self.pub_amcl_pose = self.create_publisher(PoseWithCovarianceStamped, "initialpose", 10)

        self.sub_cmd = self.create_subscription(
            OvyonCommand, "robot/commands", self.cmd_callback, 10
        )
        self.sub_bump = self.create_subscription(
            Bool, "robot/bumper", self.bump_callback, 10
        )

        self.current_goal_handle = None
        self.robot_x = 0.0
        self.robot_y = 0.0
        self.robot_heading = 0.0

        self.get_logger().info("Nav Manager ready")

    def cmd_callback(self, msg: OvyonCommand):
        command = msg.command.strip().lower()
        params = json.loads(msg.params) if msg.params else {}

        if command == "goto":
            self._navigate_to(params)
        elif command == "cancel":
            self._cancel_navigation()
        elif command == "reset_pose":
            self._reset_pose(params)

    def _navigate_to(self, params: dict):
        room = params.get("room")
        if room and room in ROOM_COORDS:
            x, y = ROOM_COORDS[room]
        else:
            x = params.get("x", self.robot_x + 1.0)
            y = params.get("y", self.robot_y + 1.0)

        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = "map"
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        goal_msg.pose.pose.position.z = 0.0

        heading = math.radians(params.get("heading", 0.0))
        goal_msg.pose.pose.orientation.z = math.sin(heading / 2.0)
        goal_msg.pose.pose.orientation.w = math.cos(heading / 2.0)

        self.get_logger().info(f"Sending nav goal: ({x:.1f}, {y:.1f})")

        if not self._action_client.wait_for_server(timeout_sec=2.0):
            self.get_logger().error("Nav2 server not available")
            return

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, feedback_callback=self._feedback_callback
        )
        self._send_goal_future.add_done_callback(self._goal_response_callback)

    def _goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.pub_cmd_result.publish(String(data=json.dumps({"result": "rejected"})))
            return

        self.current_goal_handle = goal_handle
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self._result_callback)

    def _result_callback(self, future):
        self.current_goal_handle = None
        result = future.result().result
        self.pub_cmd_result.publish(
            String(data=json.dumps({"result": "succeeded"}))
        )
        self.get_logger().info("Navigation succeeded")

    def _feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.robot_x = fb.current_pose.pose.position.x
        self.robot_y = fb.current_pose.pose.position.y

    def _cancel_navigation(self):
        if self.current_goal_handle:
            cancel_future = self.current_goal_handle.cancel_goal_async()
            self.get_logger().info("Navigation cancelled")

    def _reset_pose(self, params: dict):
        pose = PoseWithCovarianceStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.pose.position.x = params.get("x", 0.0)
        pose.pose.pose.position.y = params.get("y", 0.0)
        self.pub_amcl_pose.publish(pose)
        self.get_logger().info(f"Pose reset to ({pose.pose.pose.position.x}, {pose.pose.pose.position.y})")

    def bump_callback(self, msg: Bool):
        if msg.data:
            self._cancel_navigation()


def main(args=None):
    rclpy.init(args=args)
    node = NavManager()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
