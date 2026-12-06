
def afficher_motivations(motivations:dict[str, list[str]], theme:str):
    """
    Fonction qui affiche les phrases de motivation selon le thème demandé.
    :param motivations: le dictionnaire contenant toutes les motivations.
    :param theme: Le thème des phrases de motivation à afficher.
    """
    try:
        phrases = motivations[theme]
    except KeyError:
        print(f"Pas de phrases de motivation pour le thème.")
    else:
        print(f"- {'\n- '.join(phrases)}")


if __name__ == "__main__":
    phrases_motivation = {
        "confiance": [
            "Respire profondément et fais de ton mieux, tu as tout en toi pour réussir.",
            "Tu es capable de surmonter tous les défis que tu rencontres.",
            "Chaque jour est une opportunité de montrer de quoi tu es capable."
        ],
        "persistance": [
            "Ne baisse jamais les bras, le succès est juste derrière le prochain obstacle.",
            "Ce n'est pas le rythme qui compte, mais le fait de ne jamais abandonner.",
            "Même les petits progrès te rapprochent de ton but.",
            "Le succès n'est jamais instantané, mais il vient à ceux qui persévèrent."
        ],
        "optimisme": [
            "Les efforts d'aujourd'hui construisent les réussites de demain.",
            "Regarde toujours le côté positif, il y a toujours une leçon à en tirer.",
            "Chaque défi est une opportunité déguisée, garde ton esprit ouvert.",
        ]
    }

    theme = "optimisme"
    print(f"Motivation pour le thème du jour : {theme}")
    afficher_motivations(phrases_motivation, theme)