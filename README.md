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

### Simulation seule

```bash
# Lancer le simulateur MuJoCo
python world-engine/simulation/scripts/simulate.py --mode keyboard --record

# Lancer la stack ROS 2 dans Docker
docker compose -f docker/docker-compose.yml up
```

### Sur le robot

```bash
# 1. Compiler le firmware Zephyr
west build -b esp32s3_devkitc firmware
west flash

# 2. Lancer la passerelle OVYON
cd ovyon-bridge
cargo run

# 3. Lancer les nœuds ROS 2
ros2 launch genesis_core core.launch.py
ros2 launch genesis_nav nav.launch.py
ros2 launch genesis_ai ai.launch.py
```

## Modules logiciels

| Dossier | Description | État |
|---------|-------------|------|
| `ros2/` | ROS 2 Jazzy workspace (core, nav, ai, msgs) | ✅ Implémenté |
| `ovyon-bridge/` | Passerelle Rust MQTT ↔ ROS 2 | ✅ Implémenté |
| `firmware/` | Zephyr RTOS (moteurs PID, odométrie, micro-ROS) | ✅ Implémenté |
| `world-engine/` | Genesis World Engine (MuJoCo, Godot, gsplat) | ✅ Sim + visualisation |
| `ai/` | Conteneurs IA (YOLO, Whisper, Phi-3-V, LeRobot) | ✅ Implémentés |
| `docker/` | Docker Compose + Dockerfiles | ✅ Prêt |
| `hardware/` | BOM + guides (montage, câblage, calibration, capteurs, alim) | ✅ Documenté |
| `docs/` | Documentation technique d'architecture | ✅ |

## ROS 2 — Topics principaux

| Topic | Type | Description |
|-------|------|-------------|
| `/robot/commands` | `genesis_msgs/OvyonCommand` | Commandes OVYON reçues du hub |
| `/robot/status` | `genesis_msgs/RobotStatus` | État du robot |
| `/robot/alerts` | `genesis_msgs/AnomalyAlert` | Alertes (collision, personne, etc.) |
| `/cmd_vel` | `geometry_msgs/Twist` | Consignes moteurs |
| `/odom` | `nav_msgs/Odometry` | Odométrie du robot |
| `/perception/detection` | `genesis_msgs/Detection` | Objets détectés par YOLO |
| `/scan` | `sensor_msgs/LaserScan` | Nuage de points LiDAR |

## Commandes MQTT supportées

La passerelle `ovyon-bridge` accepte les commandes suivantes sur le topic `ovyon/control/robot_<id>/...` :

| Commande | Topic | Payload JSON |
|----------|-------|--------------|
| Aller à une pièce | `goto` | `{"room": "salon"}` |
| Patrouille | `patrol` | `{"mode": "sequential", "interval_min": 5}` |
| Retour base | `dock` | `{}` |
| Parler | `speak` | `{"message": "Bonjour", "lang": "fr"}` |
| Mode | `set_mode` | `"auto"` |

## Déploiement à l'échelle (bêta 100 unités)

```bash
# Provisionner 100 unités
make provision

# Déployer sur un robot
make deploy SERIAL=JV-G1-000042

# Calibration en usine
python scripts/factory_calibrate.py --serial JV-G1-000042

# Mise à jour OTA
python scripts/ota_update.py --apply

# Diagnostic
python scripts/diagnostics.py --output /tmp/diag.json
```

## Tests

```bash
make test
```

## Liens utiles

### Technique
- [BOM Gen 1](hardware/bom/BOM_GEN1.md)
- [Guide de montage](hardware/docs/assembly.md)
- [Guide de câblage](hardware/docs/wiring.md)
- [Guide d'étalonnage](hardware/docs/calibration.md)
- [Guide des capteurs](hardware/docs/sensors.md)
- [Guide d'alimentation](hardware/docs/power.md)
- [Architecture technique](docs/architecture.md)
- [Sécurité](docs/security.md)
- [Dépannage](docs/troubleshooting.md)

### Utilisateur
- [Manuel de l'utilisateur](docs/operator_manual.md)

## Licence

SYNOMIX Labs — Open source (licence à définir)
