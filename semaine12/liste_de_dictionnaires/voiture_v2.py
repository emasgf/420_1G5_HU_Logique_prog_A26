
# ==========================================
# GESTIONNAIRE DE VOITURES
# Pratique des structures de données Python
# ==========================================

voitures = [
    {'marque': 'Toyota', 'modele': 'MR2', 'annee': 1996},
    {'marque': 'Honda', 'modele': 'Civic', 'annee': 2010},
    {'marque': 'Ford', 'modele': 'Mustang', 'annee': 2021}
]


# 1. Afficher toutes les voitures
def afficher_voitures():
    print("\n--- LISTE DES VOITURES ---")
    for voiture in voitures:
        print(f"{voiture['marque']} {voiture['modele']} ({voiture['annee']})")


# 2. Compter les voitures
def compter_voitures():
    print("\nNombre total de voitures :", len(voitures))


# 3. Ajouter une voiture
def ajouter_voiture():
    marque = input("Marque : ")
    modele = input("Modèle : ")
    annee = int(input("Année : "))

    nouvelle_voiture = {
        'marque': marque,
        'modele': modele,
        'annee': annee
    }

    voitures.append(nouvelle_voiture)
    print("Voiture ajoutée avec succès!")


# 4. Supprimer une voiture
def supprimer_voiture():
    modele = input("Modèle de la voiture à supprimer : ")

    for voiture in voitures:
        if voiture['modele'].lower() == modele.lower():
            voitures.remove(voiture)
            print("Voiture supprimée!")
            return

    print("Voiture introuvable.")


# 5. Rechercher par marque
def rechercher_marque():
    marque = input("Marque recherchée : ")
    trouve = False

    for voiture in voitures:
        if voiture['marque'].lower() == marque.lower():
            print(voiture)
            trouve = True

    if not trouve:
        print("Aucune voiture trouvée.")


# 6. Rechercher par modèle
def rechercher_modele():
    modele = input("Modèle recherché : ")

    for voiture in voitures:
        if voiture['modele'].lower() == modele.lower():
            print(voiture)
            return

    print("Voiture introuvable.")


# 7. Afficher les voitures récentes
def voitures_recentes():
    print("\n--- VOITURES DE 2020 ET PLUS ---")

    for voiture in voitures:
        if voiture['annee'] >= 2020:
            print(voiture)


# 8. Afficher les voitures anciennes
def voitures_anciennes():
    print("\n--- VOITURES AVANT 2000 ---")

    for voiture in voitures:
        if voiture['annee'] < 2000:
            print(voiture)


# 9. Trouver la voiture la plus récente
def voiture_plus_recente():
    if len(voitures) == 0:
        print("Aucune voiture disponible.")
        return

    recente = voitures[0]

    for voiture in voitures:
        if voiture['annee'] > recente['annee']:
            recente = voiture

    print("Voiture la plus récente :", recente)


# 10. Trouver la voiture la plus ancienne
def voiture_plus_ancienne():
    if len(voitures) == 0:
        print("Aucune voiture disponible.")
        return

    ancienne = voitures[0]

    for voiture in voitures:
        if voiture['annee'] < ancienne['annee']:
            ancienne = voiture

    print("Voiture la plus ancienne :", ancienne)


# 11. Modifier l'année d'une voiture
def modifier_annee():
    modele = input("Modèle à modifier : ")

    for voiture in voitures:
        if voiture['modele'].lower() == modele.lower():
            nouvelle_annee = int(input("Nouvelle année : "))
            voiture['annee'] = nouvelle_annee
            print("Année modifiée!")
            return

    print("Voiture introuvable.")


# 12. Afficher uniquement les marques
def afficher_marques():
    print("\n--- MARQUES DISPONIBLES ---")

    for voiture in voitures:
        print(voiture['marque'])


# 13. Trier les voitures par année
def trier_voitures():
    voitures_triees = sorted(voitures, key=lambda voiture: voiture['annee'])

    print("\n--- VOITURES TRIÉES PAR ANNÉE ---")

    for voiture in voitures_triees:
        print(voiture)


# 14. Vérifier si une marque existe
def verifier_marque():
    marque = input("Marque à vérifier : ")

    for voiture in voitures:
        if voiture['marque'].lower() == marque.lower():
            print("Cette marque existe dans la liste.")
            return

    print("Cette marque n'existe pas dans la liste.")


# 15. Calculer l'âge des voitures
def age_voitures():
    annee_actuelle = 2026

    print("\n--- ÂGE DES VOITURES ---")

    for voiture in voitures:
        age = annee_actuelle - voiture['annee']
        print(voiture['marque'], voiture['modele'], ":", age, "ans")


# ==========================================
# MENU PRINCIPAL
# ==========================================

while True:

    print("\n========== GESTIONNAIRE DE VOITURES ==========")
    print("1. Afficher toutes les voitures")
    print("2. Compter les voitures")
    print("3. Ajouter une voiture")
    print("4. Supprimer une voiture")
    print("5. Rechercher par marque")
    print("6. Rechercher par modèle")
    print("7. Afficher les voitures récentes")
    print("8. Afficher les voitures anciennes")
    print("9. Trouver la voiture la plus récente")
    print("10. Trouver la voiture la plus ancienne")
    print("11. Modifier l'année d'une voiture")
    print("12. Afficher les marques")
    print("13. Trier les voitures par année")
    print("14. Vérifier si une marque existe")
    print("15. Calculer l'âge des voitures")
    print("0. Quitter")

    choix = input("\nVotre choix : ")

    if choix == "1":
        afficher_voitures()
    elif choix == "2":
        compter_voitures()
    elif choix == "3":
        ajouter_voiture()
    elif choix == "4":
        supprimer_voiture()
    elif choix == "5":
        rechercher_marque()
    elif choix == "6":
        rechercher_modele()
    elif choix == "7":
        voitures_recentes()
    elif choix == "8":
        voitures_anciennes()
    elif choix == "9":
        voiture_plus_recente()
    elif choix == "10":
        voiture_plus_ancienne()
    elif choix == "11":
        modifier_annee()
    elif choix == "12":
        afficher_marques()
    elif choix == "13":
        trier_voitures()
    elif choix == "14":
        verifier_marque()
    elif choix == "15":
        age_voitures()
    elif choix == "0":
        print("Merci d'avoir utilisé le gestionnaire de voitures!")
        break
    else:
        print("Choix invalide. Veuillez réessayer.")
