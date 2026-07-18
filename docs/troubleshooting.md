# Guide de dépannage — JOINT VIBES Gen 1

Ce guide aide les techniciens et le support OVYON à diagnostiquer les problèmes sur le terrain.

## Collecte d'informations

### Diagnostique rapide
```bash
ssh ovyon@<robot-ip>
sudo /opt/ovyon/scripts/diagnostics.py --output /tmp/diag.json
cat /tmp/diag.json
```

### Logs en temps réel
```bash
sudo journalctl -u ovyon-robot -f
```

### Topics ROS 2
```bash
ros2 topic list
ros2 topic echo /robot/status
ros2 topic echo /robot/alerts
```

## Problèmes courants

### 1. Le robot ne démarre pas

**Symptômes** : aucune LED, aucun son.

**Vérifications** :
- Tension batterie au BMS > 12 V
- Fusible principal intact
- Interrupteur branché
- LED de l'alimentation 5 V allumée

**Actions** :
```bash
multimeter / BMS P+ P-
sudo systemctl status ovyon-robot
```

### 2. Pas de connexion MQTT

**Symptômes** : `Disconnected from MQTT broker` dans les logs.

**Vérifications** :
- Wi-Fi connecté : `iwconfig` ou `nmcli dev status`
- Broker accessible : `ping mqtt.ovyon.local`
- Certificat TLS valide
- Token non expiré

**Actions** :
```bash
sudo cat /etc/ovyon/config.toml | grep mqtt
sudo systemctl restart ovyon-robot
```

### 3. Navigation impossible

**Symptômes** : Nav2 rejete les goals.

**Vérifications** :
- Carte chargée : `ros2 topic echo /map`
- Localisation active : `ros2 topic echo /amcl_pose`
- LiDAR publie : `ros2 topic echo /scan`
- Pas d'erreur de transformation : `ros2 run tf2_tools view_frames`

**Actions** :
```bash
ros2 launch genesis_nav nav.launch.py
ros2 launch nav2_bringup navigation_launch.py
```

### 4. Odométrie fausse

**Symptômes** : le robot dérive, ne revient pas à la base.

**Causes** :
- Roues glissantes
- Paramètres encodeurs incorrects
- Wheelbase mal réglé

**Actions** : suivez `hardware/docs/calibration.md`.

### 5. Vision non fonctionnelle

**Symptômes** : pas de détection.

**Vérifications** :
- Conteneur `ai-vision` en cours : `docker ps`
- Caméra reconnue : `ls /dev/video*`
- Endpoint répond : `curl http://localhost:8001/health`

**Actions** :
```bash
docker logs ai-vision
sudo docker compose restart ai-vision
```

### 6. Audio non fonctionnel

**Symptômes** : pas de retour vocal, transcription impossible.

**Vérifications** :
- Périphériques audio : `arecord -l`, `aplay -l`
- Volume non muet
- Conteneur `ai-audio` démarré

### 7. Mise à jour OTA échouée

**Symptômes** : le robot reste sur une ancienne version.

**Vérifications** :
- Connectivité registry : `curl https://registry.ovyon.io/health`
- Espace disque suffisant
- Container Docker n'est pas corrompu

**Actions** :
```bash
sudo python3 /opt/ovyon/scripts/ota_update.py --check
sudo python3 /opt/ovyon/scripts/ota_update.py --apply
```

### 8. Batterie se décharge vite

**Causes** :
- Cellule défectueuse
- Consommation anormale (moteur bloqué, chauffe)
- BMS déséquilibré

**Actions** :
```bash
ros2 topic echo /robot/status | grep battery
sudo i2cdetect -y -r 1  # si BMS I2C
```

## Codes d'erreur

| Code | Signification | Action |
|------|---------------|--------|
| E01 | Perte MQTT | Vérifier réseau |
| E02 | Batterie critique | Retour base obligatoire |
| E03 | Collision | Vérifier obstacle |
| E04 | Perte localisation | Relancer SLAM |
| E05 | Caméra inaccessible | Redémarrer conteneur |
| E06 | Moteur gauche surchauffe | Vérifier mécanique |
| E07 | Moteur droit surchauffe | Vérifier mécanique |

## Contact support

support@ovyon.io — joindre le numéro de série et le fichier `/tmp/diag.json`.
