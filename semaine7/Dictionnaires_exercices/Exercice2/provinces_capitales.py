import random


# Variable globale.
provinces_capitales = {
"Yukon"                : "Whitehorse",
"TNO"                  : "Yellowknife",
"Nunavut"              : "Iqaluit",
"Terre-Neuve"          : "St-John's",
"IPE"                  : "Charlottetown",
"Nouvelle-Écosse"      : "Halifax",
"Nouveau-Brunswick"    : "Fredericton",
"Québec"               : "Québec",
"Ontario"              : "Toronto",
"Manitoba"             : "Winnipeg",
"Saskatchewan"         : "Regina",
"Alberta"              : "Edmonton",
"Colombie-Britannique" : "Victoria"
}

def choix_province_capitale() :
    provinces = list(provinces_capitales.keys())
    capitales = list(provinces_capitales.values())

    liste_provinces_capitales = provinces + capitales
    return random.choice(liste_provinces_capitales)


choix_au_hasard = choix_province_capitale()
print(choix_au_hasard)
