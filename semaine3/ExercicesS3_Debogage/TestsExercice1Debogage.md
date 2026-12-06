# Plan de tests pour `environnement_optimal`

| Température (°C) | Poussière   | Humidité (%) | Comportement attendu                                          | Résultat attendu                        |
|------------------|-------------|--------------|---------------------------------------------------------------|-----------------------------------------|
| 25               | faible      | 40           | Tout est sous contrôle!                                       |                                         |
| 15               | faible      | 40           | Température trop basse                                        | Environnement non optimal               |
| 30               | faible      | 40           | Température trop élevée                                       | Environnement non optimal               |
| 25               | faible      | 20           | Humidité trop basse                                           | Environnement non optimal               |
| 25               | faible      | 60           | Humidité trop élevée                                          | Environnement non optimal               |
| 25               | moyen       | 40           | Trop de poussière                                             | Environnement non optimal               |
| 15               | élevé       | 60           | Température trop basse/humidité trop élevée/trop de poussière | Environnement non optimal            |
| 30               | moyen       | 25           | Température trop élevée/humidité trop basse/trop de poussière | Environnement non optimal               |
| 18               | faible      | 30           | Valeurs limites acceptables                                   | Tout est sous contrôle!                 |
| 27               | faible      | 50           | Valeurs limites acceptables                                   | Tout est sous contrôle!                 |


# Plan de tests pour `environnement_optimal`

| Température (°C) | Poussière   | Humidité (%) | Comportement attendu                                          | Résultat attendu                        |
|------------------|-------------|-------------|---------------------------------------------------------------|-----------------------------------------|
| 25               | faible      | 40          |                                                               | Tout est sous contrôle!                                           |
| 30               | faible      |40           | Température trop élevée                                       | Environnement non optimal               |
| 25               | faible      | 20          | Humidité trop basse                                           | Environnement non optimal               |
| 30               | moyen       | 25          | Température trop élevée/humidité trop basse/trop de poussière | Environnement non optimal               |
