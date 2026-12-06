produits = {
    "Fruits": ["Pomme", "Banane", "Orange"],
    "Légumes": ["Carotte", "Brocoli", "Tomate"],
    "Boissons": ["Eau", "Jus", "Café"]
}
# Exemple : afficher toutes les produits d'une catégorie de produits
for categorie, items in produits.items():
    print(f"{categorie} : {', '.join(items)}")