# code/equipe.py

class Equipe:
    """
    Représente une équipe de la NBA.
    """
    def __init__(self, id_equipe, nom, ville):
        self.id_equipe = id_equipe
        self.nom = nom
        self.ville = ville
        # Classe association : une équipe connait ses joueurs
        self.joueurs = [] 

    def ajouter_joueur(self, joueur):
        """
        Ajoute un joueur à l'équipe.
        """
        self.joueurs.append(joueur)

    def afficher_equipe_et_joueurs(self):
        """
        Affiche le nom de l'équipe et la liste de ses joueurs.
        """
        print(f"Équipe: {self.nom} de {self.ville}")
        if self.joueurs:
            print("Liste des joueurs:")
            for joueur in self.joueurs:
                print(f"  - {joueur.prenom} {joueur.nom}")
        else:
            print("Aucun joueur n'a été ajouté à cette équipe.")