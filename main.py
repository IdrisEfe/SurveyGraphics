import subprocess
from arraying import DataBase
from plot import Graph
from typing import Dict

DB_PATH = "database.csv"

def import_database():
    subprocess.Popen("python download_sheets.py", shell=True)

def getRates(index: int, yes = True) -> Dict: 
    db = DataBase(DB_PATH)
    if yes:
        tmp_wanted = db.get_yes_by_column_index(index)
    else:
        tmp_wanted = db.get_no_by_column_index(index)
    rates = db.getGenderRates(tmp_wanted)
    return rates

def plot(database: list):
    gph = Graph(database=database)
    rects_s = gph.axing()

    gph.ax.set_ylabel("Oranlar")
    gph.ax.set_xlabel("Seçimler")
    gph.ax.set_title("Cinsiyetlere Göre Kitap Kaybetme")

    gph.ticking()
    gph.addLegend()
    for rects in rects_s:
        gph.autolabel(rects)

    gph.tight_layout()
    gph.show()

def main():
    import_database()
    yes_rates = getRates(1, True)
    no_rates = getRates(1, False)

    plotInput = {
        "Labels" : ["Evet", "Hayır"],
        "Kız" : [yes_rates["Kız"], no_rates["Kız"]],
        "Erkek" : [yes_rates["Erkek"], no_rates["Erkek"]]
    }

    plot(plotInput)

if __name__ == "__main__":
    main()