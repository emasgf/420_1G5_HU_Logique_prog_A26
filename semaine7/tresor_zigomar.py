# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/chasse-au-tresor-avec-zigomar


import random


def ajouter_objets(sac, objets):
    """
    Ajoute plusieurs objets dans le sac de Zigomar.

    Paramètres :
        sac (list) : le sac contenant les objets.
        objets (list) : les nouveaux objets à ajouter.

    Retour :
        None
    """
    for objet in objets:
        sac.append(objet)


def contient_chiffre(texte):
    """
    Vérifie si une chaîne contient au moins un chiffre.

    Paramètres :
        texte (str) : texte à vérifier.

    Retour :
        bool : True si un chiffre est présent, False sinon.
    """
    for caractere in texte:
        if caractere.isdigit():
            return True

    return False


def doit_etre_retire(objet):
    """
    Détermine si un objet doit être retiré automatiquement.

    Un objet doit être retiré si son nom contient :
    - un chiffre
    - ou la lettre 'b'

    Paramètres :
        objet (str) : nom de l'objet.

    Retour :
        bool : True si l'objet doit être retiré.
    """
    nom = objet.lower()

    if contient_chiffre(nom):
        return True

    if "b" in nom:
        return True

    return False


def tri_automatique(sac):
    """
    Retire du sac tous les objets dont le nom contient
    un chiffre ou la lettre 'b'.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :
        list : le sac après le tri.
    """
    nouveau_sac = []

    for objet in sac:
        if not doit_etre_retire(objet):
            nouveau_sac.append(objet)

    return nouveau_sac


def retirer_objet(sac):
    """
    Demande à l'utilisateur quel objet retirer du sac.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :  None
    """
    if len(sac) == 0:
        print("Le sac est vide.")
        return

    print("\nObjets présents dans le sac :")

    for i in range(len(sac)):
        print(i + 1, "-", sac[i])

    choix = input("Quel objet veux-tu retirer ? ")

    if choix in sac:
        sac.remove(choix)
        print(choix, "a été retiré du sac.")
    else:
        print("Cet objet n'est pas dans le sac.")


def verifier_taille_sac(sac):
    """
    Vérifie si le sac contient au moins 15 objets.

    Si c'est le cas, Zigomar effectue un tri automatique.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :
        None
    """
    if len(sac) >= 15:
        print("\nZigomar a trop d'objets !")
        print("Elle effectue un tri automatique...")

        ancien_nombre = len(sac)

        sac[:] = tri_automatique(sac)

        nouveau_nombre = len(sac)

        print(
            ancien_nombre - nouveau_nombre,
            "objet(s) retiré(s)."
        )


def melanger_sac(sac):
    """
    Mélange aléatoirement les objets du sac.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :
        None
    """
    random.shuffle(sac)


def quiz(sac):
    """
    Choisit un objet au hasard et demande à l'utilisateur
    de deviner lequel a été choisi.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :
        None
    """
    if len(sac) == 0:
        print("Impossible de faire le quiz : le sac est vide.")
        return

    objet = random.choice(sac)

    print("\n--- MINI-QUIZ ---")
    print("Zigomar a choisi un objet au hasard.")

    reponse = input("À ton avis, quel objet a-t-elle choisi ? ")

    if reponse.lower() == objet.lower():
        print("Bravo ! Zigomar saute de joie !")
        print("Merci ! Tu as trouvé :", objet)
    else:
        print("Mauvaise réponse !")
        print("Zigomar te lance un regard noir...")
        print("L'objet était :", objet)


def trier_sac(sac):
    """
    Trie le sac par ordre alphabétique.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :
        None
    """
    sac.sort()


def afficher_sac(sac):
    """
    Affiche tous les objets du sac.

    Paramètre :
        sac (list) : le sac de Zigomar.

    Retour :
        None
    """
    print("\n--- SAC DE ZIGOMAR ---")

    if len(sac) == 0:
        print("Le sac est vide.")
    else:
        for objet in sac:
            print("-", objet)

    print("Nombre d'objets :", len(sac))


def chasse_au_tresor():
    """
    Fonction principale qui simule la chasse au trésor de Zigomar.
    """

    # Objets que Zigomar possède déjà
    sac = [
        "potion scintillante",
        "clé mystérieuse",
        "boule brillante",
        "squelette miniature"
    ]

    print("Bienvenue dans la chasse au trésor de Zigomar !")

    afficher_sac(sac)

    # Objets trouvés pendant la chasse
    objets_trouves = [
        "diamant",
        "rubis",
        "boussole",
        "épée",
        "carte",
        "pièce d'or",
        "cristal",
        "bouclier",
        "lampe",
        "livre",
        "couronne",
        "perle"
    ]

    print("\nZigomar part explorer les environs...")

    for objet in objets_trouves:
        print("\nZigomar trouve :", objet)

        ajouter_objets(sac, [objet])

        print("Nombre d'objets :", len(sac))

        verifier_taille_sac(sac)

    afficher_sac(sac)

    # Mini-quiz
    melanger_sac(sac)
    quiz(sac)

    # Tri final
    print("\nZigomar veut maintenant ranger son sac.")
    trier_sac(sac)

    print("Sac trié par ordre alphabétique :")
    afficher_sac(sac)


# Lancement du programme
chasse_au_tresor()
