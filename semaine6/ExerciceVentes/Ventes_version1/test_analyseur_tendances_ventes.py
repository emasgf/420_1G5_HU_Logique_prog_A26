from analyseur_tendances_ventes import trouver_plus_longue_serie_croissante, moyennes_ventes_par_periode, meilleure_periode

"""
Tests unitaires de la fonction trouver_plus_longue_serie_croissante
"""
def test_liste_vide():
    # Arrange
    ventes = []
    resultat_attendu = []
    # Act
    resultat = trouver_plus_longue_serie_croissante(ventes)
    # Assert
    assert resultat == resultat_attendu

def test_un_seul_element():
    ventes = [5]
    resultat_attendu = []

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_deux_valeurs_croissantes():
    ventes = [3, 7]
    resultat_attendu = [3, 7]

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_deux_valeurs_decroissantes():
    ventes = [10, 2]
    resultat_attendu = []

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_croissance_continue():
    ventes = [1, 2, 3, 4, 5]
    resultat_attendu = [1, 2, 3, 4, 5]

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_plusieurs_series():
    ventes = [5, 6, 2, 3, 4, 1]
    resultat_attendu = [2, 3, 4]

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_serie_en_fin_de_liste():
    ventes = [7, 1, 2, 3, 4]
    resultat_attendu = [1, 2, 3, 4]

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_serie_en_debut():
    ventes = [1, 2, 3, 0, 5]
    resultat_attendu = [1, 2, 3]

    resultat = trouver_plus_longue_serie_croissante(ventes)
    assert resultat == resultat_attendu

def test_valeurs_identiques():
    ventes = [3, 3, 3, 3]
    resultat_attendu = []

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_cas_mixte_longue_serie_finale():
    ventes = [2, 5, 1, 2, 3, 4, 0]
    resultat_attendu = [1, 2, 3, 4]

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

def test_cas_liste_nombres_negatifs():
    ventes = [5, -3, -1, -2, 0]
    resultat_attendu = []

    resultat = trouver_plus_longue_serie_croissante(ventes)

    assert resultat == resultat_attendu

"""
Tests unitaires de la fonction moyennes_ventes_par_periode
"""
def test_ventes_divisibles_par_periodes():
    # Arrange
    ventes = [10, 20, 30, 40]
    periode = 2
    attendu = [15.0, 35.0]

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_ventes_non_divisibles():
    # Arrange
    ventes = [10, 20, 30, 40, 50]
    periode = 2
    attendu = [15.0, 35.0]

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_periode_egale_un():
    # Arrange
    ventes = [5, 15, 25]
    periode = 1
    attendu = [5.0, 15.0, 25.0]

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_periode_egale_taille_liste():
    # Arrange
    ventes = [10, 20, 30]
    periode = 3
    attendu = [20.0]

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_longue_liste_periode_3():
    # Arrange
    ventes = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    periode = 3
    attendu = [20.0, 50.0, 80.0]

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu

def test_valeurs_negatives():
    # Arrange
    ventes = [10, -5, 15, -5]
    periode = 2
    attendu = []

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_periode_zero():
    # Arrange
    ventes = [10, 20, 30]
    periode = 0
    attendu = []

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_periode_negative():
    # Arrange
    ventes = [10, 20, 30]
    periode = -2
    attendu = []

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu

def test_liste_vide():
    # Arrange
    ventes = []
    periode = 3
    attendu = []

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_une_seule_valeur_periode_un():
    # Arrange
    ventes = [10]
    periode = 1
    attendu = [10]

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


def test_periode_plus_grande_que_taille():
    # Arrange
    ventes = [5, 10]
    periode = 5
    attendu = []

    # Act
    resultat = moyennes_ventes_par_periode(ventes, periode)

    # Assert
    assert resultat == attendu


"""
Tests unitaires de la fonction meilleure_periode
"""

def test_liste_vide():
    # Arrange
    moyennes_ventes = []
    attendu = None

    # Act
    resultat = meilleure_periode(moyennes_ventes)

    # Assert
    assert resultat == attendu

def test_une_seule_valeur():
    # Arrange
    moyennes_ventes = [50]
    attendu = 1

    # Act
    resultat = meilleure_periode(moyennes_ventes)

    # Assert
    assert resultat == attendu


def test_valeurs_identiques():
    # Arrange
    moyennes_ventes = [20, 20, 20, 20]
    attendu = 1

    # Act
    resultat = meilleure_periode(moyennes_ventes)

    # Assert
    assert resultat == attendu


def test_valeurs_mixtes():
    # Arrange
    moyennes_ventes = [15, 25, 10, 30, 5]
    attendu = 4

    # Act
    resultat = meilleure_periode(moyennes_ventes)

    # Assert
    assert resultat == attendu


def test_longue_liste_avec_plusieurs_maxima():
    # Arrange
    moyennes_ventes = [5, 100, 50, 100, 20]
    attendu = 2

    # Act
    resultat = meilleure_periode(moyennes_ventes)

    # Assert
    assert resultat == attendu
