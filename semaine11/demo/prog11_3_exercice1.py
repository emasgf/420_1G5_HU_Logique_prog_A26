import datetime as dt

def jours_avant_date_future (date_future):
    date_aujourdhui = dt.date.today()
    differance = date_future - date_aujourdhui
    nb_jours_avant_date_future = differance.days
    return nb_jours_avant_date_future

if __name__ == "__main__":
    date_noel = dt.date(2026, 12, 25)
    date_noel_str = date_noel.strftime("%Y/%m/%d") # formater une date

    nb_jours_avant_noel = jours_avant_date_future(date_noel)
    print(nb_jours_avant_noel)
    print(f"il reste {nb_jours_avant_noel} jours avant {date_noel_str} ")