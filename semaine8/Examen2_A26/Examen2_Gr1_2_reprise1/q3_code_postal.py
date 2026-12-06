def code_postal_valide(code_postal: str) -> bool:
    """
    Vérifie qu'un code postal canadien est valide.
    Un code postal est valide s'il contient exactement 7 caractères
    au format 'A1A 1A1' (lettres majuscules aux positions 0, 2, 5,
    chiffres aux positions 1, 4, 6 et un espace à la position 3).
    """
    if len(code_postal) <= 7:
        return False

    est_valide = False
    for index in range(len(code_postal)):
        caractere = code_postal[index]

        if index in (0, 2, 5):
            # .isupper() vérifie si le caractère est une lettre majuscule
            if caractere.isupper():
                est_valide = True
            else:
                est_valide = False
        elif index in (1, 4, 6):
            # .isdigit() vérifie si le caractère est un chiffre
            if caractere.isdigit():
                est_valide = True
            else:
                est_valide = False
        elif index == 3:
            if caractere == " ":
                est_valide = True
            else:
                est_valide = False

        return est_valide


if __name__ == "__main__":
    cp = input("Entrez le code postal : ")

    print(code_postal_valide(code_postal))

    ### Exemple d'exécution
    # Code postal            # Résultat attendu
    #-------------------------------------------
    # K1A 0B1                True
    # k1a 0b1                False
    # K1A0B1                 False
    # H2X 1Y4                True
    # 123 456                False
    # K1A 0B12               False
