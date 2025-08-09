# code/main.py

from .analyseur_donnees import AnalyseurDonnees
from .joueur import JoueurActif

def menu_principal():
    """
    Affiche le menu et gère les choix de l'utilisateur.
    """
    analyseur = AnalyseurDonnees()
    analyseur.charger_equipes()

    while True:
        print("\n" + "="*40)
        print("Logiciel d'analyse de données NBA")
        print("="*40)
        print("1. Afficher la liste des équipes et leurs joueurs")
        print("2. Afficher les informations et statistiques d'un joueur")
        print("3. Ajouter un nouveau joueur à une équipe (local)")
        print("4. Afficher les matchs récents d'une équipe")
        print("5. Afficher le classement des équipes")
        print("6. Quitter")
        
        choix = input("Entrez votre choix (1-6): ")

        if choix == '1':
            analyseur.afficher_toutes_les_equipes_et_joueurs()
        elif choix == '2':
            id_joueur = input("Entrez l'ID du joueur: ")
            try:
                analyseur.afficher_informations_joueur(int(id_joueur))
            except ValueError:
                print("L'ID du joueur doit être un nombre.")
        elif choix == '3':
            id_equipe_str = input("Entrez l'ID de l'équipe pour ajouter le joueur: ")
            try:
                id_equipe = int(id_equipe_str)
                nom = input("Nom du joueur: ")
                prenom = input("Prénom du joueur: ")
                origine = input("Origine du joueur: ")
                debut_nba = input("Année de début en NBA: ")
                
                nouveau_joueur = JoueurActif(nom, prenom, origine, debut_nba, id_joueur=9999, equipe_id=id_equipe)
                analyseur.ajouter_nouveau_joueur(id_equipe, nouveau_joueur)
            except ValueError:
                print("L'ID de l'équipe doit être un nombre.")
        elif choix == '4':
            id_equipe_str = input("Entrez l'ID de l'équipe: ")
            try:
                id_equipe = int(id_equipe_str)
                analyseur.afficher_matchs_equipe(id_equipe)
            except ValueError:
                print("L'ID de l'équipe doit être un nombre.")
        elif choix == '5':
            analyseur.afficher_classement_equipes()
        elif choix == '6':
            print("Merci d'avoir utilisé le logiciel. Au revoir!")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")

if __name__ == "__main__":
    menu_principal()