import hashlib

def hasher_mots(mots: list[str]) -> dict:
    hash_dict = {}

    for mot in mots:
        mot_bytes = mot.encode('utf-8')

        hash_md5 = hashlib.md5(mot_bytes).hexdigest()
        hash_sha256 = hashlib.sha256(mot_bytes).hexdigest()
        hash_sha512 = hashlib.sha512(mot_bytes).hexdigest()

        hash_dict[mot] = [hash_md5, hash_sha256, hash_sha512]

    return hash_dict

def chiffrement_cesar(chaine: str, rot: int) -> str:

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

    for mot, liste_hash in rainbow_table.items():

        if mot_hash in liste_hash:
            return mot

    return None

if __name__ == '__main__':

    # Générer les hash des mots aléatoires
    rainbow_table = hasher_mots(mots_aleatoires)

    # Parcourir les hash recherchés
    for hash_recherche in mots_cesar_hash:

        trouve = False

        # Parcourir les mots aléatoires
        for mot in mots_aleatoires:

            # Tester les 26 rotations possibles
            for rotation in range(26):

                # Chiffrer le mot avec César
                mot_chiffre = chiffrement_cesar(mot, rotation)

                # Calculer les hash du mot chiffré
                hash_calcules = hasher_mots([mot_chiffre])

                # Vérifier si le hash correspond
                mot_trouve = decoder_hash(
                    hash_recherche,
                    hash_calcules
                )

                if mot_trouve is not None:

                    print("Hash trouvé :", hash_recherche)
                    print("Mot original :", mot)
                    print("Rotation :", rotation)
                    print("Mot chiffré :", mot_chiffre)
                    print("-------------------------")

                    trouve = True
                    break

            if trouve:
                break

        if not trouve:
            print("Aucune correspondance trouvée pour :", hash_recherche)