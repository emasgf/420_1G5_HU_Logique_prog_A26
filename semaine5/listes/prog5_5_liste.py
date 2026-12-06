def modifier_sans_effet(nums_liste):
    nums_liste2 = nums_liste.copy()
    nums_liste2.append(9900)
    return nums_liste2

nums = [1, 2, 3]
print("Avant :", nums)

nouvelle = modifier_sans_effet(nums)
print("Après  :", nums)
print("Nouvelle liste :", nouvelle)