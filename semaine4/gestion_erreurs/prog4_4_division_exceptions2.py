def division(n1: int,n2: int) -> float:
    """
    La fonction qui calcule la division de deux nombres
    :param n1: 1er nombre
    :param n2: 2ème nombre
    :return: retourne la division de deux nombres
    """

    try:
        div = n1/n2
        return div
    except ZeroDivisionError:
        return None
    except TypeError:
        print("Les deux nombres doivent être des entiers")
        return None

    # programme principal

if __name__ == "__main__":

    try:
        nombre1 = int(input("Entrer le nomber #1: "))
        nombre2 = int(input("Entrer le nombre #2: "))

        res_division = division(nombre1,nombre2)
        if res_division is None:
            print("La division par zéro est impossible!!")
        else:
            print(f"La division entre {nombre1} et {nombre2} est {res_division:.2f}")
    except ValueError:

        print("Les deux nombres doivent être des entiers")




