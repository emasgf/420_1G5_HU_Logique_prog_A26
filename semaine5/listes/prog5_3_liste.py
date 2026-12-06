# copie indépendante

liste1 = [1, 2, 3]
liste2 = liste1.copy()   # crée une nouvelle liste indépendante

liste2.append(400)
print("liste1 :", liste1)  # [1, 2, 3]
print("liste2 :", liste2)  # [1, 2, 3, 400]