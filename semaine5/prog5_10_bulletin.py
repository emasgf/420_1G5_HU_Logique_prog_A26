
# 1. DICTIONNAIRE: Profil étudiant

etudiant = {
    "nom":"Alex Smith",
    "technique" : "Informatique"
}

# 2. TUPLE (Info du cours)

cours_info = ("INF101", "Logique de Programmation")

# 3. Liste 1D : Noms de sessions
sessions_noms = ["Session Automne", "Session Hiver"]

#4. Liste 2D (Grille des notes pour deux sessions: Ligne 0 --> session 1, ligne 1 = session 2

notes_grille = [
    [80, 85, 90],  # notes de session 1 (Automne)
    [88, 92, 95],  # notes de session 2 (Hiver)
]


# 5. Calcul de la moyenne de deux sessions par une fonction
def calculer_bulletin(grille_notes):
    moyenne_s1 = sum(grille_notes[0]) / len(grille_notes[0])
    moyenne_s2 = sum(grille_notes[1]) / len(grille_notes[1])

    moyenne_generale = (moyenne_s1 + moyenne_s2)/2
    return moyenne_s1, moyenne_s2, moyenne_generale

# appel de la fonction pour les calculs

moyenne_s1, moyenne_s2, moyenne_generale = calculer_bulletin(notes_grille)

# Affichage du bulletin
print("=" * 55)
print("Élève: ", etudiant["nom"], ", Technique: ", etudiant["technique"])
print("Cours: ", cours_info[0], "-", cours_info[1])
print("=" * 55)

print(sessions_noms[0], "-Notes : ", notes_grille[0])
print("Moyenne S1 (Automne) :", moyenne_s1)
print(sessions_noms[1], "-Notes : ", notes_grille[1])
print("Moyenne S2 (Hiver) :", moyenne_s2)
print("Moyenne générale :", moyenne_generale)
print("=" * 55)




