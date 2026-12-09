"""
Demo: Einfamilienhaus Baujahr 1975, 140 m² BGF, Gaskessel.
Ablauf
  1. „Wahrheit“: verstecktes Gebäude + echtes Nutzerverhalten (inkl. Urlaub, den das Modell
     NICHT kennt) erzeugt Gasabrechnungen für Jahr 1 und Jahr 2 (mit 2 % Messrauschen).
  2. Energieausweis-Methode (Normnutzung, Katalog-U-Werte, Normklima).
  3. Kalibriertes Stundenmodell: Jahr 1 kalibrieren, Jahr 2 blind vorhersagen.
  4. Sanierung (Fassade 16 cm + Fenster) – Einsparprognose Ausweis vs. kalibriert vs. Wahrheit.
  5. Wärmepumpe nach Sanierung: stündliche JAZ statt Pauschalwert.
Ergebnis: ergebnisse/*.png, ergebnisse/ergebnisse.json
"""
import json
import time
from dataclasses import replace
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import energiemodell as em

OUT = Path(__file__).parent / "ergebnisse"
OUT.mkdir(exist_ok=True)
T0 = time.time()


def log(s):
    print(f"[{time.time() - T0:6.1f}s] {s}", flush=True)


# ------------------------------------------------------------------ Szenario
geb = em.Gebaeude()                                    # Katalogwerte (so sieht's der Ausweis)
w1, w2 = em.wetter_synthetisch(2024), em.wetter_synthetisch(2025)
wn = em.wetter_synthetisch(0, rauschen=False)          # Normjahr

WAHR = {"k_U": 0.80, "n0": 0.28, "theta": 20.0, "eta_h": 0.76, "q_ww": 6.0}
nutz_wahr = em.Nutzung(personen=3, absenkung_k=3.0, urlaub_tage=tuple(range(40, 50)),
                       qi_faktor=1.15)
nutz_modell = em.Nutzung(personen=3, absenkung_k=3.0)  # Fragebogen: kennt Urlaub nicht

rng = np.random.default_rng(7)
mess1 = em.simuliere(geb, w1, WAHR, nutz_wahr)["E_monat"][0] * rng.normal(1, 0.02, 12)
wahr2 = em.simuliere(geb, w2, WAHR, nutz_wahr)["E_monat"][0]
log(f"Wahrheit Jahr 1: {mess1.sum():,.0f} kWh, Jahr 2: {wahr2.sum():,.0f} kWh")

# ------------------------------------------------------------------ Methode A
ea = em.energieausweis_monatsbilanz(geb, wn)
log(f"Energieausweis: HWB {ea['HWB']:.0f}, HEB {ea['HEB']:.0f} kWh/m²a -> {ea['E_jahr']:,.0f} kWh")

# ------------------------------------------------------------------ Methode B
kal = em.kalibriere(geb, w1, nutz_modell, mess1, log=log)
post = kal["posterior"]
sub = post[rng.choice(len(post), 400, replace=False)]
P = dict(zip(em.PARAM, sub.T))
s1 = em.simuliere(geb, w1, P, nutz_modell)
s2 = em.simuliere(geb, w2, P, nutz_modell)
e1_map = em.simuliere(geb, w1, dict(zip(em.PARAM, kal["map"])), nutz_modell)["E_monat"][0]
log("Ensemble Jahr 1/2 gerechnet")

# Witterungsbereinigung des Ausweises zum Vergleich (Heizgradtage 20/12)
def hgt(w, ti=20, hg=12):
    tm = w["te"].reshape(365, 24).mean(1)
    return np.where(tm < hg, ti - tm, 0).sum()

# ------------------------------------------------------------------ Sanierung
geb_san = replace(geb, bauteile=[
    em.Bauteil("Außenwand + 16 cm EPS", 165.0, 1 / (1 / (1.20 * 1) + 0.16 / 0.035), 1.0, True),
    *geb.bauteile[1:]], u_fenster=0.9, g_wert=0.52, du_wb=0.05, wb_bestand=False)
