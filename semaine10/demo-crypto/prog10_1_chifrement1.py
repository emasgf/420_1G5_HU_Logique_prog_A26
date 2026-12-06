
nom = "James Bond"
nom_en_bytes = b"James Bond"

print(nom)
print(nom_en_bytes)

print(list(nom))
print(list(nom_en_bytes))

pays = "Canada"

pays_en_bytes = pays.encode() # en octal

print(list(pays))
print(list(pays_en_bytes))

# convertir en hexadécimal
print("En hexadécimale : ", " ".join(f"{byte:02X}" for byte in pays_en_bytes))
