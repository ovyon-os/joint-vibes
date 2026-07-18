import rclpy
from rclpy.node import Node


class RoomReacher(Node):

    def __init__(self):
        super().__init__("room_reacher")
        self.get_logger().info("RoomReacher ready")


def main():
    rclpy.init()
    node = RoomReacher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
