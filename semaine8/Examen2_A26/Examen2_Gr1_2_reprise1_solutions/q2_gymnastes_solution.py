
noms = []
clubs = []
moyennes = []

while True:
    nom = input("Entrez le nom du gymnaste (ou Entrée pour terminer) : ").strip()
    if nom == "":
        break

    # Validation du club (ne doit pas être vide)
    club = input("Entrez le club d'origine : ").strip()
    while club == "":
        print("Erreur : Le nom du club ne peut pas être vide.")
        club = input("Entrez le club d'origine : ").strip()

    # Validation de la note moyenne (décimale entre 0.0 et 20.0)
    note_valide = False
    while not note_valide:
        try:
            note = float(input("Entrez la note moyenne (0.0 à 20.0) : "))
            if 0.0 <= note <= 20.0:
                note_valide = True
            else:
                print("Erreur : La note doit être comprise entre 0.0 et 20.0.")
        except ValueError:
            print("Erreur : Veuillez entrer un nombre décimal valide.")

    noms.append(nom)
    clubs.append(club)
    moyennes.append(note)


# Affichage du tableau aligné
print("\nGymnaste :\t\tMoyenne des scores :")
print("-" * 46)

for i in range(len(noms)):
    identite = f"{noms[i]} ({clubs[i]})"
    print(f"{identite:<24}{moyennes[i]:.2f}")

print("-" * 46)


# Nombre total de gymnastes
total = len(noms)
print("\nNombre total de gymnastes :", total)


# Meilleure note et nom du gymnaste correspondant
if total > 0:
    meilleure_note = max(moyennes)
    position = moyennes.index(meilleure_note)

    print(f"Meilleure note : {meilleure_note:.2f} ({noms[position]})")


    # Calcul de la moyenne générale
    moyenne_generale = sum(moyennes) / total
    print(f"Moyenne générale : {moyenne_generale:.2f}")

else:
    print("Aucun gymnaste n'a été inscrit.")
