"""
Teil 3 mit echtem Wetter Linz 1993–2025:
  A  Bedarfsausweis vs. Verbrauchsausweis vs. echter Verbrauch (inkl. Nutzerwechsel)
  B  Wärmepumpe: Datenblatt -> echte JAZ (Zerlegung), strenge vs. milde Winter, Kältewelle,
     Luft vs. Sole, Vorlauftemperatur, Auslegung
Vor 2007 fehlt die gemessene Globalstrahlung: dort wird das stündliche Mittel 2007–2025 verwendet.
"""
import csv
import json
import time
from dataclasses import replace
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import energiemodell as em
import standort_puffer as sp_
import waermepumpe as wpm
import wetter_geosphere as wg
from wetterjahr import modellwetter

OUT = Path(__file__).parent / "ergebnisse"
T0 = time.time()


def log(s):
    print(f"[{time.time() - T0:6.1f}s] {s}", flush=True)


# ------------------------------------------------------------------ Wetter 1993–2025
ghi_kl = np.mean([wg.stundenjahr(3202, j)["ghi"] for j in range(2007, 2026)], axis=0)
JAHRE = list(range(1993, 2026))
W = {}
for j in JAHRE:
    w = modellwetter(j, ghi_klima=ghi_kl)
    if w is not None:
        W[j] = w
JAHRE = sorted(W)
log(f"{len(JAHRE)} Wetterjahre geladen ({JAHRE[0]}–{JAHRE[-1]})")


def hgt(te, ti=20, hg=12):
    t = te.reshape(365, 24).mean(1)
    return float(np.where(t < hg, ti - t, 0).sum())


HGT = {j: hgt(W[j]["te"]) for j in JAHRE}
# Referenz für Klimafaktor: Mittel 1993–2020 (≈ WMO-Normalperiode 1991–2020)
HGT_REF = float(np.mean([HGT[j] for j in JAHRE if j <= 2020]))
res = {"jahre": JAHRE, "HGT": HGT, "HGT_ref": HGT_REF}

# ------------------------------------------------------------------ A Verbrauch
geb = em.Gebaeude()
HAUSHALTE = {
    "sparsam (2 Pers., 19 °C, 4 K Absenkung)": (dict(k_U=0.8, n0=0.25, theta=19.0, eta_h=0.76, q_ww=3.5),
                                                 em.Nutzung(personen=2, absenkung_k=4.0)),
    "normal (3 Pers., 20 °C, 3 K Absenkung)": (dict(k_U=0.8, n0=0.28, theta=20.0, eta_h=0.76, q_ww=6.0),
                                                em.Nutzung(personen=3, absenkung_k=3.0)),
    "warm (4 Pers., 22 °C, keine Absenkung, viel Lüften)": (dict(k_U=0.8, n0=0.45, theta=22.0, eta_h=0.76,
                                                              q_ww=9.0), em.Nutzung(personen=4, absenkung_k=0.0)),
}
verb = {}
for name, (p, nu) in HAUSHALTE.items():
    e, e_ww = [], []
    for j in JAHRE:
        s = em.simuliere(geb, W[j], p, nu)
        e.append(float(s["E_jahr"][0]))
        e_ww.append(float((s["Q_ww_m"] / (0.85 * p["eta_h"])).sum()))
    verb[name] = {"E": np.array(e), "E_ww": np.array(e_ww)}
    log(f"A {name}: Ø {np.mean(e):,.0f} kWh")


# Bedarfsausweis mit Klimabasis 1991–2020 (Monatsmittel aus Tageswerten Linz Stadt)
def normwetter_9120():
    r = list(csv.DictReader(open(wg.RAW / "d_56_1900_2025.csv")))
    te_m, cnt = np.zeros(12), np.zeros(12)
    for x in r:
        y = int(x["time"][:4])
        if 1991 <= y <= 2020 and x["tl_mittel"] != "":
            m = int(x["time"][5:7]) - 1
            te_m[m] += float(x["tl_mittel"])
            cnt[m] += 1
    te_m /= cnt
    sol = {o: np.mean([W[j]["sol"][o] for j in JAHRE if j >= 2007], axis=0) for o in em.ORIENT}
    sol_m = {o: np.array([sol[o][em.MONAT == m].mean() for m in range(12)])[em.MONAT] for o in sol}
    return {"te": te_m[em.MONAT], "sol": sol_m}


bedarf = em.energieausweis_monatsbilanz(geb, normwetter_9120())
log(f"A Bedarfsausweis (Klima 1991–2020): HEB {bedarf['HEB']:.0f} kWh/m²a = {bedarf['E_jahr']:,.0f} kWh")


