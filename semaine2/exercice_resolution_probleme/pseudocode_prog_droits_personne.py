
# *****************************************************************************
#  programme: analyse de la catégorie et des droits de la personne selon son âge
# *****************************************************************************

# =============================================================================
# CRÉATION DES FONCTIONS
# =============================================================================

# TODO: Créer la fonction calculer_age(annee_naissance)
    # TODO: Définir annee_actuelle à 2026
    # TODO: Retourner annee_actuelle - annee_naissance


# TODO: Créer la fonction categorie_age(age)
    # TODO: Si age >= 18
        # TODO: catégorie = "adulte"
    # TODO: Sinon si age >= 12
        # TODO: catégorie = "adolescent"
    # TODO: Sinon
        # TODO: catégorie = "enfant"
    # TODO: Retourner catégorie


# TODO: Créer la procédure afficher_droits(age)
    # TODO: Test 1 - Droit de vote
    # TODO: Si age >= 18, afficher "x Droit de vote", sinon afficher "- Droit de vote"

    # TODO: Test 2 - École
    # TODO: Si age >= 5 et age < 50, afficher "x Être à l'école", sinon afficher "- Être à l'école"

    # TODO: Test 3 - Permis de conduire
    # TODO: Si age >= 16, afficher "x Pouvoir conduire", sinon afficher "- Pouvoir conduire"

    # TODO: Test 4 - Tarif réduit STO
    # TODO: Si age < 18 ou age >= 65, afficher "x Prix spécial à la STO", sinon afficher "- Prix spécial à la STO"

    # TODO: Test 5 - Carte âge d'or
    # TODO: Si age >= 50, afficher "x Carte de l'âge d'or", sinon afficher "- Carte de l'âge d'or"


# =============================================================================
# EXÉCUTION DU PROGRAMME PRINCIPAL
# =============================================================================

# TODO: Demander le prénom à l'utilisateur et enregistrer dans prenom
# TODO: Demander le nom à l'utilisateur et enregistrer dans nom
# TODO: Demander l'année de naissance, convertir en entier, et enregistrer dans annee_naissance

# TODO: Calculer l'âge : age = calculer_age(annee_naissance)
# TODO: Déterminer la catégorie : cat = categorie_age(age)


# =============================================================================
# MENU D'OPTIONS
# =============================================================================

# TODO: Afficher une ligne de séparation (étoiles)
# TODO: Afficher "Souhaitez-vous :"
# TODO: Afficher Option A : âge et catégorie
# TODO: Afficher Option B : droits de la personne
# TODO: Afficher Option C : âge, catégorie et droits
# TODO: Afficher une ligne de séparation (étoiles)

# TODO: Demander le choix (A, B ou C) à l'utilisateur
# TODO: Nettoyer la saisie : choix = choix.strip().upper()


# =============================================================================
# TRAITEMENT DU CHOIX
# =============================================================================

# TODO: Si choix est "A"
    # TODO: Afficher prenom, nom, age et cat

# TODO: Sinon si choix est "B"
    # TODO: Afficher prenom et nom
    # TODO: Appeler afficher_droits(age)

# TODO: Sinon si choix est "C"
    # TODO: Afficher prenom, nom, age et cat
    # TODO: Appeler afficher_droits(age)

# TODO: Sinon
    # TODO: Afficher un message d'erreur pour choix invalide