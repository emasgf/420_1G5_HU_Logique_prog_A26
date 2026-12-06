# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices-datetime-math-et-random

from datetime import datetime, date, timedelta
import locale

# Pour afficher la date en français
locale.setlocale(locale.LC_ALL, "fr_CA.utf8")

def demander_date_naissance() -> datetime:
    """
    Demande à l'utilisateur une date au format jj mois aaaa (ex: 11 novembre 2025)
    et retourne un objet datetime correspondant.
    """
    while True :
        chaine = input("Veuillez entrer une date de naissance au format jj mois aaaa (ex: 11 novembre 2025) : ")
        try:
            date_naissance = datetime.strptime(chaine, "%d %B %Y")
            return date_naissance
        except ValueError:
            print("Format invalide. Veuillez entrer la date au format mois aaaa.")


def age_en_annees(date_naissance : date, a_la_date : date=date.today()) -> int:
    """
        Retourne l'âge en années à une date donnée (par défaut : aujourd'hui)

    :param date_naissance:
    :param a_la_date:
    :return:
    """
    age = a_la_date.year - date_naissance.year

    if (a_la_date.month < date_naissance.month) or (a_la_date.month == date_naissance.month and a_la_date.day < date_naissance.day):
        age -= 1

    return age

def age_en_jours(date_naissance: date, a_la_date:date=date.today()) -> int:
    """
    Calcule l'âge en nombre de jours.
    """
    difference = a_la_date - date_naissance
    return difference.days

def afficher_date_complete(date_naissance: date):
    """
    Affiche la date de naissance au format : jour_semaine le jour mois année
    Exemple : jeudi le 16 avril 2015
    """
    print("Vous êtes né(e)", date_naissance.strftime("%A le %d %B %Y"))


def age_dans_x_jours(x: int, date_naissance: datetime):
    """
    Affiche la date dans x jours et l'âge qu'aura la personne à cette date.
    """
    # Additionne : datetime + datetime --> Erreur
    # Additionner : datetime + timedelta --> Date future
    future_date = date_naissance + timedelta(days=x)
    age_futur = age_en_annees(date_naissance, future_date)
    print(f"Dans {x} jours, on sera le {future_date.strftime('%A %d %B %Y')} et vous aurez {age_futur} ans.")


if __name__ == "__main__":
    naissance = demander_date_naissance()
    afficher_date_complete(naissance)

    print(f"Vous avez {age_en_annees(naissance)} ans")
    print(f"Vous êtes vieux de {age_en_jours(naissance)} jours")

    jours = int(input("Dans combien de jours voulez-vous connaître votre âge ? "))
    age_dans_x_jours(jours, naissance)
