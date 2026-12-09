"""Importiert Produkt-CSV-Feeds (Awin, Tradedoubler, Shop-Exporte, Google-Shopping-Format).
Nutzung: python import_feed.py feeds/datei.csv [Shopname]
Zuordnung gleicher Produkte über EAN/GTIN, sonst normalisierten Titel."""
import csv, re, sys
from db import connect
from affiliate import build

COLS = {  # interne Spalte -> mögliche Feed-Spaltennamen
 "title": ["title","product_name","name","produktname"],
 "ean": ["ean","gtin","ean13","product_gtin"],
 "brand": ["brand","brand_name","marke","hersteller"],
 "category": ["category","merchant_category","category_name","google_product_category","kategorie"],
 "price": ["price","search_price","store_price","preis"],
 "shipping": ["shipping","delivery_cost","versand","shipping_cost"],
 "url": ["url","link","merchant_deep_link","product_url"],
 "affiliate_url": ["affiliate_url","aw_deep_link","tracking_url","deeplink"],
 "image": ["image","image_link","merchant_image_url","image_url","aw_image_url"],
 "shop": ["shop","merchant_name","program_name","haendler"],
 "in_stock": ["in_stock","availability","stock_status"],
}

def num(v):
    v = re.sub(r"[^\d,.\-]", "", v or "")
    if "," in v and "." in v: v = v.replace(".", "").replace(",", ".")
    else: v = v.replace(",", ".")
    try: return float(v)
    except ValueError: return None

def norm(t): return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

def pick(row, key):
    for c in COLS[key]:
        if row.get(c): return row[c].strip()
    return ""

def run(path, shop_default=None):
    con = connect(); n = 0
    with open(path, newline="", encoding="utf-8-sig") as f:
        sample = f.read(4096); f.seek(0)
        rd = csv.DictReader(f, dialect=csv.Sniffer().sniff(sample, ";,\t|"))
        rd.fieldnames = [h.strip().lower() for h in rd.fieldnames]
        for r in rd:
            title, price = pick(r, "title"), num(pick(r, "price"))
            url, shop = pick(r, "url"), pick(r, "shop") or shop_default
            if not (title and price and url and shop): continue
            ean = pick(r, "ean") or None
            key = norm(f"{pick(r,'brand')} {title}")
            row = con.execute("SELECT id FROM products WHERE ean=? OR key=?", (ean, key)).fetchone()
            if row: pid = row["id"]
            else:
                pid = con.execute("INSERT INTO products(ean,key,title,brand,category,image) VALUES(?,?,?,?,?,?)",
                    (ean, key, title, pick(r,"brand"), pick(r,"category"), pick(r,"image"))).lastrowid
            stock = pick(r, "in_stock").lower() not in ("0","false","out of stock","nicht lieferbar")
            old = con.execute("SELECT id,price FROM offers WHERE product_id=? AND shop=?", (pid, shop)).fetchone()
            con.execute("""INSERT INTO offers(product_id,shop,price,shipping,url,affiliate_url,in_stock)
                VALUES(?,?,?,?,?,?,?) ON CONFLICT(product_id,shop) DO UPDATE SET price=excluded.price,
                shipping=excluded.shipping,url=excluded.url,affiliate_url=excluded.affiliate_url,
                in_stock=excluded.in_stock,updated=CURRENT_TIMESTAMP""",
                (pid, shop, price, num(pick(r,"shipping")) or 0, url, build(url, pick(r,"affiliate_url")), int(stock)))
            if not old or old["price"] != price:
                oid = con.execute("SELECT id FROM offers WHERE product_id=? AND shop=?", (pid, shop)).fetchone()["id"]
                con.execute("INSERT INTO price_history(offer_id,price) VALUES(?,?)", (oid, price))
            n += 1
    con.commit(); print(f"{n} Angebote importiert aus {path}")

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
