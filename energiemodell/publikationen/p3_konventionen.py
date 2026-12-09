"""
P3 – Rechenkonventionen 20/12 (bis 2015, ab 2025) vs. 22/14 (2019, 2023): Wirkung auf HGT und HWB.
HGT_θi/θg = Σ (θi − θm) über Tage mit θm < θg; Messdaten 2008–2025, 10 Stationen.
HWB: Monatsbilanz mit θi = 20 bzw. 22 °C (Heizgrenze wirkt in der Monatsbilanz über den Ausnutzungsgrad).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import energiemodell as em  # noqa: E402
from p1_klimabasis import GEB_ALT, GEB_SAN, STATIONEN, solar_klima  # noqa: E402
from wetter_geosphere import tagesreihe  # noqa: E402

sol = solar_klima()
out = {}
for sid, name in STATIONEN.items():
    r = tagesreihe(sid, 1961, 2025)
    y = np.array([int(d[:4]) for d in r["datum"]]); m = np.array([int(d[5:7]) - 1 for d in r["datum"]])
    t = r["tl"]; sel = (y >= 2008) & (y <= 2025)
    hgt = lambda ti, tg: np.nansum(np.where(t[sel] < tg, ti - t[sel], 0)) / 18
    te_m = np.array([np.nanmean(t[sel & (m == k)]) for k in range(12)])
    nw = {"te": te_m[em.MONAT], "sol": sol}
    h = {g: {ti: em.energieausweis_monatsbilanz(geb, nw, theta_i=ti)["HWB"] for ti in (20, 22)}
         for g, geb in (("unsaniert", GEB_ALT), ("saniert", GEB_SAN))}
    out[name] = {"HGT20_12": hgt(20, 12), "HGT22_14": hgt(22, 14),
                 "HGT_verh": hgt(22, 14) / hgt(20, 12),
                 "HWB_unsan_20": h["unsaniert"][20], "HWB_unsan_22": h["unsaniert"][22],
                 "HWB_san_20": h["saniert"][20], "HWB_san_22": h["saniert"][22]}
    o = out[name]
    print(f"{name:20s} HGT 20/12 {o['HGT20_12']:5.0f}  22/14 {o['HGT22_14']:5.0f}  +{100*(o['HGT_verh']-1):4.1f} %   "
          f"HWB unsan {o['HWB_unsan_20']:5.1f}->{o['HWB_unsan_22']:5.1f} (+{100*(o['HWB_unsan_22']/o['HWB_unsan_20']-1):4.1f} %)  "
          f"san {o['HWB_san_20']:4.1f}->{o['HWB_san_22']:4.1f} (+{100*(o['HWB_san_22']/o['HWB_san_20']-1):4.1f} %)")
Path(__file__).resolve().parent.parent.joinpath("ergebnisse", "p3_konventionen.json").write_text(
    json.dumps(out, indent=1, ensure_ascii=False, default=float))
