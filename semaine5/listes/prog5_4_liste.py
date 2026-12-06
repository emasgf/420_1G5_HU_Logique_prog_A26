# copie indépendante

def modifier_liste(liste_nombre):
    liste_nombre.append(1000)

nums = [1, 2, 3]
print("Avant :", nums)

modifier_liste(nums)
print("Après  :", nums)