import datetime
import locale

locale.setlocale(locale.LC_ALL, "fr_CA.utf8")

# Fonction variante : cas où on entre la date en entier :
def formater_date_entree(chaine_date: str) -> str:
    """
    Reçoit une chaîne de date (ex: '2025-11-23' ou '23/11/2025' ou '23-11-2025')
    et retourne une version formatée en français.
    """
    try:
        # On essaie plusieurs formats possibles (on peut aussi se contenter d'un seul format (sans boucle for))
        for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
            try:
                d = datetime.datetime.strptime(chaine_date, fmt)
                break
            except ValueError:
                continue
        else:
            # Aucun format n'a fonctionné
            return "Format de date invalide."

        # Formatage en français
        date_formatee = d.strftime("%A %d %B %Y")
        return date_formatee

    except Exception as e:
        return f"Erreur : {e}"

if __name__ == "__main__":

    chaine = input("Entrez une date (ex. 2025-11-23 ou 23/11/2025) : ")
    print("La date formatée est :", formater_date_entree(chaine))

