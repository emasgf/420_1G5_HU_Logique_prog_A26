# TODO : Compléter le pseudocode
"""

Pseudocode à compléter :
somme_vitesses = 0
RÉPÉTER 5 FOIS
    DEMANDER vitesse
	somme_vitesses = somme_vitesses + vitesse
moyenne_vitesses = somme_vitesses / 5

Si moyenne_vitesses >= 40
    Afficher "Utilisation du mode tempête"

else Si 20 <= moyenne_temperatures >= 40
    Afficher "utilisation du Mode Vigilance"

Sinon
    Afficher "utilisation du mode standard"


"""
# TODO : Écrire le programme en python



somme_vitesses = 0
for i in range(5):
    vitesses = float(input(f"Entrer les vitesses (Km/h) #{i+1}: "))
    somme_vitesses += vitesses

moyenne_vitesses = somme_vitesses / 5

if moyenne_vitesses >= 50:
    print ("Utilisation du mode tempête")
elif 20 <= moyenne_vitesses >= 40:
    print("Utilisation du mode Vigilance")
else:
    print("utilisation du mode standard")

