liste_nombres =[4, 8, 9, 1, 5]
liste_mois = ["janvier","février","mars","avril","mai","juin","juillet", "août",
              "septembre", "octobre", "novembre", "décembre"]

liste_bool = [True, True, False, True]
liste_vide =[]
liste_mixte = [8, "a", "b", False, 0, "514", True]
notes_cours = [67, 89, 60, 80]

# longuer de liste
print(len(liste_nombres))
print(len(liste_mixte))
print(len(liste_vide))

# Accès aux éléments d'une liste

print(liste_mois[1])
print(liste_mixte[5])
# print(liste_mois[3])

# parcours inverse
print(liste_mixte[-2])

# accès à une succession d'éléments d'une liste
print(liste_mois[0:3]) # indices: 0,1,2
print(liste_mois[2:6]) # indices:
print(liste_mois[:5]) # indices:
print(liste_mois[5:]) # indices:
print(liste_mois[-1:-3]) # indices:
print(liste_mois[-1:-3]) # indices:
print(liste_mois[-4:-1]) # indices:


# Modification des éléments d'une liste

print(liste_mois[3])
liste_mois[3] = "AVRIL"
print(liste_mois[3])
print(liste_mois[:])


# Ajouter un élément à la fin d'une liste
liste_fruits = ["Pêche", "Kiwi", "Cerise"]
print(liste_fruits)
liste_fruits.append("Banana")
print(liste_fruits)

liste_fruits.insert(0,'Apple')
print(liste_fruits)

# Étendre les éléments d'une liste
liste_legumes = ["Carotte", "Aubergine"]

liste_fruits.extend(liste_legumes)

print(liste_fruits) # ['Pêche', 'Kiwi', 'Cerise', 'Banana', 'Carotte', 'Aubergine']

# Supprimer un élément d'une liste
liste_fruits.pop(5)
print(liste_fruits)
liste_fruits.pop(4) # pop
print(liste_fruits)
liste_fruits.remove('Kiwi')  # remove
print(liste_fruits)



