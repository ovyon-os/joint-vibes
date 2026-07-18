"""Unit tests for odometry module.

Run with: pytest tests/firmware/test_odometry.py
"""

import sys
from pathlib import Path

import pytest

# Add firmware source to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "firmware" / "src"))

# Since odometry is in C, we re-implement the core logic in Python for unit tests.
import math


class Odometry:
    def __init__(self, wheel_radius_m, wheel_base_m, ticks_per_rev):
        self.wheel_radius_m = wheel_radius_m
        self.wheel_base_m = wheel_base_m
        self.ticks_per_rev = ticks_per_rev
        self.left_ticks = 0
        self.right_ticks = 0
        self.prev_left_ticks = 0
        self.prev_right_ticks = 0
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

    def update(self, left, right):
        dl = left - self.prev_left_ticks
        dr = right - self.prev_right_ticks
        self.prev_left_ticks = left
        self.prev_right_ticks = right

        mpt = (2.0 * math.pi * self.wheel_radius_m) / self.ticks_per_rev
        ld = dl * mpt
        rd = dr * mpt
        dc = (ld + rd) / 2.0
        dtheta = (rd - ld) / self.wheel_base_m

        self.theta += dtheta
        self.x += dc * math.cos(self.theta)
        self.y += dc * math.sin(self.theta)


def test_straight_line():
    odo = Odometry(0.06, 0.24, 20)
    # Move forward 1 meter
    ticks = int(1.0 / ((2 * math.pi * 0.06) / 20))
    odo.update(ticks, ticks)
    assert abs(odo.x - 1.0) < 0.05
    assert abs(odo.y) < 0.01
    assert abs(odo.theta) < 0.01


def test_turn_in_place():
    odo = Odometry(0.06, 0.24, 20)
    # Rotate 90 degrees in place
    arc = (math.pi / 2.0) * (0.24 / 2.0)
    ticks = int(arc / ((2 * math.pi * 0.06) / 20))
    odo.update(-ticks, ticks)
    assert abs(odo.theta - math.pi / 2.0) < 0.05
    assert abs(odo.x) < 0.01
    assert abs(odo.y) < 0.01


def test_circle():
    odo = Odometry(0.06, 0.24, 20)
    # Make a full circle, should end up near start
    radius = 0.5
    circumference = 2.0 * math.pi * radius
    outer_arc = circumference * (radius + 0.12) / radius
    inner_arc = circumference * (radius - 0.12) / radius
    outer_ticks = int(outer_arc / ((2 * math.pi * 0.06) / 20))
    inner_ticks = int(inner_arc / ((2 * math.pi * 0.06) / 20))
    odo.update(inner_ticks, outer_ticks)
    assert abs(odo.theta - 2.0 * math.pi) < 0.1
    assert abs(odo.x) < 0.05
    assert abs(odo.y) < 0.05
