import horaire_autobus as horaire

if __name__ == "__main__":
    try:
        horaire = horaire.generer_horaire("06h14", 90, "22h00")

        print("Horaire :")
        print("-----------")
        for passage in horaire:
            print(passage)
        print("-----------")

        heure_user = input("Entrez l'heure (ex. 15h30) : ").strip()

        prochain, attente = horaire.prochain_autobus(horaire, heure_user)

        if prochain:
            print(f"\nLe prochain autobus passe à {prochain}.")
            print(f"Temps d'attente : {attente} minutes.")
        else:
            print("\nAucun autobus après cette heure. Service terminé.")

    except ValueError:
        print("Erreur : format d'heure invalide. Veuillez entrer une heure au format HHhMM (ex: 18h50).")
