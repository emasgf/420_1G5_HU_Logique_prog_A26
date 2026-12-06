# Passage par référence
liste1 = [1, 2, 3]
liste2 = liste1       # liste2 fait référence à la même liste que liste1

liste2.append(4)
print("liste1 :", liste1)  # [1, 2, 3, 4]
print("liste2 :", liste2)  # [1, 2, 3, 4]