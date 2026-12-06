import json

etudiants = {
    "etudiants": [
        {
            "nom": "Ahmed",
            "age": 20,
            "moyenne": 15.5
        },
        {
            "nom": "Fatima",
            "age": 21,
            "moyenne": 17
        }
    ]
}

with open("etudiants.json", "w", encoding="utf-8") as fichier:

    json.dump(etudiants, fichier, indent=4, ensure_ascii=False)



# Explication :
#
# import json : importe le module JSON.
#
# json.dump() : enregistre un objet Python dans un fichier JSON.
#
# indent=4 : organise le contenu avec une indentation de quatre espaces.
#
# ensure_ascii=False : conserve les caractères accentués.