# code/joueur.py

from .statistiques_joueur import StatistiquesJoueur

class Joueur:
    """
    Représente un joueur de la NBA.
    """
    def __init__(self, nom, prenom, origine, debut_nba, id_joueur):
        self.id_joueur = id_joueur
        self.nom = nom
        self.prenom = prenom
        self.origine = origine
        self.debut_nba = debut_nba
        # C'est une agrégation/composition
        self.statistiques = None 

    def afficher_informations(self):
        """
        Affiche les informations de base du joueur.
        """
        print(f"Nom: {self.prenom} {self.nom}")
        print(f"Origine: {self.origine}")
        print(f"Début en NBA: {self.debut_nba}")

    def ajouter_statistiques(self, stats: StatistiquesJoueur):
        """
        Ajoute les statistiques d'un match au joueur.
        """
        self.statistiques = stats

class JoueurActif(Joueur):
    """
    Classe enfant de Joueur, représente un joueur actif dans une équipe.
    """
    def __init__(self, nom, prenom, origine, debut_nba, id_joueur, equipe_id):
        # Appel du constructeur de la classe parente
        super().__init__(nom, prenom, origine, debut_nba, id_joueur)
        self.equipe_id = equipe_id

    def afficher_informations(self):
        """
        Surcharge de la méthode parente pour inclure l'ID de l'équipe.
        """
        super().afficher_informations()
        print(f"ID d'équipe: {self.equipe_id}")