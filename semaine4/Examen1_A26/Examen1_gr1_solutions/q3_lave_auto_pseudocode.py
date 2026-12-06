"""
DEMANDER nombre_minutes

montant_a_payer = nombre_minutes * 2,50
montant_insere = 0

TANT QUE montant_insere < montant_a_payer
    DEMANDER argent
    montant_insere = montant_insere + argent
    solde_restant = montant_a_payer - montant_insere

    SI solde_restant > 0
        AFFICHER "Solde restant : ", solde_restant, "$"
    SINON
        AFFICHER "Paiement complet"
    FIN SI

FIN TANT QUE

monnaie = montant_insere - montant_a_payer

OUVRIR "Barrière de lavage"
AFFICHER "Monnaie remise : ", monnaie, "$"

"""