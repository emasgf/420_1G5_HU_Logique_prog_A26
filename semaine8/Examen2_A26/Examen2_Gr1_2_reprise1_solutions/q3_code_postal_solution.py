def code_postal_valide(code_postal: str) -> bool:
    """
    Vérifie qu'un code postal canadien est valide.
    Un code postal est valide s'il contient exactement 7 caractères
    au format 'A1A 1A1' (lettres majuscules aux positions 0, 2, 5,
    chiffres aux positions 1, 4, 6 et un espace à la position 3).
    """
    # BUG 1 (Condition limite) : L'opérateur '<=' rejette les codes de exactement 7 caractères
    # et laisse passer ceux de plus de 7 caractères.
    # Correction : Remplacer '<=' par '!=' car la longueur doit être exactement 7.
    if len(code_postal) != 7:
        return False

    # BUG 2 (Logique de drapeau / Écrasement) : 'est_valide' était écrasé à True à chaque position valide,
    # effaçant les erreurs trouvées aux positions précédentes (ex. 'k1A 0B1' devenait True à la fin).
    # Correction : Initialiser 'est_valide = True' et ne le passer à False qu'en cas d'erreur.
    est_valide = True
    for index in range(len(code_postal)):
        caractere = code_postal[index]

        if index in (0, 2, 5):
            # .isupper() vérifie si le caractère est une lettre majuscule
            if not caractere.isupper():
                est_valide = False
        elif index in (1, 4, 6):
            # .isdigit() vérifie si le caractère est un chiffre
            if not caractere.isdigit():
                est_valide = False
        elif index == 3:
            if caractere != " ":
                est_valide = False

    # BUG 3 (Indentation / Flux de contrôle) : Le 'return' était à l'intérieur de la boucle 'for',
    # ce qui arrêtait la fonction dès le premier caractère (index 0).
    # Correction : Désindenter le 'return' pour le placer après la boucle.
    return est_valide


if __name__ == "__main__":
    cp = input("Entrez le code postal : ")

    # BUG 4 (Exécution / NameError) : La variable 'code_postal' n'existe pas dans le bloc principal.
    # Correction : Passer la variable 'cp' saisie par l'utilisateur à la fonction.
    print(code_postal_valide(cp))

    ### Exemple d'exécution
    # Code postal            # Résultat attendu
    #-------------------------------------------
    # K1A 0B1                True
    # k1a 0b1                False
    # K1A0B1                 False
    # H2X 1Y4                True
    # 123 456                False
    # K1A 0B12               False
