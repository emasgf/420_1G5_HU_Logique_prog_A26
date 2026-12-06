
# TODO: Ce programme doit être complété selon les exigences de l'énoncé (ajout et complétion de fonctions,
#       complétion du programme principal).

def afficher_details_participations(participations_cadeaux:list[list]):
    """
    Cette fonction permet d'afficher les détails des participations
    incluant, le nom du participant, les cadeaux qu'il offre
    ainsi que la date de déballage permise des cadeaux.

    Exemple d'affichage pour 2 participants :

    Participant : Franck
        Cadeaux : certificat, casquette
        Date de déballage : sam. 23 déc. 2023 à partir de 11:30
    Participant : Camilla
        Cadeaux : chocolats, orange, charbon
        Date de déballage : jeu. 23 nov. 2023 à partir de 10:45

    :param participations_cadeaux: Liste des participations à l'échange de cadeaux.
    :return: aucun
    """
    print("Voici la liste des participations : ")
    for participation in participations_cadeaux:
        nom_participant = participation[0]
        if len(participation) > 2:
            cadeaux = participation[1:-1]
        date_deballage_obj = participation[-1]

        # TODO : À compléter. Voir l'exemple d'affichage souhaité dans le docstring.
        #        Notez bien le format souhaité pour la date. Ex: jeu. 23 nov. 2023 à partir de 10:45


def obtenir_prenoms_participants(participations_cadeaux: list[list]) -> list:
    """
    Cette fonction permet d'obtenir la liste des prénoms des participants
    à partir de la liste des participations à l'échange de cadeaux.
    :param participations_cadeaux: Liste des participations à l'échange de cadeaux.
    :return: Liste des prénoms des participants.
    """

    # TODO: Créez les tests unitaires pour cette fonction.
    #       Corrigez/gérez les erreurs qui ressortent de vos tests unitaires.
    #       Voir l'énoncé pour plus de détails.

    participants = []
    for participation in participations_cadeaux:
        if not isinstance(participation, list):
            print(f"Attention, la liste des participations de l'échange de cadeaux n'est pas au bon format!")
            return None

        participants.append(participation[0])

    return participants

if __name__ == "__main__":

    participations_cadeaux = [["Rabia", "bas", "tasse", "livre", datetime.datetime(2023, 11, 20, 21, 0)],
                              ["Franck", "certificat", "casquette", datetime.datetime(2023, 12, 23, 11, 30)],
                              ["Camilla", "chocolats", "orange", "charbon", datetime.datetime(2023, 11, 23, 10, 45)]]

    print("Bienvenue dans l'application de gestion d'échange de cadeaux!")