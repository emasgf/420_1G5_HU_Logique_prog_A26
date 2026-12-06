
import datetime
import random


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

    jours = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
    mois = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
            "juil.", "août", "sept.", "oct.", "nov.", "déc."]

    for participation in participations_cadeaux:
        nom_participant = participation[0]
        if len(participation) > 2:
            cadeaux = participation[1:-1]
        date_deballage_obj = participation[-1]

        # Affichage des détails du participant
        date_formatee = (
            f"{jours[date_deballage_obj.weekday()]} "
            f"{date_deballage_obj.day:02d} "
            f"{mois[date_deballage_obj.month - 1]} "
            f"{date_deballage_obj.year} à partir de "
            f"{date_deballage_obj.strftime('%H:%M')}"
        )

        print(f"Participant : {nom_participant}")
        print(f"\tCadeaux : {', '.join(cadeaux)}")
        print(f"\tDate de déballage : {date_formatee}")


def obtenir_prenoms_participants(participations_cadeaux: list[list]) -> list:
    """
    Cette fonction permet d'obtenir la liste des prénoms des participants
    à partir de la liste des participations à l'échange de cadeaux.
    :param participations_cadeaux: Liste des participations à l'échange de cadeaux.
    :return: Liste des prénoms des participants.
    """

    participants = []

    for participation in participations_cadeaux:
        if not isinstance(participation, list):
            print("Attention, la liste des participations de l'échange de cadeaux n'est pas au bon format!")
            return None

        participants.append(participation[0])

    return participants


# Fonction pour ajouter les participations
def ajouter_participations(participations_cadeaux, nombre):
    for i in range(nombre):
        print(f"Ajout du participant {i + 1}/{nombre}")

        prenom = input("Veuillez entrer le prénom du participant : ")

        cadeaux = []

        print("Entrez les cadeaux que le participant souhaite offrir.")
        print("Si vous voulez arrêter l'ajout de cadeaux, appuyez sur 'Entrée' sans rien écrire.")

        while True:
            if len(cadeaux) == 0:
                cadeau = input("Veuillez entrer un cadeau à offrir : ")
            else:
                cadeau = input("Veuillez entrer un autre cadeau à offrir : ")

            if cadeau == "":
                break

            cadeaux.append(cadeau)

        # Demander la date de déballage
        while True:
            date_str = input(
                "Veuillez entrer la date à laquelle les cadeaux peuvent être déballés "
                "(format JJ-MM-AA HH:MM): "
            )

            try:
                date_deballage = datetime.datetime.strptime(date_str, "%d-%m-%y %H:%M")
                break
            except ValueError:
                print("Format invalide. Veuillez réessayer.")

        # Ajouter le participant à la liste
        participation = [prenom] + cadeaux + [date_deballage]
        participations_cadeaux.append(participation)


# Fonction pour effectuer la pige
def simuler_pige(participations_cadeaux):
    participants = obtenir_prenoms_participants(participations_cadeaux)

    if participants is None or len(participants) < 2:
        print("Il faut au moins deux participants pour effectuer la pige.")
        return

    donateurs = participants.copy()

    # Mélanger jusqu'à ce que personne ne pige son propre nom
    while True:
        random.shuffle(donateurs)

        pige_valide = True

        for destinataire, donateur in zip(participants, donateurs):
            if destinataire == donateur:
                pige_valide = False
                break

        if pige_valide:
            break
    print("PARTICIPANTS: ",destinataire)
    print("DONATEURS : ",donateurs)
    print("Échange de cadeaux aléatoire (la pige) :")

    maintenant = datetime.datetime.now()

    for destinataire, donateur in zip(participants, donateurs):

        # Trouver les cadeaux et la date du donateur
        for participation in participations_cadeaux:
            if participation[0] == donateur:
                cadeaux = participation[1:-1]
                date_deballage = participation[-1]
                break

        # Vérifier si les cadeaux peuvent être déballés
        if maintenant >= date_deballage:
            print(f"{destinataire} s'est fait offrir les cadeaux de {donateur} : {cadeaux}")
        else:
            print(f"{destinataire} s'est fait offrir les cadeaux de {donateur}, mais ne peut pas encore les déballer !")


if __name__ == "__main__":


    participations_cadeaux = [["Rabia", "bas", "tasse", "livre", datetime.datetime(2023, 11, 20, 21, 0)],
                              ["Franck", "certificat", "casquette", datetime.datetime(2023, 12, 23, 11, 30)],
                              ["Camilla", "chocolats", "orange", "charbon", datetime.datetime(2023, 11, 23, 10, 45)]]

    #participations_cadeaux = []
    print("Bienvenue dans l'application de gestion d'échange de cadeaux!")

    # Demander le nombre de participations à ajouter
    while True:
        try:
            nombre = int(input("\nCombien de participations voulez-vous ajouter à l'échange de cadeaux ? "))
            if nombre >= 0:
                break
            print("Veuillez entrer un nombre positif.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

    ajouter_participations(participations_cadeaux, nombre)

    print()

    afficher_details_participations(participations_cadeaux)

    print()

    simuler_pige(participations_cadeaux)

