import csv
import json


noms_eleves = ["kiki", "mimi"]
notes_eleves = [[10,20], [30,40]]


with open("c:/temp/notes_temp2.csv", "w" , newline="", encoding = "utf-8" ) as file:
    writer = csv.writer(file)
    writer.writerow(noms_eleves)
    for note in notes_eleves:
        writer.writerow(note)


with open('c:/temp/notes_temp2.csv', mode='r', encoding='utf-8') as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        print(ligne)



with open('../Temp2/etudiants.json', mode='r') as f:
    notes_dict2 = json.load(f)
    print(notes_dict2)

