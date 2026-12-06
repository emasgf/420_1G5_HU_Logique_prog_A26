import pytest
# On importe les fonctions à tester depuis le fichier principal
# Assurez-vous que votre fichier principal s'appelle `analyse_societe.py`
from prog_droits_personne import calculer_age, categorie_age, afficher_droits


# =============================================================================
# 1. Tests de la fonction calculer_age
# =============================================================================
@pytest.mark.parametrize("annee_naissance, age_attendu", [
    (2018, 8),  # Enfant
    (2012, 14),  # Adolescent (< 16 ans)
    (2009, 17),  # Adolescent (>= 16 ans)
    (1992, 34),  # Adulte standard
    (1958, 68),  # Aîné
])
def test_calculer_age(annee_naissance, age_attendu):
    assert calculer_age(annee_naissance) == age_attendu


# =============================================================================
# 2. Tests de la fonction categorie_age
# =============================================================================
@pytest.mark.parametrize("age, categorie_attendue", [
    (8, "enfant"),  # Cas Enfant (<= 11)
    (11, "enfant"),  # Limite supérieure Enfant
    (12, "adolescent"),  # Limite inférieure Adolescent
    (15, "adolescent"),  # Cas Adolescent
    (18, "adolescent"),  # Limite supérieure Adolescent
    (18.5, "adulte"),  # Frais majeur (âge décimal)
    (19, "adulte"),  # Limite inférieure Adulte
    (34, "adulte"),  # Cas Adulte
    (68, "adulte"),  # Cas Aîné
])
def test_categorie_age(age, categorie_attendue):
    assert categorie_age(age) == categorie_attendue


# =============================================================================
# 3. Tests de la fonction afficher_droits (Plan de test varié)
# =============================================================================
@pytest.mark.parametrize("age, sorties_attendues", [
    # Enfant (8 ans) : École et STO uniquement
    (8, [
        "- Droit de vote",
        "x Être à l'école",
        "- Pouvoir conduire",
        "x Prix spécial à la STO",
        "- Carte de l'âge d'or"
    ]),
    # Adolescent < 16 (14 ans) : École et STO
    (14, [
        "- Droit de vote",
        "x Être à l'école",
        "- Pouvoir conduire",
        "x Prix spécial à la STO",
        "- Carte de l'âge d'or"
    ]),
    # Adolescent >= 16 (17 ans) : École, Conduire et STO
    (17, [
        "- Droit de vote",
        "x Être à l'école",
        "x Pouvoir conduire",
        "x Prix spécial à la STO",
        "- Carte de l'âge d'or"
    ]),
    # Adulte (34 ans) : Vote, École et Conduire
    (34, [
        "x Droit de vote",
        "x Être à l'école",
        "x Pouvoir conduire",
        "- Prix spécial à la STO",
        "- Carte de l'âge d'or"
    ]),
    # Aîné (68 ans) : Vote, Conduire, STO et Carte âge d'or
    (68, [
        "x Droit de vote",
        "- Être à l'école",
        "x Pouvoir conduire",
        "x Prix spécial à la STO",
        "x Carte de l'âge d'or"
    ]),
])
def test_afficher_droits(capsys, age, sorties_attendues):
    # Appels à la fonction qui effectue des print()
    afficher_droits(age)

    # Capture la sortie console de la fonction
    captured = capsys.readouterr()
    lignes = captured.out.strip().split("\n")

    # Vérifie que chaque ligne correspond exactement aux attentes du plan de test
    for i, ligne in enumerate(lignes):
        assert ligne == sorties_attendues[i]