# code/nba_data_manager.py

import requests
import os
import json

class NbaDataManager:
    """
    Gère les appels à l'API 'balldontlie.io'.
    """
    def __init__(self):
        self.base_url = "https://api.balldontlie.io/v1"
        api_key = "a9d95017-a2f0-478a-be96-1b1bfaf6267d"
        self.headers = {
            "Authorization": api_key
        }

    def get_all_teams(self):
        """
        Récupère la liste de toutes les équipes.
        """
        url = f"{self.base_url}/teams"
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()['data']
        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de la récupération des équipes: {e}")
            return None

    def get_players_by_team(self, team_id):
        """
        Récupère les joueurs d'une équipe spécifique.
        """
        url = f"{self.base_url}/players?team_ids[]={team_id}"
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()['data']
        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de la récupération des joueurs: {e}")
            return None

    def get_player_stats(self, player_id):
        """
        Récupère les statistiques d'un joueur pour la saison actuelle.
        """
        url = f"{self.base_url}/stats?player_ids[]={player_id}"
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            data = response.json()['data']
            if data:
                return data[0]
            return None
        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de la récupération des statistiques du joueur: {e}")
            return None

    def get_team_games(self, team_id, season=2024, per_page=10):
        """
        Récupère les matchs d'une équipe pour une saison donnée.
        """
        url = f"{self.base_url}/games?team_ids[]={team_id}&seasons[]={season}&per_page={per_page}"
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()['data']
        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de la récupération des matchs: {e}")
            return None