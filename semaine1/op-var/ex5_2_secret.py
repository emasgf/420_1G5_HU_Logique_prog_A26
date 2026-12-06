# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices

# ============================================================
# Programme : Déblocage d'un niveau secret
# Description : Vérifie si le joueur peut accéder au niveau
#               secret selon ses pièces, sa clé et son passe VIP.
# ============================================================

# Déclaration des variables
cle_secrete = True
pieces = 60
passe_vip = False

# Vérifier si le joueur peut accéder au niveau secret
if (cle_secrete and pieces > 50) or passe_vip:
    print("Niveau secret débloqué")
else:
    print("Accès refusé")
