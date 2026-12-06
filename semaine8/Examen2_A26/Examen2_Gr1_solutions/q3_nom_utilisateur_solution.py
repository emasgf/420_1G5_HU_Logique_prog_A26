def nom_utilisateur_valide(nom_utilisateur: str) -> bool:
    """
    Vérifie qu'un nom d'utilisateur est valide.
    Un nom d'utilisateur est valide s'il contient au moins 5 caractères
    ET uniquement des lettres et/ou des chiffres.
    """
    if len(nom_utilisateur) < 5:
        return False

    est_valide = True
    for caractere in nom_utilisateur:
        # .isalnum() renvoie True si une chaîne de caractères contient uniquement des lettres et/ou des chiffres.
        if not caractere.isalnum(): # Erreur de logique 1 corrigé : la condition était inversée.

            est_valide = False
    return est_valide   # Erreur de logique 2 corrigé : return était mal placé dans la boucle. Donc, il devrait faire partie de la fonction.


if __name__ == "__main__":
    nom_utilisateur = input("Entrez le nom d'utilisateur : ")
    print(nom_utilisateur_valide(nom_utilisateur)) # Erreur d'exécution 3 corrigé : la variable nom_utilisateur n'était pas définie.


    ### Exemples d'exécution
    # Nom d'utilisateur     Résultat attendu
    # --------------------------------------
    # Alex12                True
    # abc                   False
    # Jean-Pierre           False
    # Marie2026             True
    # User 12               False
    # 12345                 True
    # abcde!                False