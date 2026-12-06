import csv
from datetime import datetime

def lire_classes_depuis_csv(nom_fichier):
    """
    Lit un fichier CSV contenant les classes et effectifs.
    Chaque ligne doit être : classe_heures;borne_inf;borne_sup;nombre_eleves
    Ignore l'en-tête et les lignes non numériques (comme Total)
    :param nom_fichier: Nom du fichier (incluant le chemin)
    :return: Retourne une liste de tuples : (borne_inf, borne_sup, effectif)
    """
    classes = []
    with open(nom_fichier, newline='', encoding='utf-8') as fichier:
        lecteur = csv.reader(fichier, delimiter=';')
        for ligne in lecteur:
            if not ligne or ligne[0] == "classe_heures":
                # Ignorer l'en-tête
                continue
            elif len(ligne) < 4:
                # Ignorer les lignes trop courtes
                continue
            try:
                borne_inf = float(ligne[1])
                borne_sup = float(ligne[2])
                effectif = int(ligne[3])
                ligne_tuple = (borne_inf, borne_sup, effectif)
                classes.append(ligne_tuple)

            except ValueError:
                # ignorer les lignes non numériques (ex: Total)
                continue
    return classes

def lire_donnees_csv(nom_fichier):
    """
    Lit un fichier CSV contenant les données des étudiants et retourne une liste de dictionnaires.
    Gère les erreurs de valeurs manquantes ou non numériques.
    """
    donnees = []
    try:
        with open(nom_fichier, newline='', encoding='utf-8') as f:
            lecteur = csv.DictReader(f, delimiter=';')
            for ligne in lecteur:
                try:
                    heures = float(ligne['heures_travail'])
                    revenu = float(ligne['revenu_hebdo'])
                    date = datetime.strptime(ligne['date'], '%Y-%m-%d')
                    donnees.append({
                        'date': date,
                        'nom': ligne['nom'],
                        'heures_travail': heures,
                        'revenu_hebdo': revenu
                    })
                except (ValueError, KeyError):
                    print(f"Ligne ignorée (valeurs manquantes ou non numériques) : {ligne}")
        if not donnees:
            raise ValueError("Aucune donnée valide trouvée dans le fichier.")
        return donnees
    except FileNotFoundError:
        print(f"Erreur : le fichier {nom_fichier} est introuvable.")
        return []

def sauvegarder_resultats_csv(nom_fichier, resultats):
    """
    Sauvegarde les résultats statistiques dans un fichier CSV.
    'resultats' doit être une liste de tuples ou listes [nom_mesure, valeur]
    """
    try:
        with open(nom_fichier, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Mesure', 'Valeur'])
            for mesure, valeur in resultats:
                writer.writerow([mesure, valeur])
        print(f"Résultats sauvegardés dans {nom_fichier}")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde : {e}")
