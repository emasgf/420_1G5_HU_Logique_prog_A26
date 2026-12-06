import json

with open("etudiants.json", "r", encoding="utf-8") as fichier:

    donnees = json.load(fichier)

print(donnees)