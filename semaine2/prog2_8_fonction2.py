def moyenne_cours (note_cours1, note_cours2, note_cours3, note_cours4):
    total_notes = note_cours1 + note_cours2 + note_cours3 + note_cours4
    moyenne = total_notes / 4
    return moyenne

def salutation(nom):
    print("Bonjour", nom)


nom_personne = input("Entrer ton mom: ")
note_chimie = float(input("Entrer la note de Chimie : "))
note_maths = float(input("Entrer la note de Maths : "))
note_prog = float(input("Entrer la note de Prog : "))
note_francais = float(input("Entrer la note de Francais : "))

moyenne = moyenne_cours(note_chimie, note_maths, note_prog, note_francais)
salutation(nom_personne)
print ("Ta moyenne est: ", moyenne,"%")