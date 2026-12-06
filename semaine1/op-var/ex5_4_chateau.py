# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices

# ============================================================
# Programme : Gestion d'un château
# Description : Vérifie si le joueur peut construire une
#               nouvelle tour selon le niveau du château,
#               les ressources disponibles et le climat.
# ============================================================

# Déclaration des variables
niveau_chateau = 3
or_apres_bonus = 1200
bois = 600
climat = "normal"

# Vérifier si la construction de la tour est autorisée
if (niveau_chateau >= 3 and or_apres_bonus >= 1000 and bois >= 500) or climat == "normal":
    print("Construction de la tour autorisée")
else:
    print("Construction de la tour refusée")


