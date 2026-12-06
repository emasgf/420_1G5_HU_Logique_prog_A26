def crypter_decrypter(message, clef):
    resultat = ""
    for lettre in message.lower():
        resultat += clef.get(lettre, lettre)
    return resultat


def inverser_dict(clef):
    return {valeur: lettre for lettre, valeur in clef.items()}


clef = {
    'a': 'k', 'b': 'l', 'c': 'm', 'd': 'n', 'e': 'o',
    'f': 'p', 'g': 'q', 'h': 'r', 'i': 's', 'j': 't',
    'k': 'u', 'l': 'v', 'm': 'w', 'n': 'x', 'o': 'y',
    'p': 'z', 'q': 'a', 'r': 'b', 's': 'c', 't': 'd',
    'u': 'e', 'v': 'f', 'w': 'g', 'x': 'h', 'y': 'i', 'z': 'j'
}

message = "Salut club sandwich!"

secret = crypter_decrypter(message, clef)
print(secret)

message_original = crypter_decrypter(secret, inverser_dict(clef))
print(message_original)