def verbrauchsausweis(E, E_ww, jahre_idx, ww_pauschal=None):
    """Prinzip Verbrauchsausweis: Mittel über 3 Jahre, Heizanteil × Klimafaktor KF = HGT_ref/HGT_Jahr.
    Warmwasser: gemessen (E_ww) oder Pauschale [kWh/a]; WW wird nicht witterungsbereinigt."""
    werte = []
    for i in jahre_idx:
        ww = E_ww[i] if ww_pauschal is None else ww_pauschal
        heiz = E[i] - ww
        werte.append(heiz * HGT_REF / HGT[JAHRE[i]] + ww)
    return float(np.mean(werte))


norm = verb["normal (3 Pers., 20 °C, 3 K Absenkung)"]
ref_norm = float(norm["E"][[i for i, j in enumerate(JAHRE) if j <= 2020]].mean())   # „Normverbrauch“
ww_pausch = 12.78 * geb.bgf * 1.35                                                     # WWWB × e_sys
fenster = [(i, i + 1, i + 2) for i in range(len(JAHRE) - 2)]
va_mess = np.array([verbrauchsausweis(norm["E"], norm["E_ww"], f) for f in fenster])
va_pausch = np.array([verbrauchsausweis(norm["E"], norm["E_ww"], f, ww_pausch) for f in fenster])
va_ohne = np.array([np.mean(norm["E"][list(f)]) for f in fenster])                     # ohne Bereinigung
res["A_verbrauch"] = {
    "bedarfsausweis_kWh": bedarf["E_jahr"], "bedarfsausweis_HEB": bedarf["HEB"],
    "haushalte": {k: {"E_mittel": float(v["E"].mean()), "E_min": float(v["E"].min()),
                      "E_max": float(v["E"].max()), "E_ww_mittel": float(v["E_ww"].mean()),
                      "bedarf_zu_verbrauch": float(bedarf["E_jahr"] / v["E"].mean())}
                  for k, v in verb.items()},
    "normverbrauch_normal_kWh": ref_norm,
    "VA_fehler_ww_gemessen_prozent": {"min": float((va_mess / ref_norm - 1).min() * 100),
                                      "max": float((va_mess / ref_norm - 1).max() * 100),
                                      "sd": float((va_mess / ref_norm - 1).std() * 100)},
    "VA_fehler_ww_pauschal_prozent": {"min": float((va_pausch / ref_norm - 1).min() * 100),
                                      "max": float((va_pausch / ref_norm - 1).max() * 100)},
    "VA_fehler_ohne_bereinigung_prozent": {"min": float((va_ohne / ref_norm - 1).min() * 100),
                                           "max": float((va_ohne / ref_norm - 1).max() * 100)},
}
log(f"A Verbrauchsausweis Fehler (WW gemessen): {res['A_verbrauch']['VA_fehler_ww_gemessen_prozent']}")

# ------------------------------------------------------------------ B Wärmepumpe
geb_san = replace(geb, bauteile=[
    em.Bauteil("Außenwand + 16 cm EPS", 165.0, 1 / (1 / 1.20 + 0.16 / 0.035), 1.0, True),
    *geb.bauteile[1:]], u_fenster=0.9, g_wert=0.52, du_wb=0.05, wb_bestand=False)
P_SAN = dict(k_U=0.8, n0=0.28 * 0.7, theta=20.0, eta_h=1.0, q_ww=6.0)
P_ALT = dict(k_U=0.8, n0=0.28, theta=20.0, eta_h=1.0, q_ww=6.0)
nutz = em.Nutzung(absenkung_k=0.0)        # WP-Betrieb: keine Nachtabsenkung (Empfehlung)
LAST_SAN, LAST_ALT, T_ERD = {}, {}, {}
for j in JAHRE:
    LAST_SAN[j] = em.heizlast_stuendlich(geb_san, W[j], P_SAN, nutz)
    LAST_ALT[j] = em.heizlast_stuendlich(geb, W[j], P_ALT, nutz)
    T_ERD[j] = sp_.erdreich(W[j]["te"], 1.2)[0]
log("B Heizlasten 33 Jahre gerechnet")


def normheizlast(g, p, te_norm=-13.0, theta_i=20.0):
    """Vereinfachte Normheizlast (Prinzip EN 12831): Φ_HL = (H_T + H_V)·(θi − θe,N), ohne Zuschläge."""
    h_op, h_w = g.leitwerte(p["k_U"])
    h_v = em.RHO_CP_LUFT * p["n0"] * g.volumen
    return float(h_op + h_w + h_v) * (theta_i - te_norm) / 1000


