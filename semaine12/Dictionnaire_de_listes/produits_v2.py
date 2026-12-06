
# ==========================================
# GESTIONNAIRE D'INVENTAIRE
# Pratique des listes et dictionnaires
# ==========================================

produits = {
    "Fruits": ["Pomme", "Banane", "Orange"],
    "Légumes": ["Carotte", "Brocoli", "Tomate"],
    "Boissons": ["Eau", "Jus", "Café"]
}


# 1. Afficher tous les produits
def afficher_produits():
    print("\n--- INVENTAIRE COMPLET ---")

    for categorie, items in produits.items():
        print(f"{categorie} : {', '.join(items)}")


# 2. Afficher les catégories
def afficher_categories():
    print("\n--- CATÉGORIES ---")

    for categorie in produits:
        print(categorie)


# 3. Compter les catégories
def compter_categories():
    print("Nombre de catégories :", len(produits))


# 4. Compter les produits
def compter_produits():
    total = 0

    for items in produits.values():
        total += len(items)

    print("Nombre total de produits :", total)


# 5. Ajouter une catégorie
def ajouter_categorie():
    categorie = input("Nom de la catégorie : ")

    if categorie not in produits:
        produits[categorie] = []
        print("Catégorie ajoutée!")
    else:
        print("Cette catégorie existe déjà.")


# 6. Ajouter un produit
def ajouter_produit():
    categorie = input("Dans quelle catégorie ? ")

    if categorie in produits:
        nom = input("Nom du produit : ")

        produits[categorie].append(nom)
        print("Produit ajouté!")
    else:
        print("Catégorie introuvable.")


# 7. Supprimer un produit
def supprimer_produit():
    categorie = input("Catégorie : ")

    if categorie in produits:
        nom = input("Produit à supprimer : ")

        if nom in produits[categorie]:
            produits[categorie].remove(nom)
            print("Produit supprimé!")
        else:
            print("Produit introuvable.")
    else:
        print("Catégorie introuvable.")


# 8. Supprimer une catégorie
def supprimer_categorie():
    categorie = input("Catégorie à supprimer : ")

    if categorie in produits:
        del produits[categorie]
        print("Catégorie supprimée!")
    else:
        print("Catégorie introuvable.")


# 9. Rechercher un produit
def rechercher_produit():
    nom = input("Produit recherché : ")
    trouve = False

    for categorie, items in produits.items():
        if nom.lower() in [item.lower() for item in items]:
            print(f"{nom} se trouve dans : {categorie}")
            trouve = True

    if not trouve:
        print("Produit introuvable.")


# 10. Afficher une catégorie
def afficher_une_categorie():
    categorie = input("Catégorie à afficher : ")

    if categorie in produits:
        print(categorie, ":", produits[categorie])
    else:
        print("Catégorie introuvable.")


# 11. Modifier un produit
def modifier_produit():
    categorie = input("Catégorie : ")

    if categorie in produits:
        ancien = input("Ancien nom : ")

        if ancien in produits[categorie]:
            nouveau = input("Nouveau nom : ")

            position = produits[categorie].index(ancien)
            produits[categorie][position] = nouveau

            print("Produit modifié!")
        else:
            print("Produit introuvable.")
    else:
        print("Catégorie introuvable.")


# 12. Vider une catégorie
def vider_categorie():
    categorie = input("Catégorie à vider : ")

    if categorie in produits:
        produits[categorie].clear()
        print("Catégorie vidée!")
    else:
        print("Catégorie introuvable.")


# 13. Compter les produits par catégorie
def compter_par_categorie():
    print("\n--- NOMBRE DE PRODUITS PAR CATÉGORIE ---")

    for categorie, items in produits.items():
        print(categorie, ":", len(items), "produits")


# 14. Catégorie la plus remplie
def categorie_plus_remplie():
    if len(produits) == 0:
        print("Aucune catégorie disponible.")
        return

    categorie = max(produits, key=lambda c: len(produits[c]))

    print("Catégorie la plus remplie :", categorie)


# 15. Catégorie la moins remplie
def categorie_moins_remplie():
    if len(produits) == 0:
        print("Aucune catégorie disponible.")
        return

    categorie = min(produits, key=lambda c: len(produits[c]))

    print("Catégorie la moins remplie :", categorie)


# 16. Trier les produits
def trier_produits():
    for categorie, items in produits.items():
        produits[categorie] = sorted(items)

    print("Produits triés par ordre alphabétique!")


# 17. Trier les catégories
def trier_categories():
    global produits

    produits = dict(sorted(produits.items()))

    print("Catégories triées par ordre alphabétique!")


# 18. Produits commençant par une lettre
def rechercher_par_lettre():
    lettre = input("Entrer une lettre : ").lower()

    for categorie, items in produits.items():
        for item in items:
            if item.lower().startswith(lettre):
                print(categorie, ":", item)


# 19. Rechercher un mot dans les produits
def rechercher_mot():
    mot = input("Mot à rechercher : ").lower()
    trouve = False

    for categorie, items in produits.items():
        for item in items:
            if mot in item.lower():
                print(categorie, ":", item)
                trouve = True

    if not trouve:
        print("Aucun résultat.")


# 20. Résumé de l'inventaire
def resume_inventaire():
    total = 0

    print("\n--- RÉSUMÉ DE L'INVENTAIRE ---")

    for categorie, items in produits.items():
        print(categorie, ":", len(items), "produits")
        total += len(items)

    print("Nombre de catégories :", len(produits))
    print("Nombre total de produits :", total)


# ==========================================
# MENU PRINCIPAL
# ==========================================

while True:

    print("\n========== GESTIONNAIRE D'INVENTAIRE ==========")
    print("1. Afficher tous les produits")
    print("2. Afficher les catégories")
    print("3. Compter les catégories")
    print("4. Compter les produits")
    print("5. Ajouter une catégorie")
    print("6. Ajouter un produit")
    print("7. Supprimer un produit")
    print("8. Supprimer une catégorie")
    print("9. Rechercher un produit")
    print("10. Afficher une catégorie")
    print("11. Modifier un produit")
    print("12. Vider une catégorie")
    print("13. Compter les produits par catégorie")
    print("14. Catégorie la plus remplie")
    print("15. Catégorie la moins remplie")
    print("16. Trier les produits")
    print("17. Trier les catégories")
    print("18. Rechercher par première lettre")
    print("19. Rechercher un mot")
    print("20. Résumé de l'inventaire")
    print("0. Quitter")

    choix = input("\nVotre choix : ")

    if choix == "1":
        afficher_produits()
    elif choix == "2":
        afficher_categories()
    elif choix == "3":
        compter_categories()
    elif choix == "4":
        compter_produits()
    elif choix == "5":
        ajouter_categorie()
    elif choix == "6":
        ajouter_produit()
    elif choix == "7":
        supprimer_produit()
    elif choix == "8":
        supprimer_categorie()
    elif choix == "9":
        rechercher_produit()
    elif choix == "10":
        afficher_une_categorie()
    elif choix == "11":
        modifier_produit()
    elif choix == "12":
        vider_categorie()
    elif choix == "13":
        compter_par_categorie()
    elif choix == "14":
        categorie_plus_remplie()
    elif choix == "15":
        categorie_moins_remplie()
    elif choix == "16":
        trier_produits()
    elif choix == "17":
        trier_categories()
    elif choix == "18":
        rechercher_par_lettre()
    elif choix == "19":
        rechercher_mot()
    elif choix == "20":
        resume_inventaire()
    elif choix == "0":
        print("Merci d'avoir utilisé le gestionnaire!")
        break
    else:
        print("Choix invalide. Réessayez.")
