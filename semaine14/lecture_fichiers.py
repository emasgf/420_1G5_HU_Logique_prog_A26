import csv
import json

with open("eleves.txt", "r", encoding="utf-8") as f:
    contenu = f.read()
    print(contenu)

with open("eleves.txt", "r", encoding="utf-8") as f:
    contenu = f.readline() # lis une ligne à la fois
    print(contenu)

with open("eleves.txt", "r", encoding="utf-8") as f:
    contenu = f.readlines() # lis plusieurs lignes à la fois
    print(contenu)


with open("eleves.txt", "r", encoding="utf-8") as f:
    contenu = f.read().splitlines() # lis plusieurs lignes à la fois
    print(contenu[1:])
    print(contenu)


# Lecture des notes
ls_notes = []
with open("notes.txt", "r") as f:
    contenu = f.read().splitlines()
    print(contenu)
    print()
    for ligne in contenu:
        list_notes = ligne.split(" ")
        print(list_notes)

        ls_notes.append(list_notes[:-1])


    print(ls_notes)

matrice_notes = []
with open("notes.csv", "r") as f:
    reader = csv.reader(f)
    for ligne in reader:
        matrice_notes.append(ligne)
print(matrice_notes)


# lire le contenu json

with open("notes.json", "r", ) as f:
    notes_dict2 = json.load(f)
    print(notes_dict2)

# lire le contenu json dans un dossier
with open("data/notes.json", "r", ) as f:
    notes_dict2 = json.load(f)
    print(notes_dict2)