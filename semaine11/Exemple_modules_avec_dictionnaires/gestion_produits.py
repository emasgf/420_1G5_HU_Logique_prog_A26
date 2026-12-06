"""
Module de gestion des produits.
Auteur : Dalicia Bouallouche
Créé le : 2025-10-20
"""

# Une variable globale est une variable déclarée en dehors des fonctions, et qui peut être utilisée
# par toutes les fonctions du module.
# Dans cet exemple, la variable produits est globale pour que toutes les fonctions et modules
# partagent le même inventaire sans devoir le recréer à chaque fois.
# C’est pratique pour un petit projet, mais dans de plus gros programmes, on évite les variables
# globales pour garder le code plus clair et mieux organisé.
produits = {}

def ajouter_produit(nom, prix):
    """
    Ajoute un produit dans l'inventaire de produits (produits)
    :param nom: Le nom du produit à ajouter
    :param prix: Le prix du produit à ajouter
    :return: Aucun (l'inventaire de produits est mis à jour)
    """
    produits[nom] = prix


def retirer_produit(nom):
    """
    Retire un produit de l'inventaire s'il existe.
    :param nom: Le nom du produit à retirer
    :return: Aucun (l'inventaire de produits est mis à jour)
    """
    if nom in produits:
        # Supprimer un élément dans un dictionnaire.
        del produits[nom]
    else:
        print(f"Le produit '{nom}' n'existe pas dans l'inventaire.")
