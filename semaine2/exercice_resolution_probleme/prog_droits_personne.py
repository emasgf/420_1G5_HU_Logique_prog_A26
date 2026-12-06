# *****************************************************************************
# Programme         : analyse des droits d'une personne.py
# Description       : Programme pour déterminer la catégorie d'âge d'une
#                     personne ainsi que ses droits et privilèges en société 
#                     selon son année de naissance.
# *****************************************************************************
# source: https://projets420.gitbook.io/notes-de-cours/resolution-de-problemes/pratique-resolution-de-problemes-fonctions-et-traitements-conditionnels

import datetime


def calculer_age(annee_naissance):
    """
    Calcule l'âge d'une personne à partir de son année de naissance.
    :param annee_naissance: Année de naissance (int)
    :return: Âge calculé (int)
    """
    annee_actuelle = 2026
    return annee_actuelle - annee_naissance


def categorie_age(age):
    """
    Détermine la catégorie sociale d'une personne selon son âge.
    :param age: Âge de la personne (int/float)
    :return: Une chaîne indiquant "adulte", "adolescent" ou "enfant"
    """
    if age > 18:
        categorie = "adulte"
    elif age >= 12:
        categorie = "adolescent"
    else:
        categorie = "enfant"
    return categorie


def afficher_droits(age):
    """
    Affiche sous forme de liste les droits et privilèges de la personne.
    Un 'x' indique que le droit est accordé, un '-' indique qu'il ne l'est pas.
    :param age: Âge de la personne (int/float)
    """
    print("x" if age >= 18 else "-", "Droit de vote")
    print("x" if 5 <= age < 50 else "-", "Être à l'école")
    print("x" if age >= 16 else "-", "Pouvoir conduire")
    print("x" if age < 18 or age >= 65 else "-", "Prix spécial à la STO")
    print("x" if age >= 50 else "-", "Carte de l'âge d'or")


# *****************************************************************************
# PROGRAMME PRINCIPAL
# *****************************************************************************

if __name__ == "__main__":
    # 1. Saisie des informations de la personne
    prenom = input("Entrez un prénom : ")
    nom = input("Entrez un nom : ")
    annee_naissance = int(input("Entrez l'année de naissance : "))

    # 2. Calculs et évaluations des données
    age = calculer_age(annee_naissance)
    cat = categorie_age(age)

    # 3. Affichage du menu d'options
    print("*****************************************************************")
    print("Souhaitez-vous :")
    print("    A. Afficher l'âge et la catégorie de la personne.")
    print("    B. Afficher ce que cette personne peut faire en société.")
    print("    C. Afficher l'âge, la catégorie et ce que cette personne peut faire en société.")
    print("*****************************************************************")

    # 4. Lecture et traitement du choix de l'utilisateur

    choix = input("Réponse (A, B ou C) : ").strip().upper()

    # 5. Affichage personnalisé selon l'option choisie
    if choix == "A":
        print(f"{prenom} {nom} est un ou une {cat} de {age} ans.")
    elif choix == "B":
        print(f"{prenom} {nom} a les droits suivants :")
        afficher_droits(age)
    elif choix == "C":
        print(f"{prenom} {nom} est un ou une {cat} de {age} ans. Il ou elle a les droits suivants :")
        afficher_droits(age)