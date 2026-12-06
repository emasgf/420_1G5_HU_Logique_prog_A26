def retirer_argent(solde:float, retrait: float) -> float:
    """
    Fonction qui permet de faire le retrait d'un
    montant du solde.
    :param solde: le solde du compte.
    :param retrait: le montant à retirer.
    :return: le solde restant
    """
    if retrait < 0:
        print("*** Retrait impossible!")

    elif retrait > solde:
        retrait = solde
        solde = 0
        print(f"* Solde insuffisant, retrait effectué: {retrait} $")

    else:
        solde = solde - retrait
        print(f"* Retrait effectué: {retrait}")

    return solde

if __name__ == "__main__":
    MONTANT_INITIAL = 1000

    solde = MONTANT_INITIAL

    print("*************************")
    print("***      GUICHET      ***")
    print("*************************")
    print(f"Solde initial:  {MONTANT_INITIAL} $")
    print("*********************")

    retrait = 0
    while solde > 0 and retrait > 0:
        try:
            retrait = float(input("Retrait : Combien voulez-vous retirer? "))
            solde = retirer_argent(solde, retrait)
        except ValueError:
            print("Erreur. Le montant entré n'est pas une valeur numérique.")

        try:
            print(f"Retrait :     {retrait} $")
        except NameError:
            pass

    print(f"Solde final:    {solde} $")
    print(f"*********************")
