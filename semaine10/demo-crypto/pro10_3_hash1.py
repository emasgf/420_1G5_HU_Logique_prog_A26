import hashlib

nom = "Daniel"
nom_bytes = nom.encode()
empreinte = hashlib.md5(nom_bytes).hexdigest()


print("nom original: ", nom)
print("nom en bytes: ", nom_bytes)
print("nom en bytes: ", list(nom_bytes))
print("empreinte: SHA-256 : ", empreinte)
print("Longueur :", len(empreinte))