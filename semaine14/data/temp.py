lignes = ["Troisième ligne", "Quatrième ligne"]
with open("lignes.txt", "w", encoding = "utf-8") as f:
    f.write("\n".join(lignes) )