# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices
# Programme qui fait la facture

# Constantes
TPS = 0.05
TVQ = 0.09975

# Demander le montant de la facture
montant = float(input("Quel est le montant de la facture? "))

# Calculer la TPS
tps = montant * TPS

# Calculer la TVQ
tvq = montant * TVQ

# Calculer le montant total
total = montant + tps + tvq

# Afficher les résultats
print(f"Montant Facture:    {montant}")
print(f"Montant TPS:        {tps}")
print(f"Montant TVQ:        {tvq:.3f}")
print(f"Montant Total:      {total:.2f}")
