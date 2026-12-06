# Plan de tests – Détecteur de Niveau de Survie avec du Café

| tasses_bues | heures_sommeil | est_lundi | Score attendu | Diagnostic attendu               | Message supplémentaire attendu                     |
|-------------|----------------|-----------|---------------|----------------------------------|----------------------------------------------------|
| 0           | 6              | False     | -2.0          | DANGER - BESOIN URGENT DE CAFÉ!  | Courez au café le plus proche!                    |
| 2           | 8              | True      | 7.0           | SUPERHÉROS CAFÉINÉ               | Aucun                                              |
| 4           | 3              | True      | 6.0           | HUMAIN FONCTIONNEL               | Aucun                                              |
| 7           | 6              | True      | 15            | SUPERHÉROS CAFÉINÉ               | Attention aux palpitations!                       |
| 1           | 8              | false     | 2             | ZOMBIE PAS MORT                  | Courez au café le plus proche!                    |
| 1           | 8              | True      | 5             | HUMAIN FONCTIONNEL               | Un lundi sans café? Vous êtes courageux!          |
