"""
Programme principal : Gestion et analyse d'un inventaire.

Ce fichier intègre les fonctions de gestion et d'analyse des produits.
"""

from SemaineS9.Exemple_modules_avec_dictionnaires.gestion_produits import ajouter_produit, retirer_produit, produits
from SemaineS9.Exemple_modules_avec_dictionnaires.analyse_inventaire import calculer_valeur_totale, trouver_produit_le_plus_cher

if __name__ == "__main__":
    print("=== Gestion d'inventaire ===")

    # 1. Ajouter des produits
    ajouter_produit("Stylo", 2.5)
    ajouter_produit("Cahier", 4.0)
    ajouter_produit("Sac à dos", 35.0)

    # 2. Afficher les produits
    print("Produits actuels :", produits)

    # 3. Analyser l'inventaire
    print(f"Valeur totale du stock : {calculer_valeur_totale()} $")
    print(f"Produit le plus cher : {trouver_produit_le_plus_cher()}")

    # 4. Retirer un produit
    retirer_produit("Cahier")
    print("Inventaire après retrait :", produits)
