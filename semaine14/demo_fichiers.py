# Les fichier sont utilisés pour sauvegarder les données du programme.
# Ces données peuvent être réutilisées
# Trois types : Fichiers: text, csv, json

import csv
import json

ls_eleves = ["Alice", "Bob", "Charlie"]
ls_notes = [
    [20, 50, 100],
    [60, 80, 70],
    [20, 90, 55]
]

# sauvegarder les données dans un fichier
with open("eleves.txt", "w", encoding="utf-8") as f: # le mode w: write ecrit ou crée un fichier s'il n'existe pas
    f.write("Les élèves\n")
    for eleve in ls_eleves:
        f.write(eleve + "\n")



with open("notes.txt", "w") as f:
    for ligne in ls_notes:
        for note in ligne:
            f.write(str(note) + " ")
        f.write("\n")

# créer un fichier csv
with open("notes.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(ls_notes)


# écrire dans un fichier existant txt

eleve = input("Entrez le nom de l'élève: ")
with open("eleves.txt", "a", encoding="utf-8") as f:
    f.write(eleve + "\n")


dict_notes = {
    "Alex" : 90,
    "Bob" : 60,
    "Charlie" : 80
}

# enregistrement en fichier json. Il permet de préserver la structure complexe des données
with open("notes.json", "w", encoding="utf-8") as f:
    json.dump(dict_notes, f)



# enregistrement en fichier json dans un dossier.
with open("data/notes.json", "w", encoding="utf-8") as f:
    json.dump(dict_notes, f)

