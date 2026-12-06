import random

tableau_vickings = [
    ["A", "B", "C", "D", "E", "F", "G", "H", "I"],  # Ligne 1 (index 0) : multiplicateur 1
    ["J", "K", "L", "M", "N", "O", "P", "Q", "R"],  # Ligne 2 (index 1) : multiplicateur 10
    ["S", "T", "U", "V", "W", "X", "Y", "Z"],       # Ligne 3 (index 2) : multiplicateur 100
]

def hash_vicking(mot: str) -> int:
    somme_hash = 0

    for lettre in mot.upper():
        # calcul basé sur les lettres de la première ligne
        if lettre in tableau_vickings[0]:
            colonne = tableau_vickings[0].index(lettre) + 1
            somme_hash += colonne * 1

            # calcul basé sur les lettres de la 2ème ligne
        elif lettre in tableau_vickings[1]:
            colonne = tableau_vickings[1].index(lettre) + 1
            somme_hash += colonne * 10

            # calcul basé sur les lettres de la 3ème ligne
        elif lettre in tableau_vickings[2]:
            colonne = tableau_vickings[2].index(lettre) + 1
            somme_hash += colonne * 100
    return somme_hash

def hacher_phrase(phrase: str) -> list[int]:

    mots_phrase = phrase.split()
    liste_mots_phrase_secret = []

    for mot in mots_phrase:
        liste_mots_phrase_secret.append(hash_vicking(mot))
    return liste_mots_phrase_secret


def devinette_viking():
    hach_aleatoire = random.randint(1, 1000)
    mot_devinette = input(f"Deviner le mot qui correspond au hash {hach_aleatoire} : ")

    if hach_aleatoire == hash_vicking(mot_devinette):
        print("Bravo! C'est correct.")
    else:
        print("No! Incorrect.")

if __name__ == '__main__':

    message = "canada"
    message_secret = hash_vicking(message)
    print(message_secret)

    phrase = "Voici la meilleure solution"
    phrase_secret = hacher_phrase(phrase)
    print(f" phrase originale : {phrase}")
    print(f" phrase haché : {phrase_secret}")

    devinette_viking()




