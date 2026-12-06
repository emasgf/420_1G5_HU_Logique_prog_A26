
total = 0
for i in range(4): # i sera 0-3
    note = float(input(f"Entrer la note du cours no {i+1}: "))
    total = total + note
moyenne = total / 4
print("Moyenne : ", moyenne )

if moyenne < 60 :
    print("Echec")
elif  60 <= moyenne <= 80:
    print("Bien")
else:
    print("Très bien")