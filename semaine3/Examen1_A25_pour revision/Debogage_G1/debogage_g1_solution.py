# Détecteur de Niveau de Survie avec du Café

SEUIL_ZOMBIE = 2
SEUIL_HUMAIN = 4
SEUIL_SUPERHEROS = 7

def analyser_niveau_cafe(tasses_bues, heures_sommeil, est_lundi):
    """
    Analyse le niveau de survie d'une personne selon sa consommation de café,
    ses heures de sommeil et le jour de la semaine.

    :param tasses_bues : nombre de tasses de café consommées aujourd'hui (0-15)
    :param heures_sommeil : nombre d'heures de sommeil la nuit dernière (0-24)
    :param est_lundi : True si c'est lundi, False sinon
    :return : score de survie calculé
    """
    if heures_sommeil < 8:
        malus_fatigue = 8 - heures_sommeil
    else:
        malus_fatigue = 0

    # Le lundi, on a besoin de plus de café!
    if est_lundi :
        bonus_lundi = 3
    else:
        bonus_lundi = 0

    score_total = (tasses_bues * 2) - malus_fatigue + bonus_lundi

    # Diagnostics
    if score_total >= SEUIL_SUPERHEROS: #==> Bug: les : supprimés
        print("SUPERHÉROS CAFÉINÉ")
    elif score_total >= SEUIL_HUMAIN:
        print("HUMAIN FONCTIONNEL")
    elif score_total >= SEUIL_ZOMBIE:
        print("ZOMBIE PAS MORT")
    else:
        print("DANGER - BESOIN URGENT DE CAFÉ!")

    return score_total


if __name__ == "__main__":
    print("  DÉTECTEUR DE SURVIE CAFÉ")

    tasses = int(input("Combien de tasses de café aujourd'hui? "))  # Bug : ==> enlever int
    sommeil = float(input("Heures de sommeil la nuit dernière? "))
    repondu_lundi = input("Est-ce que c'est lundi? (oui/non): ").lower()

    lundi = repondu_lundi == "oui"

    print(f"\n{'=' * 40}")
    score = analyser_niveau_cafe(tasses, sommeil, lundi) # ==> Bug : score == analyser_niveau_cafe(tasses, sommeil, lundi)

    print(f"Score de survie: {score}/15")

    if score >= 10:
        print("Attention aux palpitations!") # Bug indentation
    elif score <= 2:
        print("Courez au café le plus proche!")

    if lundi and tasses < 2: # Bug ==> enlever lundi and
        print("Un lundi sans double dose de café? Vous êtes courageux!")
