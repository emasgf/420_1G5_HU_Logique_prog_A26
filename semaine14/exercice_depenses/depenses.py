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
    # TODO 1 : Écrire la ligne d'en-têtes dans le fichier

    # TODO 2 : Écrire toutes les lignes de 'donnees' dans le fichier

# 2. LECTURE ET CALCULS
total_semaine = 0

with open('depenses.csv', mode='r', newline='', encoding='utf-8') as f:
    lecteur = csv.reader(f, delimiter=';')

    # TODO 3 : Ignorer la première ligne (les en-têtes) avec next()

    for ligne in lecteur:
        jour = ligne[0]
        # TODO 4 : Récupérer les montants du transport (index 1) et du repas (index 2) et les convertir en float
        transport = 0.0
        repas = 0.0

        # TODO 5 : Calculer le total du jour et l'ajouter à 'total_semaine'
        total_jour = 0.0

        print(f"{jour} : {total_jour:.2f} $")

# TODO 6 : Afficher le grand total des dépenses de la semaine
