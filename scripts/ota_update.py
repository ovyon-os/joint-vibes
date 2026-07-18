#!/usr/bin/env python3
"""OTA update agent for JOINT VIBES.

Checks the OVYON registry for available updates and applies them safely:
- Docker images: pull new tags and restart compose stack
- Firmware: download binary and flash via esptool/west

Usage:
    python scripts/ota_update.py --check
    python scripts/ota_update.py --apply
"""

import argparse
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

import tomllib


def load_config() -> dict:
    path = os.getenv("OVYON_CONFIG", "/etc/ovyon/config.toml")
    with open(path, "rb") as f:
        return tomllib.load(f)


def check_update(cfg: dict) -> dict:
    ota = cfg.get("ota", {})
    if not ota.get("enabled", False):
        return {"status": "disabled"}

    robot_id = cfg["robot"]["robot_id"]
    serial = cfg["robot"]["serial_number"]
    channel = ota.get("channel", "beta")
    registry = ota.get("registry_url", "")
    token = cfg.get("auth", {}).get("device_token", "")

    url = f"{registry}/v1/update?robot_id={robot_id}&serial={serial}&channel={channel}"
    req = urllib.request.Request(
        url,
        headers={"Authorization": f"Bearer {token}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return {"error": str(e)}


def apply_docker_update(version: str) -> bool:
    compose_dir = Path("/opt/ovyon/docker")
    env = os.environ.copy()
    env["OVYON_IMAGE_TAG"] = version
    try:
        subprocess.run(["docker", "compose", "pull"], cwd=compose_dir, env=env, check=True)
        subprocess.run(["docker", "compose", "up", "-d"], cwd=compose_dir, env=env, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Docker update failed: {e}")
        return False


def apply_firmware_update(url: str) -> bool:
    firmware_dir = Path("/opt/ovyon/firmware")
    binary_path = firmware_dir / "update.bin"
    try:
        urllib.request.urlretrieve(url, binary_path)
        subprocess.run(
            ["west", "flash", "--bin-file", str(binary_path)],
            cwd=firmware_dir,
            check=True,
        )
        return True
    except Exception as e:
        print(f"Firmware update failed: {e}")
        return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Check for available update")
    parser.add_argument("--apply", action="store_true", help="Apply available update")
    args = parser.parse_args()

    cfg = load_config()
    update_info = check_update(cfg)

    if args.check or not args.apply:
        print(json.dumps(update_info, indent=2))
        return

    if "error" in update_info or update_info.get("status") == "disabled":
        print("No update available or update disabled")
        return

    print(f"Applying update to version {update_info.get('version')}")
    ok = True
    if "docker_tag" in update_info:
        ok = apply_docker_update(update_info["docker_tag"]) and ok
    if "firmware_url" in update_info:
        ok = apply_firmware_update(update_info["firmware_url"]) and ok

    if ok:
        print("Update applied successfully")
        # Report success back to server
    else:
        print("Update failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
