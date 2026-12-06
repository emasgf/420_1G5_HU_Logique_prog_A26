"""

DEMANDER nombre_heures

montant_a_payer = nombre_heures * 1,50
montant_insere = 0

TANT QUE montant_insere < montant_a_payer
    DEMANDER piece
    montant_insere = montant_insere + piece
    solde_restant = montant_a_payer - montant_insere

    SI solde_restant > 0
        AFFICHER "Solde restant : ", solde_restant, "$"
    SINON
        AFFICHER "Paiement complet"
    FIN SI

FIN TANT QUE

monnaie = montant_insere - montant_a_payer

IMPRIMER "Billet de stationnement"
AFFICHER "Monnaie remise : ", monnaie, "$"
"""