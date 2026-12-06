def mot_de_passe_valide(mot_de_passe: str) -> bool:
    """
    Vérifie qu'un mot de passe est valide.
    Un mot de passe est valide s'il contient au moins 8 caractères
    ET au moins un chiffre.    
    """
    if len(mot_de_passe) < 8:   # Erreur de logique 1 corrigé : la condition utilisait <= 8.
                                # Un mot de passe de 8 caractères est valide en longueur.
        return False

    a_un_chiffre = False
    for caractere in mot_de_passe:
        # .isdigit() vérifie si le carectère est un chiffre
        if caractere.isdigit():
            a_un_chiffre = True

        # Erreur de logique 2 corrigé : on ne doit pas remettre a_un_chiffre à False
        # lorsqu'un caractère n'est pas un chiffre.
        # On conserve True dès qu'un chiffre est trouvé.
        # Alors, le bloc else doit être enlevé
               # else:
               #     a_un_chiffre = False

    return a_un_chiffre     # Erreur de logique 3 corrigé : le return était dans la boucle.
                            # Il faut vérifier tous les caractères avant de retourner le résultat.

if __name__ == "__main__":    
    mot_de_passe = input("Entrez le mot de passe : ")


    print(mot_de_passe_valide(mot_de_passe))    # Erreur d'exécution 4 corrigé : la variable mot_de_passe n'était
                                                # pas définie ici.
                                                # La saisie de l'utilisateur est stockée dans la variable mot_de_passe.

    ### Exemple d'exécution
    # Mot de passe           # Résultat attendu
    #-------------------------------------------
    # ajsd2jsf               True
    # asged2w                False
    # aiehduce               False
    # 12345678               True
    # a2a                    False
    # asueo2fjm93mw          True