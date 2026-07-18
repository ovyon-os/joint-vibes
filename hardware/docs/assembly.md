# Guide de montage — JOINT VIBES Gen 1

Ce document décrit l'assemblage mécanique du robot JOINT VIBES Gen 1. Suivez l'ordre proposé pour éviter de devoir démonter des pièces.

## Prérequis

- Tournevis cruciforme PH1/PH2
- Clés Allen 2 / 2.5 / 3 mm
- Pince à dénuder / fer à souder (optionnel pour la connectique)
- Colle Loctite 243 (frein filet faible)
- Niveau à bulle courte

## 1. Préparation du châssis

### Pièces nécessaires
- Châssis différentiel (aluminium ou impression 3D renforcée)
- 4 roues (2 motrices + 2 folles)
- Moteurs DC MY6812 avec réducteur et encodeur
- Supports moteur × 2

### Étapes
1. **Fixer les supports moteur** sur le châssis principal avec 4 vis M4×12 par support. Vérifier l'alignement : l'axe moteur doit être parallèle au grand axe du châssis.
2. **Monter les moteurs** sur les supports en coulissant le réducteur dans le logement. Serrer les 2 vis de serrage M3.
3. **Installer les roues motrices** sur les arbres de sortie. Serrer l'écrou à fond, puis reculer d'un quart de tour pour ne pas bloquer le roulement.
4. **Monter les roues folles** à l'avant et à l'arrière du châssis. Elles doivent être légèrement plus basses que les roues motrices pour assurer la stabilité.
5. **Vérifier la planéité** : poser le châssis sur une surface plane. Les 4 roues doivent toucher le sol. Si nécessaire, ajouter des rondelles d'ajustement.

## 2. Installations verticales

### Plaque intermédiaire
1. Installer 4 entretoises M3×30 mm aux coins du châssis.
2. Poser la plaque intermédiaire sur les entretoises et la fixer avec des écrous M3.

### Plaque supérieure
1. Installer 4 entretoises M3×40 mm au-dessus de la plaque intermédiaire.
2. Fixer la plaque supérieure. Elle accueillera :
   - NVIDIA Jetson Orin Nano
   - LiDAR RPLIDAR A2M12
   - Hub USB / caméra

## 3. Montage des moteurs et encodeurs

1. **Fixer les encodeurs incrémentaux** (KY-040 ou codeur intégré) sur l'axe arrière du moteur.
2. **Câbler l'encodeur** : VCC (3.3 V), GND, A, B. Garder les fils courts et torsadés pour réduire les parasites.
3. **Noter la polarité** des moteurs : noter quel fil fait tourner la roue vers l'avant quand il est positif.

## 4. Assemblage du panneau avant

1. Fixer la caméra RealSense D435i au centre du panneau avant, orientée vers l'avant avec une légère élévation (~10°).
2. Fixer les 2 microphones INMP441 de part et d'autre de la caméra, orientés vers l'avant.
3. Fixer le haut-parleur 3W sous le panneau avant, grille tournée vers l'utilisateur.
4. Fixer le bumper mécanique (ou capteur tactile) en bas du panneau avant.

## 5. Installation du LiDAR

1. Fixer le RPLIDAR A2M12 au centre de la plaque supérieure.
2. Le centre optique du LiDAR doit être à une hauteur comprise entre 150 et 250 mm du sol.
3. Vérifier qu'aucun câble ne passe dans le champ de vue à 360°.

## 6. Installation de l'électronique

1. **Jetson Orin Nano** : fixer sur la plaque supérieure avec des entretoises. Connecteur alimentation à l'arrière.
2. **ESP32-S3** : fixer sur la plaque intermédiaire, près des moteurs.
3. **Driver moteur** : fixer sur la plaque intermédiaire, près de l'ESP32 et des moteurs.
4. **Régulateurs DC-DC** : fixer près de la batterie.
5. **Batterie** : loger dans le compartiment arrière du châssis, maintenue par un velcro ou un support imprimé.

## 7. Contrôles avant première mise sous tension

- [ ] Aucun fil ne frotte contre les roues ou les poulies.
- [ ] Le LiDAR tourne librement.
- [ ] Le châssis est stable sur 4 points.
- [ ] Les masses sont bien reliées entre elles.
- [ ] L'interrupteur général coupe bien l'alimentation.

## Sécurité

- Ne jamais connecter la batterie LiPo sans le BMS.
- Toujours débrancher la batterie avant de modifier le câblage.
- Vérifier la polarité de chaque connexion avant de mettre sous tension.

## Schéma d'assemblage (description textuelle)

```
       [Plaque supérieure]
    LiDAR      Jetson     Antenne
       [Plaque intermédiaire]
    ESP32   Driver moteur   DC-DC
       [Châssis]
    MoteurG ~~~~ RoueG     RoueFolles
    MoteurD ~~~~ RoueD
       [Dessous]
    Batterie + BMS
```

## Prochaine étape
Passer au guide de câblage (`hardware/docs/wiring.md`).
