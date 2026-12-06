try:
    nombre = int(input("Entrer un nombre: "))
    resultat = 10 / nombre

except ZeroDivisionError:
    print ("La valeur entrée ne doit pas être 0!")
except ValueError :
    print("La valeur entrée doit être un nombre entier.")
except:
    print("Une erreur est survenue")
else:
    print(resultat)
finally:
    print("Fin!")