import random

# 1. Représentation du tableau de hachage viking (Listes imbriquées)
# Chaque sous-liste représente une ligne du tableau (unités, dizaines, centaines)
TABLEAU_VIKING = [
    ["A", "B", "C", "D", "E", "F", "G", "H", "I"],  # Ligne 1 (index 0) : multiplicateur 1
    ["J", "K", "L", "M", "N", "O", "P", "Q", "R"],  # Ligne 2 (index 1) : multiplicateur 10
    ["S", "T", "U", "V", "W", "X", "Y", "Z"],       # Ligne 3 (index 2) : multiplicateur 100
]


# 2. Fonctions principales
def hash_viking(mot: str) -> int:
    """Calcule la valeur hachée d'un mot."""
    score_total = 0
    # On passe le mot en majuscules pour correspondre au tableau
    for lettre in mot.upper():
        # Recherche de la lettre dans la structure imbriquée
        if lettre in TABLEAU_VIKING[0]:
            colonne = TABLEAU_VIKING[0].index(lettre) + 1
            score_total += colonne * 1
        elif lettre in TABLEAU_VIKING[1]:
            colonne = TABLEAU_VIKING[1].index(lettre) + 1
            score_total += colonne * 10
        elif lettre in TABLEAU_VIKING[2]:
            colonne = TABLEAU_VIKING[2].index(lettre) + 1
            score_total += colonne * 100
    return score_total


def hacher_phrase(phrase: str) -> list[int]:
    """Retourne une liste des valeurs hachées pour chaque mot d'une phrase."""
    # Nettoyage basique pour enlever la ponctuation courante
    for punc in [".", ",", "!", "?", ";", ":"]:
        phrase = phrase.replace(punc, "")

    mots = phrase.split()
    return [hash_viking(mot) for mot in mots]


def devinette_viking():
    """Génère un nombre magique et demande à l'utilisateur de trouver un mot correspondant."""
    # Génération d'une borne réaliste pour un mot court de 3 à 5 lettres
    nombre_cible = random.randint(10, 1500)
    print(f"\n--- MODE DEVINETTE VIKING ---")
    print(f"Les dieux ont gravé le nombre sacré : {nombre_cible}")

    tentative = input("Entrez un mot dont le hachage égale ce nombre : ").strip()

    if not tentative.isalpha():
        print("Erreur : Un vrai mot viking ne contient que des lettres !")
        return

    resultat_hash = hash_viking(tentative)
    print(f"Le mot '{tentative}' a une empreinte de : {resultat_hash}")

    if resultat_hash == nombre_cible:
        print(" Odin soit loué ! Vous avez trouvé un mot correspondant au trésor !")
    else:
        print("️ Les pilleurs ennemis se moquent de vous. Ce mot ne correspond pas.")


# 3. Interaction avec l'utilisateur (Menu Principal)
def menu_viking():
    while True:
        print("\n=============================")
        print("  FORTRESSE DE HACHAGE VIKING ")
        print("=============================")
        print("1. Hacher un mot")
        print("2. Hacher une phrase complète")
        print("3. Mode devinette viking")
        print("4. Quitter")

        choix = input("Choisissez votre action (1-4) : ").strip()

        if choix == "1":
            mot = input("Entrez le mot à hacher : ").strip()
            print(f"L'empreinte runique de '{mot}' est : {hash_viking(mot)}")
        elif choix == "2":
            phrase = input("Entrez la phrase à hacher : ").strip()
            print(f"Les empreintes de la phrase sont : {hacher_phrase(phrase)}")
        elif choix == "3":
            devinette_viking()
        elif choix == "4":
            print("Que les vents vous soient favorables, guerrier. À bientôt !")
            break
        else:
            print("Choix invalide. Les runes ne comprennent pas cette commande.")


# Lancement du programme
if __name__ == "__main__":
    menu_viking()
