# Liste ou dictionnaire ?

# Les articles à acheter à l’épicerie
epicerie = ["lait", "pain", "pommes", "œufs", "pâtes"]

# Les informations d’un jeu vidéo (titre, description, prix, etc.)
jeu_video = {
    "titre": "The Legend of Zelda",
    "description": "Aventure et exploration dans un monde fantastique",
    "prix": 79.99
}

# Tous les films en ma possession (seulement les titres)
films = ["Inception", "Avatar", "Le Seigneur des Anneaux", "Interstellar"]

# Une liste de vos amis et leur numéro de téléphone principal (un seul numéro)
# 2 options :
# Avec l'option1 :
#       + Accès rapide au numéro d’un ami avec le nom de l'ami
#       - Tu ne peux pas avoir deux amis avec le même prénom.
amis_option1 = {
    "Alex": "514-123-4567",
    "Marie": "438-987-6543",
    "Sophie": "450-222-3333"
}

# Avec l'option2 :
#       + On peut avoir plusieurs entrées avec le même nom d'amis.
#       - On doit parcourir la liste pour trouver un ami.
amis_option2 = [
    {"nom": "Alex", "telephone": "000-111-2222"},
    {"nom": "Marie", "telephone": "333-444-5555"},
    {"nom": "Alex", "telephone": "666-777-9999"}
]

# La liste de matériel dans un PC et leurs caractéristiques
pc = {
    "Carte graphique": "2 Go",
    "RAM": "32 Go",
    "Carte réseau": "1000 Mbps",
    "Processeur": "Intel Core i7"
}
