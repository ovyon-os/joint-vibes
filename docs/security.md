# Sécurité — JOINT VIBES Gen 1

Ce document liste les mesures de sécurité à appliquer avant et pendant le bêta-test de 100 unités.

## 1. Authentification

### Tokens par appareil
Chaque robot reçoit un `device_token` unique lors du provisionnement. Ce token est :
- Généré par `scripts/provision.py`
- Stocké dans `/etc/ovyon/config.toml` sous `[auth].device_token`
- Jamais commité dans Git
- Transmis aux services OVYON dans l'en-tête `Authorization: Bearer <token>`

### Rotation
- Les tokens doivent être rotés après chaque incident de sécurité.
- Prévoir une API côté OVYON pour invalider un token et en générer un nouveau.

## 2. Communication

### MQTT
- Port 8883 avec TLS obligatoire en production.
- Authentification par certificat client ou token JWT.
- ACL côté broker : un robot ne peut publier que sur `ovyon/devices/robot_<id>/#` et s'abonner à `ovyon/control/robot_<id>/#`.

### Wi-Fi
- Utiliser un SSID dédié aux robots (`OVYON-IoT`).
- WPA3-Enterprise avec certificats si possible.
- Isoler le VLAN des robots du réseau domestique principal.

## 3. Secrets

### Fichiers sensibles
Les fichiers suivants ne doivent jamais être versionnés :
- `/etc/ovyon/config.toml` (contient le token)
- `provisioning/secrets/*.token`
- Clés privées TLS

### Gestion
Utiliser un gestionnaire de secrets (HashiCorp Vault, AWS Secrets Manager, ou Azure Key Vault) pour injecter les tokens lors du provisionnement.

## 4. Hardening système

### Jetson Orin Nano
- Désactiver le login root SSH.
- Utiliser une authentification par clé SSH.
- Activer le pare-feu `ufw` : autoriser seulement les ports nécessaires (22, 8883, 443).
- Mettre à jour automatiquement les paquets de sécurité.
- Désactiver les services inutiles.

### Docker
- Lancer les conteneurs avec un utilisateur non-root quand possible.
- Limiter les ressources CPU/mémoire.
- Utiliser des images signées et scanner les CVE avant déploiement.

### Firmware
- Activer le secure boot sur l'ESP32-S3.
- Signer les binaires de firmware pour l'OTA.
- Vérifier la signature avant flash.

## 5. Données

### Collecte
- Pendant la bêta, collecter uniquement les données nécessaires (état, alertes, métriques système).
- Ne pas envoyer de flux vidéo continu.
- Anonymiser les enregistrements audio/vidéo.

### Stockage
- Chiffrer les données au repos sur la carte SD.
- Effacer les données en cas de retour ou de remplacement d'unité.

## 6. Accès physique

- Le compartiment batterie doit être verrouillé.
- Les ports de débogage (USB, JTAG) doivent être inaccessibles ou scellés en production.
- Prévoir un bouton de reset usine (efface les secrets).

## 7. Réponse aux incidents

En cas de compromission :
1. Révoquer le token côté OVYON.
2. Pousser une mise à jour OTA de sécurité.
3. Demander à l'utilisateur de redémarrer le robot.
4. Auditer les logs de la période concernée.

## 8. Checklist pré-bêta

- [ ] TLS activé sur MQTT en production
- [ ] Tokens uniques par appareil
- [ ] ACL broker configurées
- [ ] Images Docker scannées
- [ ] Firmware signé
- [ ] Pare-feu actif
- [ ] SSH par clé uniquement
- [ ] Données chiffrées au repos
- [ ] Politique de suppression des données définie
- [ ] Procédure de révocation de token documentée
