
def ajouter_jeu(jeux_videos):
    titre = input("Titre du jeu : ")
    description = input("Description : ")
    prix = float(input("Prix : "))

    jeux_videos.append({
        "titre": titre,
        "description": description,
        "prix": prix
    })

def modifier_jeu(jeux_videos):
    titre = input("Titre du jeu à modifier : ")
    for jeu in jeux_videos:
        if jeu["titre"].lower() == titre.lower():
            champ = input("Que veux-tu modifier ? (titre / description / prix)").lower()
            if champ in jeu:
                nouveau = input(f"Nouveau {champ} : ")
                if champ == "prix":
                    jeu[champ] = float(nouveau)
                else:
                    jeu[champ] = nouveau

                print("Jeu modifié avec succès.")
            else:
                print("Champ invalide.")
            return
    print("Jeu non trouvé.")

def afficher_jeux(jeux_videos):
    print("\n--- Collection de jeux ---")
    if not jeux_videos:
        print("Aucun jeu enregistré.")
    else:
        for i in range(len(jeux_videos)):
            jeu  = jeux_videos[i]
            print(f"\nJeu #{i}")
            print(f"Titre : {jeu['titre']}")
            print(f"Description : {jeu['description']}")
            print(f"Prix : {jeu['prix']} $")


if __name__ == "__main__":
    jeux = []

    while True:

        print("\n=== Menu Collection de Jeux ===")
        print("1. Ajouter un jeu")
        print("2. Modifier un jeu")
        print("3. Afficher tous les jeux")
        print("0. Quitter")

        choix = input("Choix : ")

        if choix == "1":
            ajouter_jeu(jeux)

        elif choix == "2":
            modifier_jeu(jeux)

        elif choix == "3":
            afficher_jeux(jeux)

        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
