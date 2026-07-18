# Guide d'alimentation — JOINT VIBES Gen 1

Ce document décrit la gestion de l'énergie du robot JOINT VIBES Gen 1.

## 1. Architecture électrique

```
Batterie LiPo 4S 10000 mAh (14.8 V nominal, 16.8 V pleine charge)
                    │
            BMS 4S 30A
                    │
    ┌───────────────┼───────────────┐
    │               │               │
Driver moteur   DC-DC 5 V #1    DC-DC 5 V #2
(VMOT 14.8 V)   (Jetson)        (ESP32 + périphériques)
    │               │               │
Moteurs       Jetson Orin      ESP32-S3
              Nano 8GB         LiDAR 5 V
                               Caméra USB
                               Audio 5 V
```

## 2. Batterie

### Spécifications
- Chimie : LiPo (polymère lithium)
- Configuration : 4S (4 cellules en série)
- Capacité : 10000 mAh
- Tension nominale : 14.8 V
- Tension pleine charge : 16.8 V
- Tension minimale : 12.0 V (3.0 V/cellule)

### Autonomie estimée
- Consommation moyenne du robot : 25 W
- Énergie disponible : 14.8 V × 10 Ah = 148 Wh
- Autonomie : 148 Wh / 25 W ≈ **5h30**

## 3. BMS (Battery Management System)

### Rôles
- Protection contre la surcharge
- Protection contre la décharge profonde
- Équilibrage des cellules
- Protection contre les courts-circuits

### Connexions
| Fil | Destination |
|-----|-------------|
| B+ | Borne + batterie |
| B- | Borne - batterie |
| B1-B3 | Taps intermédiaires des cellules |
| P+ | Sortie positive vers interrupteur |
| P- | Sortie négative (masse) |

### Vérifications
- Tension de chaque cellule comprise entre 3.7 V et 4.2 V
- Écart max entre cellules < 0.05 V

## 4. Régulateurs DC-DC

### DC-DC #1 — Jetson Orin Nano
- Entrée : 7 V - 21 V
- Sortie : 5 V / 3 A minimum
- Recommandé : module DC-DC 5 V 5 A pour tenir les pics

### DC-DC #2 — Périphériques 5 V
- Sortie : 5 V / 3 A
- Alimente : ESP32-S3, LiDAR, audio, capteurs

## 5. Consommation par sous-système

| Composant | Tension | Consommation moyenne | Pic |
|-----------|---------|----------------------|-----|
| Jetson Orin Nano | 5 V | 7 W | 25 W |
| LiDAR RPLIDAR A2 | 5 V | 1.5 W | 3 W |
| RealSense D435i | 5 V | 3 W | 5 W |
| ESP32-S3 | 3.3 V | 0.5 W | 1 W |
| Moteurs DC | 14.8 V | 5 W | 30 W (démarrage) |
| Audio | 3.3 V | 0.5 W | 2 W |
| Encodeurs + IMU | 3.3 V | 0.2 W | 0.5 W |
| **Total** | | **~18 W** | **~67 W** |

## 6. Station de charge

### Principe
Contacts métalliques sur le robot viennent toucher des plots sur la station d'accueil.

### Schéma de charge
```
Alim 16.8 V / 2 A
        │
    BMS de charge 4S
        │
    Contacts de charge
        │
    BMS robot ──► Batterie
```

### Procédure de retour à la base
1. Le robot reçoit la commande `dock`.
2. Il navigue vers la station de charge connue.
3. Il s'aligne avec les contacts.
4. Il recule doucement jusqu'au contact.
5. Le BMS de charge détecte le courant et démarre la charge.

## 7. Surveillance de la batterie

### Niveau estimé
Le firmware surveille la tension batterie et estime le pourcentage :
- 16.8 V = 100 %
- 14.8 V = 50 %
- 12.0 V = 0 %

### Comportements automatiques
- **< 20 %** : alerte `low_battery`, demande de retour à la base.
- **< 10 %** : arrêt des moteurs, message d'urgence.
- **< 3.3 V/cellule** : coupure par le BMS.

## 8. Sécurité

- Ne jamais court-circuiter une batterie LiPo.
- Toujours charger dans un lieu ventilé, sous surveillance.
- Ne pas décharger en dessous de 12.0 V.
- Vérifier le gonflement des cellules régulièrement.
- Remplacer la batterie si l'autonomie chute de plus de 30 %.

## 9. Fusibles recommandés

| Circuit | Fusible |
|---------|---------|
| Alimentation principale | 15 A |
| Driver moteur | 10 A |
| DC-DC Jetson | 5 A |
| DC-DC périphériques | 5 A |

## Prochaine étape
Retour au README principal du projet pour lancer le système.
