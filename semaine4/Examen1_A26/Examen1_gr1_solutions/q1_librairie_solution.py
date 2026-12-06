from functools import total_ordering


def facturer(nb_romans:int, nb_bandes_dessinees:int, carte_fidelite: bool)->float:
    """

    :param nb_romans: nombre de romans
    :param nb_bandes_dessinees: nombre de bandes dessinees
    :param carte_fidelite: étiquette carte_fidelite étudiant. Peut être Triue ou False
    :return:
    """


    PRIX_ROMAN = 12
    PRIX_BANDE_DESSINEE = 8
    total_facture = 0

    if carte_fidelite:
        total_facture = (nb_romans * PRIX_ROMAN + nb_bandes_dessinees * PRIX_BANDE_DESSINEE) - (nb_romans * PRIX_ROMAN + nb_bandes_dessinees * PRIX_BANDE_DESSINEE) * 15/100
    else:
        total_facture = (nb_romans * PRIX_ROMAN + nb_bandes_dessinees * PRIX_BANDE_DESSINEE)
    return total_facture




if __name__ == "__main__":
    # TODO : Demander le nombre de caisses de pommes et le nombre de citrouilles.

    nb_romans = int(input("Entrer le nombre de romans: "))
    nb_bandes_dessinees = int(input("Entrer le nombre de bandes dessinées: "))

    # TODO : Demander si l'utilisateur est VIP.
    carte_fidelite_reponse = input("Est-ce tu as une carte de fidélité étudiant? (True ou False) ")
    if carte_fidelite_reponse == "True":
        carte_fidelite = True
    elif carte_fidelite_reponse == "False":
        carte_fidelite = False

    # TODO : Utiliser la fonction pour calculer le total.
    total_ordering = facturer(nb_romans, nb_bandes_dessinees, carte_fidelite)

    # TODO : Afficher une phrase pour donner le total avec 2 décimales.

    print(f"Le total de la commande est: {total_ordering:.2f}")



