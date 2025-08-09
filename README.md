# Logiciel d'analyse de données NBA

## Description du projet

Ce projet est un logiciel développé en Python pour analyser les données de la NBA. Il est conçu pour aider les managers d'équipes à gérer et à consulter des informations clés sur les équipes et les joueurs.

Le logiciel utilise une approche orientée objet pour une meilleure structuration du code et utilise la version gratuite de l'API https://www.balldontlie.io/ pour récupérer les données en temps réel. 

## Fonctionnalités

- **Liste des équipes et joueurs** : Afficher la composition de chaque équipe de la NBA.
- **Informations sur un joueur** : Consulter les détails personnels et les statistiques d'un joueur.
- **Ajout de joueur** : Permet d'ajouter un nouveau joueur à une équipe (localement, non persistant via l'API).
- **Matchs récents d'une équipe** : Afficher les résultats des matchs récents de chaque équipe.
- **Classement** : Afficher le classement des équipes

## Prérequis

- Python 3.6 ou supérieur.
- La librairie 'requests' à installer avec la commande pip install requests.

## Installation

1.  **Cloner le dépôt GitHub**
    '''bash
    git clone [https://github.com/nsely/nba-data-analyzer.git](https://github.com/nsely/nba-data-analyzer.git)
    cd nba-data-analyzer
    '''

2.  **Créer un environnement virtuel (recommandé)**
    '''bash
    python -m venv venv
    # Sur Windows
    venv\Scripts\activate
    # Sur macOS/Linux
    source venv/bin/activate
    '''

3.  **Installer les dépendances**
    '''bash
    pip install requests
    '''

## Utilisation

Pour lancer le logiciel, exécutez le script 'main.py' à partir du dossier 'code'.

'''bash
python code/main.py ou python -m code.main  à partir du dossier 'nba-data-analyzer' en cas de difficulté