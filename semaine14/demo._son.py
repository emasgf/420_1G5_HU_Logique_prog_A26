import json

dict_notes = {
    "Alex" : 90,
    "Bob" : 60,
    "Charlie" : 80
}

# enregistrement en fichier json. Il permet de préserver la structure complexe des données
with open("notes.json", "w", encoding="utf-8") as f:
    json.dump(dict_notes, f)

# lire le contenu json


with open("notes.json", "r", ) as f:
    notes_dict2 = json.load(f)
    print(notes_dict2)



# enregistrement en fichier json dans un dossier.
with open("data/notes.json", "w", encoding="utf-8") as f:
    json.dump(dict_notes, f)

# lire le contenu json


with open("data/notes.json", "r", ) as f:
    notes_dict2 = json.load(f)
    print(notes_dict2)