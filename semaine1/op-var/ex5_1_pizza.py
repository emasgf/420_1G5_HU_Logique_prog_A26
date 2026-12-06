# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices

# ============================================================
# Programme : Livraison de pizza
# Description : Vérifie si une commande peut être livrée
#               dans les temps selon le paiement et la météo.
# ============================================================

# Déclaration des variables
paye_en_ligne = True
paiement_livraison = False
meteo_orageuse = False
vehicule_protege = False

# Vérifier si la livraison est possible
if (paye_en_ligne or paiement_livraison) and not (meteo_orageuse and not vehicule_protege):
    print("Livraison autorisée")
else:
    print("Livraison non autorisée")

