

# TODO: Partie 1
def creer_dates_tournoi(date_debut:datetime, nb_jours:int, format_date: str= "%d/%m/%Y") -> list:
    """
    Fonction qui permet de créer une liste de nb_jours dates commençant par date_debut.
    :param date_debut: Première date à créer.
    :param nb_jours: Nombre de jours.
    :param format_date: Le format de la date pour la conversion en chaîne de caractères.
    :return: La liste de dates créées sous formes de chaînes de caractères.
    """
    # TODO: À compléter
    pass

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

# TODO: Partie 2
# TODO: Compléter plan de tests - Créer tests unitaires - Compléter cette fonction
def trouver_equipe_gagnate(match:str):
        scores = match.split('-')

        # TODO: Décommenter
        # if score_equipe1 > score_equipe2:
        #     return score_equipe1
        # elif score_equipe2 > score_equipe1:
        #     return score_equipe2


if __name__ == "__main__":
    # TODO: PARTIE 1
    equipes = ["GigaNoobs", "Kryptoniens", "NoPainNoGame", "Lards", "Pompierettes", "SquadBizarre", "Rookies", "PompomBoys"]


    # TODO: PARTIE 2
    scores_matchs = ['Kryptoniens 2-8 NoPainNoGame',
                     'Lards 5-5 Pompierettes',
                     'SquadBizarre 7-4 Rookies',
                     'GigaNoobs 6-6 PompomBoys']

    print(f"Les matchs ont eu lieu, les résultats sont les suivants : ")

    print(f"Les équipes gagnantes sont : ")
    print(f"Les équipes qui ont fait matchs nuls sont : ")

