# Transcripteur Audio/Vidéo

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)

Un outil en ligne de commande puissant et rapide pour transcrire des fichiers audio et vidéo en texte brut et en sous-titres (format SRT), basé sur `faster-whisper`.

## Fonctionnalités

- **Transcription Rapide** : Utilise `faster-whisper` pour des performances optimales.
- **Formats Multiples** : Génère des fichiers `.txt` et `.srt`.
- **Détection de Langue** : Détecte automatiquement la langue ou permet de la spécifier.
- **Personnalisable** : Options pour choisir le modèle, le périphérique (CPU/GPU), et plus encore.

## Guide d'Utilisation

Pour des instructions détaillées sur l'installation et l'utilisation, veuillez consulter le [**Guide d'Utilisation**](docs/UTILISATEUR.md).

## Pour les Développeurs

### Structure du code
Le projet est organisé en modules :
- `src/` : Code source principal
- `tests/` : Tests unitaires
- `docs/` : Documentation

### Exécuter les tests
```bash
pytest tests/
```

### Contribuer
1. Créer une branche : `git checkout -b feature/nouvelle-fonctionnalite`
2. Implémenter les changements
3. Ajouter des tests
4. Soumettre une Pull Request

