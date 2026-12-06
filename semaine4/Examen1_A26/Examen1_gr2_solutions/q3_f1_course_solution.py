# TODO : Compléter le pseudocode
"""
Pseudocode à compléter :
somme_temperatures = 0
RÉPÉTER 5 FOIS
    DEMANDER température
	somme_temperatures = somme_temperatures + temperature
moyenne_temperatures = somme_temperatures / 5


Si moyenne_temperatures >= 30
    Afficher "Utilisation de pneu durs"

else Si 15 <= moyenne_temperatures >= 30
    Afficher "utilisation de pneus intermédiaires"

Sinon
    Afficher "utilisation des pneus mous"


"""




somme_temperatures = 0
for i in range(5):
    temperatures = float(input(f"Entrer les température {i+1}: "))
    somme_temperatures += temperatures

moyenne_temperatures = somme_temperatures / 5

if moyenne_temperatures >= 30:
    print ("Utilisation de pneu durs")

elif 15 <= moyenne_temperatures >= 30:
    print("Utilisation de pneu intermédiaires")
else:
    print("utilisation des pneus mous")

