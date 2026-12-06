# Pseudo-code fonction trouver_plus_longue_serie_croissante
# Entrées : ventes (liste de nombres)
# Sortie : meilleure_serie (liste de la plus longue série croissante)
#
# Si la liste ventes contient moins de 2 éléments
#     Retourner []
# Pour chaque vente dans la liste des ventes
#     Si vente < 0
#         Afficher message d'erreur et retourner []
#
# Initialiser serie_actuelle avec le premier élément de ventes
# Initialiser meilleure_serie à une liste vide
# Initialiser i = 0
# Tant que i < longueur de ventes - 1
#     Si ventes[i + 1] > ventes[i]
#         Ajouter ventes[i + 1] à serie_actuelle
#     Sinon
#         Si la longueur de serie_actuelle > longueur de meilleure_serie
#             Copier serie_actuelle dans meilleure_serie
#         Recommencer une nouvelle série :
#             serie_actuelle = [ventes[i + 1]]
#     Incrémenter i de 1
# Après la boucle
# Si longueur de serie_actuelle > longueur de meilleure_serie
#     Copier serie_actuelle dans meilleure_serie
# Si longueur de meilleure_serie < 2
#     Retourner []
# Retourner meilleure_serie

def trouver_plus_longue_serie_croissante(ventes):
    """
    Trouve la plus longue période où les ventes augmentent chaque jour.
    :param ventes: Liste de nombres (revenus quotidiens)
    :return: La liste ayant la plus longue série de ventes croissantes.
    """
    if len(ventes) < 2:
        return []

    for v in ventes:
        if v < 0:
            print("Impossible de calculer les moyennes des ventes. Les ventes ne doivent pas être négatives.")
            return []

    # [100, 120, 140, 130, 145, 160, 170]
    serie_actuelle = [ventes[0]]
    meilleure_serie = []

    i = 0
    while i < len(ventes) - 1:
        # Si les ventes augmentent
        if ventes[i + 1] > ventes[i]:
            serie_actuelle.append(ventes[i + 1])
        else:
            # La série se termine, vérifier si c'est la meilleure
            if len(serie_actuelle) > len(meilleure_serie):
                meilleure_serie = serie_actuelle.copy()

            # Commencer une nouvelle série
            serie_actuelle = [ventes[i + 1]]

        i += 1

    # Vérifier la dernière série (cas où la série croissante va jusqu'à la fin)
    if len(serie_actuelle) > len(meilleure_serie):
        meilleure_serie = serie_actuelle.copy()

    if len(meilleure_serie) < 2:
        return []

    return meilleure_serie

# Pseudo-code fonction moyennes_ventes_par_periode
# Entrées : ventes (liste de nombres), periode (nombre de jours)
# sorties : ventes_par_periode (liste des moyennes par période)
# Si periode < 0
#     Afficher message d'erreur et retourner []
#
# Pour chaque vente dans la liste des ventes
#     Si vente < 0
#         Afficher message d'erreur et retourner []
# Initialiser somme_ventes_periode = 0
# Initialiser compteur_periode = 0
# Initialiser ventes_par_periode = []
#
# Pour chaque vente dans la liste des ventes
#     Si compteur_periode < periode
#         Ajouter la vente à somme_ventes_periode
#         Incrémenter compteur_periode
#     Sinon
#         Calculer moyenne_periode = somme_ventes_periode / periode
#         Ajouter moyenne_periode à ventes_par_periode
#         Recommencer la période :
#           compteur_periode = 1
#           somme_ventes_periode = vente
#
# Fin de la boucle pour chaque
# Calculer moyenne_periode = somme_ventes_periode / periode
# Ajouter moyenne_periode à ventes_par_periode
# Retourner ventes_par_periode

def moyennes_ventes_par_periode(ventes, periode):
    """
    Permet de calculer les moyennes des ventes par
    période donnée en paramètre et de les mettre dans une liste.
    :param ventes: La liste des ventes.
    :param periode: La période (en nombre de jours)
    :return:
    """

    if periode < 0 :
        print(f"Impossible de calculer les moyennes des ventes sur une des périodes de {periode} jours.")
        return []

    for v in ventes:
        if v < 0:
            print("Impossible de calculer les moyennes des ventes. Les ventes ne doivent pas être négatives.")
            return []

    somme_ventes_periode = 0
    compteur_periode = 0
    ventes_par_periode = []

    for vente in ventes:
        if compteur_periode < periode:
            somme_ventes_periode += vente
            compteur_periode += 1
        else:
            try:
                moyenne_periode = somme_ventes_periode/periode
                ventes_par_periode.append(moyenne_periode)
            except ZeroDivisionError:
                print(f"Impossible de calculer les moyennes des ventes sur une des périodes de {periode} jours.")
                return []

            compteur_periode = 1
            somme_ventes_periode = vente

    if compteur_periode == periode:
        moyenne_periode = somme_ventes_periode/periode
        ventes_par_periode.append(moyenne_periode)

    return ventes_par_periode

def meilleure_periode(moyennes_ventes):
    """
    Retourne la période de la meilleure vente.
    Le numéro de la meilleure période de vente
    étant l'indice de l'élément de la liste +1.
    :param moyennes_ventes: La liste des moyennes des ventes
    :return: La meilleure période de vente
    """
    if not moyennes_ventes:
        return None

    max_moyenne = max(moyennes_ventes)
    indice_max = moyennes_ventes.index(max_moyenne) + 1

    return indice_max

if __name__ == "__main__":
    les_ventes = [100, 120, 140, 130, 145, 160, 170, 165, 180, 190, 200, 195, 210, 220, 230]

    # 1. Trouver la plus longue série croissante
    meilleure_serie = trouver_plus_longue_serie_croissante(les_ventes)
    print("La plus longue série croissante de ventes est :", meilleure_serie)

    # 2. Calculer les moyennes par période (par exemple période = 3 jours)
    periode = 3
    moyennes = moyennes_ventes_par_periode(les_ventes, periode)
    print(f"Moyennes des ventes par période de {periode} jours :", moyennes)

    # 3. Trouver la meilleure période moyenne
    periode_meilleure = meilleure_periode(moyennes)
    if periode_meilleure is not None:
        print(f"La meilleure période moyenne est la période n°{periode_meilleure} avec une moyenne de {moyennes[periode_meilleure - 1]}")
    else:
        print("Aucune meilleure période trouvée.")
