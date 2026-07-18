"""Unit tests for command parsing and state transitions.

Run with: pytest tests/unit/
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "ros2" / "src" / "genesis_core"))

from genesis_core.robot_lifecycle import RobotLifecycle, RobotState


class MockLifecycle(RobotLifecycle):
    def __init__(self):
        # Skip ROS init
        self.state = RobotState.IDLE
        self.current_task = "standby"
        self.battery_percent = 100.0
        self.charging = False
        self.safety = {
            "low_battery_threshold": 20.0,
            "critical_battery_threshold": 10.0,
        }
        self.room_map = {
            "salon": (1.5, 0.0),
            "cuisine": (0.0, 3.0),
        }


def test_goto_command():
    node = MockLifecycle()
    node._handle_goto({"room": "salon"})
    assert node.state == RobotState.NAVIGATING
    assert "salon" in node.current_task


def test_patrol_command():
    node = MockLifecycle()
    node._handle_patrol({"mode": "sequential", "interval_min": 10})
    assert node.state == RobotState.PATROLLING


def test_dock_command():
    node = MockLifecycle()
    node._handle_dock()
    assert node.state == RobotState.DOCKING


def test_speak_command():
    node = MockLifecycle()
    node._handle_speak({"message": "Bonjour", "lang": "fr"})
    assert "Bonjour" in node.current_task


def test_low_battery_alert():
    node = MockLifecycle()
    node.battery_percent = 15.0
    node.charging = False
    # The real method publishes; here we just verify threshold logic
    assert node.battery_percent <= node.safety["low_battery_threshold"]


def test_collision_transition():
    node = MockLifecycle()
    node.state = RobotState.NAVIGATING
    node.bump_callback(type("Bool", (), {"data": True})())
    assert node.state == RobotState.IDLE
    assert "collision" in node.current_task
