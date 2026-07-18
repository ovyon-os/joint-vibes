import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from std_msgs.msg import String
from genesis_msgs.msg import Detection, AnomalyAlert
import httpx
import json
import numpy as np
from cv_bridge import CvBridge
import cv2


CONFIDENCE_THRESHOLD = 0.5
VISION_API_URL = "http://ai-vision:8001/detect"
VLM_API_URL = "http://ai-vlm:8003/describe"


class PerceptionBridge(Node):
    def __init__(self):
        super().__init__("perception_bridge")
        self.bridge = CvBridge()
        self.http = httpx.AsyncClient(timeout=30.0)

        self.pub_detection = self.create_publisher(Detection, "perception/detection", 10)
        self.pub_alert = self.create_publisher(AnomalyAlert, "robot/alerts", 10)
        self.pub_vlm = self.create_publisher(String, "perception/vlm_description", 10)

        self.sub_image = self.create_subscription(
            Image, "camera/image_raw", self.image_callback, 10
        )

        self.latest_rgb = None
        self.process_interval = 1.0
        self.last_process = 0.0

        self.labels = {
            0: "person", 56: "chair", 57: "couch", 58: "potted plant",
            59: "bed", 60: "dining table", 62: "tv", 63: "laptop",
            64: "mouse", 65: "remote", 66: "keyboard", 67: "cell phone",
            39: "bottle", 41: "cup", 44: "bowl",
            73: "book", 74: "clock", 75: "vase",
        }

    async def image_callback(self, msg: Image):
        now = self.get_clock().now().nanoseconds / 1e9
        if now - self.last_process < self.process_interval:
            return
        self.last_process = now

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            _, encoded = cv2.imencode(".jpg", cv_image, [cv2.IMWRITE_JPEG_QUALITY, 80])
            self.latest_rgb = encoded.tobytes()
            await self._run_detection(msg.header.stamp)
        except Exception as e:
            self.get_logger().error(f"Image processing error: {e}")

    async def _run_detection(self, stamp):
        if not self.latest_rgb:
            return

        try:
            resp = await self.http.post(
                VISION_API_URL,
                files={"image": ("frame.jpg", self.latest_rgb, "image/jpeg")},
                params={"confidence": CONFIDENCE_THRESHOLD},
            )
            if resp.status_code != 200:
                return

            detections = resp.json().get("detections", [])
            for det in detections:
                msg = Detection()
                msg.header.stamp = stamp
                msg.header.frame_id = "camera_link"
                msg.label = det.get("name", "unknown")
                msg.confidence = det.get("confidence", 0.0)
                msg.x_min = float(det.get("x_min", 0))
                msg.y_min = float(det.get("y_min", 0))
                msg.x_max = float(det.get("x_max", 0))
                msg.y_max = float(det.get("y_max", 0))
                msg.distance_m = det.get("distance", -1.0)
                self.pub_detection.publish(msg)

                self._check_alert(det)

        except httpx.RequestError as e:
            self.get_logger().warn(f"Vision API unavailable: {e}")

    def _check_alert(self, det: dict):
        name = det.get("name", "")
        conf = det.get("confidence", 0.0)
        if name == "person" and conf > 0.6:
            alert = AnomalyAlert()
            alert.alert_type = "person_detected"
            alert.description = f"Person detected (confidence: {conf:.2f})"
            alert.confidence = conf
            self.pub_alert.publish(alert)
        elif name in ("fire", "smoke"):
            alert = AnomalyAlert()
            alert.alert_type = "hazard"
            alert.description = f"{name} detected"
            alert.confidence = conf
            self.pub_alert.publish(alert)


def main(args=None):
    rclpy.init(args=args)
    node = PerceptionBridge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
