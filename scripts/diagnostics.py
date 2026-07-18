#!/usr/bin/env python3
"""Remote diagnostics tool for JOINT VIBES.

Collects health information from the local robot and prepares a report that
can be sent to OVYON support.

Usage:
    python scripts/diagnostics.py --output /tmp/diag-report.json
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def run_cmd(cmd: list[str]) -> str:
    try:
        return subprocess.run(
            cmd, capture_output=True, text=True, check=False, timeout=10
        ).stdout.strip()
    except Exception as e:
        return f"error: {e}"


def docker_status() -> dict:
    return {
        "compose_ps": run_cmd(["docker", "compose", "ps", "--format", "json"]),
        "images": run_cmd(["docker", "images", "--format", "json"]),
    }


def system_status() -> dict:
    try:
        import psutil
        return {
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage("/").percent,
            "uptime_seconds": int(datetime.now(timezone.utc).timestamp() - psutil.boot_time()),
        }
    except ImportError:
        return {"error": "psutil not installed"}


def ros_topics() -> list[str]:
    return run_cmd(["ros2", "topic", "list"]).splitlines()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="/tmp/ovyon-diagnostics.json")
    args = parser.parse_args()

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "robot_id": os.getenv("OVYON_ROBOT_ID", "unknown"),
        "serial": os.getenv("OVYON_SERIAL", "unknown"),
        "environment": os.getenv("OVYON_ENV", "unknown"),
        "system": system_status(),
        "docker": docker_status(),
        "ros_topics": ros_topics(),
        "kernel": run_cmd(["uname", "-a"]),
        "docker_version": run_cmd(["docker", "--version"]),
    }

    output_path = Path(args.output)
    output_path.write_text(json.dumps(report, indent=2))
    print(f"Diagnostics saved to {output_path}")


if __name__ == "__main__":
    main()
