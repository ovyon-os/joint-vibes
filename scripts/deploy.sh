#!/bin/bash
# deploy.sh — Install JOINT VIBES software stack on a Jetson/robot unit.
# Usage: ./deploy.sh --env production --serial JV-G1-000042

set -euo pipefail

ENV="production"
SERIAL=""
CONFIG_SRC=""
SKIP_DOCKER_PULL=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --env) ENV="$2"; shift 2 ;;
    --serial) SERIAL="$2"; shift 2 ;;
    --config) CONFIG_SRC="$2"; shift 2 ;;
    --skip-docker-pull) SKIP_DOCKER_PULL=true; shift ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

if [[ -z "$SERIAL" ]]; then
  echo "Usage: $0 --serial JV-G1-000042 [--env production] [--config path/to/unit.toml]"
  exit 1
fi

INSTALL_DIR="/opt/ovyon"
CONFIG_DIR="/etc/ovyon"
DATA_DIR="/var/lib/ovyon"

 echo "=== Deploying JOINT VIBES $SERIAL ($ENV) ==="

# 1. System setup
sudo mkdir -p "$INSTALL_DIR" "$CONFIG_DIR" "$DATA_DIR/maps" "$DATA_DIR/logs"
sudo apt-get update && sudo apt-get install -y docker.io docker-compose-plugin git curl

# 2. Install config
if [[ -n "$CONFIG_SRC" ]]; then
  sudo cp "$CONFIG_SRC" "$CONFIG_DIR/config.toml"
else
  echo "Warning: no config provided, using default $ENV config"
  sudo cp "config/$ENV.toml" "$CONFIG_DIR/config.toml"
fi

# 3. Install source code
sudo cp -r ovyon-bridge "$INSTALL_DIR/"
sudo cp -r ros2 "$INSTALL_DIR/"
sudo cp -r docker "$INSTALL_DIR/"
sudo cp -r scripts "$INSTALL_DIR/"
sudo cp -r config "$INSTALL_DIR/"

# 4. Pull / build Docker images
if [[ "$SKIP_DOCKER_PULL" == false ]]; then
  cd "$INSTALL_DIR/docker"
  sudo -E OVYON_ENV="$ENV" OVYON_SERIAL="$SERIAL" docker compose pull
fi

# 5. Install systemd services
sudo cp scripts/systemd/ovyon-robot.service /etc/systemd/system/ovyon-robot.service
sudo sed -i "s/{SERIAL}/$SERIAL/g" /etc/systemd/system/ovyon-robot.service
sudo sed -i "s/{ENV}/$ENV/g" /etc/systemd/system/ovyon-robot.service
sudo systemctl daemon-reload
sudo systemctl enable ovyon-robot.service

# 6. Register device
python3 scripts/register_device.py --serial "$SERIAL" --config "$CONFIG_DIR/config.toml"

echo "=== Deployment complete ==="
echo "Start: sudo systemctl start ovyon-robot"
echo "Logs: sudo journalctl -u ovyon-robot -f"
