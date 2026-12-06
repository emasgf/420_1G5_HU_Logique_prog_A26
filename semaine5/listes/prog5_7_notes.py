notes_eleves = [
    [14, 16, 18],   # Élève 1
    [10, 12, 11],   # Élève 2
    [20, 19, 18]    # Élève 3

]

# affichage de la liste à 2D

print(notes_eleves)

print(notes_eleves[0][0]) # la première note de l'éleve 1
print(notes_eleves[2][2])

print(notes_eleves[0])# notes de l'éleve 2
print(notes_eleves[1]) # notes de l'éleve 2

# calcul de la moyenne de chaque élève

numero_eleve = 1
for notes in notes_eleves:
    somme = sum(notes)
    moyenne = somme / len(notes)
    print(f"Élève {numero_eleve} ->total: {somme} , Moyenne : {moyenne:.2f}")
    numero_eleve += 1
