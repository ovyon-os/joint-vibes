# JOINT VIBES Architecture

## Layers

### Layer 1 — Firmware (Zephyr RTOS + ESP32)
- Motor PID control
- Odometry via wheel encoders
- IMU reading (MPU6050)
- micro-ROS bridge to Jetson

### Layer 2 — Robot Middleware (ROS 2 Jazzy)
- `genesis_core`: Robot lifecycle, state machine, OVYON command handling
- `genesis_nav`: Nav2, SLAM, path planning, room reaching
- `genesis_ai`: Perception bridge (YOLO detections → ROS 2 topics)
- `genesis_msgs`: Custom message definitions

### Layer 3 — AI Inference (Docker containers)
- `ai/vision`: YOLO-nano object detection (ONNX Runtime)
- `ai/audio`: Whisper STT
- `ai/vlm`: Phi-3-Vision local VLM
- `ai/learning`: LeRobot fine-tuning

### Layer 4 — OVYON Bridge (Rust)
- MQTT ↔ ROS 2 bidirectional bridge
- Telemetry publishing (position, battery, status)
- Command subscription (goto, patrol, dock)

### Layer 5 — Genesis World Engine (Hub-side)
- MuJoCo physics simulation
- Godot 3D visualization
- gsplat 3D reconstruction
- MemGPT + Qdrant memory

## Communication

```
OVYON Hub (MQTT) ──┬── ovyon-bridge (Rust) ──┬── ROS 2 Topics
                    │                          │
                    │                          ├── /joint_vibes/system/*
                    │                          ├── /joint_vibes/navigation/*
                    │                          ├── /joint_vibes/perception/*
                    │                          └── /joint_vibes/actuators/*
                    │
                    └── micro-ROS ── firmware (Zephyr)
```

## Map: Blueprint → Code

| Blueprint section | Code location |
|-------------------|---------------|
| Vision TRM (YOLO) | `ai/vision/serve_yolo.py` |
| Audio TRM (Whisper) | `ai/audio/serve_whisper.py` |
| VLM (Phi-3-V) | `ai/vlm/serve_phi3v.py` |
| ROS 2 DDS | `ros2/src/genesis_core/` |
| Nav2/SLAM | `ros2/src/genesis_nav/` |
| OVYON bridge | `ovyon-bridge/src/` |
| micro-ROS | `firmware/src/micro_ros.c` |
| Motor control | `firmware/src/motor_control.c` |
| MuJoCo simulation | `world-engine/simulation/` |
| Godot vis | `world-engine/godot/` |
