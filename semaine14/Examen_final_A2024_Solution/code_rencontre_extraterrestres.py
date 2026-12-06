import hashlib

def valider_coordonnees(coord_x:int, coord_y:int) -> bool:
    """

    :param coord_x:
    :param coord_y:
    :return:
    """
    coord_valeurs_valides = -180 <= coord_x <= 180 and -180 <= coord_y <= 180
    if not coord_valeurs_valides:
        raise ValueError("Les coordonnées doivent se situer entre -180 et 180")

    coord_hors_zone_monstres = (coord_x < -47 or coord_x > 23) and (coord_y < 120 or coord_y > 142)
    if not coord_hors_zone_monstres:
        raise ValueError("Attention! Le point d'atterrissage choisi est dans la zone des monstres.")

    return coord_valeurs_valides and coord_hors_zone_monstres


def calculer_hash(message:str) -> str:
    """

    :param message:
    :return:
    """
    return hashlib.sha256(message.encode()).hexdigest()

def trier_objets(cadeaux : list[dict[str, str]]) -> tuple[list[str], list[str]]:
    """

    :param cadeaux:
    :return:
    """
    objets_neufs = []
    nourriture_fraiche = []

    for cadeau in cadeaux:
        if cadeau["type"] == "Objet" and cadeau["etat"] == "Neuf":
            objets_neufs.append(cadeau["nom"])
        elif cadeau["type"] == "Nourriture" and cadeau["etat"] == "Frais":
            nourriture_fraiche.append(cadeau["nom"])

    return objets_neufs, nourriture_fraiche

if __name__ == '__main__':

    coord_valides = False

    while not coord_valides:
        print("Veuillez entrer les coordonnées x et y.")

        try:
            x = int(input("Entrez la coordonnée x : "))
            y = int(input("Entrez la coordonnée y : "))
        except (TypeError, ValueError):
            print("Veuillez entrer des coordonnées valides (nombre entier ...) ...")
            continue

        try:
            coord_valides = valider_coordonnees(coord_x=x, coord_y=y)
        except ValueError as e:
            print(e)


    if coord_valides:
        message_en_claire = f"Bonjours étrangers, la galaxie est vaste, mais cette planète semble déjà notre coup de cœur. Pourrions-nous établir un accord interstellaire amical ? Nos coordonnées actuelles sont {x, y}. Nous serions ravis de discuter et de collaborer pour explorer cette planète ensemble."
        message_hash = calculer_hash(message_en_claire)

        print(message_hash)

    cadeaux_extra_terrestres = [
        {"nom": "Cristal Luminescent", "type": "Objet", "etat": "Neuf"},
        {"nom": "Fruit Galactique", "type": "Nourriture", "etat": "Frais"},
        {"nom": "Cube Gravitationnel", "type": "Objet", "etat": "Brisé"},
        {"nom": "Nectar Lunaire", "type": "Nourriture", "etat": "Frais"},
        {"nom": "Sphère de Mémoire", "type": "Objet", "etat": "Neuf"},
        {"nom": "Champignon Stellaire", "type": "Nourriture", "etat": "Pourri"},
        {"nom": "Médaillon Interstellaire", "type": "Objet", "etat": "Brisé"},
        {"nom": "Pain d'Étoiles", "type": "Nourriture", "etat": "Frais"},
        {"nom": "Clé Dimensionnelle", "type": "Objet", "etat": "Neuf"},
        {"nom": "Baie Solaire", "type": "Nourriture", "etat": "Pourri"}
    ]

    cadeaux_objets, cadeaux_nourriture = trier_objets(cadeaux_extra_terrestres)


    print("Les cadeaux gardés :")
    for obj in cadeaux_objets:
        print(obj)

    print("La nourriture fraîche :")
    for nourriture in cadeaux_nourriture:
        print(nourriture)

