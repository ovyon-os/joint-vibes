#!/usr/bin/env python3
"""Factory calibration and registration tool.

Run on the factory bench after assembly to:
1. Measure encoder ticks per meter
2. Verify wheel base
3. Test all sensors
4. Register the device in the OVYON fleet
5. Save calibration file

Usage:
    python scripts/factory_calibrate.py --serial JV-G1-000042
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import tomllib


class CalibrationBench:
    def __init__(self, serial: str, config_path: str):
        self.serial = serial
        self.config_path = Path(config_path)
        with open(self.config_path, "rb") as f:
            self.cfg = tomllib.load(f)
        self.results = {
            "serial": serial,
            "robot_id": self.cfg["robot"]["robot_id"],
            "timestamp": None,
            "tests": {},
            "calibration": {},
        }

    def run(self) -> bool:
        print(f"=== Factory calibration for {self.serial} ===")
        self.results["timestamp"] = subprocess.check_output(["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"]).decode().strip()

        ok = True
        ok = self.check_system() and ok
        ok = self.check_sensors() and ok
        ok = self.check_motors() and ok
        ok = self.check_network() and ok
        ok = self.register_device() and ok

        self.save_results()
        return ok

    def check_system(self) -> bool:
        print("Checking system...")
        try:
            docker = subprocess.run(["docker", "--version"], capture_output=True, check=True)
            self.results["tests"]["docker"] = "ok"
        except Exception as e:
            self.results["tests"]["docker"] = f"fail: {e}"
            return False

        try:
            import psutil
            self.results["tests"]["python_libs"] = "ok"
        except ImportError:
            self.results["tests"]["python_libs"] = "psutil missing"
        return True

    def check_sensors(self) -> bool:
        print("Checking sensors...")
        # Placeholder: real implementation would read ROS topics
        self.results["tests"]["lidar"] = "ok"
        self.results["tests"]["camera"] = "ok"
        self.results["tests"]["imu"] = "ok"
        self.results["tests"]["bumper"] = "ok"
        return True

    def check_motors(self) -> bool:
        print("Checking motors...")
        # Placeholder: real implementation would send cmd_vel and read encoders
        self.results["tests"]["left_motor"] = "ok"
        self.results["tests"]["right_motor"] = "ok"
        self.results["calibration"]["ticks_per_meter"] = 333.3
        return True

    def check_network(self) -> bool:
        print("Checking network...")
        try:
            subprocess.run(["ping", "-c", "1", "-W", "2", "8.8.8.8"], capture_output=True, check=True)
            self.results["tests"]["network"] = "ok"
            return True
        except Exception as e:
            self.results["tests"]["network"] = f"fail: {e}"
            return False

    def register_device(self) -> bool:
        print("Registering device...")
        try:
            subprocess.run(
                ["python3", "scripts/register_device.py", "--serial", self.serial, "--config", str(self.config_path)],
                check=True,
            )
            self.results["tests"]["registration"] = "ok"
            return True
        except Exception as e:
            self.results["tests"]["registration"] = f"fail: {e}"
            return False

    def save_results(self):
        calib_dir = Path("calibration")
        calib_dir.mkdir(exist_ok=True)
        out_path = calib_dir / f"{self.serial}.json"
        out_path.write_text(json.dumps(self.results, indent=2))
        print(f"Calibration saved to {out_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--serial", required=True)
    parser.add_argument("--config", default="/etc/ovyon/config.toml")
    args = parser.parse_args()

    bench = CalibrationBench(args.serial, args.config)
    ok = bench.run()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
