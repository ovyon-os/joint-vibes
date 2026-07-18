import rclpy
from rclpy.node import Node
from sensor_msgs.msg import BatteryState, Temperature
from std_msgs.msg import String, Bool


class SystemMonitor(Node):

    def __init__(self):
        super().__init__("system_monitor")

        self.battery_pub = self.create_publisher(BatteryState, "/joint_vibes/system/battery", 10)
        self.temp_pub = self.create_publisher(Temperature, "/joint_vibes/system/temperature", 10)
        self.heartbeat_pub = self.create_publisher(String, "/joint_vibes/system/heartbeat", 10)

        self.timer = self.create_timer(5.0, self.publish_heartbeat)

    def publish_heartbeat(self):
        msg = String()
        msg.data = f"alive|{self.get_clock().now().nanoseconds}"
        self.heartbeat_pub.publish(msg)


def main():
    rclpy.init()
    node = SystemMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
