
# A. Créer un fichier CSV
# Python possède un module appelé csv pour manipuler les fichiers CSV.
#
#
# python
import csv

with open("etudiants.csv", "w", newline="", encoding="utf-8") as fichier:

    writer = csv.writer(fichier)

    writer.writerow(["nom", "prenom", "age", "moyenne"])

    writer.writerow(["Ahmed", "Ali", 20, 15.5])
    writer.writerow(["Fatima", "Benali", 21, 17])
    writer.writerow(["Mohamed", "Karim", 19, 13.5])



#
# Explication :
#
# import csv : importe le module CSV.
#
# csv.writer() : crée un objet permettant d'écrire dans le CSV.
#
# writerow() : écrit une ligne.
#
# newline="" : évite les lignes vides supplémentaires sur certains systèmes.
#
# encoding="utf-8" : permet de gérer correctement les caractères accentués.