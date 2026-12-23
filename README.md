# Gestionnaire de tâches CLI (Python)

Projet de TP Git/GitHub : application en ligne de commande pour gérer des tâches stockées en JSON.

## Fonctionnalités
- Ajouter une tâche (`add`)
- Lister les tâches (`list`)
- Marquer une tâche comme terminée (`done`)
- Supprimer une tâche (`delete`)

## Utilisation
- `python3 -m src.cli add "Ma tâche"`
- `python3 -m src.cli list`
- `python3 -m src.cli done 1`
- `python3 -m src.cli delete 1`

## Tests
- `python3 -m unittest discover -s tests`

## Objectifs
- Mettre en place un dépôt GitHub structuré avec un suivi clair par commits et une version taggée (`v1.0`).
- Proposer un gestionnaire de tâches en ligne de commande simple, persistant et testable.

## Technologies utilisées
- Python 3 (`argparse`, `unittest`)
- Stockage JSON local
- Git / GitHub (commits, branches, tags/releases)
- macOS (Terminal, Zsh)
