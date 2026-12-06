import pytest
import Semaine12.code_examen3.tournois_solution.organisation_tournoi_solution as tournoi

# Arrange
@pytest.mark.parametrize("scores_match, resultat_attendu", [
    ("Kryptoniens 2-8 NoPainNoGame", "NoPainNoGame"),
    ("SquadBizarre 7-4 Rookies", "SquadBizarre"),
    ("SquadBizarre 24-8 Rookies", "Rookies"),
    ("GigaNoobs 6-6 PompomBoys", "GigaNoobs=PompomBoys")
])
def test_trouver_equipe_gagnate(scores_match, resultat_attendu):
    # Act
    equipe_gagnante_obtenue = tournoi.trouver_equipe_gagnate(scores_match)

    # Assert
    assert isinstance(equipe_gagnante_obtenue, str)
    assert equipe_gagnante_obtenue == resultat_attendu

# Arrange
@pytest.mark.parametrize("scores_match",[
    ("PompomBoys 6-"),
    ("-2 GigaNoobs"),
    ("-"),
    ("Kryptoniens"),
    ("")
])
def test_trouver_equipe_gagnate_erreurs(scores_match):
    # Act
    equipe_gagnante_obtenue = tournoi.trouver_equipe_gagnate(scores_match)

    # Assert
    assert equipe_gagnante_obtenue is None