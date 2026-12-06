
import pytest

from q1_gps import valider_coordonnee, meme_latitude


# ARRANGE : préparation des données de test
@pytest.mark.parametrize("point, resultat_attendu", [
    ([], False), # Vérifier qu'une liste vide est vide.
    ([45], False), # Vérifier qu'il manque une coordonnée.
    ([45.5, 73.5], True), # Vérifier un point valide avec des coordonnées valides
    ([-90, -180], True),  # Vérifier les limites minimales autorisées des coordonnées.
    ([-95, -190], False), # Vérifier que les valeurs sous les limites sont refusées.
    ([85, 185], False), # Vérifier qu'une longitude supérieure à 180 est refusée.
    ([98, 170], False), # Vérifier qu'une latitude supérieure à 90 est refusée.

])

def test_valider_coordonnee(point, resultat_attendu):

    # ACT : valider les coordonnées.
    resulat_obtenu = valider_coordonnee(point)


    # ASSERT : le point doit être considéré comme valide.
    assert resulat_obtenu == resultat_attendu



@pytest.mark.parametrize("liste_points, resultat_attendu", [
    ([], False), # Vérifier qu'une liste de points est vide.
    ([[45.5, 73.5],[-90, -180]], False), # Vérifier que des latitudes différentes donnent False.
    ([[45.5, 73.5],[45.5, -180]], True), # Vérifier que des latitudes identiques donnent True.

])

def test_meme_latitude(liste_points, resultat_attendu):
    # ACT : valider les coordonnées.
    resulat_obtenu = meme_latitude(liste_points)

    # ASSERT : le point doit être considéré comme valide.
    assert resulat_obtenu == resultat_attendu

