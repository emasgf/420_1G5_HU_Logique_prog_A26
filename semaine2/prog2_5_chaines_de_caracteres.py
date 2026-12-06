nom = "EMMANUEL"
nom_cours = "logique de prog"
num_groupe = 1
message1 = "Mon prénom est " + nom + ", j’étudie " + nom_cours + " au groupe " + str(num_groupe)
message2 = f"Mon prénom est {nom} j’étudie {nom_cours} au groupe  {str(num_groupe)}"
message3 = "Mon prénom est {} j’étudie {} au groupe  {}".format(nom,nom_cours,str(num_groupe))
print(message1)
print(message2)
print(message3)
print(message3.upper())
print(len(message3))
print(message3.replace(" ","---"))
