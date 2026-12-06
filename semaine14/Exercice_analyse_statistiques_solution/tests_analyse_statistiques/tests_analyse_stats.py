import pytest
import statistics
from Semaine14.Exercice_analyse_statistiques_solution.analyse_statistiques.analyse_stats import calculer_statistiques_heures, generer_liste_ponderee


def test_liste_simple():
    result = calculer_statistiques_heures([1, 2, 3, 4, 5])
    assert result['moyenne'] == 3
    assert result['mediane'] == 3
    assert round(result['ecart_type'], 5) == round(statistics.pstdev([1, 2, 3, 4, 5]), 5)


def test_valeurs_identiques():
    result = calculer_statistiques_heures([10, 10, 10, 10])
    #assert result == {'moyenne': 10, 'mediane': 10, 'ecart_type': 0}
    assert result['moyenne'] == 10
    assert result['mediane'] == 10
    assert result['ecart_type'] == 0


def test_valeurs_flottantes():
    result = calculer_statistiques_heures([2.5, 3.5, 4.5])
    assert result['moyenne'] == 3.5
    assert result['mediane'] == 3.5


def test_une_seule_valeur():
    result = calculer_statistiques_heures([100])
    assert result['moyenne'] == 100
    assert result['mediane'] == 100
    assert result['ecart_type'] == 0


def test_valeurs_negatives():
    result = calculer_statistiques_heures([-2, -4, -6])
    assert result['moyenne'] == -4
    assert result['mediane'] == -4


def test_melange_zeros():
    result = calculer_statistiques_heures([0, 0, 10, 20])
    assert result['moyenne'] == 7.5
    assert result['mediane'] == 5


def test_tres_gros_nombres():
    result = calculer_statistiques_heures([1e9, 1e9, 1e9])
    assert result['moyenne'] == 1e9
    assert result['mediane'] == 1e9
    assert result['ecart_type'] == 0


def test_liste_vide():
    with pytest.raises(statistics.StatisticsError):
        calculer_statistiques_heures([])


def test_valeur_invalide():
    with pytest.raises(TypeError):
        calculer_statistiques_heures([5, None, 3])

# Ou avec pytest.mark.parametrize
@pytest.mark.parametrize(
    "heures, moyenne_attendue, mediane_attendue, ecart_type_attendu",
    [
        ([1, 2, 3, 4, 5], 3, 3, statistics.pstdev([1, 2, 3, 4, 5])),
        ([10, 10, 10, 10], 10, 10, 0),
        ([2.5, 3.5, 4.5], 3.5, 3.5, statistics.pstdev([2.5, 3.5, 4.5])),
        ([100], 100, 100, 0),
        ([-2, -4, -6], -4, -4, statistics.pstdev([-2, -4, -6])),
        ([1e9, 1e9, 1e9], 1e9, 1e9, 0)
    ]
)
def test_statistiques_parametres(heures, moyenne_attendue, mediane_attendue, ecart_type_attendu):
    result = calculer_statistiques_heures(heures)

    assert result['moyenne'] == moyenne_attendue
    assert result['mediane'] == mediane_attendue
    assert round(result['ecart_type'], 5) == round(ecart_type_attendu, 5)


@pytest.mark.parametrize(
    "heures, exception",
    [
        ([], statistics.StatisticsError),
        ([5, None, 3], TypeError),
        (["a", "b"], TypeError),
    ]
)
def test_statistiques_erreurs(heures, exception):
    with pytest.raises(exception):
        calculer_statistiques_heures(heures)

######################################################################################################
### Tests unitaires de la fonction generer_liste_ponderee
######################################################################################################

def test_cas_simple():
    assert generer_liste_ponderee([(10, 20, 3)]) == [15.0, 15.0, 15.0]


def test_bornes_identiques():
    assert generer_liste_ponderee([(0, 0, 5)]) == [0, 0, 0, 0, 0]


