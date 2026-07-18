"""Central configuration loader for JOINT VIBES.

Usage:
    from ovyon_config import load_config
    cfg = load_config()
"""

import os
import tomllib
from pathlib import Path
from typing import Any


DEFAULT_CONFIG_PATH = Path(__file__).parent / "config" / "production.toml"


def load_config(env: str | None = None) -> dict[str, Any]:
    if env is None:
        env = os.getenv("OVYON_ENV", "production")

    config_dir = Path(__file__).parent / "config"
    config_path = config_dir / f"{env}.toml"

    if not config_path.exists():
        config_path = DEFAULT_CONFIG_PATH

    with open(config_path, "rb") as f:
        return tomllib.load(f)


def get_robot_id() -> str:
    return os.getenv("OVYON_ROBOT_ID", load_config().get("robot", {}).get("robot_id", "joint_vibes_unknown"))


def get_serial_number() -> str:
    return os.getenv("OVYON_SERIAL", load_config().get("robot", {}).get("serial_number", "UNKNOWN"))
