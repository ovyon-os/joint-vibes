"""
Genesis World Engine — MuJoCo simulation for JOINT VIBES.

This script runs a physics simulation of a differential-drive robot inside
a house-like XML scene. It records episodes, supports keyboard teleop,
and exports training trajectories for the LeRobot imitation-learning module.
"""

import os
import json
import argparse
import time
from pathlib import Path
from typing import Optional, Tuple

import mujoco
import mujoco.viewer
import numpy as np
from PIL import Image


class GenesisSimulation:
    def __init__(self, scene_path: str, output_dir: str = "world-engine/memory/data"):
        self.model = mujoco.MjModel.from_xml_path(scene_path)
        self.data = mujoco.MjData(self.model)
        self.renderer = mujoco.Renderer(self.model, 480, 640)

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.episode_dir: Optional[Path] = None

        self.action_scale = np.array([1.0, 2.0])  # [linear, angular]
        self.step_count = 0

        self.robot_joints = ["left_wheel", "right_wheel"]
        self.robot_body = "base_link"

    def reset(self):
        mujoco.mj_resetData(self.model, self.data)
        self.step_count = 0
        self.episode_dir = self.output_dir / f"episode_{int(time.time())}"
        self.episode_dir.mkdir(parents=True, exist_ok=True)
        print(f"Episode folder: {self.episode_dir}")

    def set_action(self, linear: float, angular: float):
        left_v = linear - angular * 0.12
        right_v = linear + angular * 0.12
        self.data.actuator("left_motor").ctrl[0] = left_v
        self.data.actuator("right_motor").ctrl[0] = right_v

    def get_robot_pose(self) -> Tuple[float, float, float]:
        body_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_BODY, self.robot_body)
        pos = self.data.xpos[body_id]
        quat = self.data.xquat[body_id]
        theta = 2.0 * np.arctan2(quat[3], quat[0])
        return float(pos[0]), float(pos[1]), theta

    def capture_rgb(self) -> np.ndarray:
        self.renderer.update_scene(self.data)
        return self.renderer.render()

    def step(self, action: np.ndarray, record: bool = False) -> dict:
        linear, angular = action
        self.set_action(linear, angular)
        mujoco.mj_step(self.model, self.data)

        x, y, theta = self.get_robot_pose()
        image = self.capture_rgb()

        step_data = {
            "step": self.step_count,
            "time": float(self.data.time),
            "x": x,
            "y": y,
            "theta": theta,
            "linear": linear,
            "angular": angular,
        }

        if record and self.episode_dir:
            np.savez(
                self.episode_dir / f"frame_{self.step_count:04d}.npz",
                image=image,
                action=np.array([linear, angular], dtype=np.float32),
                command="patrol",
                room="salon",
                **step_data,
            )

        self.step_count += 1
        return step_data

    def run_keyboard(self, duration_sec: float = 60.0, record: bool = False):
        import keyboard

        self.reset()
        start = time.time()
        action = np.array([0.0, 0.0])

        print("Keyboard control: W/S = forward/backward, A/D = turn, SPACE = stop, Q = quit")

        with mujoco.viewer.launch_passive(self.model, self.data) as viewer:
            while viewer.is_running() and (time.time() - start) < duration_sec:
                if keyboard.is_pressed("w"):
                    action = np.array([0.5, 0.0])
                elif keyboard.is_pressed("s"):
                    action = np.array([-0.3, 0.0])
                elif keyboard.is_pressed("a"):
                    action = np.array([0.0, 1.0])
                elif keyboard.is_pressed("d"):
                    action = np.array([0.0, -1.0])
                elif keyboard.is_pressed("space"):
                    action = np.array([0.0, 0.0])
                elif keyboard.is_pressed("q"):
                    break

                self.step(action, record=record)
                viewer.sync()
                time.sleep(self.model.opt.timestep)

    def run_random_policy(self, duration_sec: float = 60.0, record: bool = False):
        """Run a simple random policy to collect demonstration data."""
        self.reset()
        start = time.time()

        while (time.time() - start) < duration_sec:
            if self.step_count % 60 == 0:
                linear = np.random.uniform(-0.5, 0.8)
                angular = np.random.uniform(-1.5, 1.5)
            action = np.array([linear, angular])
            self.step(action, record=record)
            time.sleep(self.model.opt.timestep)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scene", default="world-engine/simulation/scenes/house_scene.xml")
    parser.add_argument("--mode", choices=["keyboard", "random"], default="keyboard")
    parser.add_argument("--duration", type=float, default=60.0)
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--output-dir", default="world-engine/memory/data")
    args = parser.parse_args()

    sim = GenesisSimulation(args.scene, args.output_dir)

    if args.mode == "keyboard":
        sim.run_keyboard(args.duration, args.record)
    elif args.mode == "random":
        sim.run_random_policy(args.duration, args.record)


if __name__ == "__main__":
    main()
