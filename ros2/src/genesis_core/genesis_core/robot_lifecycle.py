import os
import sys
import json
import rclpy
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from std_msgs.msg import String, Bool
from geometry_msgs.msg import PoseStamped
from genesis_msgs.msg import RobotStatus, OvyonCommand, AnomalyAlert

# Load centralized OVYON configuration
CONFIG_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "config"))
if CONFIG_DIR not in sys.path:
    sys.path.insert(0, CONFIG_DIR)
from ovyon_config import load_config


CONFIG = load_config()


class RobotState:
    IDLE = "idle"
    NAVIGATING = "navigating"
    PATROLLING = "patrolling"
    DOCKING = "docking"
    CHARGING = "charging"
    ERROR = "error"


class RobotLifecycle(Node):
    def __init__(self):
        super().__init__("robot_lifecycle")
        self.state = RobotState.IDLE
        self.current_task = "standby"
        self.battery_percent = 100.0
        self.charging = False
        self.safety = CONFIG.get("safety", {})
        self.room_map: dict[str, tuple[float, float]] = {
            r["name"]: (r["x"], r["y"]) for r in CONFIG.get("navigation", {}).get("rooms", [])
        }

        ctrl_grp = MutuallyExclusiveCallbackGroup()
        timer_grp = MutuallyExclusiveCallbackGroup()

        self.pub_status = self.create_publisher(RobotStatus, "robot/status", 10)
        self.pub_alert = self.create_publisher(AnomalyAlert, "robot/alerts", 10)
        self.pub_battery = self.create_publisher(String, "robot/battery", 10)
        self.pub_cmd_ack = self.create_publisher(String, "robot/cmd_ack", 10)

        self.sub_cmd = self.create_subscription(
            OvyonCommand, "robot/commands", self.cmd_callback, 10, callback_group=ctrl_grp
        )
        self.sub_bump = self.create_subscription(
            Bool, "robot/bumper", self.bump_callback, 10, callback_group=ctrl_grp
        )

        self.timer_state = self.create_timer(1.0, self.publish_state, callback_group=timer_grp)
        self.timer_battery = self.create_timer(10.0, self.update_battery, callback_group=timer_grp)

        self.get_logger().info(f"Robot started — state: {self.state}")

    def cmd_callback(self, msg: OvyonCommand):
        command = msg.command.strip().lower()
        params = json.loads(msg.params) if msg.params else {}
        self.get_logger().info(f"Received command: {command} {params}")

        try:
            if command == "goto":
                self._handle_goto(params)
            elif command == "patrol":
                self._handle_patrol(params)
            elif command == "dock":
                self._handle_dock()
            elif command == "speak":
                self._handle_speak(params)
            elif command == "set_mode":
                self._handle_set_mode(params)
            else:
                self.get_logger().warn(f"Unknown command: {command}")

            self.publish_ack(command, "ok")
        except Exception as e:
            self.get_logger().error(f"Command {command} failed: {e}")
            self.state = RobotState.ERROR
            self.current_task = f"error: {e}"
            self.publish_ack(command, f"error: {e}")

    def _handle_goto(self, params: dict):
        room = params.get("room")
        if room and room in self.room_map:
            self.state = RobotState.NAVIGATING
            self.current_task = f"goto {room}"
            x, y = self.room_map[room]
            self.get_logger().info(f"Navigating to {room} ({x}, {y})")
        else:
            raise ValueError(f"Unknown room: {room}")

    def _handle_patrol(self, params: dict):
        self.state = RobotState.PATROLLING
        mode = params.get("mode", "sequential")
        interval = params.get("interval_min", 5)
        self.current_task = f"patrol {mode} every {interval}min"
        self.get_logger().info(f"Patrolling mode={mode}")

    def _handle_dock(self):
        self.state = RobotState.DOCKING
        self.current_task = "return to dock"
        self.get_logger().info("Returning to dock")

    def _handle_speak(self, params: dict):
        message = params.get("message", "")
        lang = params.get("lang", "fr")
        self.current_task = f"speak: {message}"
        self.get_logger().info(f"TTS: [{lang}] {message}")

    def _handle_set_mode(self, params: dict):
        mode = params.get("mode", "auto")
        self.get_logger().info(f"Setting mode to {mode}")

    def bump_callback(self, msg: Bool):
        if msg.data and self.state in (RobotState.NAVIGATING, RobotState.PATROLLING):
            alert = AnomalyAlert()
            alert.alert_type = "collision"
            alert.description = "Bumper triggered"
            alert.confidence = 1.0
            self.pub_alert.publish(alert)
            self.state = RobotState.IDLE
            self.current_task = "collision recovery"
            self.get_logger().warn("Collision detected!")

    def update_battery(self):
        if not self.charging:
            self.battery_percent = max(0.0, self.battery_percent - 0.1)
        else:
            self.battery_percent = min(100.0, self.battery_percent + 0.5)

        low_threshold = self.safety.get("low_battery_threshold", 20.0)
        if self.battery_percent <= low_threshold and self.state not in (RobotState.DOCKING, RobotState.CHARGING):
            alert = AnomalyAlert()
            alert.alert_type = "low_battery"
            alert.description = f"Battery at {self.battery_percent:.0f}%"
            alert.confidence = 1.0
            self.pub_alert.publish(alert)
            self.get_logger().warn(f"Low battery: {self.battery_percent:.0f}%")

    def publish_state(self):
        msg = RobotStatus()
        msg.state = self.state
        msg.battery = self.battery_percent
        msg.task = self.current_task
        msg.position_x = 0.0
        msg.position_y = 0.0
        msg.heading = 0.0
        self.pub_status.publish(msg)

    def publish_ack(self, command: str, result: str):
        ack = String()
        ack.data = json.dumps({"command": command, "result": result, "state": self.state})
        self.pub_cmd_ack.publish(ack)


def main(args=None):
    rclpy.init(args=args)
    node = RobotLifecycle()
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
