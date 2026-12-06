from prog2_9_calcul2 import addition

def test_addition():

    # Arrange
    x = 5
    y = 10

    # Act
    resultat = addition(x, y)

    # Assert
    assert resultat == 15