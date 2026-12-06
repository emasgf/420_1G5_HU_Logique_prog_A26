
import random

# ==========================================
# QUI SUIS-JE ? - HOCKEY CANADA
# ==========================================

joueurs = [
    {
        "Nom": "Sidney Crosby",
        "Équipe": "Penguins de Pittsburgh",
        "Position": "Centre",
        "Province": "Nouvelle-Écosse",
        "Numéro": 87
    },
    {
        "Nom": "Connor McDavid",
        "Équipe": "Oilers d’Edmonton",
        "Position": "Centre",
        "Province": "Ontario",
        "Numéro": 97
    },
    {
        "Nom": "Carey Price",
        "Équipe": "Canadiens de Montréal",
        "Position": "Gardien",
        "Province": "Colombie-Britannique",
        "Numéro": 31
    },
    {
        "Nom": "Nathan MacKinnon",
        "Équipe": "Avalanche du Colorado",
        "Position": "Centre",
        "Province": "Nouvelle-Écosse",
        "Numéro": 29
    },
    {
        "Nom": "Cale Makar",
        "Équipe": "Avalanche du Colorado",
        "Position": "Défenseur",
        "Province": "Alberta",
        "Numéro": 8
    },
    {
        "Nom": "Marie-Philip Poulin",
        "Équipe": "Équipe Canada Féminine",
        "Position": "Avant",
        "Province": "Québec",
        "Numéro": 29
    },
    {
        "Nom": "Sarah Nurse",
        "Équipe": "Équipe Canada Féminine",
        "Position": "Avant",
        "Province": "Ontario",
        "Numéro": 20
    }
]


# ==========================================
# 1. CHOISIR UN JOUEUR AU HASARD
# ==========================================

joueur_secret = random.choice(joueurs)


# ==========================================
# 2. PRÉPARER LES INDICES
# ==========================================

indices = [
    "Province",
    "Équipe",
    "Position",
    "Numéro"
]

random.shuffle(indices)


# ==========================================
# 3. AFFICHER LE MESSAGE DE BIENVENUE
# ==========================================

print("\n🏒 BIENVENUE AU JEU : QUI SUIS-JE ? (Hockey Canada) 🏒")

print("Un joueur ou une joueuse canadien(ne) de hockey a été choisi(e) au hasard.")

print("À chaque tour, vous recevez un indice aléatoire et une tentative pour deviner son nom.")


# ==========================================
# 4. FAIRE DEVINER LE JOUEUR
# ==========================================

tentatives = 0
trouve = False

for indice in indices:

    tentatives += 1

    print(f"\n🔎 Indice #{tentatives} : ", end="")

    if indice == "Province":
        print(f"Sa province est {joueur_secret['Province']}.")

    elif indice == "Équipe":
        print(f"Son équipe est {joueur_secret['Équipe']}.")

    elif indice == "Position":
        print(f"Sa position est {joueur_secret['Position']}.")

    elif indice == "Numéro":
        print(f"Son numéro est {joueur_secret['Numéro']}.")

    reponse = input("Qui est-ce ? (tapez le nom complet) : ")

    if reponse.strip().lower() == joueur_secret["Nom"].lower():

        print(f"\n🎉 Bravo! Vous avez trouvé : {joueur_secret['Nom']} en {tentatives} tentative(s)!")
        trouve = True
        break

    else:
        print("❌ Mauvaise réponse... essayez encore.")


# ==========================================
# 5. FIN DU JEU
# ==========================================

if not trouve:

    print("\n😢 Vous avez utilisé tous les indices!")

    print(f"La bonne réponse était : {joueur_secret['Nom']}.")

print("\nMerci d'avoir joué!")
