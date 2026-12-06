import hashlib
from time import sleep

def hasher_mots(mots: list[str]) -> dict:
    """
    Calcul les hash de chaque mot de la liste avec les méthodes de hashage md5, sha256, sha512
    :param mots: Liste de mots à hasher
    :return: Dictionnaire où chaque clé est un mot et la valeur est un tuple
              contenant (hash_md5, hash_sha256, hash_sha512)
    """
    if len(mots) > 0:
        with open("rainbow_table.txt", "w", encoding="UTF-8") as rainbow_table:
            for mot in mots:
                mot_hash_md5 = hashlib.md5(mot.encode()).hexdigest()
                mot_hash_sha256 = hashlib.sha256(mot.encode()).hexdigest()
                mot_hash_sha512 = hashlib.sha512(mot.encode()).hexdigest()

                ligne = f"{mot} : {mot_hash_md5}, {mot_hash_sha256}, {mot_hash_sha512}\n"
                rainbow_table.write(ligne)

    else:
        print("La liste de mots envoyés est vide. Veuillez la vérifier.")


def decoder_hash(mdp_hash: str, nom_fichier:str="rainbow_table.txt") -> str:
    """
    Décode un hash en recherchant sa correspondance dans une table de hashs connus (raibow-table).

    :param mdp_hash: Hash à décoder (MD5, SHA256 ou SHA512)
    :param hashs_connus: Nom du fichier rainbow table.
    :return: Le mot correspondant au hash, ou None si non trouvé
    """

    with open(nom_fichier, "r", encoding="UTF-8") as rainbow_table:
        for ligne_mot_hashs in rainbow_table:
            liste_mot_hashs = ligne_mot_hashs.split(" : ")
            mot = liste_mot_hashs[0]
            hashs = liste_mot_hashs[1].split(", ")
            if mdp_hash in hashs:
                return mot
        else:
            return None

if __name__ == '__main__':

    mots_aleatoires = [
        "arbre", "bateau", "chat", "drapeau", "elephant", "fleur", "glace", "horizon", "iguane", "jonquille",
        "kangourou", "lumiere", "montagne", "nuage", "porte", "quiche", "requin", "soleil", "tigre",
        "univers", "vague", "wagon", "xylophone", "yeti", "zebre", "abeille", "ballon", "canard", "dejeuner",
        "etoile", "fromage", "girafe", "horloge", "internet", "joie", "karaoke", "livre", "magie", "neige",
        "orange", "parapluie", "quartz", "riz", "sable", "telephone", "uniforme", "velo", "weekend", "xylocope",
        "yaourt", "zeste", "amour", "banane", "cerise", "dent", "enfant", "fete", "guitare", "herisson",
        "idee", "jardin", "koala", "lune", "maison", "nature", "oiseau", "pomme", "quai", "riviere",
        "serpent", "tomate", "ulysse", "vent", "whisky", "xenon", "yeux", "zen", "avion", "boulangerie",
        "cerf", "dromadaire", "epinard", "fusil", "grange", "hameau", "ilot", "jongleur", "kilogramme",
        "lavoir", "muguet", "navire", "ours", "pierre", "quatre", "renard", "scie", "trousseau", "universite"
    ]

    
    mots_de_passes_hash = [
        'dc0add0b9d59afd7f5d38ee814f85c37', 
        '3378673b4755b9c5d291a295aade6ed10ab531e77cdb96b92e531e3b4be1aa260e34507681117cd8212341e2a37d31540af25302584bb489b5614f805883e2ff',
        'ceac214f32b3bc28669d0e09487d82a171fbc38f7b48140e50279e7774c079ae',
        'ef0738953fcb9fbfedc6795a7c5e8a7d5894d3534adc346e0f9f1bf0a3017f87a21ef14bac9340b7d1fcdc9579906ae1bde0bd514b9b8c1e2e091d1314abf528'
        ]

    hasher_mots(mots_aleatoires)

    for hash in mots_de_passes_hash:
        crack = decoder_hash(hash)
        print(f"Le hash {hash} correspond au mot de passe: {crack}")
