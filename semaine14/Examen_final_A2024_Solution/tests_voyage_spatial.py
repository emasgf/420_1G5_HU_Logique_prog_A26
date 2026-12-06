import pytest
from voyage_spatial import calculer_carburant


def test_calculer_carburant_suffisant_aller_retour():
    # Arrange
    dist = 200
    reserve = 320

    resultat_attendu = "Vous avez suffisament de carburant pour faire l'aller-retour."

    # Act
    resultat_obtenu = calculer_carburant(dist, reserve)

    # Assert
    assert isinstance(resultat_attendu, str)
    assert resultat_obtenu == resultat_attendu

def test_calculer_carburant_manque_carburant():
    dist = 200
    reserve = 30

    resultat_attendu = "Vous manquerez de carburant en cours de chemin!"
    resultat_obtenu = calculer_carburant(dist, reserve)

    assert isinstance(resultat_obtenu, str)
    assert resultat_obtenu == resultat_attendu


def test_calculer_carburant_manque_carburant_peut_se_rendre_a_destination():
    dist = 200
    reserve = 160

    resultat_attendu = "Vous pouvez vous rendre à destination, mais pas revenir."
    resultat_obtenu = calculer_carburant(dist, reserve)

    assert isinstance(resultat_obtenu, str)
    assert resultat_obtenu == resultat_attendu

def test_calculer_carburant_distance_negative_retourne_none():
    assert calculer_carburant(-200, 160) == None

def test_calculer_carburant_reserve_negative_retourne_none():
    dist = 200
    reserve = -160

    resultat_obtenu = calculer_carburant(dist, reserve)

    assert resultat_obtenu is None


def test_calculer_carburant_distance_str_retourne_none():
    dist = "200"
    reserve = -160

    resultat_obtenu = calculer_carburant(dist, reserve)

    assert resultat_obtenu is None

def test_calculer_carburant_reserve_str_retourne_none():
    dist = 200
    reserve = "-160"

    resultat_obtenu = calculer_carburant(dist, reserve)

    assert resultat_obtenu is None


# Même tests avec parametrize
# Arrange
@pytest.mark.parametrize("distance, carburant, resultat_attendu",[
    (200, 320, "Vous avez suffisament de carburant pour faire l'aller-retour."),
    (200, 160, "Vous pouvez vous rendre à destination, mais pas revenir."),
    (200, 30, "Vous manquerez de carburant en cours de chemin!"),
    ("200", 30, None),
    (200, "30", None),
    (-200, 320, None),
    (200, -320, None)
])
def test_calculer_carburant(distance, carburant, resultat_attendu):
    # Act
    resultat = calculer_carburant(distance, carburant)

    # Assert
    if resultat is not None:
        assert isinstance(resultat, str)

    assert resultat == resultat_attendu
