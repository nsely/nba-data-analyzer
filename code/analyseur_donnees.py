# code/analyseur_donnees.py

from .nba_data_manager import NbaDataManager
from .equipe import Equipe
from .joueur import JoueurActif, StatistiquesJoueur

class AnalyseurDonnees:
    """
    Gère l'analyse des données de la NBA en utilisant les autres classes.
    """
    def __init__(self):
        self.manager_api = NbaDataManager()
        self.equipes = {}

    def charger_equipes(self):
        print("Chargement des équipes depuis l'API...")
        data_equipes = self.manager_api.get_all_teams()
        if data_equipes:
            for item in data_equipes:
                equipe = Equipe(
                    id_equipe=item['id'],
                    nom=item['full_name'],
                    ville=item['city']
                )
                self.equipes[equipe.id_equipe] = equipe
            print(f"Chargement terminé. {len(self.equipes)} équipes trouvées.")
        else:
            print("Impossible de charger les équipes.")

    def charger_joueurs_par_equipe(self, id_equipe):
        """
        Charge les joueurs d'une équipe spécifique.
        """
        if id_equipe not in self.equipes:
            print(f"L'équipe avec l'ID {id_equipe} n'existe pas.")
            return

        equipe = self.equipes[id_equipe]
        print(f"Chargement des joueurs pour l'équipe '{equipe.nom}'...")
        data_joueurs = self.manager_api.get_players_by_team(id_equipe)

        if data_joueurs:
            for item in data_joueurs:
                joueur = JoueurActif(
                    id_joueur=item['id'],
                    nom=item['last_name'],
                    prenom=item['first_name'],
                    origine="Inconnue", # L'API ne donne pas cette info directement
                    debut_nba="Inconnue", # Idem
                    equipe_id=item['team']['id']
                )
                equipe.ajouter_joueur(joueur)
            print(f"{len(equipe.joueurs)} joueurs chargés pour {equipe.nom}.")
        else:
            print("Impossible de charger les joueurs.")

    def afficher_toutes_les_equipes_et_joueurs(self):
        """
        Affiche toutes les équipes et leurs joueurs.
        """
        for id_equipe, equipe in self.equipes.items():
            self.charger_joueurs_par_equipe(id_equipe)
            equipe.afficher_equipe_et_joueurs()
            print("-" * 30)

    def afficher_informations_joueur(self, id_joueur):
        """
        Affiche les informations et statistiques d'un joueur.
        (NOTE: Nous simulons le chargement de l'info du joueur car l'API est limitée)
        """
        # Pour une implémentation réelle, nous irons chercher l'info du joueur.
        print(f"Recherche des informations pour le joueur ID {id_joueur}...")
        # Exemple statique pour démonstration
        joueur_exemple = JoueurActif("James", "LeBron", "Akron, Ohio", "2003", 237, 14)
        joueur_exemple.afficher_informations()
        
        # Exemple de stats (on peut aussi les récupérer)
        stats_data = self.manager_api.get_player_stats(id_joueur)
        if stats_data:
            stats = StatistiquesJoueur(
                temps_de_jeu=stats_data.get('min', 'N/A'),
                points=stats_data.get('pts', 0),
                passes_decisives=stats_data.get('ast', 0),
                rebonds=stats_data.get('reb', 0)
            )
            joueur_exemple.ajouter_statistiques(stats)
            print("\nStatistiques d'un match récent:")
            joueur_exemple.statistiques.afficher_stats()
        else:
            print("Statistiques du joueur non trouvées.")

    def ajouter_nouveau_joueur(self, id_equipe, joueur):
        """
        Ajoute un nouveau joueur à une équipe.
        Cette fonctionnalité est purement locale, car l'API n'a pas d'écriture.
        """
        if id_equipe in self.equipes:
            equipe = self.equipes[id_equipe]
            equipe.ajouter_joueur(joueur)
            print(f"Le joueur {joueur.prenom} {joueur.nom} a été ajouté à l'équipe {equipe.nom}.")
        else:
            print(f"L'équipe avec l'ID {id_equipe} n'existe pas.")
    
    def afficher_statistiques_equipe(self, id_equipe):
        """
        Récupère et affiche les statistiques d'une équipe (victoires/défaites) pour la saison 2024.
        """
        if id_equipe not in self.equipes:
            print(f"L'équipe avec l'ID {id_equipe} n'existe pas.")
            return

        equipe = self.equipes[id_equipe]
        print(f"Chargement des derniers matchs de l'équipe '{equipe.nom}' pour la saison 2024...")
        
        games = self.manager_api.get_team_games(id_equipe, season=2024)
        
        if games:
            victoires = 0
            defaites = 0
            
            for game in games:
                score_domicile = game['home_team_score']
                score_exterieur = game['visitor_team_score']
                
                # Vérifie si l'équipe est à domicile ou à l'extérieur
                if game['home_team']['id'] == id_equipe:
                    if score_domicile > score_exterieur:
                        victoires += 1
                    else:
                        defaites += 1
                else:
                    if score_exterieur > score_domicile:
                        victoires += 1
                    else:
                        defaites += 1

            print("\n" + "="*40)
            print(f"Statistiques récentes pour l'équipe {equipe.nom}:")
            print(f"  - Victoires: {victoires}")
            print(f"  - Défaites: {defaites}")
            print("="*40)
        else:
            print("Aucun match trouvé pour cette équipe et cette saison.")

    def afficher_matchs_equipe(self, id_equipe):
        """
        Affiche les 10 derniers matchs d'une équipe avec leurs scores.
        """
        if id_equipe not in self.equipes:
            print(f"L'équipe avec l'ID {id_equipe} n'existe pas.")
            return

        equipe = self.equipes[id_equipe]
        print(f"\nMatchs récents de l'équipe {equipe.nom} :")
        print("=" * 40)
        
        matchs = self.manager_api.get_team_games(id_equipe)
        
        if not matchs:
            print("Aucun match trouvé pour cette équipe!")
            return

        for match in matchs:
            score_domicile = match['home_team_score']
            score_exterieur = match['visitor_team_score']
            nom_domicile = match['home_team']['full_name']
            nom_exterieur = match['visitor_team']['full_name']
            
            # Détermine le vainqueur pour l'affichage
            resultat = "Victoire" if (score_domicile > score_exterieur and match['home_team']['id'] == id_equipe) or \
                                     (score_exterieur > score_domicile and match['visitor_team']['id'] == id_equipe) else "Défaite"
            
            print(f"  - {nom_domicile} ({score_domicile}) vs {nom_exterieur} ({score_exterieur}) -> Résultat : {resultat}")
        print("=" * 40)

    def afficher_classement_equipes(self):
        """
        Simule un classement en se basant sur les victoires et défaites des équipes.
        """
        print("\nChargement du classement des équipes...")
        
        # Ce serait plus efficace avec une API dédiée, mais nous le faisons manuellement
        # pour chaque équipe chargée. Cela peut être lent.
        classement = []
        for id_equipe, equipe in self.equipes.items():
            matchs = self.manager_api.get_team_games(id_equipe, per_page=100) # Augmente le nombre de matchs
            if matchs:
                victoires = 0
                defaites = 0
                for match in matchs:
                    score_domicile = match['home_team_score']
                    score_exterieur = match['visitor_team_score']
                    if (score_domicile > score_exterieur and match['home_team']['id'] == id_equipe) or \
                       (score_exterieur > score_domicile and match['visitor_team']['id'] == id_equipe):
                        victoires += 1
                    else:
                        defaites += 1
                classement.append({'nom': equipe.nom, 'victoires': victoires, 'defaites': defaites})

        # Trie le classement par nombre de victoires (décroissant)
        classement_trie = sorted(classement, key=lambda x: x['victoires'], reverse=True)

        print("\n" + "=" * 40)
        print("Classement des équipes (Victoires/Défaites)")
        print("=" * 40)
        for i, equipe_stats in enumerate(classement_trie, 1):
            print(f"{i:2}. {equipe_stats['nom']:30s} V: {equipe_stats['victoires']:3d} | D: {equipe_stats['defaites']:3d}")
        print("=" * 40)

    