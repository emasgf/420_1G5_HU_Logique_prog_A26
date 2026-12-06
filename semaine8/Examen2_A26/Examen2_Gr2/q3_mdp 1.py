def mot_de_passe_valide(mot_de_passe: str) -> bool:
    """
    Vérifie qu'un mot de passe est valide.
    Un mot de passe est valide s'il contient au moins 8 caractères
    ET au moins un chiffre.    
    """
    if len(mot_de_passe) <= 8:
        return False

    a_un_chiffre = False
    for caractere in mot_de_passe:
        # .isdigit() vérifie si le carectère est un chiffre
        if caractere.isdigit():
            a_un_chiffre = True
        else:
            a_un_chiffre = False

        return a_un_chiffre

if __name__ == "__main__":    
    mdp = input("Entrez le mot de passe : ")


    print(mot_de_passe_valide(mot_de_passe))

    ### Exemple d'exécution
    # Mot de passe           # Résultat attendu
    #-------------------------------------------
    # ajsd2jsf               True
    # asged2w                False
    # aiehduce               False
    # 12345678               True
    # a2a                    False
    # asueo2fjm93mw          True