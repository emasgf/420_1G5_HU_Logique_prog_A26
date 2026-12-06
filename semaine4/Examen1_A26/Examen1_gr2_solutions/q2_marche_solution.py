from functools import total_ordering


def facturer(nb_caisses_pommes:int, nb_citrouilles:int, vip: bool)->float:
    """

    :param nb_caisses_pommes: nombre de pommes achetées
    :param nb_citrouilles:  nombre de citrouilles achetées
    :param vip: étiquette VIP. Peut être Tri=ue ou False
    :return:
    """
    PRIX_POMME = 15
    PRIX_CITROUILLE = 4
    total_facture = 0

    if vip:
        total_facture = (nb_caisses_pommes * PRIX_POMME + nb_citrouilles * PRIX_CITROUILLE) - (nb_caisses_pommes * PRIX_POMME + nb_citrouilles * PRIX_CITROUILLE) * 10/100
    else:
        total_facture = nb_caisses_pommes * PRIX_POMME + nb_citrouilles * PRIX_CITROUILLE
    return total_facture




if __name__ == "__main__":
    # TODO : Demander le nombre de caisses de pommes et le nombre de citrouilles.

    nb_caisses_pommes = int(input("Entrer le nombre de caisses pommes: "))
    nb_citrouilles = int(input("Entrer le nombre de citrouilles: "))

    # TODO : Demander si l'utilisateur est VIP.
    vip_reponse = input("Est-ce un client V.I.P? (True ou False) ")
    if vip_reponse == "True":
        vip = True
    elif vip_reponse == "False":
        vip = False

    # TODO : Utiliser la fonction pour calculer le total.
    total_ordering = facturer(nb_caisses_pommes, nb_citrouilles, vip)

    # TODO : Afficher une phrase pour donner le total avec 2 décimales.

    print(f"Le total de la commande est: {total_ordering:.2f}")



