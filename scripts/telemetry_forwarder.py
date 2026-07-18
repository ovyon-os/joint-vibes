#!/usr/bin/env python3
"""Beta telemetry forwarder.

Collects selected ROS topics, system metrics and error logs, batches them, and
forwards them to the OVYON telemetry endpoint. Used during the 100-unit beta.

Usage:
    python scripts/telemetry_forwarder.py
"""

import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_system_default
from genesis_msgs.msg import RobotStatus, AnomalyAlert
from std_msgs.msg import String
import psutil


class TelemetryForwarder(Node):
    def __init__(self):
        super().__init__("telemetry_forwarder")
        self.cfg = self._load_config()
        self.buffer = []
        self.endpoint = self.cfg.get("telemetry", {}).get("upload_endpoint", "")
        self.interval = self.cfg.get("telemetry", {}).get("sample_interval_sec", 30)
        self.enabled = self.cfg.get("telemetry", {}).get("beta_upload_enabled", False)

        self.sub_status = self.create_subscription(
            RobotStatus, "/robot/status", self.on_status, qos_profile_system_default
        )
        self.sub_alert = self.create_subscription(
            AnomalyAlert, "/robot/alerts", self.on_alert, qos_profile_system_default
        )
        self.timer = self.create_timer(float(self.interval), self.upload)

    def _load_config(self) -> dict:
        try:
            import tomllib
            path = os.getenv("OVYON_CONFIG", "/etc/ovyon/config.toml")
            with open(path, "rb") as f:
                return tomllib.load(f)
        except Exception:
            return {}

    def on_status(self, msg: RobotStatus):
        self.buffer.append({
            "ts": datetime.now(timezone.utc).isoformat(),
            "type": "status",
            "state": msg.state,
            "battery": msg.battery,
            "task": msg.task,
        })

    def on_alert(self, msg: AnomalyAlert):
        self.buffer.append({
            "ts": datetime.now(timezone.utc).isoformat(),
            "type": "alert",
            "alert_type": msg.alert_type,
            "description": msg.description,
            "confidence": msg.confidence,
        })

    def upload(self):
        if not self.enabled or not self.endpoint:
            self.buffer.clear()
            return

        try:
            system = {
                "cpu": psutil.cpu_percent(interval=None),
                "mem": psutil.virtual_memory().percent,
                "disk": psutil.disk_usage("/").percent,
            }
            payload = {
                "robot_id": self.cfg.get("robot", {}).get("robot_id", "unknown"),
                "serial": self.cfg.get("robot", {}).get("serial_number", "unknown"),
                "system": system,
                "events": self.buffer,
            }
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                self.endpoint,
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(req, timeout=10)
            self.buffer.clear()
        except Exception as e:
            self.get_logger().warn(f"Telemetry upload failed: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = TelemetryForwarder()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
