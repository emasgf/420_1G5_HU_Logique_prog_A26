import pytest
from prog2_9_calcul2 import addition

@pytest.mark.parametrize("x, y, resultat_attendu",[
    (10, 15, 25),
    (20, 20, 40),
    (30, 30, 60),
    (40, 40, 80),
    (50, 150, 200),

])
def test_addition(x, y, resultat_attendu):

    # Assert
    assert addition(x, y) == resultat_attendu