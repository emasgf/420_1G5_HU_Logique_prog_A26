def valider_coordonnee(point: list[float]) -> bool:
    """
    Vérifie qu'un point géographique [latitude, longitude] est valide.
    :param point: Liste contenant la latitude et la longitude, exemple : [45.5017, -73.5673]
    :return: Vrai si la liste contient exactement 2 éléments, que la latitude (index 0)
             est entre -90.0 et 90.0, et la longitude (index 1) est entre -180.0 et 180.0.
    """
    if len(point) != 2:
        return False

    latitude = point[0]
    longitude = point[1]

    if latitude < -90.0 or latitude > 90.0:
        return False

    if longitude < -180.0 or longitude > 180.0:
        return False

    return True


def meme_latitude(liste_points: list[list[float]]) -> bool:
    """
    Vérifie si tous les points géographiques de la liste partagent la même latitude.
    On suppose que chaque point fourni est valide (contient au moins 2 éléments).
    :param liste_points: Liste de points géographiques (une liste 2D).
    Exemple : [[45.5, -73.5], [45.5, 2.3], [45.5, 139.6]]
    :return: Vrai si tous les points ont le même premier élément (index 0).
             Retourne Faux si la liste globale est vide.
    """
    if len(liste_points) == 0:
        return False

    lat_reference = liste_points[0][0]

    for point in liste_points:
        if point[0] != lat_reference:
            return False

    return True