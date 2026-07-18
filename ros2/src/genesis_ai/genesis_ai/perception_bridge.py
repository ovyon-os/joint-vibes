import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from genesis_msgs.msg import Detection


class PerceptionBridge(Node):

    def __init__(self):
        super().__init__("perception_bridge")

        self.image_sub = self.create_subscription(
            Image,
            "/joint_vibes/perception/camera/image_raw",
            self.image_callback,
            10,
        )

        self.detection_pub = self.create_publisher(
            Detection,
            "/joint_vibes/perception/detections/objects",
            10,
        )

        self.get_logger().info("PerceptionBridge started")

    def image_callback(self, msg: Image):
        pass


def main():
    rclpy.init()
    node = PerceptionBridge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
