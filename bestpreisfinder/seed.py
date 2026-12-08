"""Demo-Daten (nur zum Testen). Echte Daten kommen aus Feeds: python import_feed.py feeds/x.csv"""
import csv, os
from db import connect
from import_feed import run
path = os.path.join(os.path.dirname(__file__), "feeds", "demo.csv")
with open(path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["title","brand","ean","price","shipping","url","shop","in_stock"])
    rows = [
     ["Bosch Professional GSB 18V-55 Schlagbohrmaschine","Bosch","3165140939181","129,00","0","https://shop-a.example/bosch-gsb","ShopA","1"],
     ["Bosch Professional GSB 18V-55 Schlagbohrmaschine","Bosch","3165140939181","119,90","4,95","https://shop-b.example/bosch-gsb","ShopB","1"],
     ["Makita DHP484 Akku-Schlagbohrschrauber","Makita","0088381799071","149,00","0","https://shop-a.example/makita","ShopA","1"],
     ["Einhell TE-CD 18 Akku-Bohrschrauber","Einhell","4006999338613","59,99","4,90","https://shop-c.example/einhell","ShopC","1"],
     ["Einhell TE-CD 18 Akku-Bohrschrauber","Einhell","4006999338613","54,50","6,90","https://shop-b.example/einhell","ShopB","0"],
    ]
    w.writerows(rows)
run(path)
