"""Grafiken zu P1 (aus ergebnisse/p1_klimabasis.json und _p1_hgt_reihen.npy)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

AUS = Path(__file__).resolve().parent.parent / "ergebnisse"
BLAU, ORANGE, INK, GRAU = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": GRAU, "axes.labelcolor": INK, "xtick.color": GRAU, "ytick.color": GRAU})
res = json.loads((AUS / "p1_klimabasis.json").read_text())
R = np.load(AUS / "_p1_hgt_reihen.npy", allow_pickle=True).item()
jahre = R.pop("jahre")
R["Linz Stadt"] = np.where(np.isin(jahre, [1971, 1973, 1974]), np.nan, R["Linz Stadt"])  # >5 % Fehltage

fig, ax = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={"width_ratios": [1, 1.25]})
a = ax[0]
namen = sorted(res, key=lambda k: res[k]["diff_prozent"])
for i, k in enumerate(namen):
    v = res[k]; A = v["HGT_A_1978_2007"]
    lo, hi = 100 * v["KI95_Kd"][0] / A, 100 * v["KI95_Kd"][1] / A
    a.plot([lo, hi], [i, i], color=BLAU, lw=2, alpha=.45)
    a.plot(v["diff_prozent"], i, "o", color=BLAU, ms=7)
    a.text(hi + 0.4, i, f"{v['diff_prozent']:.1f} %", va="center", color=INK, fontsize=9)
a.axvline(0, color=GRAU, lw=1)
a.set_yticks(range(len(namen)), namen)
a.set_xlim(-20, 3)
a.set_xlabel("Änderung HGT 20/12: 2008–2025 gegenüber Normbasis 1978–2007 [%]")
a.set_title("Alle 10 Stationen signifikant wärmer (Punkt: Mittel, Balken: 95-%-KI)", loc="left", fontsize=10)

b = ax[1]
idx = {k: 100 * R[k] / res[k]["HGT_A_1978_2007"] for k in R}
for k, s in idx.items():
    b.plot(jahre, s, color=GRAU, lw=.7, alpha=.35)
mittel = np.nanmean([s for k, s in idx.items() if "Sonnblick" not in k], axis=0)
glatt = np.convolve(mittel, np.ones(10) / 10, mode="valid")
b.plot(jahre, mittel, color=BLAU, lw=1.2, alpha=.6, label="Mittel 9 Tieflandstationen")
b.plot(jahre[9:], glatt, color=BLAU, lw=2.6, label="gleitendes 10-Jahres-Mittel")
b.plot(jahre, idx["Sonnblick (3109 m)"], color=ORANGE, lw=1.4, label="Sonnblick 3109 m (keine Stadtwärme)")
b.axvspan(1978, 2007, color=GRAU, alpha=.08)
b.text(1992.5, 124, "Klimabasis Energieausweis\n1978–2007 (OIB-RL 6)", ha="center", color=GRAU, fontsize=9)
b.axhline(100, color=GRAU, lw=1, ls=":")
b.set_ylim(70, 130)
b.set_ylabel("HGT 20/12, Index (Mittel 1978–2007 = 100)")
b.legend(frameon=False, loc="lower left", fontsize=9)
b.set_title("Heizgradtage 1961–2025, GeoSphere Austria, je Station", loc="left", fontsize=10)
fig.tight_layout()
fig.savefig(AUS / "p1_klimabasis.png", dpi=150)
print("ok")
