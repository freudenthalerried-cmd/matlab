"""
P6-Baustein: Saisonalität des österreichischen Stroms vs. Jahresmittel-Konversionsfaktor (OIB-RL 6 2025).
Daten: Energy-Charts (Fraunhofer ISE), public_power, country=at, 15-min, 2023 und 2024 (CC BY 4.0).
Bewertung wie im OIB-Verfahren (Erläuterungen 2025, S. 14): Netto-Importe gelten als fossil gedeckt.
Kennzahl je Monat: fossiler Anteil an der Last = (Erdgas + Netto-Import) / Last.
Gewichtung mit dem Heizstrom-Profil einer Wärmepumpe, Näherung: monatliche HGT 20/12 Linz desselben Jahres.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from wetter_geosphere import tagesreihe  # noqa: E402

SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("daten/raw")
out = {}
for jahr in (2023, 2024):
    d = json.loads((SRC / f"pp_{jahr}.json").read_text())
    t = np.array(d["unix_seconds"])
    mon = np.array([datetime.fromtimestamp(x, tz=timezone.utc).month - 1 for x in t])
    P = {p["name"]: np.array([np.nan if v is None else v for v in p["data"]], float) for p in d["production_types"]}
    last, gas, cbet = P["Load"], P["Fossil gas"], P["Cross border electricity trading"]
    imp = np.maximum(cbet, 0)            # positive Werte = Import (Vorzeichen geprüft: Jahressumme siehe Ausgabe)
    m_last = np.array([np.nansum(last[mon == m]) for m in range(12)])
    m_fos = np.array([np.nansum(gas[mon == m] + imp[mon == m]) for m in range(12)])
    anteil = m_fos / m_last
    r = tagesreihe(56, jahr, jahr)
    tl = r["tl"]; mm = np.array([int(x[5:7]) - 1 for x in r["datum"]])
    hgt = np.array([np.nansum(np.where(tl[mm == m] < 12, 20 - tl[mm == m], 0)) for m in range(12)])
    jahresmittel = m_fos.sum() / m_last.sum()
    wp_gewichtet = (anteil * hgt).sum() / hgt.sum()
    out[jahr] = {"fossil_anteil_monat_prozent": (100 * anteil).round(1).tolist(),
                 "jahresmittel_prozent": 100 * jahresmittel, "wp_gewichtet_prozent": 100 * wp_gewichtet,
                 "verhaeltnis": wp_gewichtet / jahresmittel,
                 "netto_import_TWh": float(np.nansum(cbet) / 4 / 1e6), "last_TWh": float(m_last.sum() / 4 / 1e6),
                 "hgt_monat": hgt.round(0).tolist()}
    print(jahr, "fossil+Import an Last je Monat [%]:", (100 * anteil).round(0).astype(int).tolist())
    print(f"   Jahresmittel {100*jahresmittel:.1f} %, WP-gewichtet {100*wp_gewichtet:.1f} %, Faktor {wp_gewichtet/jahresmittel:.2f},"
          f" Saldo CBET {out[jahr]['netto_import_TWh']:.2f} TWh, Last {out[jahr]['last_TWh']:.1f} TWh")
Path(__file__).resolve().parent.parent.joinpath("ergebnisse", "p6_strom_saison.json").write_text(json.dumps(out, indent=1))
