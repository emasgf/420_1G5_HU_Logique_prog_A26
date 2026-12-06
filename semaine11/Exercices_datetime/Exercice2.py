import datetime
import locale

locale.setlocale(locale.LC_ALL, "fr_CA.utf8")

def formater_date(annee: int, mois: int, jour: int) -> str:
    """
    Transforme une date en format : jour_semaine jour_mois mois année
    Exemple : jeudi 23 novembre 2023
    annee: l'année (4 chiffres)
    mois : Le mois en chiffre (int)
    jour : Le jour du mois.
    Return : la date formatée au format voulu.
    """
    d = datetime.date(annee, mois, jour)

    date_formatee = d.strftime("%A %d %B %Y")

    return date_formatee

if __name__ == "__main__":
    annee = int(input("Entrez une année : "))
    mois = int(input("Entrez un mois (1-12) : "))
    jour = int(input("Entrez un jour (1-31) : "))

    resultat = formater_date(annee, mois, jour)

    print("La date formatée est :", resultat)
