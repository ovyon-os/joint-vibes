import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


class YoloServer(Node):

    def __init__(self):
        super().__init__("yolo_server")
        self.sub = self.create_subscription(
            Image, "/joint_vibes/perception/camera/image_raw", self.image_cb, 10
        )
        self.get_logger().info("YOLO server ready")

    def image_cb(self, msg: Image):
        pass


def main():
    rclpy.init()
    node = YoloServer()
    rclpy.spin(node)


if __name__ == "__main__":
    main()
