# main.py : programme principal de la playlist de party

# --------------------------------------------------
# TODO 0 : corriger les erreurs de syntaxe dans le fichier playlist
# --------------------------------------------------

    # Cette étape est réalisée dans le module playlist.py.
    # Il faut s'assurer que le module fonctionne avant de l'importer.

# --------------------------------------------------
# TODO 1 : importer le module playlist
# --------------------------------------------------


import playlist

# --------------------------------------------------
# TODO 2 : créer le dictionnaire vide ma_playlist
#          et les listes titres et durees (5 éléments chacune)
# --------------------------------------------------

# Dictionnaire vide :
# Les titres seront les clés et les durées les valeurs.
ma_playlist = {}

# Liste des titres des chansons.

titres = ["Nuit blanche",
        "Dernière danse",
        "Énergie",
        "Soleil",
        "Minuit"

          ]

# Liste des durées correspondantes, en secondes.
durees = [185, 240, 59, 300, 120]


# --------------------------------------------------
# TODO 3 : avec une boucle for et range(len(titres)),
#          ajouter chaque chanson à ma_playlist
# --------------------------------------------------


# range(len(titres)) permet de parcourir les indices
# des deux listes en utilisant le même indice.
for i in range(len(titres)):

    # Appeler la fonction du module playlist.
    playlist.ajouter_chanson(
        ma_playlist,
        titres[i],
        durees[i]
    )


# --------------------------------------------------
# TODO 4 : afficher chaque chanson avec sa durée formatée
#          (ex. : Nuit blanche - 3:05)
# --------------------------------------------------

print("\n===== MA PLAYLIST DE PARTY =====")

for titre in ma_playlist:

    # Récupérer la durée associée au titre.
    duree = ma_playlist[titre]

    # Transformer les secondes en minutes:secondes.
    duree_formatee = playlist.formater_duree(duree)

    print(f"{titre} -> {duree_formatee}")


# --------------------------------------------------
# TODO 5 : afficher la durée totale de la playlist, formatée
# --------------------------------------------------

total = playlist.duree_totale(ma_playlist)

# Formater la durée totale.
total_formate = playlist.formater_duree(total)

print("\nDurée totale :", total_formate)

# --------------------------------------------------
# TODO 6 : afficher la chanson la plus longue
# --------------------------------------------------

plus_longue = playlist.chanson_la_plus_longue(ma_playlist)

print("Chanson la plus longue :", plus_longue)


# --------------------------------------------------
# TODO 7 : demander une durée maximale en secondes (input, converti en int),
#          puis afficher la liste des chansons plus courtes que cette durée
# --------------------------------------------------

try:

    # Demander une durée maximale à l'utilisateur.
    max_sec = int(input("\nDurée maximale en secondes : "))

    # Appeler la fonction chansons_courtes().
    resultat = playlist.chansons_courtes(ma_playlist, max_sec)

    print("\nChansons plus courtes que", max_sec, "secondes :")

    if resultat:

        for titre in resultat:
            print(
                titre,
                "->",
                playlist.formater_duree(ma_playlist[titre])
            )

    else:
        print("Aucune chanson ne correspond.")

except ValueError as e:

    # Intercepter une saisie non numérique
    # ou une durée maximale invalide.
    print("Erreur :", e)

except TypeError as e:

    print("Erreur de type :", e)


# --------------------------------------------------
# TODO 8 : demander le titre d'une chanson à retirer
#          - si elle est absente : afficher un message
#          - sinon : la retirer et réafficher la playlist
# --------------------------------------------------

titre_a_retirer = input("\nTitre de la chanson à retirer : ")

try:

    # Appeler la fonction de suppression.
    playlist.retirer_chanson(ma_playlist, titre_a_retirer)

    print("\nChanson retirée avec succès !")

except KeyError as e:

    # Gérer le cas où le titre n'existe pas.
    print("Erreur :", e , "n'existe pas dans la liste de chansons")

# Afficher la playlist après la tentative de suppression.
print("\n===== PLAYLIST ACTUELLE =====")

for titre in ma_playlist:

    duree = ma_playlist[titre]

    print(
        titre,
        "->",
        playlist.formater_duree(duree)
    )


# --------------------------------------------------
# TODO 9 : tester votre programme, corriger les erreurs d'exécutions et de logique
#          incluant celles dans le module.
# --------------------------------------------------



# TODO 10 : tester avec des valeurs incorrectes, exemple un titre qui n'existe pas,
#           une durée en str, et ajouter la gestion d'exceptions, incluant dans le module.