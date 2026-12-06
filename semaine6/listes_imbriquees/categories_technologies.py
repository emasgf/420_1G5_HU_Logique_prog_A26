# réponse à cet exercice https://projets420.gitbook.io/notes-de-cours/banque-dexercices-supplementaires/laboratoire-1-2#exercice-5-listes-a-deux-dimensions

"""
[["Python", "JavaScript", "Java", "C++", "C#"],
 ["MySQL", "PostgreSQL", "MongoDB", "Oracle"],
 ["HTML", "CSS", "React", "Node.js"],
 ["Linux", "Windows", "macOS", "iOS", "Android"]]

Les éléments aux indices 0 à 4 sont des langages de programmation.
Les éléments aux indices 5 à 8 sont des Bases de données.
Les éléments aux indices 9 à 12 sont des technologies web.
Les éléments aux indices 13 à 17 sont des systèmes d’exploitation.


"""
def separer_categories_technologies(liste_technologies:list[str]):
    langages_prog = liste_technologies[0:5]
    bases_de_donnees = liste_technologies[5:9]
    tech_web = liste_technologies[9:12]
    systemes_exploitation = liste_technologies[13:17]

    categories_tech = [langages_prog, bases_de_donnees, tech_web, systemes_exploitation]

    return categories_tech

if __name__ == "__main__":
    technologies = ["Python", "JavaScript", "Java", "C++", "C#",
                    "MySQL", "PostgreSQL", "MongoDB", "Oracle",
                    "HTML", "CSS", "React", "Node.js",
                    "Linux", "Windows", "macOS", "iOS", "Android"]

    categories_technologies = separer_categories_technologies(liste_technologies=technologies)

    # print(f"langages de programmation: {categories_technologies[0]}")
    # print(f"Bases de données: {categories_technologies[1]}")
    # print(f"technologies web: {categories_technologies[2]}")
    # print(f"systèmes d’exploitation: {categories_technologies[3]}")

    for i in range(len(categories_technologies)):
        if i == 0 :
            titre_categorie = "langages de programmation"
        elif i == 1 :
            titre_categorie = "Bases de données"
        elif i == 2:
            titre_categorie = "technologies web"
        elif i == 3 :
            titre_categorie = "systèmes d’exploitation"

        print(f"{titre_categorie} : {categories_technologies[i]}")