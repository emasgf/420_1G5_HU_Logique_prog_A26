n1 = float(input("Premier nombre: "))
operateur = input("Opérateur (+,-,*,/)==> ")
n2 = float(input("Deuxième nombre: "))



if operateur == "+":
    resultat = n1 + n2
elif operateur == "-":
    resultat = n1 - n2
elif operateur == "*":
    resultat = n1 * n2
elif operateur == "/":
    if n2 !=0:
        resultat = n1 / n2
    else:
        resultat = None
        print("impossible de diviser par zéro")
else:
  resultat = None
  print("Opéeratuer inconnu ou invalide")

if operateur is not None:
    print("Résultat: ", resultat)