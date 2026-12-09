"""
P6-Bausteine: Wirkung einzelner Normannahmen (laut OIB-Erläuterungen 2025, Anhang „maßgeschneiderte
Nutzungsprofile“, Herleitung der ÖNORM-B-8110-5-Werte) in einer Monatsbilanz mit Ausnutzungsgrad.
  a) Innere Gewinne EFH 2,15 W/m²BGF = Geräte 1,99·0,8·0,8 + Personen 1,10·0,8
     ohne Doppelabschlag (Nutzbarkeit steckt bereits im Ausnutzungsgrad η): 1,99·0,8 + 1,10 bzw. 1,99 + 1,10
  b) Hygienischer Luftwechsel EFH 0,28 h⁻¹ (10 l/s, 24/7) vs. 0,20 (7 l/s „durchschnittlich“, 24/7)
  c) Flächenbezug BGF: Dämmstärke vergrößert BGF; OIB-„worst-case-EFH“ 10,30 × 10,00 m
  d) EPBD-Schwellen NWG: Nachrechnung der Herleitung (Erläuterungen 2025, S. 12)
Klima: Linz Stadt, Monatsmittel 1978–2007 (Basis Standortklima laut OIB), Strahlung Linz 2007–2025.
"""
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import energiemodell as em  # noqa: E402
from p1_klimabasis import GEB_ALT, GEB_SAN, solar_klima  # noqa: E402
from wetter_geosphere import tagesreihe  # noqa: E402

GEB_NEU = replace(GEB_ALT, bauteile=[replace(b, u=u) for b, u in zip(GEB_ALT.bauteile, [0.15, 0.10, 0.15])],
                  u_fenster=0.8, g_wert=0.5, du_wb=0.02)
r = tagesreihe(56, 1961, 2025)
y = np.array([int(d[:4]) for d in r["datum"]]); m = np.array([int(d[5:7]) - 1 for d in r["datum"]])
sel = (y >= 1978) & (y <= 2007)
te = np.array([np.nanmean(r["tl"][sel & (m == k)]) for k in range(12)])
NW = {"te": te[em.MONAT], "sol": solar_klima()}

geraete, personen = 2663 / 8760 / (122.27 * 1.25) * 1000, 70 / 51.10 / 1.25     # W/m²BGF brutto
QI = {"Norm (0,8·0,8 bzw. 0,8)": geraete * 0.64 + personen * 0.8,
      "ohne Nutzbarkeitsabschlag (nur 0,8 Effizienz)": geraete * 0.8 + personen,
      "physikalisch vollständig": geraete + personen}
NL = {"Norm 10 l/s, 24/7": 0.28, "7 l/s „durchschnittlich“, 24/7": 0.197, "OIB-Beispiel 7 l/s, 12 h": 0.10}
res = {"qi_W_m2": QI, "n_L": NL, "a": {}, "b": {}}
for g, geb in (("unsaniert", GEB_ALT), ("saniert", GEB_SAN), ("Neubau", GEB_NEU)):
    basis = em.energieausweis_monatsbilanz(geb, NW, qi=QI["Norm (0,8·0,8 bzw. 0,8)"], n_l=0.28)["HWB"]
    res["a"][g] = {k: em.energieausweis_monatsbilanz(geb, NW, qi=v, n_l=0.28)["HWB"] for k, v in QI.items()}
    res["b"][g] = {k: em.energieausweis_monatsbilanz(geb, NW, qi=QI["Norm (0,8·0,8 bzw. 0,8)"], n_l=v)["HWB"]
                   for k, v in NL.items()}
    print(f"{g:10s} HWB Norm {basis:6.1f} | qi: " + ", ".join(f"{v:6.1f} ({100*(v/basis-1):+.0f} %)" for v in res['a'][g].values())
          + " | n_L: " + ", ".join(f"{v:6.1f} ({100*(v/basis-1):+.0f} %)" for v in res['b'][g].values()))
print("qi [W/m²BGF]:", {k: round(v, 2) for k, v in QI.items()})

# c) Flächenbezug
res["c"] = {}
for d in (0.10, 0.16, 0.20, 0.30):
    f = (10.30 + 2 * d) * (10.00 + 2 * d) / (10.30 * 10.00)
    res["c"][f"{int(d*100)} cm"] = {"BGF_plus_prozent": 100 * (f - 1), "HWB_je_m2_minus_prozent": 100 * (1 - 1 / f)}
print("BGF-Effekt:", {k: f"+{v['BGF_plus_prozent']:.1f} % BGF / −{v['HWB_je_m2_minus_prozent']:.1f} % HWB" for k, v in res['c'].items()})

# d) EPBD-Schwellen
verbrauch, lc, hgt20, hgt22 = 54.0, 2.96, 2626, 3230
linie = verbrauch / (1 + 2.0 / lc)
mu_exakt = linie * 3400 / hgt20
d = {"Linie_aus_54": linie, "mu_exakt": mu_exakt, "OIB": {"mu": 43, "sigma": 16.7}}
for name, z in (("OIB-sigma (z=2,575)", 43 / 16.7), ("„99 % > 0“ korrekt (z=2,326)", norm.ppf(0.99))):
    s = 43 / z
    d[name] = {"sigma": s, "P84": 43 + norm.ppf(0.84) * s, "P74": 43 + norm.ppf(0.74) * s}
for e in (1.2, 1.4):
    mu = 43 / e; s = mu / norm.ppf(0.99)
    d[f"Endenergie→Nutzwärme e={e}"] = {"mu": mu, "P84": mu + norm.ppf(0.84) * s, "P74": mu + norm.ppf(0.74) * s}
res["d"] = d
print(json.dumps(d, indent=1, default=lambda x: round(float(x), 2)))
Path(__file__).resolve().parent.parent.joinpath("ergebnisse", "p6_profil_flaeche.json").write_text(
    json.dumps(res, indent=1, ensure_ascii=False, default=float))
