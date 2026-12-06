age = int(input("Entre ton âge: "))

permis = True

if age >= 18:

    if permis:
        print("Tu peux conduire")
    else:
        print("Tu es majeur , mais pa de permis. Donc tu ne peux pas conduire")

else:
    print("Tu es mineur")