qd_san = normheizlast(geb_san, P_SAN)
qd_alt = normheizlast(geb, P_ALT)
qmax_san = np.max(np.concatenate([LAST_SAN[j] for j in JAHRE])) / 1000


def a7_fuer(qd, f):          # Q_max(−13) = 0,6·Q_A7 = f·Q_design
    return f * qd / 0.6


VAR = {
    "Luft/Wasser, Fußbodenheizung VL 35": (wpm.WP("luft", 35, exp_hk=1.1, q_a7_kw=a7_fuer(qd_san, 0.9)), "san"),
    "Luft/Wasser, VL 45": (wpm.WP("luft", 45, q_a7_kw=a7_fuer(qd_san, 0.9)), "san"),
    "Luft/Wasser, Heizkörper VL 55": (wpm.WP("luft", 55, q_a7_kw=a7_fuer(qd_san, 0.9)), "san"),
    "Luft/Wasser VL 55, knapp ausgelegt": (wpm.WP("luft", 55, q_a7_kw=a7_fuer(qd_san, 0.6)), "san"),
    "Luft/Wasser VL 55, überdimensioniert": (wpm.WP("luft", 55, q_a7_kw=a7_fuer(qd_san, 1.6)), "san"),
    "Sole/Wasser Tiefensonde, VL 45": (wpm.WP("sonde", 45, q_a7_kw=0.95 * qd_san, mod_min=0.5), "san"),
    "Sole/Wasser Flachkollektor, VL 45": (wpm.WP("kollektor", 45, q_a7_kw=0.95 * qd_san, mod_min=0.5), "san"),
    "Luft/Wasser im UNSANIERTEN Haus, VL 65": (wpm.WP("luft", 65, q_a7_kw=a7_fuer(qd_alt, 0.9)), "alt"),
}
wp_res = {}
for name, (wp, haus) in VAR.items():
    rr = [wpm.simuliere_wp(wp, W[j]["te"], W[j]["rf"], (LAST_SAN if haus == "san" else LAST_ALT)[j],
                           T_ERD[j]) for j in JAHRE]
    jaz = np.array([r["JAZ"] for r in rr])
    wp_res[name] = {"JAZ_mittel": float(jaz.mean()), "JAZ_min": float(jaz.min()), "JAZ_max": float(jaz.max()),
                    "JAZ_je_jahr": jaz.round(3).tolist(),
                    "strom_mittel_kWh": float(np.mean([r["W_el_kWh"] for r in rr])),
                    "strom_min_kWh": float(np.min([r["W_el_kWh"] for r in rr])),
                    "strom_max_kWh": float(np.max([r["W_el_kWh"] for r in rr])),
                    "heizstab_prozent_mittel": float(np.mean([r["heizstab_anteil_prozent"] for r in rr])),
                    "heizstab_prozent_max": float(np.max([r["heizstab_anteil_prozent"] for r in rr])),
                    "taktstunden": float(np.mean([r["taktstunden"] for r in rr])),
                    "hilfsstrom_kWh": float(np.mean([r["W_hilf_kWh"] for r in rr])),
                    "Q_A7_kW": wp.q_a7_kw}
    log(f"B {name}: JAZ {jaz.mean():.2f} ({jaz.min():.2f}–{jaz.max():.2f}), "
        f"Stab {wp_res[name]['heizstab_prozent_mittel']:.1f} %")
res["B_wp"] = wp_res
res["B_heizlast"] = {"normheizlast_saniert_kW": qd_san, "max_stunde_saniert_kW": float(qmax_san),
                     "normheizlast_unsaniert_kW": qd_alt}

# Zerlegung Datenblatt -> Realität (Luft/Wasser VL 55)
basis = VAR["Luft/Wasser, Heizkörper VL 55"][0]
schritte = [("Datenblatt A7/W35", dict(mit_heizkurve=False, mit_quelle_real=False, mit_abtauen=False,
                                        mit_takten=False, mit_heizstab=False, mit_ww=False, mit_hilfsstrom=False)),
            ("+ Vorlauf nach Heizkurve (bis 55 °C)", dict(mit_heizkurve=True)),
            ("+ echte Außenluft (Quelle)", dict(mit_quelle_real=True)),
            ("+ Abtauen (Luftfeuchte)", dict(mit_abtauen=True)),
            ("+ Takten bei Teillast", dict(mit_takten=True)),
            ("+ Heizstab bei Kälte", dict(mit_heizstab=True)),
            ("+ Warmwasser 52 °C + Legionellen", dict(mit_ww=True)),
            ("+ Pumpen, Standby, Kurbelwanne", dict(mit_hilfsstrom=True))]
