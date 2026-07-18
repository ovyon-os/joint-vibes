# Guide de câblage — JOINT VIBES Gen 1

Ce document détaille les connexions électriques entre les sous-systèmes du robot.

## Vue d'ensemble

```
Batterie 4S (14.8 V)
       │
       ├── BMS 4S 30A
       │      │
       │      ├── Interrupteur principal
       │      │        │
       │      │        ├── Fusible 10 A ──► Driver moteur (VMOT)
       │      │        │                        │
       │      │        │                        ├── Moteur gauche
       │      │        │                        └── Moteur droit
       │      │        │
       │      │        ├── DC-DC 5 V/3 A #1 ──► Jetson Orin Nano (5 V barrel ou USB-C PD)
       │      │        │
       │      │        └── DC-DC 5 V/3 A #2 ──► ESP32-S3
       │      │                                      ├── LiDAR (5 V)
       │      │                                      ├── Caméra RealSense (USB)
       │      │                                      ├── Micros + haut-parleur (I2S)
       │      │                                      └── Bumper + encodeurs
```

## 1. Alimentation principale

| Source | Destination | Tension | Fil | Protection |
|--------|-------------|---------|-----|------------|
| Batterie + | BMS B+ | 14.8 V | 14 AWG | - |
| Batterie - | BMS B- | GND | 14 AWG | - |
| BMS P+ | Interrupteur | 14.8 V | 14 AWG | - |
| Interrupteur | Driver VMOT | 14.8 V | 16 AWG | Fusible 10 A |
| Interrupteur | DC-DC #1 IN+ | 14.8 V | 18 AWG | Fusible 5 A |
| Interrupteur | DC-DC #2 IN+ | 14.8 V | 18 AWG | Fusible 5 A |
| BMS P- | GND commun | GND | 14 AWG | - |

**Règle d'or** : toutes les masses (BMS, Jetson, ESP32, driver) doivent être reliées à un point de masse commun.

## 2. Moteurs et driver

### Driver L298N

| Signal | Pin driver | Destination | Note |
|--------|------------|-------------|------|
| VMOT | +12 V | Alim 14.8 V | Le L298N supporte jusqu'à 35 V |
| GND | GND | Masse commune | - |
| ENA | ENA | ESP32 GPIO 12 | PWM moteur gauche |
| IN1 | IN1 | ESP32 GPIO 13 | Direction gauche |
| IN2 | IN2 | ESP32 GPIO 14 | Direction gauche |
| IN3 | IN3 | ESP32 GPIO 15 | Direction droite |
| IN4 | IN4 | ESP32 GPIO 16 | Direction droite |
| ENB | ENB | ESP32 GPIO 17 | PWM moteur droit |
| OUT1/OUT2 | OUT1/OUT2 | Moteur gauche | - |
| OUT3/OUT4 | OUT3/OUT4 | Moteur droit | - |

### Driver BTS7960 (plus robuste)

| Signal | Pin driver | Destination | Note |
|--------|------------|-------------|------|
| VCC | B+ | Alim 14.8 V | - |
| GND | GND | Masse | - |
| R_PWM | RPWM | ESP32 GPIO 12 | PWM droit |
| L_PWM | LPWM | ESP32 GPIO 13 | Direction droit |
| R_EN | R_EN | ESP32 GPIO 14 | Enable droit |
| L_EN | L_EN | ESP32 GPIO 15 | Enable droit |
| Idem pour le second BTS7960 côté gauche | | | |

## 3. Encodeurs

| Encodeur | Signal | ESP32 GPIO | Note |
|----------|--------|------------|------|
| Gauche | VCC | 3.3 V | - |
| Gauche | GND | GND | - |
| Gauche | A | GPIO 4 | Interruption externe |
| Gauche | B | GPIO 5 | - |
| Droite | VCC | 3.3 V | - |
| Droite | GND | GND | - |
| Droite | A | GPIO 6 | Interruption externe |
| Droite | B | GPIO 7 | - |

