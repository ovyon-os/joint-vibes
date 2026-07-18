# J.O.I.N.T. VIBES

**Joint Open Intelligence Network Technology — Versatile Intelligence for Behavioral & Embodied Systems**

Robot domestique autonome intégré à l'écosystème OVYON. Navigation SLAM, vision IA locale, commande vocale via AION, apprentissage par imitation.

## Architecture

```
┌─────────────────────────────────────────────┐
│           OVYON Écosystème (Hub)             │
│   MQTT │ World Engine │ AION │ Dashboard     │
└─────────────────┬───────────────────────────┘
                  │ OVMP (MQTT)
┌─────────────────▼───────────────────────────┐
│         J.O.I.N.T. VIBES Robot OS            │
│                                              │
│  ┌──────────────┐  ┌──────────────────────┐ │
│  │  genesis-ai   │  │  genesis-nav         │ │
│  │  (YOLO,       │  │  (Nav2, SLAM,        │ │
│  │   Whisper,    │  │   cartographie)      │ │
│  │   Phi-3-V)   │  └──────────────────────┘ │
│  └──────────────┘                            │
│  ┌──────────────┐  ┌──────────────────────┐ │
│  │ genesis-core  │  │ ovyon-bridge (Rust) │ │
│  │ (ROS 2 DDS)   │  │ (MQTT ↔ ROS 2)      │ │
│  └──────────────┘  └──────────────────────┘ │
│  ┌────────────────────────────────────────┐ │
│  │ Firmware (Zephyr + micro-ROS)          │ │
│  │ Moteurs PID │ Odométrie │ IMU          │ │
│  └────────────────────────────────────────┘ │
└─────────────────────────────────────────────┘
```

## Démarrage rapide

```bash
# Simulation uniquement (sans hardware)
docker compose -f docker/docker-compose.yml up ros2-core
```

## Structure du repo

| Dossier | Description |
|---------|-------------|
| `ros2/` | ROS 2 Jazzy workspace (core, nav, ai, msgs) |
| `ovyon-bridge/` | Passerelle Rust MQTT ↔ ROS 2 |
| `firmware/` | Zephyr RTOS (moteurs, micro-ROS) |
| `world-engine/` | Genesis World Engine (simulation, Godot, gsplat) |
| `ai/` | Conteneurs IA (YOLO, Whisper, Phi-3-V) |
| `docker/` | Docker Compose + Dockerfiles |
| `hardware/` | BOM, CAD, schémas |
| `docs/` | Documentation technique |

## Licence

SYNOMIX Labs — Open source (licence à définir)
