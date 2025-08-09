# code/statistiques_joueur.py

class StatistiquesJoueur:
    """
    Représente les statistiques d'un joueur pour un match.
    """
    def __init__(self, temps_de_jeu, points, passes_decisives, rebonds):
        self.temps_de_jeu = temps_de_jeu
        self.points = points
        self.passes_decisives = passes_decisives
        self.rebonds = rebonds

    def afficher_stats(self):
        """
        Affiche les statistiques du joueur.
        """
        print(f"  Temps de jeu: {self.temps_de_jeu} minutes")
        print(f"  Points: {self.points}")
        print(f"  Passes décisives: {self.passes_decisives}")
        print(f"  Rebonds: {self.rebonds}")