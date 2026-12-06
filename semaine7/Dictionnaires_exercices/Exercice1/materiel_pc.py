def ajouter_materiel(pc):
    nom = input("Nom du matériel : ")
    caracteristique = input("Caractéristique : ")
    pc[nom] = caracteristique

def modifier_materiel(pc):
    nom = input("Quel matériel veux-tu modifier ? ")
    if nom in pc:
        valeur = input("Nouvelle caractéristique : ")
        pc[nom] = valeur
    else:
        print("Matériel introuvable.")

def afficher_pc(pc):
    print("\n--- Matériel du PC ---")
    for nom, valeur in pc.items():
        print(f"{nom} : {valeur}")


if __name__ == "__main__":
    ordi = {}

    while True:
        print("\n=== Menu principal ===")
        print("1. Ajouter un matériel au PC")
        print("2. Modifier un matériel du PC")
        print("3. Afficher le matériel du PC")
        print("0. Quitter")

        choix = input("Choix : ")

        if choix == "1":
            ajouter_materiel(ordi)
        elif choix == "2":
            modifier_materiel(ordi)
        elif choix == "3":
            afficher_pc(ordi)
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
