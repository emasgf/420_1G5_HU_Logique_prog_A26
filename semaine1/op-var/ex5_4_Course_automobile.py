# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices

# ============================================================
# Programme : Course automobile
# Description : Vérifie si le pilote peut passer à l'étape
#               suivante selon sa vitesse, son temps restant,
#               ses pièces bonus et son niveau bonus.
# ============================================================

# Déclaration des variables
vitesse = 130
temps_restant = 6
pieces_bonus = 20
niveau_bonus = 1

# Vérifier si le pilote peut passer à l'étape suivante
if (vitesse > 120 and temps_restant > 5) or pieces_bonus >= 50 or niveau_bonus >= 2:
    print("Vous pouvez passer à l'étape suivante")
else:
    print("Vous ne pouvez pas passer à l'étape suivante")