# Hinweis: U_neu = 1/(1/U_alt + d/λ) – der alte Wandwiderstand bleibt unsicher (k_U wirkt weiter)
ea_san = em.energieausweis_monatsbilanz(geb_san, wn)
P_san = dict(P, n0=P["n0"] * 0.7)                      # dichtere Fenster: −30 % Luftwechsel
s2_san = em.simuliere(geb_san, w2, P_san, nutz_modell)
wahr_san = em.simuliere(geb_san, w2, dict(WAHR, n0=WAHR["n0"] * 0.7), nutz_wahr)["E_monat"][0]
log("Sanierung gerechnet")

# U-Wert der sanierten Wand hängt bei Bestandsfaktor k_U nichtlinear ab -> exakt nachrechnen
def u_san(k):
    return 1 / (1 / (1.20 * k) + 0.16 / 0.035)

# ------------------------------------------------------------------ Wärmepumpe
p_map = dict(zip(em.PARAM, kal["map"]))
qh_h = em.heizlast_stuendlich(geb_san, w2, dict(p_map, n0=p_map["n0"] * 0.7), nutz_modell)
an = em.heizbetrieb(w2["te"])
wp55 = em.waermepumpe_jaz(w2["te"], qh_h, an, vl_norm=55)
wp45 = em.waermepumpe_jaz(w2["te"], qh_h, an, vl_norm=45)
wp70 = em.waermepumpe_jaz(w2["te"], em.heizlast_stuendlich(geb, w2, p_map, nutz_modell),
                          an, vl_norm=70)
log(f"WP JAZ: saniert VL55 {wp55['JAZ']:.2f}, VL45 {wp45['JAZ']:.2f}, unsaniert VL70 {wp70['JAZ']:.2f}")


# ------------------------------------------------------------------ Kennzahlen
def q(a, p):
    return float(np.percentile(a, p))


E2 = s2["E_jahr"]
spar_mod = s2["E_jahr"] - s2_san["E_jahr"]
res = {
    "wahr_param": WAHR,
    "map": dict(zip(em.PARAM, map(float, kal["map"]))),
    "posterior_mittel": dict(zip(em.PARAM, map(float, post.mean(0)))),
    "posterior_sd": dict(zip(em.PARAM, map(float, post.std(0)))),
    "prior_sd": dict(zip(em.PARAM, map(float, em.PRIOR_SD))),
    "korrelation": np.corrcoef(post.T).round(2).tolist(),
    "mcmc_akzeptanz": float(kal["akzeptanz"]),
    "ausweis": {"H_T": ea["H_T"], "H_V": ea["H_V"], "tau_h": ea["tau_h"], "HWB": ea["HWB"],
                "HEB": ea["HEB"], "E_jahr": ea["E_jahr"], "eta_monat": ea["eta"].round(3).tolist()},
    "jahr1": {"messung": float(mess1.sum()), "modell_p50": q(s1["E_jahr"], 50),
              "ashrae14_map": em.ashrae14(e1_map, mess1, p=len(em.PARAM)),
              "ashrae14_ausweis": em.ashrae14(ea["E_monat"], mess1, p=0)},
    "jahr2": {"wahrheit": float(wahr2.sum()), "ausweis": ea["E_jahr"],
              "ausweis_witterungsbereinigt": ea["E_jahr"] * hgt(w2) / hgt(wn),
              "modell_p05": q(E2, 5), "modell_p50": q(E2, 50), "modell_p95": q(E2, 95)},
    "sanierung": {"ausweis_E_vorher": ea["E_jahr"], "ausweis_E_nachher": ea_san["E_jahr"],
                  "ausweis_ersparnis": ea["E_jahr"] - ea_san["E_jahr"],
                  "modell_ersparnis_p05": q(spar_mod, 5), "modell_ersparnis_p50": q(spar_mod, 50),
                  "modell_ersparnis_p95": q(spar_mod, 95),
                  "wahre_ersparnis": float(wahr2.sum() - wahr_san.sum()),
                  "u_wand_neu_katalog": u_san(1.0), "u_wand_neu_wahr": u_san(WAHR["k_U"])},
    "waermepumpe": {"JAZ_saniert_VL55": wp55["JAZ"], "JAZ_saniert_VL45": wp45["JAZ"],
                    "JAZ_unsaniert_VL70": wp70["JAZ"], "W_el_saniert_VL55_kWh": wp55["W_el"],
                    "Q_h_saniert_kWh": float(qh_h.sum() / 1000)},
    "hgt_norm": float(hgt(wn)), "hgt_j1": float(hgt(w1)), "hgt_j2": float(hgt(w2)),
}
(OUT / "ergebnisse.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
log("ergebnisse.json geschrieben")

# ------------------------------------------------------------------ Diagramme
BLAU, ORANGE, TINTE, GRAU = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "axes.labelcolor": TINTE, "xtick.color": GRAU,
                     "ytick.color": GRAU, "axes.grid": True, "grid.color": "#eeeeee",
                     "grid.linewidth": 0.8, "axes.axisbelow": True})
