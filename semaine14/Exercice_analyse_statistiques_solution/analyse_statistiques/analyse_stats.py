import math
import statistics
from datetime import date


def generer_liste_ponderee(classes : list[tuple[int]]):
    """
    Fonction pour générer la liste complète des heures selon les effectifs
    :param classes:
    :return:
    """
    heures = []
    # Une liste d'une classe (10, 15, 500)
    # ==> borne_inf = 10, borne_sup = 15, borne_sup = 500
    for borne_inf, borne_sup, effectif in classes:

        if borne_inf < 0 or borne_sup < 0 or effectif < 0 or borne_inf > borne_sup:
            continue # Ignore le code suivant (dans la boucle) et continue sur la prochaine itération.

        try:
            milieu = (borne_inf + borne_sup) / 2
            for i in range(effectif):
                heures.append(milieu)
        except TypeError:
            pass

        # Code plus compact.
        # heures_classe = [milieu] * effectif
        # heures.extend(heures_classe)
    return heures


def calculer_ecart_type(heures : int, moyenne : float) -> float:
    """
    Fonction qui calcule l'écart-type
    :param heures: Une liste contenant les heures
    :param moyenne: La moyenne
    :return:
    """
    somme = 0
    N = len(heures)
    for h in heures:
        somme += (h - moyenne) ** 2
    variance = somme / N
    return math.sqrt(variance)


def calculer_statistiques_heures(heures_liste : list[int]) -> dict[str, float]:
    """
    Calcule moyenne, médiane et écart-type pour les heures.
    Retourne un dictionnaire avec les résultats.

    """
    moyenne = statistics.mean(heures_liste)
    mediane = statistics.median(heures_liste)
    ecart_type = calculer_ecart_type(heures_liste, moyenne)
    return {'moyenne': moyenne, 'mediane': mediane, 'ecart_type': ecart_type}


def calculer_revenu_horaire_moyen(donnees: dict[str, int]) -> float:
    """
    Calcule le revenu horaire moyen des étudiants.
    :param donnees: Dictionnaire de données contenant les heures de travail et les revenus des étudiants.
    :return: Le revenu horaire moyen des étudiants, 0 si aucune heure travaillée.
    """
    # Extraction des listes
    heures_liste = [d['heures_travail'] for d in donnees]
    revenus_liste = [d['revenu_hebdo'] for d in donnees]

    total_heures = sum(heures_liste)
    total_revenus = sum(revenus_liste)

    if total_heures == 0:
        return 0
    return total_revenus / total_heures


def obtenir_date_plus_recente(dates_liste : list[date]):
    """
        Retourne la date la plus récente à partir d'une liste de dates.
    :param dates_liste: Une liste de dates
    :return: la date la plus récente.
    """
    if not dates_liste:
        return None

    return max(dates_liste)


def afficher_resultats(stat_heures:dict[str, float], revenu_horaire:float, date_plus_recente:date) -> None:
    """
    Affichage des statistiques sur les heures travaillées, la moyenne des revenus et la date la plus récente.
    """
    print(f"Moyenne des heures : {stat_heures['moyenne']:.2f}")
    print(f"Médiane des heures : {stat_heures['mediane']:.2f}")
    print(f"Écart-type des heures : {stat_heures['ecart_type']:.2f}")
    print(f"Revenu horaire moyen : {revenu_horaire:.2f}")
    if date_plus_recente:
        print(f"Date la plus récente : {date_plus_recente.strftime('%Y-%m-%d')}")


def preparer_resultats_csv(stat_heures, revenu_horaire, date_plus_recente):
    """
    Prépare les résultats sous forme de liste pour la sauvegarde CSV et la retourne.
    """
    resultats = [
        ['Moyenne des heures', f"{stat_heures['moyenne']:.2f}"],
        ['Médiane des heures', f"{stat_heures['mediane']:.2f}"],
        ['Écart-type des heures', f"{stat_heures['ecart_type']:.2f}"],
        ['Revenu horaire moyen', f"{revenu_horaire:.2f}"],
        ['Date la plus récente', date_plus_recente.strftime('%Y-%m-%d')]
    ]

    return resultats