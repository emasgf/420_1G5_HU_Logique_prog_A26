import pytest
from prog6_1_roche_papier_ciseau import roche_papier_ciseau

@pytest.mark.parametrize("choix_joueur1, choix_joueur2, resultat_attendu",[
    ("roche", "ciseau","joueur 1"),
    ("roche", "papier","joueur 2"),
    ("papier", "roche","joueur 1"),
    ("papier", "ciseau","joueur 2")

])

def test_roche_papier_ciseau(choix_joueur1, choix_joueur2, resultat_attendu):
    assert roche_papier_ciseau(choix_joueur1, choix_joueur2) == resultat_attendu