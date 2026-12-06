# ====================================================================
# UN SEUL TEST UNIQUE POUR TOUT LE PLAN DE TESTS (3 cas du tableau)
# ====================================================================

import pytest
from prog6_1_roche_papier_ciseau_v2 import roche_papier_ciseau

@pytest.mark.parametrize("choix1, choix2, resultat_attendu",
    [
        ("roche", "ciseau", "\nLe gagnant est joueur 1 avec roche, félicitation.\n"),
        ("roche", "papier", "\nLe gagnant est joueur 2 avec papier, félicitation.\n"),
        ("Roche", "Papier", "\nLe gagnant est joueur 2 avec papier, félicitation.\n")
    ]
)
def test_roche_papier_ciseau(capsys, choix1, choix2, resultat_attendu):
    roche_papier_ciseau(choix1, choix2)
    captured = capsys.readouterr()
    assert resultat_attendu in captured.out


import pytest
from prog6_1_roche_papier_ciseau_v2 import roche_papier_ciseau

@pytest.mark.parametrize(
    "choix1, choix2, resultat_attendu",
    [
        # Fixed strings to include the space "joueur 1" and the leading/trailing newlines
        ("roche", "ciseau", "\nLe gagnant est joueur 1 avec roche, félicitation.\n"),
        ("roche", "papier", "\nLe gagnant est joueur 2 avec papier, félicitation.\n"),
        ("Roche", "Papier", "\nLe gagnant est joueur 2 avec papier, félicitation.\n")
    ]
)
def test_roche_papier_ciseau(capsys, choix1, choix2, resultat_attendu):
    roche_papier_ciseau(choix1, choix2)
    captured = capsys.readouterr()
    # Using strict equality check is safer for console output testing
    assert captured.out == resultat_attendu