# Liste des températures enregistrées pendant la semaine
temperatures = [18, 21, 19, 23, 25, 22, 20]

# 2. Afficher le nombre de températures enregistrées
nombre_temperatures = len(temperatures)
print(nombre_temperatures)                 # 7

# 3. Afficher la température du premier jour
print(temperatures[0])                     # 18

# 4. Afficher la température du dernier jour
#    -1 correspond au dernier élément
print(temperatures[-1])                    # 20

# 5. Afficher la température du troisième jour
#    Le troisième élément est à l'indice 2
print(temperatures[2])                     # 19

# 6. Afficher les températures des trois premiers jours
#    Les indices 0, 1 et 2 sont sélectionnés
print(temperatures[:3])                    # [18, 21, 19]

# 7. Afficher les températures des trois derniers jours
print(temperatures[-3:])                   # [25, 22, 20]

# 8. Afficher la température du jour le plus chaud
print(max(temperatures))                   # 25

# 9. Afficher la température du jour le plus froid
print(min(temperatures))                   # 18

# 10. Vérifier si les deux listes sont identiques
print([18, 21, 19] == [19, 21, 18])        # False