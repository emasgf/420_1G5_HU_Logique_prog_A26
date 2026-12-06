import random

def choisir_mot(liste_mots):
    """
    Choisit un mot au hasard dans la liste de mots.
    :param liste_mots: Liste de mots
    :return: Le mot choisi
    """
    return random.choice(liste_mots)

def afficher_mot(mot_cache):
    """
    Affiche l’état actuel du mot (avec lettres et tirets bas).
    :param mot_cache: mot caché avec lettres et tirets
    :return: None
    """
    print(" ".join(mot_cache))  #  << L'erreur était ici

def demander_lettre(lettres_tentees):
    """
    Permet d'entrer une lettre valide (Une lettre qui n'a pas déjà été entrée
    qui est alphabétique et de longueur = 1)
    Affiche des messages pour orienter le joueur.
    :param lettres_tentees: Toutes les lettres déjà entrées auparavant
    :return: La lettre entrée valide.
    """
    while True:

        lettre = input("Propose une lettre: ")

        # vérification de la lettre entrée
        if len(lettre) !=1 or not lettre.isalpha():
            print("Entre une seule lettre de l'alphabet.")
        elif lettre in lettres_tentees:
            print(f"Tu a déjà essayé cette lettre: {lettre}")
        else:
            return lettre

def maj_mot_cache(mot_secret, mot_cache, lettre):
    """
    Met à jour le mot caché avec la lettre trouvée.
    :param mot_secret: Le mot secret
    :param mot_cache: Le mot caché
    :param lettre: La lettre trouvée
    :return: None
    """
    for i in range(len(mot_cache)):
        if mot_secret[i] == lettre:
            mot_cache[i] = lettre


def verifier_lettre(mot_cache, mot_secret, lettre, vies):
    """
    Vérifie si la lettre est dans le mot ou non. Dans le cas positif,   affiche un message
    de bon coup et met à jour le mot caché en révélant les occurrences de la lettre dans le mot
    Dans le cas négatif, diminue les vies et affiche un message à l'utilisateur
    :param mot_cache: Mot caché
    :param mot_secret: Mot secret
    :param lettre: Lettre à vérifier
    :param vies: le nombre de vies restant
    :return: le nombre de vies restant
    """
    if lettre in mot_secret:
        print("Trouvée !")
        maj_mot_cache(mot_secret, mot_cache, lettre) # << L'erreur était ici, devrait être maj_mot_cache(mot_secret, mot_cache, lettre) and not maj_mot_cache(mot_cache, mot_secret, lettre)
    else:
        vies -= 1   # << L'erreur était ici, on avait oublié de reduire les vies
        print(f" Mauvaise lettre. Il te reste {vies} vies.") # << L'erreur était ici,

    return vies # << L'erreur était ici, on avait oublié de retourner les vies

def mot_trouve(mot_cache):
    """
    Retourne True si le mot est entièrement découvert
    :param mot_cache: mot caché
    :return: True si le mot est découvert, False sinon
    """
    return "_" not in mot_cache

def jouer():
    """Boucle principale du jeu du pendu."""
    liste_mots = ["python", "programmation", "ordinateur", "pendu", "liste", "etudiant", "ami"]
    mot_secret = choisir_mot(liste_mots)
    mot_cache = ["_"] * len(mot_secret)
    lettres_tentees = []
    vies = 3 * len(mot_secret)

    print("🎮 Bienvenue au jeu du pendu ! 🎮")
    print("Devine le mot secret :")
    afficher_mot(mot_cache)

    while vies > 0 and not mot_trouve(mot_cache):
        lettre = demander_lettre(lettres_tentees)

        # ajout la lettre à la liste après la saisie
        if lettre not in lettres_tentees:
            lettres_tentees.append(lettre)

        vies = verifier_lettre(mot_cache, mot_secret, lettre, vies)

        print(f"Mot actuel: {' '.join(mot_cache)}") #  <-- L'erreur était ici
        print(f"Lettres tentées: {lettres_tentees}\n")

    if mot_trouve(mot_cache):
        print(f"Bravo ! Ta trouvé le mot: {mot_secret}")
    else:
        print(f"Tu as perdu ! Le mot secret était: {mot_secret}")

# Lancer le jeu
jouer()


