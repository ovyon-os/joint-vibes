import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from enum import Enum
import json

from genesis_msgs.msg import RobotStatus, OvyonCommand, NavGoal
from std_msgs.msg import String


class RobotState(Enum):
    IDLE = "idle"
    NAVIGATING = "navigating"
    PATROLLING = "patrolling"
    DOCKING = "docking"
    CHARGING = "charging"
    ERROR = "error"


class RobotLifecycle(Node):

    def __init__(self):
        super().__init__("robot_lifecycle")
        self.cb_group = ReentrantCallbackGroup()

        self.declare_parameter("robot_id", "joint_vibes_001")
        self.declare_parameter("state_publish_hz", 2.0)

        self.robot_id = self.get_parameter("robot_id").value
        self.state = RobotState.IDLE
        self.current_room = "unknown"

        self.status_pub = self.create_publisher(
            RobotStatus, f"/joint_vibes/system/status", 10
        )
        self.nav_goal_pub = self.create_publisher(
            NavGoal, "/joint_vibes/navigation/goal", 10
        )
        self.ovyon_telemetry_pub = self.create_publisher(
            String, "/joint_vibes/ovyon/telemetry/outbound", 10
        )

        self.ovyon_cmd_sub = self.create_subscription(
            OvyonCommand,
            "/joint_vibes/ovyon/commands/inbound",
            self.handle_ovyon_command,
            10,
            callback_group=self.cb_group,
        )

        self.timer = self.create_timer(
            1.0 / self.get_parameter("state_publish_hz").value,
            self.publish_status,
            callback_group=self.cb_group,
        )

        self.get_logger().info(f"Robot {self.robot_id} started — state: {self.state.value}")

    def handle_ovyon_command(self, msg: OvyonCommand):
        self.get_logger().info(f"Command received: {msg.command_type} -> {msg.target}")
        cmd = msg.command_type

        if cmd == "goto":
            self.state = RobotState.NAVIGATING
            goal = NavGoal()
            goal.goal_type = "room"
            goal.room_name = msg.target
            goal.description = msg.parameters_json
            self.nav_goal_pub.publish(goal)

        elif cmd == "patrol":
            self.state = RobotState.PATROLLING
            params = json.loads(msg.parameters_json) if msg.parameters_json else {}
            self.get_logger().info(f"Patrol mode: {params.get('mode', 'start')}")

        elif cmd == "dock":
            self.state = RobotState.DOCKING
            goal = NavGoal()
            goal.goal_type = "dock"
            self.nav_goal_pub.publish(goal)

        elif cmd == "set_mode":
            if msg.target == "idle":
                self.state = RobotState.IDLE

        self.publish_status()

    def publish_status(self):
        msg = RobotStatus()
        msg.battery_percent = 78.0
        msg.charging = self.state == RobotState.CHARGING
        msg.cpu_temp_c = 45.0
        msg.gpu_temp_c = 50.0
        msg.state = self.state.value
        msg.pos_x = 0.0
        msg.pos_y = 0.0
        msg.heading_deg = 0.0
        msg.current_room = self.current_room
        msg.ovyon_connected = True
        msg.wifi_signal_dbm = -45.0
        self.status_pub.publish(msg)

    def transition_to(self, new_state: RobotState):
        old = self.state
        self.state = new_state
        self.get_logger().info(f"State: {old.value} -> {new_state.value}")


def main():
    rclpy.init()
    node = RobotLifecycle()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
