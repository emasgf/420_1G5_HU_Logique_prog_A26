# Petite image 3x3 en niveaux de gris (valeurs de luminosité)
image = [
    [0, 120, 255],
    [60, 180, 200],
    [30, 90, 220]
]

# Afficher les lignes de pixels
for ligne_pixels in image:
    print(ligne_pixels)

# Afficher les pixels un à un
for ligne_pixels in image:
    for pixel in ligne_pixels:
        print(pixel)