# ==============================
# Programme : Tic Tac Toe (Morpion)
# Auteur : Dalica Bouallouche
# ==============================
import random

def creer_grille():
    """
    Permet de créer la grille de départ (vide) pour le jeu Tic Tac Toe
    :return: La grille de départ
    """
    grille_depart = []

    # La variable _ (underscore) est utilisée dans une boucle for
    # lorsqu’on n’a pas besoin de la valeur de la variable dans le code.
    for _ in range(3):
        ligne = []
        for _ in range(3):
            ligne.append(" ")
        grille_depart.append(ligne)

    return grille_depart


def afficher_grille(grille):
    """
    Affiche la grille du jeu.
    :param grille: La grille qu'on veut afficher.
    :return: None
    """
    print("\n")
    for i in range(3):
        print(" | ".join(grille[i]))
        if i < 2:
            print("--+---+--")
    print("\n")


def est_pleine(grille):
    """
    Permet de vérifier si la grille est pleine (ne contient que des 'o' et des 'x') ou non.
    :param grille: La grille du Tic Tac Toe
    :return: Retourne True si la grille est pleine et False sinon.
    """
    # Il suffit qu'une case soit vide (" ") pour dire que la grille n'est pas pleine.
    for ligne in grille:
        for case in ligne :
            if case == " ":
                return False
    return True

def demander_position(joueur, grille):
    """
    Demande une position valide au joueur (1 à 9)
    :param joueur: Le symbole du joueur (x ou o)
    :param grille: la grille actuelle du tic tac toe
    :return: les numéros de ligne et de colonne déduites de la position entrée.
    """
    while True:
        # TODO: Et si on entrait autre chose qu'un int ?
        #       Faire en sorte d'éviter que votre programme ne plante pas!

        position = int(input(f"{joueur}, choisis une case (1 à 9) : ")) - 1
        if position < 0 or position > 8:
            print("Entrez un nombre entre 1 et 9.")
            continue

        # TODO: À partir de la position de la case choisie, trouver la ligne et la colonne
        ligne = position // 3
        col = position % 3

        # TODO: Remplacer True par une condition valide :
        #       Accéder à la case de la grille et vérifier si vide " "
        if True :
            print("Case déjà occupée !")
            continue

        return ligne, col



def verifier_victoire(grille, symbole):
    """
    Vérifie si le joueur avec le symbole donné a gagné.
    :param grille: La grille actuelle du jeu de Tic Tac Toe
    :param symbole: Le symbole du joueur à vérifier.
    :return: True si le joueur a gagné, False sinon.
    """
    # Vérifier les lignes
    for ligne in grille:
        # TODO: Voir l'organigramme et ajouter une condition valide
        #       Voir la méthode count dans le tableau ici https: // projets420.gitbook.io / notes - de - cours / les - collections - de - donnees / les - listes  # tableau-recapitulatif-des-operations-sur-les-listes
        if 3 == 3:
            return True

    # Vérifier les colonnes
    # TODO: Compléter selon l'algorithme fourni.

    # Vérifier les diagonales
    # TODO: Compléter selon l'algorithme fourni.

    return False

if __name__ == "__main__":
    print("Bienvenue dans le jeu du Morpion (Tic Tac Toe) !")
    print("Les positions sont numérotées ainsi :")
    print("1 | 2 | 3\n--+---+--\n4 | 5 | 6\n--+---+--\n7 | 8 | 9\n")

    grille = creer_grille()

    symboles = ["x", "o"]

    joueur_actuel = random.choice(symboles)

    while True:
        afficher_grille(grille)
        ligne, col = demander_position(f"Joueur {joueur_actuel}", grille)

        grille[ligne][col] = joueur_actuel

        if verifier_victoire(grille, joueur_actuel):
            afficher_grille(grille)
            print(f"Félicitations ! Joueur {joueur_actuel} a gagné !")
            break

        if est_pleine(grille):
            afficher_grille(grille)
            print("Match nul !")
            break

        # Changer de joueur
        if joueur_actuel == "o":
            joueur_actuel = "x"
        else:
            joueur_actuel = "o"