# Guide des capteurs — JOINT VIBES Gen 1

Ce document décrit l'installation, la configuration et l'utilisation de chaque capteur du robot.

## 1. LiDAR RPLIDAR A2M12

### Rôle
- Création de la carte 2D de la maison (SLAM).
- Détection d'obstacles fixes et mobiles.
- Localisation du robot dans l'espace.

### Caractéristiques
- Portée : 0.15 m à 12 m
- Fréquence : 10 Hz
- Résolution angulaire : 0.9°
- Interface : UART 115200 bauds

### Configuration ROS 2
```yaml
laser:
  scan_topic: /scan
  frame_id: laser
  angle_min: -3.14159
  angle_max: 3.14159
  range_min: 0.15
  range_max: 12.0
```

### Vérification
```bash
ros2 launch rplidar_ros rplidar.launch.py
ros2 topic echo /scan
```

### Maintenance
- Nettoyer la vitre du LiDAR avec un chiffon microfibre.
- Vérifier que le moteur de rotation démarre à chaque mise sous tension.

## 2. Caméra Intel RealSense D435i

### Rôle
- Vision par ordinateur (YOLO, VLM).
- Carte de profondeur 3D complémentaire du LiDAR.
- Reconnaissance d'objets, de personnes, de dangers.

### Caractéristiques
- Résolution RGB : 1280×720 @ 30 fps
- Profondeur : 1280×720 @ 30 fps
- Champ de vision : 87° × 58°
- Interface : USB 3.0

### Configuration ROS 2
```bash
ros2 launch realsense2_camera rs_launch.py \
  depth_module.profile:=1280x720x30 \
  rgb_camera.profile:=1280x720x30 \
  align_depth.enable:=true
```

### Vérification
```bash
ros2 topic list | grep camera
ros2 run rqt_image_view rqt_image_view
```

### Conseils
- Utiliser un câble USB 3.0 court et de bonne qualité.
- Éviter la lumière directe du soleil sur les capteurs IR.

## 3. Encodeurs des roues

### Rôle
- Mesure précise de la distance parcourue.
- Calcul de l'odométrie du robot.
- Boucle de régulation PID des moteurs.

### Caractéristiques
- Type : incrémental quadrature (A/B)
- Résolution : 20 ticks/tour (avec codeur simple)
- Alimentation : 3.3 V ou 5 V

### Vérification
```bash
ros2 topic echo /odom
```
Faire tourner manuellement une roue et vérifier que les ticks augmentent.

## 4. IMU MPU6050

### Rôle
- Mesure de l'accélération et de la vitesse angulaire.
- Complément de l'odométrie pour la rotation.
- Détection de collisions/chutes.

### Caractéristiques
- Accéléromètre : ±2g/±4g/±8g/±16g
- Gyroscope : ±250°/s à ±2000°/s
- Interface : I2C

### Calibration
Placer le robot à plat et lire les offsets. Les axes X/Y de l'accéléromètre doivent être proches de 0, l'axe Z proche de 1g.

### Vérification
```bash
ros2 topic echo /imu/data
```

## 5. Microphones INMP441 (×2)

### Rôle
- Reconnaissance vocale (Whisper).
- Localisation directionnelle des sons.
- Interaction vocale avec l'utilisateur.

### Caractéristiques
- Interface I2S
- Réponse fréquentielle : 100 Hz - 10 kHz
- Sensibilité : -26 dBFS

### Placement
- Un micro à gauche du panneau avant.
- Un micro à droite du panneau avant.
- Distance entre les deux : environ 120 mm.

## 6. Haut-parleur 3W + MAX98357

### Rôle
- Retour vocal (TTS).
- Signaux sonores d'état.

### Caractéristiques
- Puissance : 3 W
- Interface I2S
- Amplificateur classe D

## 7. Bumper / capteurs tactiles

### Rôle
- Sécurité d'urgence en cas d'obstacle non détecté par le LiDAR.
- Arrêt immédiat des moteurs.

### Placement
- Bumper avant (obligatoire).
- Bumper arrière (recommandé).

### Comportement
Lors d'un appui, le firmware publie `collision` sur `robot/status`, arrête les moteurs et repasse en état `idle`.

## 8. Intégration logicielle

Tous les capteurs publient sur des topics ROS 2 :

| Capteur | Topic | Type de message |
|---------|-------|-----------------|
| LiDAR | /scan | sensor_msgs/LaserScan |
| RealSense | /camera/color/image_raw | sensor_msgs/Image |
| Encodeurs | /odom | nav_msgs/Odometry |
| IMU | /imu/data | sensor_msgs/Imu |
| Bumper | /robot/bumper | std_msgs/Bool |
| Micro | (traitement par `ai/audio`) | audio brut |

## Prochaine étape
Guide d'alimentation (`hardware/docs/power.md`).
