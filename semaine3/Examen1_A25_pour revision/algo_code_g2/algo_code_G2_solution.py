# ***********************************************************************
# ajuster_temperature : Fonction qui ajuste la température ressentie selon la force du vent
# ************************** Entrées/sorties ****************************
# Entrées : temperature, vent
# Sorties : la temperature ressentie
# ***********************************************************************
# Début :
#       Si vent = "faible", alors
#           Augmenter la température de 2
#       Sinon si vent = "fort", alors
#           Réduire la temperature de 2
#
#       Si temperature negative et vent fort, alors
#           Réduire la temperature de 8
#       Retourner la temperature ressentie (température mise à jour)
# Fin


# ***********************************************************************
# choisir_activite : Fonction qui choisit une activité selon la météo et la température ressentie
# ************************** Entrées/sorties ****************************
# Entrées : meteo, temperature_ressentie
# Sorties : activité conseillée (string)
# ***********************************************************************
# Début :
#       Si meteo = "ensoleillé" et temperature_ressentie >= 25 :
#           Retourner "Aller à la plage"
#       Sinon si meteo = "ensoleillé" et temperature_ressentie entre 10 et 25 :
#           Retourner "Faire une promenade"
#       Sinon :
#           Retourner "Rester à l'intérieur"
# Fin


# ***********************************************************************
# Programme principal
# ************************** Entrées/sorties ****************************
# Entrées : météo actuelle, température, force du vent
# Sorties : température ressentie et activité conseillée
# ***********************************************************************
# Début :
#       Lire la météo actuelle (ensoleillé/pluvieux/nuageux)
#       Lire la température actuelle (°C)
#       Lire la force du vent (faible/fort)
#
#       Appeler la fonction ajuster_temperature avec temperature et vent
#       Stocker le résultat dans temperature_ressentie
#
#       Appeler la fonction choisir_activite avec meteo et temperature_ressentie
#       Stocker le résultat dans activite
#
#       Afficher "˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜"
#       Afficher la température ressentie
#       Afficher "˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜"
#       Afficher l'activité conseillée
#       Afficher "˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜"
# Fin


def ajuster_temperature(temperature, vent):
    if vent == "faible":
        temperature = temperature + 2
    elif vent == "fort":
        temperature = temperature - 2

    if temperature < 0 and vent == "fort":
        temperature = temperature - 8

    return temperature

def choisir_activite(meteo, temperature_ressentie):
    if meteo == "ensoleillé" and temperature_ressentie >= 25:
        return "Aller à la plage"
    elif meteo == "ensoleillé" and 10 <= temperature_ressentie < 25:
        return "Faire une promenade"
    else:
        return "Rester à l'intérieur"


if __name__ == "__main__":
    meteo = input("Météo actuelle (ensoleillé/pluvieux/nuageux) : ").lower()
    temperature = float(input("Température actuelle (°C) : "))
    vent = input("Force du vent (faible/fort) : ").lower()

    temperature_ressentie = ajuster_temperature(temperature, vent)
    activite = choisir_activite(meteo, temperature_ressentie)

    print(f"˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜")
    print(f"Température ressentie : {temperature_ressentie:.1f} °C")
    print(f"˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜")
    print(f"Activité conseillée : {activite}")
    print(f"˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜˜")
