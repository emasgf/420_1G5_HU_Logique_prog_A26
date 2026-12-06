import pytest
from q1_couleurs import verifier_rgb, meme_rouge


# Arrange : préparation de données de test
@pytest.mark.parametrize('couleur, resultat_attendu', [
    ([200,145,255], True), # Vérifier qu'une couleur RGB a trois éléments valides.
    ([200,145], False), # Cas où la taille de la liste est inférieure à 3.
    ([58,145,200], True), # Vérifier qu'une couleur RGB a trois éléments valides.
    ([508,145,200], False), # Vérifier qu'une composante supérieure à 255 est refusée.
    ([], False), # Vérifier qu'une liste EST vide.
])


def test_verifier_rgb(couleur, resultat_attendu):
    # Act : faire les actions réquises
    resultat_obtenu = verifier_rgb(couleur)

    # Assert : vérifier la réponse
    assert resultat_obtenu == resultat_attendu


# Arrange : préparation de données de test
@pytest.mark.parametrize('liste_couleurs, resultat_attendu', [
    ([], False), # Cas où la taille de la liste est 0
    ([[220,145,200],[220,145,200]], True), # Tester si les couleurs ont la même valeur de rouge.
    ([[250,145,200],[250,145,200]], True), # Tester si les couleurs ont la même valeur de rouge.
    ([[220,145,200],[100,145,200]], False) # Tester si les couleurs ont les valeurs de rouge différentes.


])


def test_meme_rouge(liste_couleurs, resultat_attendu):
    # Act : faire les actions réquises
    resultat_obtenu = meme_rouge(liste_couleurs)

    # Assert : vérifier si le résultat obtenu correspond à clui souhaité au départ
    assert resultat_obtenu == resultat_attendu