zer, flags = [], {}
for lab, f in schritte:
    flags.update(f)
    wp = replace(basis, **flags)
    zer.append((lab, float(np.mean([wpm.simuliere_wp(wp, W[j]["te"], W[j]["rf"], LAST_SAN[j], T_ERD[j])["JAZ"]
                                    for j in JAHRE]))))
res["B_zerlegung_VL55"] = zer
log("B Zerlegung: " + " | ".join(f"{a}: {b:.2f}" for a, b in zer))

# Kältewelle: kälteste 7 Tage im ganzen Zeitraum
best = None
for j in JAHRE:
    tm = np.convolve(W[j]["te"], np.ones(168) / 168, mode="valid")
    i = int(np.argmin(tm))
    if best is None or tm[i] < best[2]:
        best = (j, i, float(tm[i]))
jk, ik, tk = best
rk = wpm.simuliere_wp(basis, W[jk]["te"], W[jk]["rf"], LAST_SAN[jk], T_ERD[jk])
sl = slice(max(ik - 48, 0), min(ik + 168 + 48, em.H))
res["B_kaeltewelle"] = {"jahr": jk, "start_tag": int(ik // 24), "mittel_7d": tk,
                        "min_te": float(W[jk]["te"][sl].min()),
                        "heizstab_kWh_woche": float(rk["q_hs_h"][ik:ik + 168].sum()),
                        "strom_kWh_woche": float(rk["w_h"][ik:ik + 168].sum()),
                        "cop_mittel_woche": float(np.mean(rk["cop_h"][ik:ik + 168][rk["q_heiz_h"][ik:ik + 168] > 0]))}
log(f"B Kältewelle {jk}, Tag {ik // 24}: Ø {tk:.1f} °C")
(OUT / "verbrauch_wp.json").write_text(json.dumps(res, indent=2, ensure_ascii=False, default=float))

# ------------------------------------------------------------------ Diagramme
BLAU, ORANGE, AQUA, GELB, TINTE, GRAU = "#257de0", "#f47230", "#00b894", "#f2a600", "#191919", "#666666"
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "xtick.color": GRAU, "ytick.color": GRAU,
                     "axes.grid": True, "grid.color": "#eeeeee", "axes.axisbelow": True})

# A: Verbrauch
fig, ax = plt.subplots(1, 2, figsize=(13, 4.6), dpi=150, gridspec_kw={"width_ratios": [1, 1.25]})
a = ax[0]
names = list(verb)
x = np.arange(len(names))
for i, n in enumerate(names):
    v = verb[n]["E"]
    a.bar(i, v.mean(), color=BLAU, width=0.55, edgecolor="white", linewidth=2)
    a.errorbar(i, v.mean(), yerr=[[v.mean() - v.min()], [v.max() - v.mean()]], color=TINTE, capsize=5, lw=1.2)
    a.text(i, v.max() + 900, f"{v.mean():,.0f}".replace(",", "."), ha="center", fontsize=8.5)
a.axhline(bedarf["E_jahr"], color=ORANGE, lw=2)
a.text(-0.42, bedarf["E_jahr"] + 900, f"Bedarfsausweis {bedarf['E_jahr']:,.0f}".replace(",", "."),
       ha="left", color=TINTE, fontsize=8.5)
a.set_xticks(x, ["sparsam\n2 Pers., 19 °C", "normal\n3 Pers., 20 °C", "warm\n4 Pers., 22 °C"])
a.set_ylabel("Gas [kWh/a]  (Balken: Spanne 1993–2025)")
a.set_ylim(0, max(bedarf["E_jahr"], max(verb[n]["E"].max() for n in names)) * 1.15)
a.set_title("Gleiches Haus, drei Haushalte, echtes Wetter", loc="left")
a = ax[1]
xs = [JAHRE[f[2]] for f in fenster]
a.plot(xs, (va_ohne / ref_norm - 1) * 100, color=GRAU, lw=1.5, label="Mittel 3 Jahre, nicht bereinigt")
a.plot(xs, (va_pausch / ref_norm - 1) * 100, color=ORANGE, lw=2, label="Verbrauchsausweis, WW pauschal")
a.plot(xs, (va_mess / ref_norm - 1) * 100, color=BLAU, lw=2, label="Verbrauchsausweis, WW gemessen")
a.axhline(0, color=TINTE, lw=1)
a.set_ylabel("Abweichung vom Normverbrauch [%]")
a.set_xlabel("Ende des 3-Jahres-Zeitraums")
a.legend(frameon=False, fontsize=8.5, loc="upper right")
a.set_title("Verbrauchsausweis: wie gut ist die Witterungsbereinigung?", loc="left")
fig.tight_layout()
fig.savefig(OUT / "verbrauch.png")

