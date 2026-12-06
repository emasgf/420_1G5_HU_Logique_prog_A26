
import hashlib


def hasher_mots(mots: list[str]) -> dict:
    """
    Génère les hash MD5, SHA256 et SHA512 de chaque mot.
    """
    hash_dict = {}

    for mot in mots:
        mot_bytes = mot.encode('utf-8')

        hash_md5 = hashlib.md5(mot_bytes).hexdigest()
        hash_sha256 = hashlib.sha256(mot_bytes).hexdigest()
        hash_sha512 = hashlib.sha512(mot_bytes).hexdigest()

        hash_dict[mot] = [hash_md5, hash_sha256, hash_sha512]

    return hash_dict


def chiffrement_cesar(chaine: str, rot: int) -> str:
    """
    Effectue le chiffrement de César.
    """
    caracteres_remplacement = "abcdefghijklmnopqrstuvwxyz"
    chaine_chiffree = ""

    for car in chaine:
        car = car.lower()

        if car in caracteres_remplacement:
            index = caracteres_remplacement.index(car)
            nouvel_index = (index + rot) % 26

            chaine_chiffree += caracteres_remplacement[nouvel_index]
        else:
            chaine_chiffree += car

    return chaine_chiffree


def decoder_hash(mot_hash, rainbow_table):
    """
    Recherche un hash dans la rainbow table.
    Retourne le mot correspondant si trouvé.
    """
    for mot, liste_hash in rainbow_table.items():

        if mot_hash in liste_hash:
            return mot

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

    mots_cesar = [
        "ozsxkbn",
        "thecqtqyhu",
        "diozmizo"
    ]

    mots_hash = [
        'dc0add0b9d59afd7f5d38ee814f85c37',
        '3378673b4755b9c5d291a295aade6ed10ab531e77cdb96b92e531e3b4be1aa260e34507681117cd8212341e2a37d31540af25302584bb489b5614f805883e2ff',
        'ceac214f32b3bc28669d0e09487d82a171fbc38f7b48140e50279e7774c079ae',
        'ef0738953fcb9fbfedc6795a7c5e8a7d5894d3534adc346e0f9f1bf0a3017f87a21ef14bac9340b7d1fcdc9579906ae1bde0bd514b9b8c1e2e091d1314abf528'
    ]

    mots_cesar_hash = [
        '95b7aa774ee5d86302c89ef3bc6e3fcd',
        '059f79fbb20a17eb6c7dc12883fb6105eca60071034ac32ae201a57762020e07'
    ]

    # Création de la rainbow table
    rainbow_table = hasher_mots(mots_aleatoires)

    # Recherche des hash des mots chiffrés avec César
    print("\n--- RECHERCHE DES HASH CESAR ---\n")

    for hash_recherche in mots_cesar_hash:

        trouve = False

        for mot in mots_aleatoires:

            for rotation in range(26):

                # Chiffrer le mot original
                mot_chiffre = chiffrement_cesar(mot, rotation)

                # Calculer les trois hash du mot chiffré
                hash_calcules = hasher_mots([mot_chiffre])

                # Vérifier si le hash recherché correspond
                resultat = decoder_hash(hash_recherche, hash_calcules)

                if resultat is not None:

                    print("Hash trouvé :", hash_recherche)
                    print("Mot original :", mot)
                    print("Mot chiffré :", mot_chiffre)
                    print("Rotation :", rotation)
                    print("-----------------------------")

                    trouve = True
                    break

            if trouve:
                break

        if not trouve:
            print("Aucune correspondance trouvée :", hash_recherche)


    # Recherche des hash des mots simples
    print("\n--- RECHERCHE DES HASH SIMPLES ---\n")

    for hash_recherche in mots_hash:

        resultat = decoder_hash(hash_recherche, rainbow_table)

        if resultat is not None:
            print("Hash trouvé :", hash_recherche)
            print("Mot original :", resultat)
            print("-----------------------------")
        else:
            print("Aucune correspondance trouvée :", hash_recherche)
