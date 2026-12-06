
#################################################################################################
# Description : Ce programme permet d'enregistrer et afficher les informations des employés.
# Auteur : EM
#################################################################################################

# Initialiser les listes
noms = []
departements = []
salaires = []

# Répéter la saisie tant que l'utilisateur souhaite ajouter des employés
while True:
    nom = input("Entrez le nom de l'employé (Laissez vide et appuiyez sur Entrée pour terminer) : ")

    # Si le nom est vide, arrêter la saisie des employés
    if nom == "":
        break

    # Demander le département
    departement = input("Entrez le département : ")

    # Vérifier que le salaire est valide
    while True:
        try:
            salaire = float(input("Entrez le salaire mensuel : "))

            if salaire > 0:
                break
            else:
                print("Erreur : le salaire doit être supérieur à 0.")

        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

    # Ajouter les informations dans les listes
    noms.append(nom)
    departements.append(departement)
    salaires.append(salaire)


# Afficher les informations des employés
print("\nEmployé (Département) :\t\tSalaire mensuel")
print("-" * 65)

for i in range(len(noms)):
    print(f"{noms[i]} ({departements[i]}) :\t\t{salaires[i]:.2f} $")

print("-" * 65)
