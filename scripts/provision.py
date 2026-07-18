#!/usr/bin/env python3
"""Factory provisioning script for JOINT VIBES beta units.

Generates unique serial numbers, robot IDs, and device tokens. Produces a fleet
manifest for registration in the OVYON device manager.

Usage:
    python scripts/provision.py --batch 100 --env production --output provisioning/
"""

import argparse
import json
import secrets
import uuid
from datetime import datetime, timezone
from pathlib import Path


def generate_serial(batch_prefix: str, index: int) -> str:
    return f"{batch_prefix}-{index:06d}"


def generate_robot_id(serial: str) -> str:
    short_uuid = uuid.uuid4().hex[:8]
    return f"joint_vibes_{serial.lower().replace('-', '_')}_{short_uuid}"


def generate_device_token() -> str:
    return secrets.token_urlsafe(32)


def main():
    parser = argparse.ArgumentParser(description="Provision JOINT VIBES beta units")
    parser.add_argument("--batch", type=int, default=100, help="Number of units")
    parser.add_argument("--env", default="production", help="Environment config")
    parser.add_argument("--prefix", default="JV-G1", help="Serial prefix")
    parser.add_argument("--output", default="provisioning", help="Output directory")
    args = parser.parse_args()

    repo_root = Path(__file__).parent.parent
    base_config_path = repo_root / "config" / f"{args.env}.toml"
    base_config = base_config_path.read_text(encoding="utf-8")

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    secrets_dir = output_dir / "secrets"
    secrets_dir.mkdir(parents=True, exist_ok=True)

    manifest = []
    for i in range(1, args.batch + 1):
        serial = generate_serial(args.prefix, i)
        robot_id = generate_robot_id(serial)
        token = generate_device_token()

        # Patch base config
        unit_config = base_config.replace(
            'robot_id = "joint_vibes_001"', f'robot_id = "{robot_id}"'
        ).replace(
            'serial_number = "JV-G1-000001"', f'serial_number = "{serial}"'
        )
        unit_config += f'\n[auth]\ndevice_token = "{token}"\n'

        config_path = output_dir / f"{serial}.toml"
        config_path.write_text(unit_config, encoding="utf-8")

        token_path = secrets_dir / f"{serial}.token"
        token_path.write_text(token)

        manifest.append({
            "serial_number": serial,
            "robot_id": robot_id,
            "environment": args.env,
            "hardware_revision": "gen1",
            "created_at": datetime.now(timezone.utc).isoformat(),
        })

    manifest_path = output_dir / "manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print(f"Provisioned {args.batch} units")
    print(f"Manifest: {manifest_path}")
    print(f"Configs: {output_dir}")
    print(f"Tokens: {secrets_dir}")


if __name__ == "__main__":
    main()
