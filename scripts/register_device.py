#!/usr/bin/env python3
"""Register a robot in the OVYON fleet manager.

Usage:
    python scripts/register_device.py --serial JV-G1-000042 --config /etc/ovyon/config.toml
"""

import argparse
import json
import os
import urllib.request
import urllib.error
from pathlib import Path

import tomllib


def load_config(path: str) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def register(serial: str, config: dict, endpoint: str, token: str) -> dict:
    payload = {
        "serial_number": serial,
        "robot_id": config["robot"]["robot_id"],
        "hardware_revision": config["robot"].get("hardware_revision", "gen1"),
        "environment": os.getenv("OVYON_ENV", "production"),
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"error": e.read().decode("utf-8"), "status": e.code}
    except Exception as e:
        return {"error": str(e)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--serial", required=True)
    parser.add_argument("--config", default="/etc/ovyon/config.toml")
    parser.add_argument("--endpoint", default="https://api.ovyon.io/v1/devices")
    args = parser.parse_args()

    cfg = load_config(args.config)
    token = cfg.get("auth", {}).get("device_token", "")
    if not token:
        print("Warning: no device token in config, registration skipped")
        return

    result = register(args.serial, cfg, args.endpoint, token)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
