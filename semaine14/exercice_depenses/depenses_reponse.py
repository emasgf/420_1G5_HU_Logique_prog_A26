import csv

# 1. CRÉATION DU FICHIER CSV
donnees = [
    ['Lundi', 5.50, 14.00],
    ['Mardi', 5.50, 12.50],
    ['Mercredi', 0.00, 16.00],
    ['Jeudi', 5.50, 11.00],
    ['Vendredi', 5.50, 22.00]
]
entetes = ['Jour', 'Transport', 'Repas']

with open('depenses.csv', mode='w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(entetes)
    writer.writerows(donnees)

# 2. LECTURE ET CALCULS
total_semaine = 0

with open('depenses.csv', mode='r', newline='', encoding='utf-8') as f:
    lecteur = csv.reader(f, delimiter=',')
    next(lecteur)  # Ignore la ligne d'en-tête

    for ligne in lecteur:
        jour = ligne[0]
        transport = float(ligne[1])
        repas = float(ligne[2])

        total_jour = transport + repas
        total_semaine += total_jour

        print(f"{jour} : {total_jour:.2f} $")

print(f"\nTotal de la semaine : {total_semaine:.2f} $")
