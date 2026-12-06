# source: https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices

# ============================================================
# Programme : Mission spatiale
# Description : Prépare un rapport de mission afin de vérifier
#               si une fusée peut décoller et calculer la
#               quantité de carburant nécessaire.
# ============================================================

# -------------------------
# Déclaration des constantes
# -------------------------

MASSE_ASTRONAUTE = 80.0       # Masse moyenne d'un astronaute en kg
MASSE_MODULE = 500.0          # Masse d'un module en kg
FACTEUR_CARBURANT = 2.0       # 2 litres de carburant par kg
BONUS_VIP = 50.0              # Bonus de carburant pour un VIP

# -------------------------
# Déclaration des variables
# -------------------------

nom_mission = "AlgoNova"
nombre_astronautes = 6
nombre_modules = 3
carburant_disponible = 4010.0
organisateur_vip = True
tempete_solaire = False

# -------------------------
# Calcul des masses
# -------------------------

# Calculer la masse totale des astronautes
masse_astronautes = nombre_astronautes * MASSE_ASTRONAUTE

# Calculer la masse totale des modules
masse_modules = nombre_modules * MASSE_MODULE

# Calculer la masse totale du vaisseau
masse_totale = masse_astronautes + masse_modules

# -------------------------
# Calcul du carburant
# -------------------------

# Calculer le carburant nécessaire selon la masse totale
carburant_necessaire = masse_totale * FACTEUR_CARBURANT

# Ajouter le bonus VIP
# True = 50 litres ajoutés
# False = 0 litre ajouté
carburant_apres_bonus = carburant_necessaire + (BONUS_VIP * organisateur_vip)

# -------------------------
# Vérifications
# -------------------------

# Vérifier si la quantité de carburant disponible est suffisante
mission_realisable = carburant_disponible >= carburant_apres_bonus

# Vérifier si la mission peut partir malgré la tempête solaire
mission_peut_partir = not tempete_solaire

# -------------------------
# Affichage du rapport
# -------------------------

print("=" * 48)
print(f"RAPPORT DE MISSION : {nom_mission.upper()}")
print(f"Nom centré : {nom_mission.center(30, '-')}")
print(f"Astronautes : {nombre_astronautes} (masse totale {masse_astronautes:.0f} kg)")
print(f"Modules disponibles : {nombre_modules} (masse totale {masse_modules:.0f} kg)")
print(f"Masse totale du vaisseau : {masse_totale:.0f} kg")
print(f"Carburant nécessaire : {carburant_necessaire:.2f} litres")
print(f"Carburant après bonus VIP : {carburant_apres_bonus:.2f} litres")
print(f"Mission réalisable : {mission_realisable}")
print(f"Mission peut partir malgré tempête solaire : {mission_peut_partir}")
print("=" * 48)


