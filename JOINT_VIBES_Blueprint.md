# J.O.I.N.T. VIBES
## Joint Open Intelligence Network Technology — Versatile Intelligence for Behavioral & Embodied Systems

> **Une déclinaison robotique de l'écosystème OVYON / SYNOMIX Labs**
> *"L'intelligence qui marche, voit, rêve et apprend — chez vous, pour vous, sans jamais vous espionner."*

---

## TABLE DES MATIÈRES

1. [Identité & Vision](#1-identité--vision)
2. [Ce Que J.O.I.N.T. VIBES Peut Faire](#2-ce-que-joint-vibes-peut-faire)
3. [Architecture Technique Complète](#3-architecture-technique-complète)
4. [GENESIS WORLD ENGINE — Le Module de Génération de Monde](#4-genesis-world-engine--le-module-de-génération-de-monde)
5. [Intégration dans l'Écosystème OVYON](#5-intégration-dans-lécosystème-ovyon)
6. [L'Ampleur du Projet — Ce Que Ça Change](#6-lampleur-du-projet--ce-que-ça-change)
7. [Simulations Financières (3 Scénarios)](#7-simulations-financières-3-scénarios)
8. [Roadmap Détaillée (24 Mois)](#8-roadmap-détaillée-24-mois)
9. [Risques & Atténuation](#9-risques--atténuation)
10. [Impact Sociétal & Positionnement Global](#10-impact-sociétal--positionnement-global)

---

## 1. IDENTITÉ & VISION

### Signification du Nom

**J.O.I.N.T.** = **J**oint **O**pen **I**ntelligence **N**etwork **T**echnology
**VIBES** = **V**ersatile **I**ntelligence for **B**ehavioral & **E**mbodied **S**ystems

Le mot "Joint" est intentionnellement double-sens :
- **Articulation** (joint mécanique) → La physicalité du robot, ses membres articulés
- **Connexion** → Le pont entre le monde physique et l'écosystème OVYON
- **Collaboration** → L'intelligence partagée entre le robot, la maison et ses habitants

Le mot "VIBES" ancre le projet dans une identité :
- **Moderne, africaine, accessible** — pas un robot de laboratoire froid et inaccessible
- **Ambiance**, présence, caractère — un compagnon qui s'intègre à votre vie

### Positionnement

```
J.O.I.N.T. VIBES n'est pas un aspirateur robot.
J.O.I.N.T. VIBES n'est pas un robot industriel.
J.O.I.N.T. VIBES est un agent physique autonome,
intégré au réseau OVYON, capable d'apprendre,
d'agir et de s'améliorer — 100 % localement.
```

### Philosophie Fondamentale

- **Local-First** : Aucune image de votre maison ne quitte votre réseau
- **Learn-First** : Le robot apprend de vous, pas d'une base de données externe
- **Open-First** : Tout le code est auditable, forkable, contributable
- **Africa-First** : Conçu pour les réalités locales (réseaux instables, coupures de courant, multilinguisme)

---

## 2. CE QUE J.O.I.N.T. VIBES PEUT FAIRE

### 2.1 Capacités Immédiates (MVP — Génération 1)

#### Navigation Autonome
- Cartographie complète de votre maison (SLAM 2D/3D)
- Navigation entre pièces sans heurter les obstacles
- Retour automatique à la base de recharge
- Gestion des zones interdites définies par l'utilisateur

#### Vision & Perception Locale
- Détection de personnes, animaux, objets (modèles YOLO embarqués)
- Reconnaissance faciale locale (les membres du foyer uniquement)
- Détection d'anomalies visuelles (fuite d'eau, fumée, fenêtre ouverte)
- Estimation de l'état des pièces (rangée / en désordre)

#### Communication Vocale Locale
- Intégration native avec AION (l'IA vocale de l'écosystème OVYON)
- Réponse à des commandes en français, fon et autres langues configurées
- Synthèse vocale embarquée pour feedback en temps réel
- Dialogue contextuel simple ("Je vais dans la cuisine — veux-tu que j'allume la lumière ?")

#### Automatisations Domotiques Actives
- Allumer/éteindre les appareils OVYON sur son passage
- Rapporter l'état physique des pièces au serveur OVYON
- Déclencher des scénarios domotiques par sa présence ou ses observations
- Servir de relais mobile pour des capteurs temporaires

#### Surveillance & Patrouille
- Mode patrouille planifiée (rondes à intervalles configurables)
- Capture photo/vidéo d'anomalies avec notification via OVYON
- Détection d'intrusion et alerte sonore locale
- Journal visuel quotidien de l'état de la maison

### 2.2 Capacités Avancées (Génération 2 — avec apprentissage embarqué)

#### Apprentissage Par Imitation (On-Device)
- Enregistrement de démonstrations gestuelles de l'utilisateur
- Fine-tuning local de modèles comportementaux (Diffusion Policy, ACT)
- Reproduction autonome des tâches apprises avec adaptation visuelle
- Exemples de tâches apprenables :
  - Ramasser et ranger un objet désigné
  - Apporter un verre d'eau à une personne spécifique
  - Trier du linge par couleur (avec bras optionnel)
  - Vérifier si une fenêtre est fermée avant de quitter la pièce

#### Modèle du Monde Embarqué (World Model Local)
- Compréhension causale de la maison ("Si la porte est ouverte et qu'il pleut, le couloir sera mouillé")
- Prédiction des besoins basée sur les habitudes observées
- Interaction avec le World Model du serveur OVYON via MQTT (mise en commun des inférences)
- Anticipation des actions utilisateur avant qu'elles soient demandées

#### VLM Local (Vision-Language Model)
- Compréhension d'ordres complexes en langage naturel associés à la vision
- Réponses descriptives sur ce que le robot voit ("Il reste deux pommes sur la table")
- Lecture d'étiquettes, d'écrans de télévision, de notices
- Assistance aux personnes âgées ou à mobilité réduite

#### Apprentissage Fédéré Inter-Robots (OVYON Federated Network)
- Si plusieurs J.O.I.N.T. VIBES sont déployés dans différents foyers (avec consentement opt-in)
- Partage des gradients d'apprentissage anonymisés (ε-Differential Privacy)
- Les robots s'améliorent collectivement sans jamais partager de données brutes
- Modèles communs distribués via le serveur OVYON National (tier supérieur)

### 2.3 Capacités Futures (Génération 3 — Horizon 5 ans)

- **Bras articulé modulaire** : Manipulation d'objets du quotidien
- **Interaction médicale légère** : Rappel de médicaments, mesure de tension (capteurs intégrés)
- **Coordination multi-robots** : Deux J.O.I.N.T. VIBES qui collaborent dans une grande maison
- **Interface BCI légère** : Commande par gestes ou expression faciale pour personnes à mobilité réduite
- **Déploiement agricole** : Version outdoor pour inspection de cultures (partenariat AGRITECH)
- **Version entreprise** : Patrouille de bureaux, inventaire d'entrepôts, assistance aux visiteurs

---

## 3. ARCHITECTURE TECHNIQUE COMPLÈTE

### 3.1 Vue Globale du Système

```
╔═══════════════════════════════════════════════════════════════════════════╗
║                    ÉCOSYSTÈME OVYON (Serveur Local)                       ║
║         MQTT Broker │ World Model │ AION │ Dashboard Web & Mobile         ║
╚═══════════════════════════════════════╦═══════════════════════════════════╝
                                        ║ Wi-Fi / LAN (OVMP Protocol)
╔═══════════════════════════════════════╩═══════════════════════════════════╗
║                      J.O.I.N.T. VIBES ROBOT OS                           ║
║                                                                           ║
║  ┌─────────────────────────────────────────────────────────────────────┐  ║
║  │  COUCHE IA (NVIDIA Jetson Orin Nano 8GB)                           │  ║
║  │                                                                     │  ║
║  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌───────────┐ │  ║
║  │  │ Vision TRM   │ │  Audio TRM   │ │  World Model │ │ VLM Local │ │  ║
║  │  │ (YOLO-nano)  │ │  (Whisper)   │ │  (Causal)    │ │ (Phi-3-V) │ │  ║
║  │  └──────────────┘ └──────────────┘ └──────────────┘ └───────────┘ │  ║
║  │                                                                     │  ║
║  │  [PyTorch + LeRobot] [ONNX Runtime] [TensorRT-LLM] [llama.cpp]    │  ║
║  └───────────────────────────────┬─────────────────────────────────────┘  ║
║                                  │ (Inter-container via DDS/ROS 2)        ║
║  ┌───────────────────────────────▼─────────────────────────────────────┐  ║
║  │  COUCHE LOGIQUE (Ubuntu LTS + Docker + ROS 2 Jazzy)                │  ║
║  │                                                                     │  ║
║  │  ┌─────────────┐ ┌──────────────┐ ┌──────────────┐ ┌───────────┐  │  ║
║  │  │genesis-core │ │ genesis-nav  │ │ genesis-ai   │ │ovyon-bridge│  │  ║
║  │  │ (ROS 2 DDS) │ │ (Nav2/SLAM)  │ │(PyTorch/LRbt)│ │(MQTT/Rust) │  │  ║
║  │  └─────────────┘ └──────────────┘ └──────────────┘ └───────────┘  │  ║
║  └───────────────────────────────┬─────────────────────────────────────┘  ║
║                                  │ micro-ROS (UART/USB à 921600 bauds)    ║
║  ┌───────────────────────────────▼─────────────────────────────────────┐  ║
║  │  COUCHE TEMPS RÉEL (STM32 / ESP32 + Zephyr RTOS)                  │  ║
║  │                                                                     │  ║
║  │  Contrôle PID moteurs │ Odométrie │ Capteurs IMU │ Arrêt urgence   │  ║
║  └─────────────────────────────────────────────────────────────────────┘  ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

### 3.2 Stack Technologique Détaillée

| Couche | Technologie | Rôle |
|--------|-------------|------|
| **Hardware Robot (Base mobile)** | Châssis différentiel custom, moteurs DC brushless | Déplacement physique |
| **Firmware** | Zephyr RTOS + micro-ROS | Contrôle moteurs, sécurité temps réel |
| **Carte de calcul principale** | NVIDIA Jetson Orin Nano 8GB (40 TOPS) | Cerveau du robot |
| **OS embarqué** | Ubuntu 22.04 LTS + JetPack SDK | Base système |
| **Conteneurisation** | Docker + Docker Compose | Isolation modules |
| **Middleware robotique** | ROS 2 Jazzy Jalisco | Communication inter-modules |
| **Navigation** | Nav2 + SLAM Toolbox | Cartographie & déplacement autonome |
| **Vision IA** | YOLO-nano (INT8) via ONNX Runtime | Détection temps réel |
| **Audio IA** | Whisper-tiny quantifié | STT local |
| **VLM** | Phi-3-Vision (4-bit) via llama.cpp | Compréhension visio-linguistique |
| **Apprentissage** | PyTorch + Hugging Face LeRobot | Entraînement comportemental |
| **Passerelle OVYON** | Rust (service Tokio + paho-mqtt) | Connexion écosystème domotique |
| **Protocole domotique** | OVMP (MQTT sur port 1883) | Standard maison OVYON |
| **Capteurs** | LiDAR 2D + caméra de profondeur RealSense D435i | Perception de l'environnement |
| **Alimentation** | Batterie LiPo 4S 10000 mAh + dock de recharge autonome | Autonomie & recharge |

### 3.3 Topics ROS 2 Principaux

```
/joint_vibes/
  ├── perception/
  │   ├── camera/image_raw          → Flux caméra principale
  │   ├── camera/depth              → Carte de profondeur
  │   ├── lidar/scan                → Scan LiDAR 2D
  │   ├── detections/objects        → Objets détectés (YOLO)
  │   └── detections/persons        → Personnes détectées
  ├── navigation/
  │   ├── pose                      → Position du robot dans la maison
  │   ├── goal                      → Destination demandée
  │   ├── map                       → Carte SLAM active
  │   └── status                    → Statut de navigation
  ├── voice/
  │   ├── input/audio               → Entrée microphone
  │   └── output/speech             → Synthèse vocale
  ├── actuators/
  │   ├── cmd_vel                   → Commandes de vitesse
  │   └── arm/joints (opt)          → Angles bras articulé
  ├── system/
  │   ├── battery                   → Niveau batterie
  │   ├── temperature               → Température CPU/GPU
  │   └── heartbeat                 → Pulse système
  └── ovyon/
      ├── commands/inbound          → Commandes reçues d'OVYON
      └── telemetry/outbound        → Données envoyées à OVYON
```

### 3.4 Topics MQTT OVYON (Pont Robot ↔ Maison)

```
ovyon/devices/robot_joint_001/
  ├── position          → {"room": "salon", "x": 2.3, "y": 1.7, "heading": 45}
  ├── battery           → {"percent": 78, "charging": false}
  ├── status            → {"state": "patrolling", "task": "inspection_nuit"}
  ├── camera/snapshot   → Base64 JPEG (sur demande ou anomalie)
  └── alert             → {"type": "anomalie", "description": "fenêtre ouverte chambre"}

ovyon/control/robot_joint_001/
  ├── goto              → {"room": "cuisine"}
  ├── patrol            → {"mode": "start", "interval_min": 30}
  ├── dock              → "return_to_base"
  └── speak             → {"message": "Le dîner est prêt", "lang": "fr"}
```

---

## 4. GENESIS WORLD ENGINE — Le Module de Génération de Monde

> *"Le robot explore la réalité le jour. Il rêve et apprend la nuit. Il revient plus fort au matin."*

### 4.1 Concept Fondamental

Le **Genesis World Engine** est le module qui transforme J.O.I.N.T. VIBES d'un simple robot autonome en une **plateforme d'intelligence incarnée auto-apprenante**. Inspiré de Genie 3 (Google DeepMind), il est entièrement repensé pour fonctionner **100 % en local**, hébergé sur le serveur OVYON (hub central), et non sur le robot lui-même.

**Principe clé :**

```
RÉALITÉ ──────► SCAN 3D ──────► JUMEAU NUMÉRIQUE ──────► SIMULATION
   │              (robot)          (World Engine)          (physique)
   │                                     │                     │
   └─────────────────────────────────────┤                     │
                                         ▼                     │
                                   NOUVELLES              COMPORTEMENTS
                                   COMPÉTENCES ◄──────── ENTRAÎNÉS
                                   (déployées sur le robot)
```

Le robot vit dans deux mondes simultanément :
- **Le monde réel** : il navigue, observe, agit
- **Le monde virtuel** : il s'entraîne, teste, échoue sans risque, optimise

### 4.2 Pourquoi sur le Hub OVYON et pas sur le Robot ?

Le Jetson Orin Nano embarqué est déjà sollicité par la navigation, la vision et l'audio en temps réel. La génération de monde est un processus lourd mais **non temps-réel** — il peut se faire en arrière-plan sur le hub OVYON Core (qui dispose de beaucoup plus de ressources) pendant que le robot opère normalement.

```
┌─────────────────────────────────────────────────────────────────┐
│                    SERVEUR OVYON CORE (Hub)                      │
│                                                                   │
│   ┌────────────────────────────────────────────────────────┐    │
│   │          GENESIS WORLD ENGINE MODULE                    │    │
│   │                                                         │    │
│   │  [Reconstruction 3D]   [Simulation Physique]           │    │
│   │   gsplat / LGM          MuJoCo / Isaac Lab             │    │
│   │                                                         │    │
│   │  [Rendu & Visualisation] [Génération Procédurale]       │    │
│   │   Godot Engine (Rust)    DreamGaussian                  │    │
│   │                                                         │    │
│   │  [Agents Cognitifs]    [Mémoire Long Terme]            │    │
│   │   Ollama + Llama-3     MemGPT + Qdrant (vector DB)     │    │
│   └────────────────────────────────────────────────────────┘    │
│                             │                                     │
│            OVMP Protocol (réseau local)                          │
└─────────────────────────────┼───────────────────────────────────┘
                              │
              ┌───────────────▼──────────────┐
              │      J.O.I.N.T. VIBES        │
              │   [Scan caméra + LiDAR]       │
              │   [Exécution comportements]   │
              │   [Feedback physique réel]    │
              └──────────────────────────────┘
```

### 4.3 Stack Technologique Open Source Complète

| Sous-module | Technologie | Rôle | Licence |
|-------------|-------------|------|---------|
| **Reconstruction 3D** | `gsplat` (3D Gaussian Splatting) | Transforme les vidéos du robot en scène 3D photoréaliste en quelques minutes | Apache 2.0 |
| **Génération 3D IA** | `DreamGaussian` / `LGM` | Génère des objets 3D texturés depuis une seule image (ex: "à quoi ressemble ce meuble ?") en <5s | MIT |
| **Simulation Physique** | `MuJoCo` (DeepMind open source) | Simule des milliers d'interactions physiques (saisies, déplacements, contacts) à grande vitesse | Apache 2.0 |
| **Entraînement Robotique** | `Isaac Lab` (NVIDIA) | Pipeline d'apprentissage par renforcement accéléré GPU pour comportements moteurs complexes | BSD |
| **Moteur de Rendu** | `Godot Engine 4` + `godot-rust` | Visualisation du monde virtuel, interface 3D pour l'utilisateur | MIT |
| **Génération Visuelle** | `ComfyUI` + `Stable Diffusion XL` local | Génère des images de nouvelles zones ou scénarios hypothétiques | GPL |
| **Génération Vidéo/État** | `AnimateDiff` / `SVD` | Prédit le prochain état visuel à partir d'une action (moteur neuronal) | Apache 2.0 |
| **Agents Cognitifs** | `Ollama` + `Llama-3-8B-Instruct` (GGUF 4-bit) | Cerveau de décision et de planification des agents | MIT / Llama License |
| **Mémoire Long Terme** | `MemGPT` + `Qdrant` (vector DB) | Le robot se souvient des habitudes, des objets, des personnes d'un jour à l'autre | MIT |
| **Orchestration** | `LlamaIndex` | Relie le LLM, la mémoire vectorielle et les outils ROS 2 | MIT |

### 4.4 Les 4 Modes d'Opération du World Engine

#### MODE 1 — SCAN & RECONSTRUCT (Le Jour)
```
DÉCLENCHEUR : Commande manuelle ou routine automatique
DURÉE : 20-40 minutes de déplacement
PROCESSUS :
  1. Le robot effectue une tournée de la maison
  2. Sa caméra RGB-D enregistre flux vidéo + profondeur
  3. gsplat reconstruit la scène 3D (traitement sur hub)
  4. Le jumeau numérique est mis à jour dans Godot
  5. Nouveaux objets détectés → enrichissement de la mémoire Qdrant

RÉSULTAT : Jumeau numérique actualisé de la maison entière
```

#### MODE 2 — DREAM & TRAIN (La Nuit)
```
DÉCLENCHEUR : Robot en charge + hub inactif (21h → 6h)
DURÉE : 6-9 heures de simulation
PROCESSUS :
  1. MuJoCo charge le jumeau numérique 3D
  2. Lancement de milliers d'épisodes d'apprentissage :
       - Attraper différents objets à différentes positions
       - Ouvrir des portes avec des angles variés
       - Naviguer dans des configurations de meubles inédites
  3. Les meilleurs comportements (politique d'action) sont sauvegardés
  4. Au matin : déploiement automatique des nouvelles compétences

RÉSULTAT : Robot qui s'améliore chaque nuit sans intervention humaine
```

#### MODE 3 — PLAN & PREVIEW (Avant Action)
```
DÉCLENCHEUR : Commande utilisateur risquée reçue
EXEMPLE : "Va ranger le vase sur l'étagère du haut"
PROCESSUS :
  1. Avant d'exécuter, le robot simule l'action dans MuJoCo (2-5 secondes)
  2. Le World Engine évalue : risque de chute ? collision ? échec de préhension ?
  3. Si risque détecté → propose une alternative ou demande confirmation
  4. Si validé → exécute en physique avec confiance

RÉSULTAT : Actions physiques sûres et prévisibles
```

#### MODE 4 — GENERATE & EXPLORE (Hypothétique)
```
DÉCLENCHEUR : Requête utilisateur ou redesign de l'espace
EXEMPLE : "Montre-moi à quoi ressemblerait le salon si je déplaçais le canapé"
PROCESSUS :
  1. L'utilisateur indique le changement dans l'interface OVYON
  2. DreamGaussian génère la nouvelle configuration 3D
  3. Le rendu apparaît dans le dashboard OVYON (vue Godot)
  4. Nav2 recalcule automatiquement les trajectoires optimales
  5. Option : lancer une simulation de déménagement assisté

RÉSULTAT : Planification d'espace augmentée par IA, sans aucune action physique préalable
```

### 4.5 Architecture du Flux de Données Complet

```
RÉALITÉ PHYSIQUE                         MONDE VIRTUEL (Hub OVYON)
─────────────────                        ──────────────────────────

Robot (caméra RGB-D)                     gsplat
  │ flux vidéo 30fps                       │ Reconstruction 3D
  └──────────────────────────────────────► │ (5-10 min pour une maison)
                                           │
                                           ▼
                                        Godot Engine
                                           │ Jumeau numérique
                                           │ actualisé
                                     ┌─────┴──────────────┐
                                     │                    │
                                     ▼                    ▼
                                  MuJoCo              Qdrant DB
                               Simulation           Mémoire vectorielle
                               physique             (objets, lieux, gens)
                                     │                    │
                                     ▼                    ▼
                              Nouvelles            LlamaIndex + Llama-3
                              politiques          Raisonnement contextuel
                              d'action                    │
                                     │                    │
                                     └──────────┬─────────┘
                                                │
                                                ▼
                                         OVMP Protocol
                                                │
                                                ▼
                              Robot reçoit : comportements mis à jour
                                            + carte enrichie
                                            + mémoire contextualisée
```

### 4.6 Scénarios Utilisateur Concrets

**Scénario "Le Maître d'Hôtel Silencieux"**
```
Contexte : Vous invitez des amis pour la soirée.
Le World Engine (via Llama-3 + mémoire MemGPT) sait que :
  - Vous recevez habituellement 4 personnes
  - Vous mettez de la musique à 19h
  - Vous servez généralement des boissons dans le salon

ACTION ANTICIPÉE (sans que vous demandiez rien) :
  1. Le robot allume les lumières du salon (via OVYON) à l'ambiance habituelle
  2. Il vérifie que le passage est dégagé (via le jumeau numérique)
  3. Il se positionne discrètement dans la cuisine, prêt à aider
  4. Il dit doucement : "Vos invités arrivent dans 10 minutes d'après votre agenda.
      Voulez-vous que j'amène les verres au salon ?"
```

**Scénario "L'Entraîneur de Nuit"**
```
Contexte : Vous avez acheté de nouveaux meubles IKEA (assemblés mais déplacés).
PROCESSUS :
  1. Robot scanne la nouvelle configuration (15 min)
  2. gsplat met à jour le jumeau numérique (20 min)
  3. La nuit : MuJoCo simule 50 000 essais de navigation dans la nouvelle disposition
  4. Au matin : le robot navigue parfaitement dans la nouvelle configuration
     comme s'il y avait vécu depuis toujours
```

**Scénario "Le Prévisualisateur d'Espace"**
```
Via l'interface OVYON :
  - Vous glissez virtuellement le canapé vers la fenêtre
  - Le World Engine génère la vue 3D en temps réel dans Godot
  - Il calcule : "Cette position bloque le passage vers la cuisine"
  - Il propose 3 alternatives avec un score d'optimisation de l'espace
  - Vous validez → le robot réel vous aide à déplacer le meuble
```

### 4.7 Intégration avec le Federated Learning OVYON

Le World Engine amplifie encore le système d'apprentissage fédéré :

```
SANS WORLD ENGINE (FL standard) :
  Maison A partage gradients → Serveur central → Maison B
  (apprentissage limité aux expériences réelles vécues)

AVEC WORLD ENGINE (Synthetic FL) :
  Maison A génère 10 000 scénarios simulés supplémentaires
    → Gradients synthétiques + réels partagés
    → Serveur central reçoit 100× plus de diversité de données
    → Maison B apprend des situations qu'elle n'a JAMAIS rencontrées physiquement
```

**Résultat :** L'apprentissage fédéré devient exponentiel. Un réseau de 1 000 robots partageant des données simulées équivaut à un réseau de 100 000 robots opérant uniquement en réel.

### 4.8 Potentiel Additionnel : Le World Engine comme Produit Indépendant

Le Genesis World Engine n'est pas seulement un sous-module de J.O.I.N.T. VIBES. Il peut devenir un **produit à part entière** distribué via SYNOMIX Labs :

| Marché | Usage | Modèle de Revenu |
|--------|-------|-----------------|
| **Jeu vidéo indépendant** | Génération de mondes procéduraux pour RPG / jeux narratifs | Licence SDK : 299€/an |
| **Architecture & Design d'intérieur** | Clients visualisent leurs projets en 3D avant travaux | B2B SaaS : 49€/mois |
| **Formation & Simulation industrielle** | Entraîner des robots industriels en simulation avant déploiement | Enterprise : sur devis |
| **Éducation** | Simulateurs pédagogiques immersifs générés par IA | EdTech : 9€/mois |
| **Recherche académique** | Environnements de benchmark pour chercheurs en RL | Gratuit (open source) |

---

## 5. INTÉGRATION DANS L'ÉCOSYSTÈME OVYON

### 4.1 Le Robot comme Nœud du Réseau OVYON

Dans l'interface OVYON, J.O.I.N.T. VIBES apparaît comme un appareil spécial avec des capacités étendues :

```
Tableau de bord OVYON
  └── Appareils
        └── 🤖 J.O.I.N.T. VIBES #1
              ├── 📍 Localisation : Couloir (mise à jour en temps réel)
              ├── 🔋 Batterie : 78%
              ├── 📷 Caméra Live : [Activer le flux]
              ├── 🗺️ Carte de la maison : [Vue avec position]
              └── ⚡ Actions rapides :
                    ├── [Patrouille]
                    ├── [Va en cuisine]
                    ├── [Retour base]
                    └── [Parle à AION via robot]
```

### 4.2 Scénarios d'Automatisation OVYON + Robot

**Scénario 1 — Gardien de nuit**
```
DÉCLENCHEUR : Mode "Absent" ou "Nuit" activé dans OVYON
ACTION :
  1. OVYON envoie ovyon/control/robot/patrol = start
  2. Le robot démarre une ronde toutes les 45 minutes
  3. Sa caméra IA analyse chaque pièce (Vision TRM)
  4. Si anomalie détectée → snapshot + alerte OVYON + notification téléphone
  5. Au lever du jour → retour automatique à la base
```

**Scénario 2 — Assistance personnes âgées**
```
DÉCLENCHEUR : Capteur de chute OVYON (accéléromètre bracelet) se déclenche
ACTION :
  1. OVYON localise la personne (dernière position connue)
  2. Envoie le robot à cette position avec priorité maximale
  3. Le robot arrive et dit via ses haut-parleurs :
     "Bonjour [Prénom], j'ai vu que vous avez peut-être chuté.
      Êtes-vous blessé(e) ? J'appelle les secours si vous le souhaitez."
  4. Si pas de réponse après 30s → OVYON envoie une alerte à la famille
```

**Scénario 3 — Intendance intelligente**
```
DÉCLENCHEUR : Routine matinale quotidienne à 07h30
ACTION :
  1. Le robot inspecte la cuisine (Vision TRM + VLM)
  2. Analyse : "Il reste 2 œufs, plus de pain, lait presque vide"
  3. Génère automatiquement une liste de courses dans l'app OVYON
  4. Allume les lumières et met en route la cafetière (via OVYON)
  5. Dit à voix haute : "Bonjour ! La cafetière est prête.
      Pensez à racheter du pain et du lait aujourd'hui."
```

**Scénario 4 — Apprentissage collaboratif**
```
DÉCLENCHEUR : Utilisateur active "Mode démonstration"
ACTION :
  1. L'utilisateur guide manuellement le robot via le joystick de l'app
  2. Le robot enregistre : images caméra + actions moteurs (15-30 épisodes)
  3. Fine-tuning local lancé sur Jetson (2-4 heures, aucune donnée externe)
  4. Le robot peut désormais répéter la tâche de façon autonome
  5. Les gradients anonymisés (FL) sont partagés avec le réseau OVYON
     pour améliorer les modèles des autres robots (si opt-in)
```

---

## 5. L'AMPLEUR DU PROJET — CE QUE ÇA CHANGE

### 5.1 Pour l'Utilisateur Final

J.O.I.N.T. VIBES redéfinit ce que signifie "vivre dans une maison intelligente" :

- **Aujourd'hui** : Une maison smart = des ampoules qui s'allument toutes seules
- **Avec J.O.I.N.T. VIBES** : Une maison smart = un agent physique qui comprend votre vie, agit à votre place, apprend vos habitudes — sans jamais envoyer une seule image à un serveur distant

C'est la différence entre une calculatrice et un assistant.

### 5.2 Pour SYNOMIX Labs / OVYON

L'ajout d'une dimension robotique transforme OVYON d'un écosystème domotique en **plateforme d'agents physiques distribués** :

| Avant J.O.I.N.T. VIBES | Après J.O.I.N.T. VIBES |
|--------------------------|--------------------------|
| Domotique = capteurs fixes + actionneurs fixes | Domotique = capteurs mobiles + agents autonomes |
| L'utilisateur contrôle sa maison | La maison s'adapte à son habitant |
| Données statiques (température, présence) | Données riches (état visuel, comportement, anomalies) |
| Produits hardware simples | Plateforme software à forte récurrence |
| TAM : ~60 Mds€ (smart home) | TAM : ~150 Mds€ (smart home + robotique service) |

### 5.3 Pour le Continent Africain

Le positionnement de J.O.I.N.T. VIBES sur le marché africain est stratégique et unique :

**Problèmes spécifiques adressés :**
- Sécurité du domicile (criminalité dans certaines zones urbaines)
- Assistance aux aînés dans des foyers multigénérationnels
- Surveillance agricole (version outdoor)
- Infrastructure résiliente hors réseau (fonctionne sans internet)
- Langues locales (Fon, Yoruba, Haoussa, Swahili via AION multilingue)

**Avantage compétitif africain :**
Il n'existe aujourd'hui aucun robot domestique abordable, adapté aux langues africaines, fonctionnant hors réseau et fabriqué localement. J.O.I.N.T. VIBES est premier entrant sur ce segment.

### 5.4 Perspective Mondiale — Ce que Ça Représente

Si le projet est mené à son terme :

```
5 ANS — 50 000 robots déployés
  → Standard de facto de la robotique domestique open source
  → Plateforme d'apprentissage fédéré la plus grande au monde (hors Big Tech)
  → Données comportementales maison = actif stratégique mondial

10 ANS — 500 000 robots
  → Infrastructure nationale possible (gestion crise, aide aux seniors)
  → Partenariats gouvernementaux (santé, sécurité, agriculture)
  → Valorisation potentielle > 2 Mds€

Vision ultime :
  Ce que Android a fait pour le téléphone,
  J.O.I.N.T. VIBES le fait pour la robotique domestique.
  Un OS ouvert, une plateforme commune, des milliers de robots différents.
```

---

## 6. SIMULATIONS FINANCIÈRES (3 SCÉNARIOS)

### Hypothèses Communes (Base)

- **Prix de vente** Robot Gen 1 : **1 299 €** (base mobile + IA embarquée)
- **Prix de vente** Robot Gen 2 (avec bras) : **2 199 €**
- **Abonnement JOINT+ (maintenance, mises à jour, accès FL)** : **14.99 €/mois**
- **Coût de revient** Gen 1 : **780 €** (Jetson 200€ + châssis/moteurs 200€ + capteurs 200€ + assemblage 100€ + packaging/logistique 80€)
- **Marge brute hardware** : ~40%
- **Marge logicielle** : ~75%
- **Équipe initiale** : 4 personnes (2 fondateurs + 1 roboticien + 1 ML engineer)

---

### 6.1 SCÉNARIO PESSIMISTE

**Hypothèse :** Adoption lente, difficultés de fabrication, marché peu éduqué, concurrence forte sur le prix.

#### Ventes Estimées (Unités)

| Année | Robots vendus | Dont Gen 2 | Abonnés JOINT+ |
|-------|--------------|------------|----------------|
| 1 | 200 | 0 | 80 |
| 2 | 500 | 50 | 220 |
| 3 | 1 100 | 150 | 600 |

#### P&L Pessimiste

**ANNÉE 1**
```
REVENUS
  Hardware (200 × 1 299€)              :   259 800 €
  Abonnements (80 × 14.99€ × 8 mois)  :     9 594 €
  TOTAL                                :   269 394 €

COGS
  Hardware (200 × 780€)                :   156 000 €
  Infra logicielle                     :     5 000 €
  TOTAL                                :   161 000 €

MARGE BRUTE                            :   108 394 € (40%)

OPEX
  Salaires (4p)                        :   240 000 €
  R&D & prototypes                     :    80 000 €
  Marketing                            :    30 000 €
  G&A (juridique, outils, cloud)       :    20 000 €
  TOTAL OPEX                           :   370 000 €

EBITDA                                 :  -261 606 €
NET INCOME                             :  -261 606 €
```

**ANNÉE 2**
```
REVENUS
  Hardware (500 × mix 1 450€ moy)      :   725 000 €
  Abonnements (220 × 14.99€ × 12)      :    39 574 €
  TOTAL                                :   764 574 €

COGS                                   :   450 000 €
MARGE BRUTE                            :   314 574 € (41%)

OPEX
  Salaires (6p)                        :   360 000 €
  R&D                                  :   100 000 €
  Marketing                            :    60 000 €
  G&A                                  :    30 000 €
  TOTAL OPEX                           :   550 000 €

EBITDA                                 :  -235 426 €
```

**ANNÉE 3**
```
REVENUS
  Hardware (1 100 × mix 1 550€)        : 1 705 000 €
  Abonnements (600 × 14.99€ × 12)      :   107 928 €
  TOTAL                                : 1 812 928 €

COGS                                   :   990 000 €
MARGE BRUTE                            :   822 928 € (45%)

OPEX (8 personnes + marketing accru)   :   750 000 €

EBITDA                                 :    72 928 €  ← Premier seuil de rentabilité
NET INCOME (après taxes 25%)           :    54 696 €
```

**Résumé Pessimiste**

| Métrique | Année 1 | Année 2 | Année 3 |
|----------|---------|---------|---------|
| **Revenus** | 269K€ | 765K€ | 1.81M€ |
| **EBITDA** | -262K€ | -235K€ | +73K€ |
| **Robots déployés** | 200 | 700 | 1 800 |
| **Besoin financement** | 500K€ seed | Breakeven Y3 | Profitable |

> Même dans ce scénario défavorable, la rentabilité est atteinte en Année 3. Le projet survit.

---

### 6.2 SCÉNARIO RÉALISTE

**Hypothèse :** Adoption progressive grâce au crowdfunding, intégration OVYON comme avantage concurrentiel fort, communauté open source active.

#### Ventes Estimées (Unités)

| Année | Robots vendus | Dont Gen 2 | Abonnés JOINT+ |
|-------|--------------|------------|----------------|
| 1 | 800 | 0 | 350 |
| 2 | 2 500 | 400 | 1 400 |
| 3 | 7 000 | 1 500 | 4 500 |

#### P&L Réaliste

**ANNÉE 1**
```
REVENUS
  Hardware (800 × 1 299€)              : 1 039 200 €
  Abonnements (350 × 14.99€ × 8)      :    41 972 €
  TOTAL                                : 1 081 172 €

COGS
  Hardware (800 × 780€)                :   624 000 €
  Infra                                :    12 000 €
  TOTAL COGS                           :   636 000 €

MARGE BRUTE                            :   445 172 € (41%)

OPEX
  Salaires (6p)                        :   360 000 €
  R&D & prototypes                     :   120 000 €
  Marketing / crowdfunding             :    80 000 €
  G&A                                  :    30 000 €
  TOTAL OPEX                           :   590 000 €

EBITDA                                 :  -144 828 €
```

**ANNÉE 2**
```
REVENUS
  Hardware mix (2 500 × 1 500€ moy)   : 3 750 000 €
  Abonnements (1 400 × 14.99€ × 12)   :   251 832 €
  Marketplace plugins (5% rev)         :    50 000 €
  TOTAL                                : 4 051 832 €

COGS (scaling -8%)                     : 2 175 000 €
MARGE BRUTE                            : 1 876 832 € (46%)

OPEX (10 personnes)
  Salaires                             :   600 000 €
  R&D                                  :   200 000 €
  Marketing                            :   200 000 €
  G&A                                  :    80 000 €
  TOTAL OPEX                           : 1 080 000 €

EBITDA                                 :   796 832 €
NET INCOME (après taxes)               :   597 624 €
```

**ANNÉE 3**
```
REVENUS
  Hardware (7 000 × mix 1 650€)       : 11 550 000 €
  Abonnements (4 500 × 14.99€ × 12)  :    809 460 €
  Marketplace                          :    250 000 €
  Enterprise B2B (10 contrats)         :    500 000 €
  TOTAL                                : 13 109 460 €

COGS (scaling -15% vs Y1)             :  5 600 000 €
MARGE BRUTE                            :  7 509 460 € (57%)

OPEX (20 personnes)
  Salaires                             : 1 200 000 €
  R&D                                  :   400 000 €
  Marketing                            :   600 000 €
  G&A                                  :   200 000 €
  TOTAL OPEX                           : 2 400 000 €

EBITDA                                 : 5 109 460 €
NET INCOME                             : 3 832 095 €
MARGE NETTE                            : 29%
```

**Résumé Réaliste**

| Métrique | Année 1 | Année 2 | Année 3 |
|----------|---------|---------|---------|
| **Revenus** | 1.08M€ | 4.05M€ | 13.1M€ |
| **EBITDA** | -145K€ | +797K€ | +5.1M€ |
| **Marge EBITDA** | -13% | 20% | 39% |
| **Robots déployés (cumulés)** | 800 | 3 300 | 10 300 |
| **Abonnés actifs** | 350 | 1 400 | 4 500 |

---

### 6.3 SCÉNARIO OPTIMISTE

**Hypothèse :** Crowdfunding viral, partenariat OVYON solide, presse tech internationale, communauté open source massive, expansion Afrique rapide.

#### Ventes Estimées (Unités)

| Année | Robots vendus | Dont Gen 2 | Abonnés JOINT+ | B2B |
|-------|--------------|------------|----------------|-----|
| 1 | 2 500 | 100 | 1 200 | 0 |
| 2 | 9 000 | 2 000 | 5 500 | 5 |
| 3 | 25 000 | 7 000 | 18 000 | 20 |

#### P&L Optimiste

**ANNÉE 1**
```
REVENUS
  Hardware (2 400 × 1 299€ + 100 × 2 199€) : 3 337 500 €
  Abonnements (1 200 × 14.99€ × 8)          :   143 904 €
  TOTAL                                      : 3 481 404 €

COGS                                         : 1 950 000 €
MARGE BRUTE                                  : 1 531 404 € (44%)

OPEX (10 personnes dès Y1)                   :   700 000 €
EBITDA                                       :   831 404 €
NET INCOME                                   :   623 553 €
```

**ANNÉE 2**
```
REVENUS
  Hardware mix (9 000 × 1 600€ moy)    : 14 400 000 €
  Abonnements (5 500 × 14.99€ × 12)   :    989 340 €
  Marketplace                           :    400 000 €
  B2B (5 × 150K€)                      :    750 000 €
  TOTAL                                 : 16 539 340 €

COGS (scaling -12%)                     :  7 500 000 €
MARGE BRUTE                             :  9 039 340 € (55%)

OPEX (25 personnes)                     :  2 000 000 €
EBITDA                                  :  7 039 340 €
NET INCOME                              :  5 279 505 €
MARGE NETTE                             :  32%
```

**ANNÉE 3**
```
REVENUS
  Hardware (25 000 × mix 1 700€)        : 42 500 000 €
  Abonnements (18 000 × 14.99€ × 12)   :  3 237 840 €
  Marketplace                           :  1 200 000 €
  B2B (20 × 250K€)                     :  5 000 000 €
  Data Insights (opt-in FL)             :    800 000 €
  TOTAL                                 : 52 737 840 €

COGS (scaling -20% vs Y1)              : 18 000 000 €
MARGE BRUTE                             : 34 737 840 € (66%)

OPEX (50 personnes)                     :  5 500 000 €
EBITDA                                  : 29 237 840 €
NET INCOME                              : 21 928 380 €
MARGE NETTE                             :      42%
```

**Résumé Optimiste**

| Métrique | Année 1 | Année 2 | Année 3 |
|----------|---------|---------|---------|
| **Revenus** | 3.48M€ | 16.5M€ | 52.7M€ |
| **EBITDA** | +831K€ | +7.0M€ | +29.2M€ |
| **Marge EBITDA** | 24% | 43% | 55% |
| **Robots déployés (cumulés)** | 2 500 | 11 500 | 36 500 |
| **Valorisation estimée (5× rev)** | 17M€ | 82.7M€ | 263M€ |

---

### 6.4 Tableau de Synthèse des 3 Scénarios

| Scénario | Rev. Y1 | Rev. Y2 | Rev. Y3 | Breakeven | Robots Y3 |
|----------|---------|---------|---------|-----------|-----------|
| **Pessimiste** | 269K€ | 765K€ | 1.81M€ | Fin Y3 | 1 800 |
| **Réaliste** | 1.08M€ | 4.05M€ | 13.1M€ | Début Y2 | 10 300 |
| **Optimiste** | 3.48M€ | 16.5M€ | 52.7M€ | Y1 | 36 500 |

### 6.5 Besoin en Financement Initial

| Scénario | Seed Requis | Source Recommandée | Runway |
|----------|-------------|-------------------|--------|
| Pessimiste | 800K€ | Crowdfunding + Business Angels | 24 mois |
| Réaliste | 1.5M€ | Crowdfunding + Seed round | 18 mois |
| Optimiste | 2.5M€ | Seed + Subventions (BPI, UE) | 24 mois avec accélération |

---

## 7. ROADMAP DÉTAILLÉE (24 MOIS)

### PHASE 0 — FONDATIONS & SIMULATION (Mois 1-3)

**Objectif :** Valider l'architecture sans dépenser un centime en hardware

#### Mois 1 — Setup Environnement

- [ ] Installer et configurer ROS 2 Jazzy en local
- [ ] Setup simulateur robotique Gazebo (ou NVIDIA Isaac Sim)
- [ ] Modéliser une maison type dans le simulateur (maison africaine style villa)
- [ ] Connecter le simulateur au serveur OVYON local (MQTT)
- [ ] Vérifier que le robot virtuel publie sa position sur le dashboard OVYON

**Livrable :** Robot virtuel visible sur l'interface OVYON

#### Mois 2 — Navigation Simulée

- [ ] Configurer Nav2 + SLAM Toolbox dans le simulateur
- [ ] Le robot virtuel crée une carte de la maison en naviguant
- [ ] Tester les automations : "OVYON envoie une commande → robot se déplace"
- [ ] Tester la patrouille automatique simulée

**Livrable :** Patrouille autonome fonctionnelle dans le simulateur

#### Mois 3 — IA Simulée

- [ ] Intégrer un modèle YOLO-nano dans le simulateur (détection d'objets)
- [ ] Tester la passerelle OVYON-bridge (Rust + MQTT)
- [ ] Intégrer AION (le TRM audio d'OVYON) comme interface vocale du robot
- [ ] Rédiger le cahier des charges hardware complet (BOM v1)

**Livrable :** Architecture logicielle complète validée en simulation
**KPI :** Aucun budget hardware dépensé, 100% software validé

---

### PHASE 1 — PROTOTYPE MATÉRIEL (Mois 4-8)

**Objectif :** Construire le premier robot physique fonctionnel

#### Mois 4 — Commandes Composants & Firmware

- [ ] Commander les composants (BOM Phase 1) — Budget : 1 200€ - 2 000€
  - 1× NVIDIA Jetson Orin Nano 8GB Dev Kit (450€)
  - 1× Châssis différentiel robotique (200€)
  - 1× LiDAR 2D (RPLIDAR A2 ou similaire) (180€)
  - 1× Caméra RGB + capteur de profondeur (150€)
  - 1× ESP32 ou STM32 pour firmware RTOS (15€)
  - Moteurs DC brushless + drivers (100€)
  - Batterie LiPo + chargeur (80€)
  - Micro, haut-parleur, câbles divers (70€)
- [ ] Démarrer le développement du firmware Zephyr RTOS (contrôle moteurs PID)
- [ ] Implémenter micro-ROS sur l'ESP32 / STM32

**Livrable :** Firmware RTOS qui reçoit cmd_vel et fait bouger les roues

#### Mois 5-6 — Intégration Bas-Niveau

- [ ] Assembler la base mobile physique
- [ ] Configurer Ubuntu + Docker + ROS 2 sur Jetson
- [ ] Brancher la communication micro-ROS (UART → Jetson)
- [ ] Tester les boucles de contrôle PID physiques
- [ ] Implémenter l'odométrie (calcul position par encodeurs roues)
- [ ] Configurer le LiDAR et obtenir les premiers scans
- [ ] Lancer Nav2 sur le Jetson et tester la navigation physique dans une pièce

**Livrable :** Le robot physique se déplace dans une pièce de manière autonome

#### Mois 7-8 — IA Embarquée & OVYON Bridge

- [ ] Déployer le conteneur genesis-ai (YOLO-nano, ONNX Runtime)
- [ ] La caméra détecte des personnes et des objets en temps réel
- [ ] Coder et tester la passerelle ovyon-bridge (Rust)
- [ ] Le robot envoie sa position, sa batterie, ses détections → OVYON Dashboard
- [ ] OVYON envoie des commandes goto → le robot obéit physiquement
- [ ] Intégrer AION pour les commandes vocales via le robot

**Livrable :** Prototype Gen 0 complet, intégré à OVYON
**KPI :** Le robot reçoit une commande vocale "Va dans la cuisine" et s'y rend physiquement

---

### PHASE 2 — BETA PROGRAM & ITERATION (Mois 9-14)

**Objectif :** 20 beta-testeurs, feedback produit, iterations

#### Mois 9-10 — Préparation Beta

- [ ] Construire 5 unités beta (version améliorée du prototype)
- [ ] Développer l'interface OVYON pour le robot (pages dédiées Dashboard)
- [ ] Créer la documentation d'installation et d'utilisation
- [ ] Recruter 20 beta-testeurs (OVYON community, tech enthusiasts Afrique + EU)
- [ ] Mettre en place le système de feedback (logs automatiques, surveys)

#### Mois 11-13 — Beta Testing Intensif

- [ ] Déployer les 5 robots chez les beta-testeurs
- [ ] Itérations bi-hebdomadaires (bugs hardware et software)
- [ ] Collecte NPS hebdomadaire (cible : >60)
- [ ] Identifier les 3 use-cases les plus utilisés spontanément
- [ ] Premiers enregistrements de démonstrations (apprentissage par imitation)
- [ ] Tester le pipeline d'entraînement local (LeRobot fine-tuning)

#### Mois 14 — Préparation Production

- [ ] Finaliser le design mécanique Gen 1 pour la production
- [ ] Trouver un partenaire de fabrication local (Bénin, Ghana, Sénégal) ou Asie
- [ ] Obtenir certifications CE (UE) / ARTP (Bénin)
- [ ] Figer la BOM Gen 1 et négocier les prix volume

**Livrable :** Gen 1 production-ready, NPS > 65
**KPI :** 5 robots en conditions réelles, 500 heures d'autonomie cumulées sans incident critique

---

### PHASE 3 — CROWDFUNDING & LANCEMENT COMMERCIAL (Mois 15-18)

**Objectif :** Lever 300K€ - 800K€, livrer les premiers clients

#### Mois 15-16 — Campagne Crowdfunding

- [ ] Produire une vidéo de présentation de 4 minutes (qualité professionnelle)
- [ ] Lancer une campagne Kickstarter ou Indiegogo
- [ ] Tiers suggérés :
  - Early Bird : 999€ (50 unités)
  - Standard : 1 299€ (illimité)
  - JOINT+ Bundle : 1 449€ (robot + 12 mois d'abonnement)
  - Hacker Edition : 699€ (kit non assemblé pour DIY)
- [ ] Campagne de presse tech (01net, TechCrunch, Africa Tech Circuit)
- [ ] Partenariat influenceurs tech Africa (YouTube, X)

#### Mois 17-18 — Production Premier Batch & Livraison

- [ ] Lancer la production du premier batch (500 unités)
- [ ] QC strict (<2% défauts)
- [ ] Livraison backers Kickstarter
- [ ] Ouverture des ventes en ligne sur ovyon.ai/robot

**Livrable :** 500 robots livrés, première communauté d'utilisateurs actifs
**KPI :** NPS > 70, taux de retour < 5%

---

### PHASE 4 — GÉNÉRATION 2 & APPRENTISSAGE AVANCÉ (Mois 19-24)

**Objectif :** Lancer Gen 2 avec bras articulé, déployer le FL à grande échelle

#### Mois 19-21 — R&D Gen 2

- [ ] Développer le module de bras articulé (3 degrés de liberté minimum)
- [ ] Intégrer LeRobot pour l'apprentissage par imitation du bras
- [ ] VLM local (Phi-3-Vision) déployé sur Jetson
- [ ] Interface "Mode Démonstration" dans l'app OVYON
- [ ] Tester le pipeline FL complet (10 robots → gradients → amélioration collective)

#### Mois 22-23 — Lancement Gen 2

- [ ] Lancer JOINT VIBES Gen 2 à 2 199€
- [ ] Premier déploiement enterprise B2B (immeubles résidentiels)
- [ ] Partenariat avec au moins un acteur santé (maison de retraite)
- [ ] Expansion : Bénin, Côte d'Ivoire, Sénégal, France

#### Mois 24 — Bilan & Series A

- [ ] Atteindre les métriques Series A :
  - 3 000+ robots déployés (scénario réaliste)
  - ARR > 600K€ (abonnements)
  - NPS > 75
  - Taux de churn < 3%
- [ ] Préparer le pitch Series A (5-10M€)
- [ ] Dossier brevet JOINT VIBES + OVMP robotique

**Livrable :** Plateforme robotique complète Gen 1 + Gen 2 commercialisée
**KPI :** Breakeven opérationnel atteint, Series A ready

---

### Vue Synthétique de la Roadmap

```
MOIS  1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24
      │───────────────│
      │ PHASE 0       │   Simulation & Validation Architecture
      │               │───────────────────────────────│
      │               │ PHASE 1                       │  Prototype Matériel
      │               │               │───────────────────────────────────────│
      │               │               │ PHASE 2                               │  Beta & Itération
      │               │               │               │───────────────────────────────────│
      │               │               │               │ PHASE 3                           │  Crowdfunding & Launch
      │               │               │               │               │───────────────────────────────│
      │               │               │               │               │ PHASE 4                       │  Gen 2 & Scale
```

---

## 8. RISQUES & ATTÉNUATION

### Risques Techniques

| Risque | Probabilité | Impact | Mitigation |
|--------|-------------|--------|------------|
| Batterie insuffisante (<3h autonomie) | Élevée | Moyen | Tests d'endurance en Phase 1, batterie upgradeable modulaire |
| Réseau Wi-Fi instable → perte connexion OVYON | Élevée (Afrique) | Faible | Mode autonome offline, reconnexion auto, buffer local des commandes |
| Surchauffe Jetson sous charge IA | Moyenne | Élevé | Throttling thermique logiciel, ventilos actifs, limitation inférence |
| Précision navigation en environnement encombré | Moyenne | Élevé | Simulation extensive, ajout capteurs ultrasons en backup |
| Latence micro-ROS trop élevée | Faible | Critique | Protocole série dédié + watchdog arrêt urgence hardware |

### Risques Business

| Risque | Probabilité | Impact | Mitigation |
|--------|-------------|--------|------------|
| Coût fabrication supérieur aux estimations | Élevée | Moyen | BOM buffer +15%, sourcing local partiel |
| Marché non prêt (prix trop élevé) | Moyenne | Élevé | Hacker Edition (kit) à 699€, modèle location à terme |
| Concurrent majeur (Xiaomi, Samsung) arrive | Moyenne | Moyen | Différenciation open source + privacy + OVYON natif |
| Difficulté recrutement ML/Robotique | Élevée | Élevé | Remote-first, collaboration universités, contribueurs open source |

### Risques Réglementaires

| Risque | Probabilité | Impact | Mitigation |
|--------|-------------|--------|------------|
| Réglementation robots domestiques (UE AI Act) | Moyenne | Moyen | Architecture locale-first = faible risque, pas d'IA générative cloud |
| Certification CE coûteuse ou refusée | Faible | Élevé | Démarrer avec beta fermée, anticiper les coûts de certification dès Y1 |

---

## 9. IMPACT SOCIÉTAL & POSITIONNEMENT GLOBAL

### Ce Que J.O.I.N.T. VIBES Change

**Pour les personnes âgées :**
Un compagnon robotique qui rappelle les médicaments, détecte les chutes, appelle de l'aide et transmet le flux vidéo à la famille — sans envoyer d'images sur un serveur à San Francisco.

**Pour les familles africaines :**
Un assistant domestique qui parle Fon, qui surveille la maison en cas d'absence, qui fonctionne même sans internet. Un produit pensé pour eux, pas adapté depuis l'Occident.

**Pour les développeurs :**
Une plateforme robotique open source avec une communauté, un SDK, une marketplace. Le "Android" de la robotique domestique.

**Pour les gouvernements :**
Une infrastructure d'agents physiques distribuée, résiliente, que l'État peut intégrer pour des missions d'urgence, de santé publique ou de gestion de crise.

### Positionnement Concurrentiel Unique

```
                         HIGH PRIVACY
                              ▲
                              │
          Home Assistant      │      J.O.I.N.T. VIBES ★
          Robot (DIY only)    │    (Sweet Spot Mondial)
                              │
Low AI ◄──────────────────────┼──────────────────────► High AI
Capability                    │                     Capability
                              │
    Roomba / Xiaomi           │    iRobot / Boston Dynamics
    (cloud, pas d'IA réelle)  │    (très cher, industriel)
                              │
                              ▼
                         LOW PRIVACY
```

### Notre "Blue Ocean"

Aucun produit existant ne combine simultanément :
- ✅ Robot physique autonome
- ✅ IA avancée embarquée locale
- ✅ Apprentissage on-device (pas de cloud requis)
- ✅ Intégration native domotique open source
- ✅ Multilinguisme africain
- ✅ Prix accessible (<1 500€ Gen 1)
- ✅ Open source & communauté

**J.O.I.N.T. VIBES n'a pas de concurrent direct.**

---

## 1. ANALYSE CRITIQUE & OPTIMISATIONS TECHNIQUES

### La Bande Passante de micro-ROS (UART vs USB)

* **Le point sensible :** L'architecture mentionne `micro-ROS (UART/USB à 921600 bauds)` pour l'échange entre la couche temps réel (STM32/ESP32) et le Jetson Orin Nano.
* **L'optimisation :** Si tu passes de la simple navigation (Gen 1) à la manipulation avec un bras articulé à plusieurs degrés de liberté (Gen 2), le flux de données d'odométrie, des joints du bras et des commandes de vitesse va saturer une liaison UART classique à ce débit, entraînant de la latence ou des pertes de paquets critiques.
* **La solution :** Privilégie une connexion **USB native (CDC)** ou, idéalement pour la robustesse industrielle en robotique, un bus **CAN (ou CAN-FD)** via un transceiver connecté au Jetson. Cela garantira le déterminisme de ton bouton d'arrêt d'urgence hardware.

### La Réalité du Calcul Local : VLM vs Jetson Orin Nano 8GB

* **Le point sensible :** Faire tourner Nav2 + SLAM Toolbox + YOLO-nano + Whisper-tiny + **Phi-3-Vision (4-bit)** en même temps sur un Jetson Orin Nano 8GB (40 TOPS) va saturer la VRAM de la carte, même avec une quantification agressive. Phi-3-Vision à lui seul nécessite une part immense des 8 GB partagés entre le CPU et le GPU.
* **L'optimisation :** Le VLM local ne doit pas tourner en continu. La couche logique (`genesis-core`) doit l'éveiller uniquement sur déclencheur contextuel (ex: interruption de patrouille pour analyser un objet inconnu, ou commande vocale complexe reçue). Pendant l'activation du VLM, certaines tâches de navigation non critiques doivent être mises en pause ou déchargées.

### La Robustesse Algorithmique du World Engine (`gsplat` + MuJoCo)

* **La transition 3D $\rightarrow$ Simulation :** Le passage automatique d'un nuage de points/splats 3D généré par `gsplat` à un modèle XML MuJoCo (`.xml` MJCF) avec des propriétés physiques (masses, frictions, collisionneurs) est le verrou technique le plus complexe.
* **L'atténuation :** Il faut prévoir dans le pipeline du hub une étape intermédiaire de segmentation sémantique 3D. Le système doit reconnaître qu'un groupe de splats est une "table" et instancier une primitive géométrique simple (un cube avec des propriétés physiques standards) dans MuJoCo à cette position, plutôt que d'essayer de simuler la physique de maillages complexes bruts.

---

## 2. SYNTHÈSE DES SIMULATIONS FINANCIÈRES (COMPARED)

Pour donner un coup d'œil immédiat et percutant à un investisseur ou à ton mentor, voici la centralisation visuelle de tes trois scénarios :

| Métrique / Scénario | Scénario Pessimiste | Scénario Réaliste | Scénario Optimiste |
| --- | --- | --- | --- |
| **Revenus Année 1** | $269\,394 \text{ €}$ | $1\,081\,172 \text{ €}$ | $3\,481\,404 \text{ €}$ |
| **Revenus Année 3** | $1\,812\,928 \text{ €}$ | $13\,109\,460 \text{ €}$ | $52\,737\,840 \text{ €}$ |
| **EBITDA Année 1** | $-261\,606 \text{ €}$ | $-144\,828 \text{ €}$ | $+831\,404 \text{ €}$ |
| **EBITDA Année 3** | $+72\,928 \text{ €}$ | $+5\,109\,460 \text{ €}$ | $+29\,237\,840 \text{ €}$ |
| **Robots Déployés (Y3)** | $1\,800 \text{ unités}$ | $10\,300 \text{ unités}$ | $36\,500 \text{ unités}$ |
| **Seuil de Rentabilité** | Fin Année 3 | Début Année 2 | Dès l'Année 1 |
| **Financement Requis** | $800\text{K€}$ (Seed / 24m) | $1.5\text{M€}$ (Seed / 18m) | $2.5\text{M€}$ (Seed + Subventions) |

---

## 3. LE STRATÉGIQUE "AFRICA-FIRST" : L'ATOUT MAÎTRE POUR LE MENTOR

C'est le point qui va faire briller ton projet lors des pitchs locaux ou devant ton professeur mentor. La résilience aux coupures d'électricité et l'intégration des langues locales (via AION) ne sont pas de simples options, ce sont des barrières à l'entrée majeures pour les géants occidentaux ou asiatiques.

> **Note de positionnement :** Un Roomba ou un robot grand public connecté au cloud devient une brique dysfonctionnelle dès que la connexion internet coupe ou que le serveur distant subit de la latence. J.O.I.N.T. VIBES maintient sa patrouille, son traitement d'image et ses interactions vocales au sein du réseau local de la maison, sans dépendance extérieure. C'est l'argument ultime de souveraineté technologique.

---

## CONCLUSION

J.O.I.N.T. VIBES est la prochaine frontière naturelle de l'écosystème OVYON.

Si OVYON donne une intelligence à la maison,
J.O.I.N.T. VIBES lui donne des yeux, des pieds et une voix.

Ensemble, ils forment quelque chose d'inédit dans le monde :
**une infrastructure d'agents intelligents — physiques et logiques — 100% locale, ouverte et souveraine.**

Ce n'est pas un gadget.
C'est une plateforme.
Une plateforme qui, dans 10 ans, pourrait être à la robotique domestique
ce que Linux est aux serveurs : **le fondement invisible de tout le reste.**

```
SYNOMIX Labs
  └── OVYON (Domotique IA locale)
        └── J.O.I.N.T. VIBES (Robotique IA embarquée)
              └── Réseau VIBES (Apprentissage fédéré physique)
                    └── Infrastructure Nationale (Smart Cities, Santé, Sécurité)
```

*Blueprint v1.0 — SYNOMIX Labs / OVYON*
*"L'intelligence qui marche."*
