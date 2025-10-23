# Guide d'Utilisation

Ce guide explique comment installer et utiliser l'outil de transcription.

## Installation

1. **Prérequis** :
   - Python 3.8+
   - FFmpeg (doit être dans le PATH de votre système)

2. **Installation des dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

## Utilisation

La syntaxe de base est la suivante :
```bash
python main.py <fichier_audio_ou_video> [options]
```

### Exemples

- **Transcription simple** :
  ```bash
  python main.py mon_fichier.mp4
  ```

- **Avec un modèle plus grand et en français** :
  ```bash
  python main.py mon_fichier.mp4 --model large-v3 --language fr
  ```

### Arguments

| Argument | Description | Défaut |
|---|---|---|
| `input` | Chemin du fichier à transcrire | (Requis) |
| `--model` | Taille du modèle (tiny, base, small, medium, large-v3) | `medium` |
| `--language` | Code langue (fr, en, etc.) | Détection auto |
| `--device` | `auto`, `cpu`, `cuda` | `auto` |
| `--vad` | Active la détection de voix | (Désactivé) |
| `--output` | Préfixe des fichiers de sortie | Nom du fichier d'entrée |
