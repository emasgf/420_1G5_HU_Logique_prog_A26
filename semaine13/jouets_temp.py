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

def trier_jouets_a_reparer(jouets: list[dict]) -> dict:
    jouets_a_reparer = []
    for jouet in jouets:
        if jouet["etat"] == "cassé":
            jouets_a_reparer.append(jouet)
            print(jouet)
            print(jouet["nom"], "-", jouet["etat"])
    return jouets_a_reparer



trier_jouets_a_reparer(jouets)

def distribuer_jouets(joutes_bon_etat):
