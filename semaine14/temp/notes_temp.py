import csv


with open('notes_temp.csv', mode='r', encoding='utf-8') as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        print(ligne)

noms_eleves = ["kiki", "mimi"]
notes_eleves = [[10,20], [30,40]]


with open("notes_eleves_temp.csv", "w" , newline="", encoding = "utf-8" ) as file:
    writer = csv.writer(file)
    writer.writerow(noms_eleves)
    for note in notes_eleves:
        writer.writerow(note)





