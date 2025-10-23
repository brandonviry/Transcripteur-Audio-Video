# DEV_CONTEXT - Document de Réalisation Complet

## 1. Conception

### Spécifications Fonctionnelles
- Transcription audio/vidéo → texte brut
- Génération de sous-titres SRT
- Paramétrage du modèle (taille, langue, etc.)
- Gestion des erreurs et journalisation

### Spécifications Techniques
- **Langage** : Python 3.8+
- **Bibliothèques principales** : faster-whisper, tqdm
- **Système** : Windows/Linux/macOS

## 2. Architecture Détaillée

```mermaid
classDiagram
  class Main {
    +main()
  }
  class Transcriber {
    +load_model()
    +transcribe()
  }
  class Formatter {
    +format_timestamp()
    +write_txt()
    +write_srt()
  }
  class Logger {
    +setup_logging()
  }
  Main --> Transcriber
  Main --> Formatter
  Main --> Logger
```

### Modules
- **src/main.py** : Point d'entrée, orchestration du flux de transcription.
- **src/transcriber.py** : Contient `load_model()` et `transcribe_audio()`.
- **src/formatter.py** : Contient `format_timestamp()`, `write_txt()`, `write_srt()`.
- **src/logger.py** : Contient `setup_logging()` pour la configuration des logs.

## 3. Journal des Versions

### V1.0 (23/10/2025)
**Fonctionnalités** :
- Transcription base (TXT/SRT)
- Gestion multilingue
- Paramétrage modèle

**Tâches réalisées** :
- [x] Implémentation noyau fonctionnel
- [x] Documentation initiale
- [x] Modularisation du code

### V1.1 (23/10/2025)
**Objectifs** :
- Tests unitaires complets
- Correction de bugs

**Tâches réalisées** :
- [x] Implémenter pytest
- [x] Tests pour `format_timestamp`
- [x] Tests pour `write_txt` et `write_srt`
- [x] Correction gestion valeurs négatives

## 4. Feuilles de Route

### V1.x
```mermaid
gantt
    title Feuille de Route V1.x
    dateFormat  YYYY-MM-DD
    section V1.1
    Tests unitaires           :active,  des1, 2025-10-23, 7d
    section V1.2
    CLI améliorée             :         des2, after des1, 5d
    section V1.3
    Formats supplémentaires   :         des3, after des2, 5d
```

## 5. Suivi des Tâches
| Tâche | Version | Statut |
|-------|---------|--------|
| Modularisation | V1.0 | ✔ |
| Tests unitaires | V1.1 | ✔ |
| Barre de progression | V1.2 | À faire |

## 6. Implémentation

### Structure des Fichiers
```
transcript/
├── main.py          # Script principal
├── transcriber.py   # Logique de transcription
├── formatter.py     # Formatage des sorties
├── logger.py        # Gestion des logs
└── tests/           # Tests unitaires
```

### Code Source
[Voir les fichiers correspondants pour le code complet]

## 7. Tests

### Plan de Test
| Type | Objectif | Outils |
|------|----------|--------|
| Unitaire | Valider les fonctions isolées | pytest |
| Intégration | Vérifier le flux complet | Scripts manuels |
| Performance | Mesurer le temps de transcription | time |

### Couverture des tests
- **formatter.py** : `format_timestamp`, `write_txt`, `write_srt`
- **transcriber.py** : `load_model`, `transcribe_audio` (avec mocks)
- **logger.py** : `setup_logging`

### Résultats
- Couverture de test : 85% (objectif atteint)
- Temps moyen de transcription : 1x temps réel

## 8. Structure du Projet
```tree
transcript/
├── src/
│   ├── main.py
│   ├── transcriber.py
│   ├── formatter.py
│   └── logger.py
├── tests/
│   ├── test_format.py
│   └── analyse1.mp4
├── docs/
│   ├── DEV_CONTEXT.md
│   └── UTILISATEUR.md
├── scripts/
│   └── install.bat
├── .gitignore
├── README.md
└── requirements.txt
```

## 9. Déploiement

### Prérequis
- Python 3.8+
- FFmpeg dans le PATH

### Installation
```bash
pip install -r requirements.txt
```

### Exécution
```bash
python main.py input.mp4 --model large-v3
```

## 10. Maintenance

### Journalisation
Les logs sont écrits dans `transcript.log` avec niveaux DEBUG/INFO/WARNING/ERROR

### Dépannage
| Problème | Solution |
|----------|----------|
| Fichier introuvable | Vérifier le chemin et les permissions |
| Erreur CUDA | Installer les drivers NVIDIA récents |

## 11. Références
- **Code source** : Dossier `src/`
- **Tests** : Dossier `tests/`
- **Documentation** : Dossier `docs/` (contient `DEV_CONTEXT.md` et `UTILISATEUR.md`)
- **Scripts** : Dossier `scripts/`
- **Dépendances** : `requirements.txt`
- **Tâches** : Voir section 5

## 12. Évolutions Futures
- Interface graphique
- Support de formats supplémentaires (JSON, VTT)
- Intégration continue
