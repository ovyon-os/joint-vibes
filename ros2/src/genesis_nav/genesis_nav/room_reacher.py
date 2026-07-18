import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped, Twist
from std_msgs.msg import String
from genesis_msgs.msg import OvyonCommand, RobotStatus
import json
import math
import asyncio


ROOMS = [
    {"name": "salon", "x": 1.5, "y": 0.0, "heading": 0.0},
    {"name": "cuisine", "x": 0.0, "y": 3.0, "heading": 90.0},
    {"name": "chambre", "x": 4.0, "y": 2.0, "heading": 180.0},
    {"name": "buanderie", "x": 3.0, "y": 4.0, "heading": 270.0},
]


class RoomReacher(Node):
    def __init__(self):
        super().__init__("room_reacher")
        self._action_client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.pub_cmd = self.create_publisher(OvyonCommand, "robot/commands", 10)
        self.pub_status = self.create_publisher(String, "robot/patrol_status", 10)

        self.rooms = ROOMS
        self.current_room_idx = 0
        self.patrol_active = False
        self.patrol_mode = "sequential"
        self.patrol_interval = 30.0
        self._patrol_timer = None

    def start_patrol(self, mode: str = "sequential", interval_sec: float = 30.0):
        self.patrol_active = True
        self.patrol_mode = mode
        self.patrol_interval = interval_sec
        self.get_logger().info(f"Patrol started: {mode} every {interval_sec}s")
        self._visit_next_room()

    def stop_patrol(self):
        self.patrol_active = False
        if self._patrol_timer:
            self._patrol_timer.cancel()
            self._patrol_timer = None
        self.get_logger().info("Patrol stopped")

    def _visit_next_room(self):
        if not self.patrol_active:
            return

        if self.patrol_mode == "sequential":
            room = self.rooms[self.current_room_idx]
            self.current_room_idx = (self.current_room_idx + 1) % len(self.rooms)
        elif self.patrol_mode == "random":
            import random
            room = random.choice(self.rooms)
        else:
            room = self.rooms[self.current_room_idx]

        self._send_nav_goal(room)

    def _send_nav_goal(self, room: dict):
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = "map"
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = room["x"]
        goal_msg.pose.pose.position.y = room["y"]
        heading = math.radians(room["heading"])
        goal_msg.pose.pose.orientation.z = math.sin(heading / 2.0)
        goal_msg.pose.pose.orientation.w = math.cos(heading / 2.0)

        self.get_logger().info(f"Patrol visiting {room['name']} ({room['x']}, {room['y']})")

        if not self._action_client.wait_for_server(timeout_sec=1.0):
            self.get_logger().warn("Nav2 unavailable, skipping room")
            self._schedule_next()
            return

        send_future = self._action_client.send_goal_async(goal_msg)
        send_future.add_done_callback(lambda f: self._patrol_goal_callback(f, room))

    def _patrol_goal_callback(self, future, room):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self._schedule_next()
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(lambda f: self._patrol_done(f, room))

    def _patrol_done(self, future, room):
        status = future.result().status
        self.pub_status.publish(
            String(data=json.dumps({
                "room": room["name"],
                "status": "succeeded" if status == 4 else "failed",
            }))
        )
        self._schedule_next()

    def _schedule_next(self):
        if self.patrol_active:
            if self._patrol_timer and not self._patrol_timer.is_cancelled():
                self._patrol_timer.cancel()
            self._patrol_timer = self.create_timer(self.patrol_interval, self._visit_next_room)


def main(args=None):
    rclpy.init(args=args)
    node = RoomReacher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
