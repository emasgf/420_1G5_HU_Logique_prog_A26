# B. Lire un fichier CSV
#
# python
import csv

with open("etudiants.csv", "r", encoding="utf-8") as fichier:

    lecteur = csv.reader(fichier)

    for ligne in lecteur:
        print(ligne)