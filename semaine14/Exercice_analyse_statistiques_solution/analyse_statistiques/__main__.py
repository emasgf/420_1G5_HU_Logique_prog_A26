from gestion_fichiers import lire_classes_depuis_csv, lire_donnees_csv, sauvegarder_resultats_csv
import analyse_stats

if __name__ == "__main__":

    print("Partie 1 ******************************")
    nom_fichier_partie1 = 'Data/heures_travail_etudiants.csv'

    # Lecture des données du fichier
    classes = lire_classes_depuis_csv(nom_fichier_partie1)
    if len(classes) > 0:
        # Génération de la liste complète
        heures = analyse_stats.generer_liste_ponderee(classes)

        stats = analyse_stats.calculer_statistiques_heures(heures)
        moyenne = stats["moyenne"]
        mediane = stats["mediane"]
        ecart_type = stats["ecart_type"]

        print(f"Moyenne : {moyenne:.3f} h")
        print(f"Médiane : {mediane:.3f} h")
        print(f"Écart-type : {ecart_type:.3f} h")

    print("Partie 2 ************************************")
    nom_fichier_partie2 = 'Data/donnees_etudiants.csv'
    resultat_fichier = 'Data/resultats.csv'

    # Lecture des données
    donnees = lire_donnees_csv(nom_fichier_partie2)
    if len(donnees) > 0:
        # Extraction des listes
        heures_liste = [d['heures_travail'] for d in donnees]
        dates_liste = [d['date'] for d in donnees]

        # Calculs statistiques en utilisant les nouvelles fonctions
        stat_heures = analyse_stats.calculer_statistiques_heures(heures_liste)
        revenu_horaire_moyen = analyse_stats.calculer_revenu_horaire_moyen(donnees)
        date_plus_recente = analyse_stats.obtenir_date_plus_recente(dates_liste)

        # Affichage
        analyse_stats.afficher_resultats(stat_heures, revenu_horaire_moyen, date_plus_recente)

        # Préparer et sauvegarder CSV
        resultats = analyse_stats.preparer_resultats_csv(stat_heures, revenu_horaire_moyen, date_plus_recente)
        sauvegarder_resultats_csv(resultat_fichier, resultats)
