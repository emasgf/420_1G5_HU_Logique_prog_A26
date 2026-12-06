import random
import datetime

# TODO: signature fonction donnée + corp de la fonction à compléter par les étudiants
def creer_dates_tournoi(date_debut:datetime, nb_jours:int, format_date: str= "%d/%m/%Y") -> list:
    """
    Fonction qui permet de créer une liste de nb_jours dates commençant par date_debut.
    :param date_debut: Première date à créer.
    :param nb_jours: Nombre de jours.
    :param format_date: Le format de la date pour la conversion en chaîne de caractères.
    :return: La liste de dates créées sous formes de chaînes de caractères.
    """
    dates_tournois = []

    for n in range(nb_jours):
        date_obj = date_debut + datetime.timedelta(days=n)
        date_str = date_obj.strftime(format_date)
        dates_tournois.append(date_str)

    return dates_tournois

# TODO: fonction à créer entièrement par les étudiants
def organiser_tournoi(equipes:list[str], dates:list[str])->list:
    """
    Fonction qui permet d'organiser le tournoi. À chaque date de tournoi,
    les équipes sont sélectionnées aléatoirement.
    :param equipes: Les noms des équipes
    :param dates: les dates des tournois
    :return: liste contenent la date du match et les équipes qui s'affrontent.
    """
    tournoi = []

    for d in dates:

        equipe = random.choice(equipes)
        equipes.remove(equipe)

        equipe_ad = random.choice(equipes)
        equipes.remove(equipe_ad)

        match = [equipe, equipe_ad, d]
        tournoi.append(match)

    return tournoi

# TODO: Fonction entièrement fournie - aucune modification à faire par les étudiants
def afficher_tournoi(matchs_tournoi:list[list[str]]):
    """
    Affiche les dates des matchs du tournoi.
    Exemple :
        Le 09/11/2024 : Rookies vs Kryptoniens
        Le 10/11/2024 : Lards vs PompomBoys

    :param matchs_tournoi: La liste des équipes qui s'affronteront à une date.
    :return: aucun
    """
    for match in matchs_tournoi:
        try:
            eq1_maj = match[0]
            eq2_maj = match[1]
            date_match = match[2]
            print(f"Le {date_match} : {eq1_maj} vs {eq2_maj}")
        except IndexError:
            pass


# TODO: Pour Partie 2
# TODO: Signature donnée - fonction à compléter - quelques lignes de code données - Plan de tests à compléter - Créer tests unitaires - corriger bogues
def trouver_equipe_gagnate(match:str):
        scores = match.split('-')

        try:
            score_eq1 = int(scores[0][-1])
            score_eq2 = int(scores[1][0])
        except (IndexError, ValueError):
            print(f"Erreur dans le format du résultat du match suivant: {match}.")
            return None

        nom_equipe1 = scores[0][:-1].strip()
        nom_equipe2 = scores[1][1:].strip()

        if score_eq1 > score_eq2:
            return nom_equipe1
        elif score_eq2 > score_eq1:
            return nom_equipe2
        else:
            return nom_equipe1 + "=" + nom_equipe2

if __name__ == "__main__":
    # TODO: PARTIE 1
    equipes = ["GigaNoobs", "Kryptoniens", "NoPainNoGame", "Lards", "Pompierettes", "SquadBizarre", "Rookies", "PompomBoys"]

    jours_tournoi = creer_dates_tournoi(date_debut=datetime.datetime.today(), nb_jours=4)

    tournoi_organise = organiser_tournoi(equipes, jours_tournoi)

    afficher_tournoi(tournoi_organise)

    # TODO: PARTIE 2
    # TODO: Score : de 0 à 9 (un seul chiffre).
    scores_matchs = ['Kryptoniens 2-8 NoPainNoGame',
                     'Lards 5-5 Pompierettes',
                     'SquadBizarre 7-4 Rookies',
                     'GigaNoobs 6-6 PompomBoys']

    print(f"\nLes matchs ont eu lieu, les résultats sont les suivants : ")
    equipes_gagnantes = []
    matchs_nulls = []
    for res_match in scores_matchs:
        equipe_gagnante = trouver_equipe_gagnate(res_match)

        if equipe_gagnante != None and "=" not in equipe_gagnante:
            equipes_gagnantes.append(equipe_gagnante)
        elif "=" in equipe_gagnante:
            equipes_match_null = equipe_gagnante.split('=')
            matchs_nulls.append(f"{equipes_match_null[0]} et {equipes_match_null[1]}")

    print(f"\tLes équipes gagnantes sont : {', '.join(equipes_gagnantes)}")
    print(f"\tLes équipes avec match null sont : {', '.join(matchs_nulls)}")

