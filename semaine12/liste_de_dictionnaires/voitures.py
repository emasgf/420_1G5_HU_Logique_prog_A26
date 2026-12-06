voitures = [
    {'marque': 'Toyota', 'modele': 'MR2', 'annee': 1996},
    {'marque': 'Honda', 'modele': 'Civic', 'annee': 2010},
    {'marque': 'Ford', 'modele': 'Mustang', 'annee': 2021}
]

# Exemple : afficher toutes les voitures
for voiture in voitures:
    print(f"{voiture['marque']} {voiture['modele']} ({voiture['annee']})")