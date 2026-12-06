def trier_jouets(liste_jouets: list[dict]) -> tuple[list[dict], list[str]]:
    """Sépare les jouets valides (bon état et <= 200$) des jouets cassés."""
    bons_jouets = []
    jouets_casses = []

    for jouet in liste_jouets:
        if jouet["etat"] == "cassé":
            jouets_casses.append(jouet["nom"])
        elif jouet["valeur"] <= 200:
            bons_jouets.append(jouet)

    return bons_jouets, jouets_casses


def distribuer_aux_lutins(bons_jouets: list[dict], limite: int = 200) -> list[list[str]]:
    """Répartit les jouets en bon état entre les lutins sans dépasser 200$ par lutin."""
    lutins = []
    sac_actuel = []
    valeur_actuelle = 0

    for jouet in bons_jouets:
        if valeur_actuelle + jouet["valeur"] <= limite:
            sac_actuel.append(jouet["nom"])
            valeur_actuelle += jouet["valeur"]
        else:
            lutins.append(sac_actuel)
            sac_actuel = [jouet["nom"]]
            valeur_actuelle = jouet["valeur"]

    if sac_actuel:
        lutins.append(sac_actuel)

    return lutins


def afficher_resultats(lutins: list[list[str]], jouets_casses: list[str]) -> None:
    """Affiche la distribution des lutins et la liste des jouets à réparer."""
    for index, sac in enumerate(lutins, start=1):
        print(f"Lutin {index} reçoit : {', '.join(sac)}")

    print()
    print(f"Jouets à réparer : {', '.join(jouets_casses)}")


# --- Programme principal ---
jouets = [
    {"nom": "Voiture télécommandée", "valeur": 50, "etat": "bon"},
    {"nom": "Poupée magique", "valeur": 120, "etat": "bon"},
    {"nom": "Puzzle 3D", "valeur": 30, "etat": "cassé"},
    {"nom": "Jeu de société", "valeur": 60, "etat": "bon"},
    {"nom": "Drones miniatures", "valeur": 100, "etat": "bon"},
    {"nom": "Blocs de construction", "valeur": 40, "etat": "bon"},
    {"nom": "Train électrique", "valeur": 300, "etat": "bon"},
    {"nom": "Robot programmable", "valeur": 90, "etat": "bon"},
    {"nom": "Camion de pompier", "valeur": 70, "etat": "cassé"},
    {"nom": "Maison de poupée", "valeur": 30, "etat": "bon"},
    {"nom": "Kit scientifique", "valeur": 20, "etat": "bon"},
    {"nom": "Jeu vidéo éducatif", "valeur": 220, "etat": "bon"},
    {"nom": "Bateau pirate en bois", "valeur": 190, "etat": "bon"},
    {"nom": "Mallette d'artiste", "valeur": 95, "etat": "cassé"},
    {"nom": "Éléphant en peluche géant", "valeur": 150, "etat": "bon"},
    {"nom": "Billes en verre colorées", "valeur": 25, "etat": "cassé"},
    {"nom": "Tirelire électronique", "valeur": 40, "etat": "bon"},
    {"nom": "Machine à bulles", "valeur": 40, "etat": "cassé"},
    {"nom": "Kit de magie pour enfants", "valeur": 130, "etat": "bon"},
    {"nom": "Tambourin en bois", "valeur": 50, "etat": "bon"},
    {"nom": "Coffret LEGO spatial", "valeur": 200, "etat": "bon"},
    {"nom": "Set de mini voitures", "valeur": 110, "etat": "bon"}
]

bons, casses = trier_jouets(jouets)
repartition = distribuer_aux_lutins(bons)
afficher_resultats(repartition, casses)