mon = ["Jän", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
x = np.arange(12)
fig, ax = plt.subplots(2, 2, figsize=(12, 8.2), dpi=150)
fig.suptitle("Energieausweis vs. kalibriertes Stundenmodell – EFH 1975, 140 m² BGF "
             "(synthetische Testdaten)", fontsize=12, color=TINTE, x=0.01, ha="left")

# (1) Monatswerte Jahr 1
a = ax[0, 0]
lo, med, hi = (np.percentile(s1["E_monat"], p, axis=0) for p in (5, 50, 95))
a.fill_between(x, lo, hi, color=BLAU, alpha=0.18, lw=0)
a.plot(x, med, color=BLAU, lw=2, label="Kalibriertes Modell (Median, 90 %-Band)")
a.plot(x, ea["E_monat"], color=ORANGE, lw=2, label="Energieausweis (Normnutzung)")
a.plot(x, mess1, "o", color=TINTE, ms=6, mec="white", mew=1.5, label="Gasabrechnung (Messung)")
a.set_xticks(x, mon)
a.set_ylabel("Endenergie Gas [kWh/Monat]")
a.set_title("1  Kalibrierjahr: Monatswerte", loc="left", fontsize=10.5)
a.legend(frameon=False, fontsize=8.5)

# (2) Validierung Jahr 2
a = ax[0, 1]
labels = ["Energieausweis", "Ausweis\nwitterungsber.", "Kalibr. Modell\n(Prognose)", "Wahrheit"]
vals = [ea["E_jahr"], res["jahr2"]["ausweis_witterungsbereinigt"], res["jahr2"]["modell_p50"],
        wahr2.sum()]
cols = [ORANGE, ORANGE, BLAU, TINTE]
bars = a.bar(range(4), vals, color=cols, width=0.55, edgecolor="white", linewidth=2)
bars[1].set_alpha(0.55)
a.errorbar(2, res["jahr2"]["modell_p50"],
           yerr=[[res["jahr2"]["modell_p50"] - res["jahr2"]["modell_p05"]],
                 [res["jahr2"]["modell_p95"] - res["jahr2"]["modell_p50"]]],
           color=TINTE, capsize=6, lw=1.5)
for i, v in enumerate(vals):
    dev = (v / wahr2.sum() - 1) * 100
    top = res["jahr2"]["modell_p95"] if i == 2 else v
    a.text(i, top + 600, f"{v:,.0f}".replace(",", ".") + (f"\n{dev:+.0f} %" if i < 3 else ""),
           ha="center", va="bottom", fontsize=8.5, color=TINTE)
a.set_xticks(range(4), labels, fontsize=8.5)
a.set_ylabel("Endenergie Jahr 2 [kWh/a]")
a.set_ylim(0, max(vals) * 1.25)
a.set_title("2  Blindprognose Folgejahr (anderes Wetter)", loc="left", fontsize=10.5)

# (3) Sanierungsersparnis
a = ax[1, 0]
sv = [res["sanierung"]["ausweis_ersparnis"], res["sanierung"]["modell_ersparnis_p50"],
      res["sanierung"]["wahre_ersparnis"]]
bars = a.bar(range(3), sv, color=[ORANGE, BLAU, TINTE], width=0.55, edgecolor="white", linewidth=2)
a.errorbar(1, sv[1], yerr=[[sv[1] - res["sanierung"]["modell_ersparnis_p05"]],
                           [res["sanierung"]["modell_ersparnis_p95"] - sv[1]]],
           color=TINTE, capsize=6, lw=1.5)
for i, v in enumerate(sv):
    top = res["sanierung"]["modell_ersparnis_p95"] if i == 1 else v
    a.text(i, top + 400, f"{v:,.0f}".replace(",", ".") + " kWh/a", ha="center", fontsize=8.5)
a.set_xticks(range(3), ["Energieausweis", "Kalibriertes Modell", "Wahrheit"], fontsize=8.5)
a.set_ylabel("Einsparung [kWh Gas/a]")
a.set_ylim(0, max(sv) * 1.25)
a.set_title("3  Fassade 16 cm + neue Fenster: Einsparprognose", loc="left", fontsize=10.5)

# (4) Posterior k_U vs eta_h
a = ax[1, 1]
a.scatter(post[:, 0], post[:, 3], s=4, color=BLAU, alpha=0.25, lw=0, label="Posterior-Stichprobe")
a.plot(WAHR["k_U"], WAHR["eta_h"], marker="*", ms=16, color=TINTE, mec="white", mew=1.5,
       ls="none", label="Wahrer Wert")
a.plot(1.0, 1 / 1.35, marker="s", ms=9, color=ORANGE, mec="white", mew=1.5, ls="none",
       label="Annahme Energieausweis")
a.set_xlabel("U-Wert-Faktor Bestand k_U [-]")
a.set_ylabel("Nutzungsgrad Heizung η_h [-]")
r = np.corrcoef(post[:, 0], post[:, 3])[0, 1]
a.set_title(f"4  Hülle vs. Kessel: aus der Rechnung allein kaum trennbar (r = {r:.2f})", loc="left",
            fontsize=10.5)
a.legend(frameon=False, fontsize=8.5, loc="lower right")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(OUT / "vergleich.png")

# Raumtemperatur-Verlauf (Winterwoche) für MAP-Parameter
st = em.simuliere(geb, w1, dict(zip(em.PARAM, kal["map"])), nutz_modell, temperaturen=True)
fig2, a = plt.subplots(figsize=(11, 3.4), dpi=150)
sl = slice(24 * 20, 24 * 27)
hh = np.arange(sl.stop - sl.start) / 24
a.plot(hh, st["theta_i"][sl, 0], color=BLAU, lw=2, label="Raumluft θi (Modell)")
a.plot(hh, w1["te"][sl], color=GRAU, lw=1.5, label="Außenluft θe")
a.axhline(20, color=ORANGE, lw=1.5, ls="--", label="Energieausweis: konstant 20 °C")
a.set_xlabel("Tage ab 21. Jänner")
a.set_ylabel("°C")
a.set_title("Stundenmodell bildet Nachtabsenkung, Sonne und Speichermasse ab – "
            "die Monatsbilanz kennt nur 20 °C", loc="left", fontsize=10.5)
a.legend(frameon=False, fontsize=8.5, ncol=3, loc="lower right")
fig2.tight_layout()
fig2.savefig(OUT / "winterwoche.png")
log("Diagramme gespeichert – fertig")
