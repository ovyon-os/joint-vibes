import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32, Bool
from genesis_msgs.msg import AnomalyAlert
import psutil
import json


class SystemMonitor(Node):
    def __init__(self):
        super().__init__("system_monitor")
        self.pub_cpu = self.create_publisher(Float32, "monitor/cpu", 10)
        self.pub_mem = self.create_publisher(Float32, "monitor/memory", 10)
        self.pub_disk = self.create_publisher(Float32, "monitor/disk", 10)
        self.pub_temp = self.create_publisher(Float32, "monitor/temp", 10)
        self.pub_alert = self.create_publisher(AnomalyAlert, "robot/alerts", 10)
        self.pub_heartbeat = self.create_publisher(Bool, "monitor/heartbeat", 10)

        self.timer = self.create_timer(5.0, self.check)

        self.thresholds = {
            "cpu_max": 85.0,
            "mem_max": 90.0,
            "disk_max": 95.0,
            "temp_max": 75.0,
        }

        self._temp_paths = ["/sys/class/thermal/thermal_zone0/temp"]

    def check(self):
        heartbeat = Bool()
        heartbeat.data = True
        self.pub_heartbeat.publish(heartbeat)

        try:
            cpu = Float32()
            cpu.data = psutil.cpu_percent(interval=0)
            self.pub_cpu.publish(cpu)
            if cpu.data > self.thresholds["cpu_max"]:
                self._alert("overheat_cpu", f"CPU at {cpu.data:.0f}%", cpu.data / 100.0)

            mem = Float32()
            mem.data = psutil.virtual_memory().percent
            self.pub_mem.publish(mem)
            if mem.data > self.thresholds["mem_max"]:
                self._alert("high_memory", f"Memory at {mem.data:.0f}%", mem.data / 100.0)

            disk = Float32()
            disk.data = psutil.disk_usage("/").percent
            self.pub_disk.publish(disk)
            if disk.data > self.thresholds["disk_max"]:
                self._alert("disk_full", f"Disk at {disk.data:.0f}%", disk.data / 100.0)

            temp = Float32()
            temp.data = self._read_temp()
            self.pub_temp.publish(temp)
            if temp.data > self.thresholds["temp_max"]:
                self._alert("overheat", f"CPU temp {temp.data:.0f}°C", temp.data / 100.0)

        except Exception as e:
            self.get_logger().error(f"Monitor error: {e}")

    def _read_temp(self) -> float:
        for path in self._temp_paths:
            try:
                raw = open(path).read().strip()
                return int(raw) / 1000.0
            except (FileNotFoundError, ValueError, OSError):
                continue
        return 0.0

    def _alert(self, alert_type: str, desc: str, confidence: float):
        alert = AnomalyAlert()
        alert.alert_type = alert_type
        alert.description = desc
        alert.confidence = confidence
        self.pub_alert.publish(alert)


def main(args=None):
    rclpy.init(args=args)
    node = SystemMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
