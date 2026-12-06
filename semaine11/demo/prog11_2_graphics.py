import matplotlib.pyplot as plt

cours = ["Mathématiques", "Français", "Anglais", "Chimie", "Python"]
resultats = [85, 72, 90, 67,98]

# Afficher les résultats
for i in range (len(cours)):
    print(f"{cours[i]}: {resultats[i]}")

# 1. Diagramme en barres de résultats

plt.figure()
plt.bar(cours, resultats, color="skyblue")
plt.title("Mes résultats")
plt.xlabel("COURS")
plt.ylabel("RESULTATS")
plt.xticks(rotation = 30)
plt.tight_layout()
plt.show()

