def afficher_info(info: dict[str, str, str, str]):
    print("Nom: ", info["nom"]),
    print("Prenom: ", info["prenom"]),
    print(f"age: {info["age"]} "),
    print("Ville: ", info["ville"])

def afficher_info2(nom, prenom , age, ville):
    print(f"{nom} {prenom} a {age}, et habite à {ville}")

def ajouter_pays(info):
    info["pays"] = "Canada"

info_client = {
    "nom": "Alex",
    "prenom": "Bob",
    "age": 30,
    "ville": "Gatineau"
}

if __name__ == "__main__":

        afficher_info(info_client) # appel de la fonction donnant un dictionnaire comme argument
        afficher_info2(**info_client) # Utiliser ** avec un dictionnaire
        ajouter_pays(info_client)
        print(info_client)
        print(info_client.get("voiture"))
        print(info_client.get("nom"))


