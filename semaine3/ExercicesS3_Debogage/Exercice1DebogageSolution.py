def environnement_optimal(temp, poussiere, humidite):
    """
    Vérifie si l'environnement d'un ordinateur est optimal.

    Paramètres :
    - temp : température en °C
    - poussiere : niveau de poussière ("faible", "moyen", "élevé")
    - humidite : humidité en %

    Retour :
    - "Tout est sous contrôle!" si tout est bon
    - "Environnement non optimal : ..." avec les problèmes sinon
    """
    alerte = False
    message = ""

    # Vérification température
    if temp < 18:
        message += "Température trop basse/"
        alerte = True
    elif temp > 27:
        message+= "Température trop élevée/"
        alerte  =True

    # Vérification humidité
    if humidite < 30:
        message += "/Humidité trop basse/"
        alerte = True
    elif humidite > 50:
        message += "/Humidité trop élevée/"
        alerte = True

    # Vérification poussière
    if poussiere != "faible":
        message += "/Trop de poussière/"
        alerte = True

    if message != "":
        print(message)

    # Résultat
    if not alerte:
        return "==> Tout est sous contrôle!"
    else:
        return "==> Environnement non optimal"


if __name__ == "__main__":
    print(environnement_optimal(25, "faible", 40))   # Tout est sous contrôle!
    print(environnement_optimal(15, "élevé", 60))   # Environnement non optimal : Température trop basse, Humidité trop élevée, Trop de poussière
