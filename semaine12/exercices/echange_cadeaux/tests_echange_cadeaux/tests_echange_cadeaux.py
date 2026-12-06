from echange_cadeaux.app_echange_cadeaux.echange_cadeaux_solution2 import(
    afficher_details_participations,
obtenir_prenoms_participants,
ajouter_participations,
simuler_pige,

            )

import pytest
import datetime

# plan de test pour afficher_details_participations

list_participations = [
        ["Franck", "certificat", "casquette", datetime.datetime(2023, 12, 23, 11, 30)],
        ["Camilla", "chocolats",  datetime.datetime(2023, 11, 23, 10, 45)],

    ]

@pytest.mark.parametrize("list_participations, affichage_attendu",
                         [
                             (list_participations,

                              [

                "Voici la liste des participations :",
                "Participant : Franck",
                "Cadeaux : certificat, casquette",
                "Date de déballage : sam. 23 déc. 2023 à partir de 11:30",
                "Participant : Camilla",
                "Cadeaux : chocolats",
                "Date de déballage : jeu. 23 nov. 2023 à partir de 10:45",

                              ],
                              ),
                             ([],"Voici la liste des participations :")

                         ]

                            )


def test_afficher_details_participations(capsys, list_participations, affichage_attendu):
    afficher_details_participations(list_participations)
    sortie = capsys.readouterr().out

    for texte in affichage_attendu:
        assert texte in sortie
