from prog2_9_calcul2 import addition

def test_addition_1():

    # Arrange
    x = 5
    y = 10

    # Act
    resultat = addition(x, y)

    # Assert
    assert resultat == 15

def test_addition_2():

    # Arrange
    x = 50
    y = 100

    # Act
    resultat = addition(x, y)

    # Assert
    assert resultat == 150

def test_addition_3():

    # Arrange
    x = 55
    y = 15

    # Act
    resultat = addition(x, y)

    # Assert
    assert resultat == 70

def test_addition_4():

    # Arrange
    x = 200
    y = 300

    # Act
    resultat = addition(x, y)

    # Assert
    assert resultat == 500