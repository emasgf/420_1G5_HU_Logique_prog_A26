import pytest
from q1_colis import verifier_colis, meme_hauteur


# --- Tests pour verifier_colis ---

def test_verifier_colis_valide_limite_somme():
    # Cas limite : chaque dimension est <= 100.0 et la somme totale vaut exactement 200.0 cm
    assert verifier_colis([100.0, 60.0, 40.0]) is True


def test_verifier_colis_depassement_somme():
    # Cas limite : les 3 dimensions sont valides individuellement, mais leur somme (200.1) dépasse 200.0
    assert verifier_colis([100.0, 60.0, 40.1]) is False


@pytest.mark.parametrize("dimensions_invalides", [
    [30.0, 0.0, 15.0],       # Cas limite : dimension nulle (doit être strictement > 0)
    [100.1, 20.0, 15.0],     # Cas limite : une dimension dépasse la limite de 100.0 cm
    [30.0, 20.0],            # Mauvaise longueur de liste (seulement 2 dimensions au lieu de 3)
])
def test_verifier_colis_cas_invalides(dimensions_invalides):
    # Vérifie que tous les cas hors normes retournent False
    assert verifier_colis(dimensions_invalides) is False


# --- Tests pour meme_hauteur ---

def test_meme_hauteur_vrai():
    # Cas nominal : vérifie le retour True lorsque 3 colis ont exactement la même hauteur (15.0)
    chargement = [
        [30.0, 20.0, 15.0],
        [45.0, 25.0, 15.0],
        [10.0, 10.0, 15.0],
    ]
    assert meme_hauteur(chargement) is True


def test_meme_hauteur_faux():
    # Vérifie le retour False dès qu'un colis du chargement a une hauteur différente
    chargement = [
        [30.0, 20.0, 15.0],
        [45.0, 25.0, 15.5],
    ]
    assert meme_hauteur(chargement) is False


@pytest.mark.parametrize("chargement_insuffisant", [
    [],                      # Cas limite : liste complètement vide
    [[30.0, 20.0, 15.0]],    # Cas limite : un seul colis (il en faut au moins 2 pour comparer)
])
def test_meme_hauteur_taille_insuffisante(chargement_insuffisant):
    # Vérifie que la fonction retourne False s'il y a moins de 2 colis dans le chargement
    assert meme_hauteur(chargement_insuffisant) is False
