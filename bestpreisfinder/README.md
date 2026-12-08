# Bestpreisfinder

Preisdatenbank + Chat-Suche + Affiliate-Links. Keine Abhängigkeiten (Python 3.10+).

## Starten
```bash
cd bestpreisfinder
python seed.py          # Demo-Daten laden (optional)
python server.py        # http://localhost:8000
```

## Echte Daten importieren
Händler-/Netzwerk-Feeds (CSV) z. B. aus Awin, Tradedoubler, Shop-Exporten:
```bash
python import_feed.py feeds/awin_shop.csv "Shopname"
```
Spaltennamen werden automatisch erkannt (siehe `import_feed.py`). Produkte werden über EAN oder normalisierten Titel zusammengeführt, je Shop gibt es ein Angebot mit Preis-Historie.

## Affiliate-Links (Umgebungsvariablen, nie ins Repo)
- `AMAZON_TAG` – Partner-Tag für amazon.*-Links
- `AWIN_AFFID` + `AWIN_SHOPS="shop.at=12345,shop2.de=678"` – Awin-Tracking

Feed-eigene Tracking-Links (`affiliate_url`) haben Vorrang.
Klicks laufen über `/go/<offer_id>` und werden in `clicks` gezählt.

## Hinweise
- „Alle Produkte im Internet“ ist nicht realistisch: Die Basis sind Partner-Feeds und Shop-APIs. Scraping verstößt meist gegen AGB.
- Affiliate-Kennzeichnung ist Pflicht (Ausgabe enthält den Hinweis).
