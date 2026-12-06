# Détecteur de Procrastination Simplifié

BONUS_SMARTPHONE_LOIN = 2

def evaluer_procrastination_simple(taches_restantes, heures_avant_deadline, smartphone_proche):
    """
    Évalue le niveau de procrastination d'une personne de manière simplifiée.

    :param taches_restantes: nombre de tâches encore à accomplir (≥0)
    :param heures_avant_deadline: nombre d'heures restantes avant la deadline (>0)
    :param smartphone_proche: True si le smartphone est à portée de main, False sinon
    :return: score de procrastination (plus le score est élevé, plus le risque de procrastination est grand)
    """
    if heures_avant_deadline > 0:
        urgence = 24 // heures_avant_deadline
    else:
        urgence = 10

    if not smartphone_proche:
        malus_telephone = 0
        bonus_discipline = BONUS_SMARTPHONE_LOIN
    else:
        malus_telephone = 3
        bonus_discipline = 0

    score_procrastination = taches_restantes + urgence + malus_telephone - bonus_discipline

    return score_procrastination


if __name__ == "__main__":
# Bug: Désindenter ce qu'il y a sous le if __name__ == "__main__":
    print("  DÉTECTEUR PROCRASTINATION")

    taches = int(input("Nombre de tâches restantes: "))
    heures = float(input("Heures avant la deadline: ")) # ==> Enlever une parenthèse

    telephone_proche = input("Smartphone à côté de vous? (oui/non): ").lower()

    telephone = telephone_proche == "oui" # Bug: telephone_proche = "oui"

    score = evaluer_procrastination_simple(taches, heures, telephone)

    print(f"\n{'=' * 35}")
    print(f"Score de risque: {score}/15")

    if score >= 12:
        print("Courez faire vos tâches MAINTENANT!")
    elif score >= 8: # Bug: Enlever les :
        print("Éteignez ce téléphone et au boulot!")
    elif telephone and taches > 0: # Bug : enlever and taches > 0:
        print("Ce téléphone vous nargue... Posez-le vite!")

    if heures <= 2:
        print("Moins de 2h? C'est du sprint maintenant!")
    elif heures <= 6:
        print("Il est temps de passer à l'action!")
