| #  | heures_liste       | Description                        | Résultat attendu                         |
| -- | ------------------ | ---------------------------------- | ---------------------------------------- |
| 1  | `[1, 2, 3, 4, 5]`  | Liste simple, valeurs consécutives | moyenne=3, médiane=3, écart_type calculé |
| 2  | `[10, 10, 10, 10]` | Valeurs identiques                 | moyenne=10, médiane=10, écart_type=0     |
| 3  | `[2.5, 3.5, 4.5]`  | Valeurs flottantes                 | moyenne=3.5, médiane=3.5                 |
| 4  | `[100]`            | Cas limite : 1 seule valeur        | moyenne=100, médiane=100, écart_type=0   |
| 5  | `[-2, -4, -6]`     | Valeurs négatives                  | moyenne=-4, médiane=-4                   |
| 7  | `[1, 100, 1000]`   | Valeurs très dispersées            | Vérification stabilité écart-type        |
| 8  | `[]`               | Cas d’erreur : liste vide          | Exception `StatisticsError` attendue     |
| 10 | `[1e9, 1e9, 1e9]`  | Très gros nombres                  | moyenne=1e9, écart-type=0                |
| 9  | `[5, None, 3]`     | Valeur invalide                    | Exception TypeError                      |

# Plan tests fonction generer_liste_ponderee
# Cas fonctionnels (valides)
| # | Description                         | Entrée `classes`                                                  | Résultat attendu                 |
| - |-------------------------------------|-------------------------------------------------------------------|----------------------------------|
| 1 | Une seule classe, effectif positif  | `[(10, 20, 3)]`                                                   | `[15.0, 15.0, 15.0]`             |
| 2 | Bornes identiques                   | `[(0, 0, 5)]`                                                     | `[0, 0, 0, 0, 0]`                |
| 3 | Effectif zéro --> aucune répétition | `[(5, 15, 0)]`                                                    | `[]`                             |
| 4 | Plusieurs classes                   | `[(10, 20, 2), (0, 10, 1)]`                                       | `[15.0, 15.0, 5.0]`              |
| 5 | Bornes négatives                    | `[(-20, 10, 2)]`                                                  | `[0.0, 0.0]`                     |
| 6 | Grandes valeurs                     | `[(1000, 2000, 1)]`                                               | `[1500.0]`                       |
| 7 | Bornes flottantes                   | `[(10.5, 20.5, 2)]`                                               | `[15.5, 15.5]`                   |
| 8 | Liste vide                          | `[]`                                                              | `[]`                             |
| 9 | Mélange de cas                      | `[(10, 20, 3), (30, 50, 0), (5, 9, 2)]`                           | `[15.0, 15.0, 15.0, 7.0, 7.0]`   |
| 3 | Effectif zéro --> aucune répétition | `[(15, 5, 2)]`                                                    | `[]`                             |
| 9 | Mélange de cas limites et normaux   | `[(10, 20, 3), (50, 20, 3), (30, 50, 0), (5, 9, 2), (-5, -9, 2)]` | `[15.0, 15.0, 15.0, 7.0, 7.0]`   |

# Cas limites

| #  | Description                | Entrée `classes`  | Résultat observé / attendu |
| -- |----------------------------| ----------------- |----------------------------|
| 10 | Effectif négatif           | `[(10, 20, -3)]`  | `[]`                       |
| 11 | Effectif float (non prévu) | `[(10, 20, 3.5)]` | `TypeError`                |

# Cas provoquants une erreur 
| #  | Description                           | Entrée `classes`     | Type d’erreur attendue |
| -- |---------------------------------------| -------------------- | ---------------------- |
| 12 | Tuple avec seulement 2 éléments       | `[(10, 20)]`         | `ValueError`           |
| 13 | Tuple vide                            | `[()]`               | `ValueError`           |
| 14 | Tuple trop court                      | `[(10,)]`            | `ValueError`           |
| 15 | Tuple trop long                       | `[(10, 20, 30, 40)]` | `ValueError`           |
| 16 | Élément non tuple                     | `["abc"]`            | `TypeError`            |
| 17 | Élément non itérable                  | `[None]`             | `TypeError`            |
| 18 | Somme impossible : addition int + str | `[(10, 20, "x")]`    | `TypeError`            |
| 19 | Calcul du milieu impossible           | `[(10, "abc", 3)]`   | `TypeError`            |
| 20 | Effectif non entier (range(list))     | `[(10, 20, [1,2])]`  | `TypeError`            |