# B: Zerlegung + Jahre
fig, ax = plt.subplots(1, 2, figsize=(13, 5.4), dpi=150, gridspec_kw={"width_ratios": [1.15, 1]})
a = ax[0]
labs = [z[0] for z in zer]
vals = [z[1] for z in zer]
for i, v in enumerate(vals):
    if i == 0 or i == len(vals) - 1:
        a.barh(i, v, color=BLAU if i == 0 else TINTE, height=0.6, edgecolor="white")
    else:
        lo, hi = sorted([vals[i - 1], v])
        a.barh(i, hi - lo, left=lo, color=ORANGE if v < vals[i - 1] else AQUA, height=0.6, edgecolor="white")
    a.text(max(v, vals[i - 1] if i else v) + 0.05, i, f"{v:.2f}", va="center", fontsize=8.5)
a.set_yticks(range(len(labs)), labs)
a.invert_yaxis()
a.set_xlim(0, vals[0] * 1.15)
a.set_xlabel("Arbeitszahl [-]  (Luft/Wasser, saniertes Haus, Heizkörper VL 55, Mittel 1993–2025)")
a.set_title("Vom Datenblatt zur echten Jahresarbeitszahl", loc="left")
a = ax[1]
hg = np.array([HGT[j] for j in JAHRE])
order = np.argsort(hg)
for name, c in [("Luft/Wasser, Fußbodenheizung VL 35", AQUA), ("Luft/Wasser, Heizkörper VL 55", BLAU),
                ("Sole/Wasser Tiefensonde, VL 45", GELB), ("Luft/Wasser im UNSANIERTEN Haus, VL 65", ORANGE)]:
    jz = np.array(wp_res[name]["JAZ_je_jahr"])
    a.plot(hg, jz, "o", color=c, ms=5, mec="white", mew=0.8, label=name)
    k = np.polyfit(hg, jz, 1)
    a.plot(hg[order], np.polyval(k, hg[order]), color=c, lw=1.2, alpha=0.8)
a.set_xlabel("Heizgradtage 20/12 des Jahres [Kd]  (links mild, rechts streng)")
a.set_ylabel("Jahresarbeitszahl [-]")
a.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2)
a.set_title("Strenger Winter = schlechtere JAZ (Linz 1993–2025)", loc="left")
fig.tight_layout()
fig.savefig(OUT / "wp_jaz.png")

# Kältewelle
fig, ax = plt.subplots(3, 1, figsize=(11, 6.6), dpi=150, sharex=True)
tt = np.arange(sl.stop - sl.start) / 24
a = ax[0]
a.plot(tt, W[jk]["te"][sl], color=GRAU, lw=1.5, label="Außenluft θe")
a.plot(tt, rk["vl"][sl], color=ORANGE, lw=1.5, label="Vorlauf")
a.set_ylabel("°C")
a.legend(frameon=False, fontsize=8.5, ncol=2, loc="center right")
a.set_title(f"Kälteste Woche {jk} (Linz, Ø {tk:.1f} °C): Luft/Wasser VL 55, saniertes Haus", loc="left")
a = ax[1]
a.fill_between(tt, 0, rk["q_heiz_h"][sl] - rk["q_hs_h"][sl], color=BLAU, alpha=0.5, lw=0, label="Wärme aus WP")
a.fill_between(tt, rk["q_heiz_h"][sl] - rk["q_hs_h"][sl], rk["q_heiz_h"][sl], color=ORANGE, alpha=0.8, lw=0,
               label="Heizstab (COP 1)")
a.set_ylabel("kW")
a.legend(frameon=False, fontsize=8.5, loc="upper left", ncol=2)
a = ax[2]
a.plot(tt, np.where(rk["q_heiz_h"][sl] > 0, rk["cop_h"][sl], np.nan), color=TINTE, lw=1.2)
a.set_ylabel("COP")
a.set_ylim(0, 5)
a.set_xlabel("Tage")
fig.tight_layout()
fig.savefig(OUT / "wp_kaeltewelle.png")
log("Diagramme fertig")
