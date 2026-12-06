# Algo : voir organigramme

def fizz_buzz(nombre):
    if nombre % 15 == 0 :
        print("FizzBuzz")
    elif nombre % 5 == 0 :
        print("Buzz")
    elif nombre % 3 == 0 :
        print("Fizz")
    else:
        print(nombre)

if __name__ == "__main__":

    while True:
        entree = input("Veuillez entrer un nombre : ")

        if entree == "":
            break

        nb = int(entree)
        fizz_buzz(nb)