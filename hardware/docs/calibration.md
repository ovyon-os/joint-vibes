# Guide d'étalonnage — JOINT VIBES Gen 1

Ce document explique comment calibrer les capteurs et les paramètres de contrôle du robot.

## 1. Calibrage des encodeurs

### Objectif
Déterminer le nombre de ticks par mètre parcouru et vérifier la symétrie gauche/droite.

### Procédure
1. Placer le robot sur une surface plane avec un mètre au sol.
2. Lancer le service de test moteur via le firmware (mode `test_pwm`) :
   ```bash
   ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{linear: {x: 0.2}, angular: {z: 0.0}}'
   ```
3. Faire avancer le robot de 1 mètre.
4. Noter le nombre de ticks affichés sur `ros2 topic echo /odom`.
5. Répéter 3 fois et calculer la moyenne.

### Formule
```
meters_per_tick = distance_m / average_ticks
ticks_per_rev = average_ticks_for_one_wheel_revolution
```

### Paramètres à mettre à jour
Dans `firmware/src/main.c` :
```c
#define WHEEL_RADIUS_M 0.06f
#define WHEEL_BASE_M   0.24f
#define TICKS_PER_REV  20
```

## 2. Calibrage de la base (wheelbase)

### Procédure
1. Faire tourner le robot sur lui-même de 10 tours complets (3600°).
2. Mesurer l'erreur angulaire finale.
3. Ajuster `WHEEL_BASE_M` jusqu'à ce que 10 tours donnent 3600° ± 5°.

### Formule d'ajustement
```
new_wheelbase = old_wheelbase * (actual_angle / 3600.0)
```

## 3. Réglage PID des moteurs

### Paramètres par défaut
```c
motor->pid.kp = 0.8f;
motor->pid.ki = 0.05f;
motor->pid.kd = 0.01f;
```

### Méthode Ziegler-Nichols simplifiée
1. Mettre `ki = 0`, `kd = 0`.
2. Augmenter `kp` jusqu'à obtenir des oscillations régulières autour de la consigne.
3. Noter la valeur critique `Kcrit` et la période d'oscillation `Tcrit`.
4. Appliquer :
   ```
   kp = 0.6 * Kcrit
   ki = 2 * kp / Tcrit
   kd = kp * Tcrit / 8
   ```

### Vérification
La vitesse mesurée doit suivre la consigne sans dépassement supérieur à 10 %.

## 4. Calibrage du LiDAR

### Vérification du frame
```bash
ros2 launch genesis_nav nav.launch.py
ros2 run tf2_tools view_frames
```
Le frame `laser` doit être aligné avec `base_link` à la hauteur réelle du LiDAR.

### Ajustement dans `genesis_nav/config/nav2_params.yaml`
```yaml
laser:
  scan_height: 0.20
  min_range: 0.15
  max_range: 12.0
```

## 5. Calibrage de la caméra RealSense

### Vérification de l'image
```bash
ros2 launch realsense2_camera rs_launch.py
ros2 run rqt_image_view rqt_image_view
```

### Alignement
La caméra doit être horizontale. Utiliser un niveau à bulle sur le boîtier.

### Vérification de la profondeur
Pointer la caméra vers un mur plat à 1 m. Les distances mesurées doivent être uniformes.

## 6. Calibrage audio

### Niveau du micro
1. Émettre un son constant (clap ou tonalité).
2. Vérifier que le signal occupe 60-80 % de la plage dynamique.
3. Ajuster le gain logiciel dans `ai/audio/serve_whisper.py` si nécessaire.

### Niveau du haut-parleur
Tester le TTS avec différents volumes jusqu'à obtenir une voix claire sans distorsion.

## 7. Tests de navigation

### Test de ligne droite
```bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{linear: {x: 0.3}, angular: {z: 0.0}}' --once
```
Le robot doit avancer droit sur 2 mètres.

### Test de rotation
```bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{linear: {x: 0.0}, angular: {z: 0.5}}' --once
```
Le robot doit tourner de 90° en environ 3.1 secondes.

### Test de but
```bash
ros2 topic pub /robot/commands genesis_msgs/msg/OvyonCommand '{command: "goto", params: "{\"room\":\"salon\"}"}'
```
Le robot doit planifier un chemin et atteindre la pièce cible.

## 8. Sauvegarde des paramètres

Une fois l'étalonnage terminé, copier les valeurs dans :
- `firmware/src/main.c`
- `ros2/src/genesis_nav/config/nav2_params.yaml`
- `ros2/src/genesis_core/config/robot_params.yaml`

## Prochaine étape
Guide d'utilisation des capteurs (`hardware/docs/sensors.md`).
