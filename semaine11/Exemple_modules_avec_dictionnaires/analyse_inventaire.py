"""
Module d'analyse de l'inventaire.
Auteur : Dalicia Bouallouche
Créé le : 2025-10-20
"""
from SemaineS9.Exemple_modules_avec_dictionnaires.gestion_produits import produits

def calculer_valeur_totale():
    """
    Retourne la somme totale des prix de tous les produits.
    """
    return sum(produits.values())


def trouver_produit_le_plus_cher():
    """
    Retourne le produit le plus cher de l'inventaire.
    """
    if not produits:
        return "Aucun produit dans l'inventaire."

    produit_plus_cher = None
    prix_max = 0

    for nom, prix in produits.items():
        if prix > prix_max:
            prix_max = prix
            produit_plus_cher = nom

    return produit_plus_cher

