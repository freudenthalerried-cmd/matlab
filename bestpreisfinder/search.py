"""Suche + Chat-Logik: freie Eingabe ("Bohrmaschine unter 80 Euro") -> Suchfilter -> bestes Angebot je Produkt."""
import re
from db import connect

PRICE_RE = re.compile(r"(?:unter|max\.?|maximal|bis|höchstens)\s*(\d+(?:[.,]\d+)?)\s*(?:€|eur|euro)?", re.I)
STOP = {"ich","suche","möchte","will","einen","eine","ein","den","die","das","und","mit","für","fuer","nach",
        "bitte","zeig","zeige","finde","mir","günstig","guenstig","preis","preise","von","der","dem","im"}

def parse(text):
    max_price = None
    m = PRICE_RE.search(text)
    if m:
        max_price = float(m.group(1).replace(",", "."))
        text = PRICE_RE.sub(" ", text)
    tokens = [t for t in re.findall(r"[\wäöüß-]+", text.lower()) if t not in STOP and len(t) > 1]
    return {"terms": tokens, "max_price": max_price}

def search(q, max_price=None, limit=20):
    """q: Freitext. Gibt je Produkt das günstigste Angebot (Preis + Versand) zurück."""
    con = connect()
    terms = parse(q)["terms"] if isinstance(q, str) else q
    if isinstance(q, str) and max_price is None:
        max_price = parse(q)["max_price"]
    # LIKE statt FTS: findet auch Komposita ("Bohrmaschine" -> "Schlagbohrmaschine")
    sql = """
    SELECT p.id, p.title, p.brand, p.category, p.image,
           o.id AS offer_id, o.shop, o.price, o.shipping, o.in_stock,
           ROUND(o.price + o.shipping, 2) AS total
    FROM offers o JOIN products p ON p.id = o.product_id
    WHERE o.in_stock = 1 {fts_clause} {price_clause}
    ORDER BY total ASC LIMIT ?"""
    params, fts_clause, price_clause = [], "", ""
    for t in terms:
        fts_clause += " AND (p.title LIKE ? OR p.brand LIKE ? OR p.category LIKE ?)"
        params += [f"%{t}%"] * 3
    if max_price is not None:
        price_clause = "AND (o.price + o.shipping) <= ?"
        params.append(max_price)
    rows = con.execute(sql.format(fts_clause=fts_clause, price_clause=price_clause), params + [limit * 5]).fetchall()
    seen, out = set(), []
    for r in rows:             # erstes Vorkommen = günstigstes Angebot des Produkts
        if r["id"] in seen: continue
        seen.add(r["id"]); out.append(dict(r))
        if len(out) >= limit: break
    for item in out:           # Vergleich: alle Shops zu diesem Produkt
        item["offers"] = [dict(x) for x in con.execute(
            "SELECT id AS offer_id, shop, price, shipping, ROUND(price+shipping, 2) AS total FROM offers "
            "WHERE product_id=? AND in_stock=1 ORDER BY total", (item["id"],)).fetchall()]
    return out

def chat_reply(text):
    p = parse(text)
    if not p["terms"]:
        return {"text": "Was suchst du? Z. B.: **Bohrmaschine unter 80 €**", "results": []}
    res = search(p["terms"], p["max_price"])
    if not res:
        return {"text": f"Leider nichts gefunden zu **{' '.join(p['terms'])}**"
                        + (f" bis {p['max_price']:.0f} €" if p["max_price"] else "") + ".", "results": []}
    best = res[0]
    return {"text": f"Günstigstes Angebot: **{best['title']}** ab **{best['total']:.2f} €** bei {best['shop']}. "
                    f"{len(res)} Treffer:", "results": res}
