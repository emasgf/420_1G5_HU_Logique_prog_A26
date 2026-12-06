# ***********************************************************************
# ajuster_conso : Fonction qui ajuste la consommation d'une voiture selon le poids transporté
# ************************** Entrées/sorties ****************************
# Entrées : consommation, poids
# Sorties : consommation ajustée
# ***********************************************************************
# Début :
#       Si le poids est au moins à 400 kg, alors
#           augmentation est de 10 %
#       Sinon si le poids est au moins à 200, alors
#           augmentation est de 5 %
#       Sinon si le poids est au plus à 50:
#           augmentation est de -2 %
#
#       Calculer la consommation ajustée en ajoutant l'augmentation.
#       Retourner la consommation ajustée
# Fin


# ***********************************************************************
# determiner_conduite : Fonction qui détermine le type de conduite conseillé
# ************************** Entrées/sorties ****************************
# Entrées : consommation, vitesse
# Sorties : type de conduite conseillé (string)
# ***********************************************************************
# Début :
#       Entrées : consommation, vitesse
#       Si vitesse > 120 et consommation > 12 --> Retourner "Conduite sportive"
#       Sinon si vitesse <= 120 et consommation > 10 --> Retourner "Conduite économique"
#       Sinon --> Retourner "Conduite tranquille"
# Fin

# ***********************************************************************
# Programme principal
# ************************** Entrées/sorties ****************************
# Entrées : consommation prévue, vitesse prévue, poids transporté
# Sorties : consommation ajustée et type de conduite conseillé
# ***********************************************************************
# Début :
#       Lire la vitesse prévue (km/h)
#       Lire la consommation prévue (L/100 km)
#       Lire le poids transporté (kg)
#
#       Appeler la fonction ajuster_conso avec consommation et poids
#       Stocker le résultat dans consommation_ajustee
#
#       Appeler la fonction determiner_conduite avec consommation_ajustee et vitesse
#       Stocker le résultat dans type_conduite
#
#       Afficher ">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>"
#       Afficher la consommation ajustée
#       Afficher ">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>"
#       Afficher le type de conduite conseillé
#       Afficher ">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>"
# Fin

def ajuster_conso(consommation, poids):
    augmentation = 0
    if poids > 400:
        augmentation = 10
    elif poids > 200:
        augmentation = 5
    elif poids < 50:
        augmentation = -2

    consommation = consommation + (consommation * augmentation) / 100
    return consommation

def determiner_conduite(consommation, vitesse):
    if vitesse > 120 and consommation > 12:
        return "Conduite sportive"
    elif vitesse <= 120 and consommation > 10:
        return "Conduite économique"
    else:
        return "Conduite tranquille"


if __name__ == "__main__":
    vitesse = float(input("Vitesse prévue (km/h) : "))
    consommation_base = float(input("Consommation prévue (L/100 km) : "))
    poids = float(input("Poids transporté (kg) : "))

    consommation_ajustee = ajuster_conso(consommation_base, poids)
    type_conduite = determiner_conduite(consommation_ajustee, vitesse)

    print(f">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print(f"Consommation ajustée : {consommation_ajustee:.2f} L/100 km")
    print(f">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print(f"Type de conduite conseillé : {type_conduite}")
    print(f">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
