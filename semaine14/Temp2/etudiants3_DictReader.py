# C. Utiliser DictReader
# csv.DictReader() permet de lire chaque ligne sous forme de dictionnaire.
#
#
# python
import csv

with open("etudiants.csv", "r", encoding="utf-8") as fichier:

    lecteur = csv.DictReader(fichier)

    for etudiant in lecteur:
        print(etudiant["nom"])
        print(etudiant["moyenne"])