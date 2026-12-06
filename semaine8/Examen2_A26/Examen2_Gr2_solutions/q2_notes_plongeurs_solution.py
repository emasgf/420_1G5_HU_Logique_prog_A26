
#################################################################################################
# Description : Ce programme permet d'enregistrer et afficher les noms, pays et notes moyennes des plongeurs.
# Auteur : EM
#################################################################################################


# Initialiser les listes
noms = []
pays = []
moyennes = []

# Saisir les informations des plongeurs
while True:
    nom = input("Entrez le nom du plongeur (Laissez vide et appuiyez sur Entrée pour terminer) : ")

    # Arrêter la saisie si le nom est vide
    if nom == "":
        break

    pays_origine = input("Entrez le pays d'origine : ")

    # Vérifier que la moyenne est valide
    while True:
        try:
            moyenne = float(input("Entrez la note moyenne (0 à 10) : "))

            if 0 <= moyenne <= 10:
                break
            else:
                print("Erreur : la note doit être comprise entre 0 et 10.")

        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

    # Enregistrer les informations dans les listes
    noms.append(nom)
    pays.append(pays_origine)
    moyennes.append(moyenne)


# Afficher les résultats dans un tableau
print("\nPlongeur :\t\tMoyenne des scores :")
print("-" * 45)

for i in range(len(noms)):
    print(f"{noms[i]} ({pays[i]})\t\t{moyennes[i]:.1f}")

print("-" * 45)
