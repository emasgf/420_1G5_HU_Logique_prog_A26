

import json

# Depuis la racine
with open("notes.json", "r") as f:
    notes_dict2 = json.load(f)

# Depuis un sous-dossier
with open("data/notes.json", "r") as f:
    notes_dict2 = json.load(f)


