def verifier_colis(dimensions: list[float]) -> bool:
    """
    Vérifie qu'un colis respecte les normes postales.
    :param dimensions: Liste [longueur, largeur, hauteur] en cm, exemple : [30.0, 20.0, 15.0]
    :return: vrai si la liste contient 3 valeurs strictement positives (> 0),
             chacune inférieure ou égale à 100.0 cm,
             et que la somme des 3 dimensions ne dépasse pas 200.0 cm.
    """
    if len(dimensions) != 3:
        return False

    for cote in dimensions:
        if cote <= 0 or cote > 100.0:
            return False

    if sum(dimensions) > 200.0:
        return False

    return True


def meme_hauteur(liste_colis: list[list[float]]) -> bool:
    """
    Vérifie si tous les colis d'un chargement ont la même hauteur (3e élément).
    On suppose que chaque colis est valide (3 valeurs).
    :param liste_colis: liste de dimensions de colis, donc une liste 2D.
    Exemple : [[30.0, 20.0, 15.0], [45.0, 25.0, 15.0]]
    :return: vrai si la liste contient au moins 2 colis et qu'ils ont tous
             la même hauteur (indice 2), faux sinon.
    """
    if len(liste_colis) < 2:
        return False

    hauteur_ref = liste_colis[0][2]

    for colis in liste_colis:
        if colis[2] != hauteur_ref:
            return False

    return True
