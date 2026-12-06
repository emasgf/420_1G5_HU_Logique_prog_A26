def chiffrement_cesar(texte, decalage):
    resultat = []

    for caractere in texte:
        if 'a' <= caractere <= 'z':
            base = ord('a')
            nouveau = chr((ord(caractere) - base + decalage) % 26 + base)
            resultat.append(nouveau)
        elif 'A' <= caractere <= 'Z':
            base = ord('A')
            nouveau = chr((ord(caractere) - base + decalage) % 26 + base)
            resultat.append(nouveau)
        else:
            resultat.append(caractere)

    return ''.join(resultat)


message = "bonjour"
chiffre = chiffrement_cesar(message, 3)
dechiffre = chiffrement_cesar(chiffre, -3)

print("Original :", message)
print("Chiffré  :", chiffre)
print("Déchiffré:", dechiffre)