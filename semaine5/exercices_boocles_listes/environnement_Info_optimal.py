def environnement_optimal(temp, poussiere, humidite):
    """
    Vérifie si l'environnement d'un ordinateur est optimal.
    Affiche les problèmes lorsqu'il y'en a.

    Paramètres :
    - temp : température en °C
    - poussiere : niveau de poussière ("faible", "moyen", "élevé")
    - humidite : humidité en %

    Retour :
    - "Tout est sous contrôle!" si tout est bon
    - "Environnement non optimal" les problèmes sinon
    """
    alerte = False
    message = ""

    if temp < 18:
        message += "Température trop basse/"
        alerte = True
    elif temp > 27:
        message += "Température trop élevée/"
        alerte  =True

    if humidite < 30:
        message += "Humidité trop basse/"
        alerte = True
    elif humidite > 50:
        message += "/Humidité trop élevée/"
        alerte = True

    if poussiere != "faible":
        message += "Trop de poussière/"
        alerte = True

    if message != "":
        print(message)

    if not alerte:
        return "==> Tout est sous contrôle!"
    else:
        return "==> Environnement non optimal"

if __name__ == "__main__":

    nb_ordinateurs = int(input("Veuillez entrer un nombre de ordinateurs : "))

    for num_ordi in range(nb_ordinateurs):
        temp = int(input("Veuillez entrer la température :"))
        poussiere = input("Veuillez entrer le niveau de poussière :")
        humidite = int(input("Veuillez entrer le taux d'humidité :"))
        print(environnement_optimal(temp, poussiere, humidite))

    # TODO: Ajouter les validations et la gestion d'exceptions (prochain cours)