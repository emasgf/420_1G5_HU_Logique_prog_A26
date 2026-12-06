import pytest
from horaire_autobus import generer_horaire, prochain_autobus

@pytest.mark.parametrize("heure_premier, intervalle, heure_fin, expected", [
                       (    "06h00",        90,        "09h00",  ["06h00", "07h30", "09h00"] ),
                       (    "06h00",        15,        "06h00",  ["06h00"] ),
                       (    "06h00",        200,       "07h00",  ["06h00"]   )]
)
def test_generer_horaire_cas_normaux(heure_premier, intervalle, heure_fin, expected):
    assert generer_horaire(heure_premier, intervalle, heure_fin) == expected

@pytest.mark.parametrize(
    "horaire,                     heure_actuelle, expected",    [
    (["06h00", "07h30", "09h00"],   "06h10",      ("07h30", 80)),
    (["06h00", "07h30", "09h00"],   "07h30",      ("07h30", 0)),
    (["06h00", "07h30", "09h00"],   "05h00",      ("06h00", 60))
    ]
)
def test_prochain_autobus_cas_normaux(horaire, heure_actuelle, expected):
    assert prochain_autobus(horaire, heure_actuelle) == expected


@pytest.mark.parametrize(
        "horaire                   , heure_actuelle", [
     (  ["06h00", "07h30", "09h00"],  "10h00"),
     (  [],                           "08h00"),
    ]
)
def test_prochain_autobus_aucun_bus(horaire, heure_actuelle):
    assert prochain_autobus(horaire, heure_actuelle) == (None, None)
