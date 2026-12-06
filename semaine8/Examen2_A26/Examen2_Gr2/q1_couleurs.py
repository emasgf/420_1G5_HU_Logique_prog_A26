def verifier_rgb(couleur: list[int]) -> bool:
    """
    Vérifie qu'une couleur RGB est valide.
    :param couleur: Liste des composantes de la couleur [rouge, vert, bleu], exemple : [255, 128, 0]
    :return: vrai si la couleur est composée de 3 valeurs de 0 à 255.
    """
    if len(couleur) != 3:
        return False

    for valeur in couleur:
        if valeur < 0 or valeur > 255:
            return False

    return True


def meme_rouge(liste_couleurs: list[list[int]]) -> bool:
    """
    Vérifie si toutes les couleurs de la liste ont la même valeur de rouge.
    On suppose que chaque couleur est valide (3 valeurs).
    :param liste_couleurs: liste de couleurs, donc une liste 2D.
    Exemple : [[255, 0, 0], [255, 128, 64], [255, 255, 255]]
    :return: vrai si toutes les couleurs ont le même premier élément, faux si la liste est vide.
    """
    if len(liste_couleurs) == 0:
        return False

    rouge_ref = liste_couleurs[0][0]

    for couleur in liste_couleurs:
        if couleur[0] != rouge_ref:
            return False

    return True