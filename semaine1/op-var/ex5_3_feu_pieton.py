# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices

# ============================================================
# Programme : Traverser au feu piéton
# Description : Vérifie si un piéton peut traverser la rue
#               selon la couleur du feu et l'état de la barrière.
# ============================================================

# Déclaration des variables
feu_vert = False
feu_rouge = True
feu_orange = False
barriere_ouverte = True

# Vérifier si le piéton peut traverser
if feu_vert or (feu_rouge and barriere_ouverte):
    print("Vous pouvez traverser")
else:
    print("Vous ne pouvez pas traverser")

