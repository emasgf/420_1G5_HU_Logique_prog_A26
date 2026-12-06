from datetime import datetime, timedelta, time

def generer_horaire(heure_premier: str, intervalle: int, heure_fin: str) -> list[str]:
    """
    Génère la liste complète des passages d'autobus à un arrêt donné.

    :param heure_premier: Heure du premier passage au format "HHhMM" (ex: "06h14")
    :param intervalle: Intervalle de passage en minutes (ex: 90)
    :param heure_fin: Heure de fin du service au format "HHhMM" (ex: "22h00")
    :return: Liste d'heures sous forme de chaînes "HHhMM"
    """
    horaire = []

    heure_passage = datetime.strptime(heure_premier.replace("h", ":"), "%H:%M")
    fin = datetime.strptime(heure_fin.replace("h", ":"), "%H:%M")

    # Génération de la liste d'horaires
    while heure_passage <= fin:
        horaire.append(heure_passage.strftime("%Hh%M"))
        heure_passage += timedelta(minutes=intervalle)

    return horaire


def prochain_autobus(horaire: list[str], heure_actuelle: str) -> tuple[str, int]:
    """
    Trouve le prochain autobus et calcule le temps d'attente.

    :param horaire: Liste d'horaires sous forme "HHhMM"
    :param heure_actuelle: Heure saisie par l'utilisateur ("HHhMM")
    :return: (heure du prochain autobus, temps d'attente en minutes)
    """
    heure_user = datetime.strptime(heure_actuelle.replace("h", ":"), "%H:%M")

    for passage in horaire:
        h = datetime.strptime(passage.replace("h", ":"), "%H:%M")
        if h >= heure_user:
            attente = int((h - heure_user).total_seconds() // 60)
            return passage, attente

    # Si aucun bus après l'heure entrée
    return None, None

