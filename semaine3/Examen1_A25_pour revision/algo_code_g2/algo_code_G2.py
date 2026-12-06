# ***********************************************************************
# ajuster_temperature : Fonction qui ajuste la température ressentie selon la force du vent
# ************************** Entrées/sorties ****************************
# Entrées : temperature, vent
# Sorties : la temperature ressentie
# ***********************************************************************
# Début :
#       Si vent est "faible", alors
#           Augmenter la température de 2
#       Sinon si vent est "fort", alors
#           Réduire la temperature de 2
#
#       Si temperature negative et vent fort, alors
#           Réduire la temperature de 8
#       Retourner la temperature ressentie (température mise à jour)
# Fin