def test_effectif_zero():
    assert generer_liste_ponderee([(5, 15, 0)]) == []


def test_plusieurs_classes():
    assert generer_liste_ponderee([(10, 20, 2), (0, 10, 1)]) == [15.0, 15.0, 5.0]


def test_effectif_negatif_non_gere():
    # range(-3) ne donne aucune itération -> résultat vide
    assert generer_liste_ponderee([(10, 20, -3)]) == []


def test_bornes_negatives():
    assert generer_liste_ponderee([(-20, 10, 2)]) == []


def test_valeurs_tres_grandes():
    assert generer_liste_ponderee([(1000, 2000, 1)]) == [1500.0]


def test_bornes_flottantes():
    assert generer_liste_ponderee([(10.5, 20.5, 2)]) == [15.5, 15.5]


def test_liste_vide():
    assert generer_liste_ponderee([]) == []


def test_melange_effectifs_zero_et_normaux():
    assert generer_liste_ponderee([(10, 20, 3), (30, 50, 0), (5, 9, 2)]) == [
        15.0, 15.0, 15.0, 7.0, 7.0
    ]

def test_borne_inf_plus_grande_que_borne_sup():
    assert generer_liste_ponderee([(15, 5, 2)]) == []


def test_melange_cas_limites_et_normaux():
    assert generer_liste_ponderee([(10, 20, 3), (50, 20, 3), (30, 50, 0), (5, 9, 2), (-5, -9, 2)]) == [
        15.0, 15.0, 15.0, 7.0, 7.0
    ]

@pytest.mark.parametrize(
    "classes, resultat_attendu",
    [
        ([(10, 20, 3)], [15.0, 15.0, 15.0]),                                 # Cas simple
        ([(0, 0, 5)], [0, 0, 0, 0, 0]),                                      # Bornes identiques
        ([(5, 15, 0)], []),                                                  # Effectif 0
        ([(10, 20, 2), (0, 10, 1)], [15.0, 15.0, 5.0]),                      # Plusieurs classes
        ([(10, 20, -3)], []),                                                # Effectif négatif (non géré)
        ([(-10, 10, 2)], [0.0, 0.0]),                                        # Bornes négatives
        ([(1000, 2000, 1)], [1500.0]),                                       # Grandes valeurs
        ([(10.5, 20.5, 2)], [15.5, 15.5]),                                   # Bornes flottantes
        ([], []),                                                            # Liste vide
        ([(10, 20, 3), (30, 50, 0), (5, 9, 2)], [15.0, 15.0, 15.0, 7.0, 7.0]) # Mélange effectifs
    ]
)
def test_generer_liste_ponderee(classes, resultat_attendu):
    assert generer_liste_ponderee(classes) == resultat_attendu


# Tests cas limites ne provoquant pas une erreur
def test_generer_liste_effectif_negatif():
    assert generer_liste_ponderee([(10, 20, -3), (12, 12, 1)]) == [12.0]

def test_generer_liste_ponderee_effectif_float_raise_type_error():
    with pytest.raises(TypeError):
        assert generer_liste_ponderee([(10, 20, 3.5)])

def test_generer_liste_ponderee_effectif_float():
    assert generer_liste_ponderee([(10, 20, 3.5)]) == []

# Tests unitaires, cas limites provoquant une erreur

def test_effectif_n_existe_pas():
    with pytest.raises(ValueError):
        assert generer_liste_ponderee([(10, 20)])

@pytest.mark.parametrize(
    "classes",
    [
        [(10,)],                    # tuple trop court
        [()],                       # tuple vide
        [(10, 20, 30, 40)],         # tuple trop long
        ["abc"],                    # pas un tuple
        [None],                     # élément non itérable
        [(10, "abc", 3)],           # addition impossible
        [(10, 20, [1,2])],          # effectif liste → range(list)
    ]
)
def test_generer_liste_ponderee_erreurs(classes):
    with pytest.raises(Exception):
        generer_liste_ponderee(classes)
