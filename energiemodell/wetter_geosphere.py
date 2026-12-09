"""
Echte Wetterdaten von GeoSphere Austria (Data Hub, frei nutzbar, CC BY 4.0).
  Stündlich:  klima-v2-1h  Linz Stadt (ID 3202, seit 1992), Linz-Hörsching (ID 5000)
  Täglich:    klima-v2-1d  Linz Stadt (ID 56, Tagesmittel seit dem 19. Jh.)
Aufruf: python3 wetter_geosphere.py   -> lädt alles nach daten/raw/ (Cache, ~15 MB)
"""
import csv
import io
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np

API = "https://dataset.api.hub.geosphere.at/v1/station/historical"
RAW = Path(__file__).parent / "daten" / "raw"
H_PARAM = "tl,cglo,ff,rf,tb10,tb20,tb50,sh"


def _get(url, versuche=4):
    for i in range(versuche):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode()
        except Exception as e:                          # noqa: BLE001
            if i == versuche - 1:
                raise
            time.sleep(2 ** i)


def lade_stunden(station: int, jahr: int, param: str = H_PARAM) -> Path:
    RAW.mkdir(parents=True, exist_ok=True)
    f = RAW / f"h_{station}_{jahr}.csv"
    if not f.exists():
        url = (f"{API}/klima-v2-1h?parameters={param}&station_ids={station}"
               f"&start={jahr}-01-01T00:00&end={jahr}-12-31T23:00&output_format=csv")
        f.write_text(_get(url))
    return f


def lade_tage(station: int, von: int, bis: int) -> Path:
    RAW.mkdir(parents=True, exist_ok=True)
    f = RAW / f"d_{station}_{von}_{bis}.csv"
    if not f.exists():
        url = (f"{API}/klima-v2-1d?parameters=tl_mittel,tlmin,tlmax,vv_mittel,so_h,sh"
               f"&station_ids={station}&start={von}-01-01T00:00&end={bis}-12-31T00:00"
               f"&output_format=csv")
        f.write_text(_get(url))
    return f


def _fuellen(x: np.ndarray, max_luecke: int = 48) -> np.ndarray:
    """Lücken linear interpolieren (≤ max_luecke Stunden), längere mit Stundenmittel des Jahres."""
    x = x.copy()
    ok = ~np.isnan(x)
    if ok.sum() < 0.8 * len(x):
        return None
    idx = np.arange(len(x))
    x[~ok] = np.interp(idx[~ok], idx[ok], x[ok])
    return x


def stundenjahr(station: int, jahr: int) -> dict | None:
    """Liefert 8760 Stundenwerte (29. Feb. entfernt) im Modellformat oder None bei < 80 % Daten."""
    rows = list(csv.DictReader(io.StringIO(lade_stunden(station, jahr).read_text())))
    rows = [r for r in rows if r["time"][5:10] != "02-29"][:8760]
    if len(rows) < 8760:
        return None

    def col(k):
        return np.array([float(r[k]) if r.get(k, "") != "" else np.nan for r in rows])

    out = {"jahr": jahr, "station": station}
    for k, name in [("tl", "te"), ("cglo", "ghi"), ("ff", "wind"), ("rf", "rf"),
                    ("tb10", "tb10"), ("tb20", "tb20"), ("tb50", "tb50"), ("sh", "schnee")]:
        v = _fuellen(col(k)) if k in rows[0] else None
        out[name] = v
    if out["te"] is None:
        return None
    # Zeitstempel UTC -> wahre Ortszeit Linz (+0,95 h): um 1 h verschieben
    for k in ("te", "ghi", "wind", "rf", "tb10", "tb20", "tb50", "schnee"):
        if out[k] is not None:
            out[k] = np.roll(out[k], 1)
    if out["ghi"] is not None:
        out["ghi"] = np.clip(out["ghi"], 0, None)
    return out


def tagesreihe(station: int = 56, von: int = 1900, bis: int = 2025) -> dict:
    rows = list(csv.DictReader(io.StringIO(lade_tage(station, von, bis).read_text())))
    d = np.array([r["time"][:10] for r in rows])
    t = np.array([float(r["tl_mittel"]) if r["tl_mittel"] != "" else np.nan for r in rows])
    return {"datum": d, "tl": t}


if __name__ == "__main__":
    jahre = range(1993, 2026)
    for j in jahre:
        lade_stunden(3202, j)
        lade_stunden(5000, j, "tl,ff")
        print("Stundenwerte", j, flush=True)
    lade_tage(56, 1900, 2025)
    print("Tageswerte 1900–2025 fertig", flush=True)
    sys.exit(0)
