from SemaineS9.Dictionnaires.Exercice1.liste_ou_dict import jeu_video


def creer_jeu():
    jeu = {}

    titre = input("Veuillez entrer le nom du jeu :")
    description = input("Veuillez entrer la description du jeu :")
    prix = input("Veuillez entrer le prix :")

    jeu["titre"] = titre
    jeu["description"] = description
    jeu["prix"] = float(prix)

    return jeu

def afficher_jeu(jeu):
    for cle, valeur in jeu.items():
        print(f"{cle} : {valeur}")

def modifier_jeu(jeu, cle, nouvelle_valeur):
    if cle in jeu:
        jeu[cle] = nouvelle_valeur

if __name__ == "__main__":
    jeu_video = creer_jeu()

    afficher_jeu(jeu_video)

    jeu_video_copie = jeu_video.copy()

    modifier_jeu(jeu_video_copie, cle="prix", nouvelle_valeur=999)

    afficher_jeu(jeu_video)

