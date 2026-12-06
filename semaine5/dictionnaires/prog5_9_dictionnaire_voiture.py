voiture = {
    'marque':'Toyota',
    'modele':'Rav4',
    'annee':1996
}

print(voiture)

# ajouter un élément
voiture['couleur'] = 'Vert'
print(voiture)

# modification

voiture['annee'] = 2012
print(voiture)

print(voiture.items())
# parcourir lae dictionnaire

# for cle, valeur in voiture.items():