
def creer_jeu(jeu_video):
    titre = input("Titre du jeu : ")
    description = input("Description : ")
    prix = float(input("Prix : "))

    jeu_video["titre"] = titre
    jeu_video["description"] = description
    jeu_video["prix"] = prix


def modifier_jeu(jeu_video):
    cle = input("\nQue veux-tu modifier ? (titre / description / prix)").lower()
    if cle in jeu_video:
        valeur = input(f"Nouveau {cle} : ")
        jeu_video[cle] = valeur

        if cle == "prix":
            jeu_video["prix"] = float(jeu_video["prix"])
    else:
        print("Champ invalide.")


def afficher_jeu(jeu_video):
    print("\n--- Informations du jeu ---")
    for cle, valeur in jeu_video.items():
        print(f"{cle.capitalize()} : {valeur}")


if __name__ == "__main__":

    jeu = {}

    while True:
        print("\n=== Menu principal ===")
        print("1. Créer un jeu vidéo")
        print("2. Modifier un jeu vidéo")
        print("3. Afficher le jeu vidéo")
        print("0. Quitter")

        choix = input("Choix : ")

        if choix == "1":
            creer_jeu(jeu)
        elif choix == "2":
            modifier_jeu(jeu)
        elif choix == "3":
            afficher_jeu(jeu)
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