## 4. LiDAR RPLIDAR A2M12

| Signal | Destination | Note |
|--------|-------------|------|
| 5 V | DC-DC #2 OUT+ | Consommation ~1.5 A peak |
| GND | GND | - |
| TXD | Jetson USB-TTL RX | UART 115200 bauds |
| RXD | Jetson USB-TTL TX | Optionnel |
| PWM | Non connecté ou ESP32 GPIO 18 | Contrôle vitesse rotation |

## 5. Caméra Intel RealSense D435i

| Signal | Destination | Note |
|--------|-------------|------|
| USB-C | Port USB 3.0 Jetson | Utiliser un câble court blindé |
| - | - | Alimentation fournie par USB |

## 6. Audio (INMP441 + MAX98357)

### Microphones I2S (×2)

| Signal | ESP32 GPIO | Note |
|--------|------------|------|
| VDD | 3.3 V | - |
| GND | GND | - |
| SCK | GPIO 26 | Bit clock |
| WS | GPIO 25 | Word select / L/R |
| SD | GPIO 33 | Data |
| L/R | GND / 3.3 V | Gauche=GND, Droite=3.3 V |

### MAX98357 (amplificateur + haut-parleur)

| Signal | ESP32 GPIO | Note |
|--------|------------|------|
| VIN | 3.3 V / 5 V | Selon module |
| GND | GND | - |
| BCLK | GPIO 26 | Partagé avec micro |
| LRC | GPIO 25 | Partagé avec micro |
| DIN | GPIO 19 | Data out vers ampli |
| GAIN | GND | Gain fixe |

## 7. Bumper / capteurs tactiles

| Capteur | Signal | ESP32 GPIO | Note |
|---------|--------|------------|------|
| Bumper avant | OUT | GPIO 21 | Pull-up interne |
| Bumper arrière | OUT | GPIO 22 | Pull-up interne |

## 8. IMU MPU6050

| Signal | ESP32 GPIO | Note |
|--------|------------|------|
| VCC | 3.3 V | - |
| GND | GND | - |
| SCL | GPIO 22 | I2C |
| SDA | GPIO 21 | I2C |
| AD0 | GND | Adresse 0x68 |

**Attention** : les GPIO 21/22 sont aussi utilisés pour le bumper et l'IMU. Si conflit, utiliser un autre GPIO pour le bumper (ex. GPIO 23).

## 9. Tableau récapitulatif des GPIO ESP32-S3

| GPIO | Fonction | Type |
|------|----------|------|
| 4 | Encoder gauche A | Entrée IRQ |
| 5 | Encoder gauche B | Entrée |
| 6 | Encoder droit A | Entrée IRQ |
| 7 | Encoder droit B | Entrée |
| 12 | PWM moteur gauche | Sortie PWM |
| 13 | Direction moteur gauche | Sortie |
| 14 | PWM moteur droit | Sortie PWM |
| 15 | Direction moteur droit | Sortie |
| 16 | Enable moteur | Sortie |
| 17 | Libre | - |
| 21 | I2C SDA / Bumper | Entrée/Sortie |
| 22 | I2C SCL | Entrée/Sortie |
| 25 | I2S WS | Sortie |
| 26 | I2S SCK | Sortie |
| 33 | I2S SD in | Entrée |
| 19 | I2S SD out | Sortie |
| 34 | UART TX (micro-ROS) | Sortie |
| 35 | UART RX (micro-ROS) | Entrée |
| 38 | USB-JTAG | Débogage |

## 10. Vérifications

- [ ] Continuité de la masse entre tous les modules
- [ ] Tension 5 V stable sous charge (≥ 4.9 V)
- [ ] Tension batterie au repos : 16.8 V (pleine charge) à 14.0 V (déchargée)
- [ ] Aucun court-circuit entre les phases moteur
- [ ] Fusibles dimensionnés (ne jamais les shunter)

## Prochaine étape
Guide d'étalonnage (`hardware/docs/calibration.md`).
