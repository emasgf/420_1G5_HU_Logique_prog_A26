import datetime
import locale
locale.setlocale(locale.LC_ALL, "fr_CA.utf8")

def formater_date(annee, mois, jous):

    d = datetime.date(annee, mois, jous)
    date_formate = d.strftime("%A %d %B %Y")
    return date_formate

if __name__ == "__main__":
    annee = int(input("Entrez l'annee : "))
    mois = int(input("Entrez le mois (1-12) : "))
    jour = int(input("Entrez le jour( 1-31) : "))

    date_donnee = formater_date(annee, mois, jour)
    print(date_donnee)