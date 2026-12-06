import datetime as dt

def jours_avant_date_future(date_future:dt.datetime.date) -> None:
    # date_future - date d'aujourd,Hui
    date_aujourdhui = dt.date.today()

    difference = date_future - date_aujourdhui

    nb_jour_avant_date_future = difference.days

    return nb_jour_avant_date_future

if __name__ == "__main__":
    date_noel = dt.date(2025, 12, 25)

    nb_jours_avant_noel = jours_avant_date_future(date_future=date_noel)
    date_noel_str = date_noel.strftime("%d/%m/%Y")
    print(f"Il reste {nb_jours_avant_noel} jours avant le {date_noel_str}.")


