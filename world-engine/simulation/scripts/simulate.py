import mujoco
import numpy as np
from pathlib import Path

SCENE_PATH = Path(__file__).parent.parent / "scenes" / "house_scene.xml"


def run_simulation(duration: float = 10.0):
    model = mujoco.MjModel.from_xml_path(str(SCENE_PATH))
    data = mujoco.MjData(model)

    while data.time < duration:
        mujoco.mj_step(model, data)

        pos = data.body("robot").xpos
        print(f"t={data.time:.2f}s  robot=({pos[0]:.2f}, {pos[1]:.2f})")


if __name__ == "__main__":
    run_simulation(5.0)
