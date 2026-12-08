"""
Analyse mit ECHTEN Wetterdaten (GeoSphere Austria, Linz):
  A  Klimatrend Heizgradtage 1936–2025 (Tageswerte), Stadt vs. Flughafen (Wärmeinsel)
  B  Testhaus 2007–2025 stündlich: Streuung von Jahr zu Jahr, veraltete Klimabasis
  C  Erdreich: Kusuda-Modell vs. gemessene Bodentemperatur 10/20/50 cm
  D  Pufferräume: Dachraum (Neigung, Ausrichtung, Dichtheit), Keller, Wintergarten, Garage
  E  Exposition/Wind: Infiltration nach Abschirmungsklasse und Gelände
  F  Strahlung opaker Flächen (Sonne, Himmelsabstrahlung), Horizont, Wind auf U-Werte
  G  Zusammenfassung als Einflussdiagramm (Tornado)
Voraussetzung: python3 wetter_geosphere.py (Daten-Cache)
"""
import csv
import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import energiemodell as em
import standort_puffer as sp_
import wetter_geosphere as wg

OUT = Path(__file__).parent / "ergebnisse"
T0 = time.time()
SP = sp_.sonnenstand(48.30)
JAHRE = list(range(2007, 2026))           # Globalstrahlung ab 2007 verfügbar


def log(s):
    print(f"[{time.time() - T0:6.1f}s] {s}", flush=True)


# ------------------------------------------------------------------ Wetter laden
def schnee_tage():
    r = list(csv.DictReader(open(wg.RAW / "d_schnee_2007_2025.csv")))
    d = {}
    for x in r:
        if x["station"] == "56" and x["time"][5:10] != "02-29":
            v = x["sh_manu"] or x["sh"]
            d.setdefault(int(x["time"][:4]), []).append(float(v) if v else 0.0)
    return d


SCHNEE = schnee_tage()


def modellwetter(jahr):
    w = wg.stundenjahr(3202, jahr)
    hw = wg.stundenjahr(5000, jahr)
    # Wind: Flughafen Hörsching (freies Gelände, z0 ≈ 0,03 m), Stadtstation ist abgeschattet
    if hw is not None and hw["wind"] is not None:
        w["wind_ref"] = hw["wind"]
        w["te_hoersching"] = hw["te"]
    else:
        w["wind_ref"] = w["wind"] * 2.8
    s = SCHNEE.get(jahr)
    w["schnee"] = np.repeat(np.array(s[:365] + [0] * (365 - len(s[:365]))), 24) if s else None
    dni, dhi, _ = sp_.erbs(w["ghi"], SP)
    alb = np.where(w["schnee"] > 2, 0.6, 0.2) if w["schnee"] is not None else 0.2
    w["sol"] = {o: sp_.flaechenstrahlung(w["ghi"], dni, dhi, SP, 90, az, alb)
                for o, az in em.ORIENT.items()}
    # Wind am Gebäude (Siedlung z0 = 0,3, 6 m Höhe) für das Hauptmodell
    w["wind"] = sp_.wind_standort(w["wind_ref"], z_geb=6, z0_geb=0.3, z0_mess=0.03)
    return w


log("Lade Wetterjahre ...")
W = {j: modellwetter(j) for j in JAHRE}
res = {"quelle": "GeoSphere Austria Data Hub, Stationen Linz Stadt (3202/56), Linz-Hörsching (5000)"}

# ------------------------------------------------------------------ A Klimatrend
r = list(csv.DictReader(open(wg.RAW / "d_56_1900_2025.csv")))
tl = {}
for x in r:
    if x["tl_mittel"] != "":
        tl.setdefault(int(x["time"][:4]), []).append((x["time"][5:10], float(x["tl_mittel"])))


def hgt_jahr(werte, ti=20.0, hg=12.0):
    t = np.array([v for _, v in werte])
    return np.where(t < hg, ti - t, 0).sum(), len(t)


hgt = {}
for y, v in tl.items():
    s, n = hgt_jahr(v)
    if n >= 360:
        hgt[y] = s
yy = np.array(sorted(hgt))
hh = np.array([hgt[y] for y in yy])


def mittel(a, b):
    m = (yy >= a) & (yy <= b)
    return float(hh[m].mean()), int(m.sum())


trend = np.polyfit(yy[yy >= 1961], hh[yy >= 1961], 1)[0] * 10
res["A_klima"] = {"HGT_20_12": {str(int(y)): round(float(h)) for y, h in zip(yy, hh)},
                  "mittel_1961_1990": mittel(1961, 1990), "mittel_1991_2020": mittel(1991, 2020),
                  "mittel_2016_2025": mittel(2016, 2025), "trend_Kd_pro_Jahrzehnt_ab_1961": trend}
# Stadt vs. Flughafen (Wärmeinsel), gleiche Jahre stündlich
uhi = []
for j in JAHRE:
    a, b = W[j]["te"], W[j].get("te_hoersching")
    if b is not None:
        ta, tb = a.reshape(365, 24).mean(1), b.reshape(365, 24).mean(1)
        uhi.append((np.where(ta < 12, 20 - ta, 0).sum(), np.where(tb < 12, 20 - tb, 0).sum()))
uhi = np.array(uhi)
res["A_klima"]["waermeinsel"] = {"HGT_Linz_Stadt": float(uhi[:, 0].mean()),
                                 "HGT_Hoersching": float(uhi[:, 1].mean()),
                                 "differenz_prozent": float(100 * (uhi[:, 1] / uhi[:, 0] - 1).mean())}
log(f"A Klima: HGT 1961-90 {mittel(1961, 1990)[0]:.0f}, 1991-2020 {mittel(1991, 2020)[0]:.0f}, "
    f"2016-25 {mittel(2016, 2025)[0]:.0f}, Trend {trend:.0f} Kd/10a")

# ------------------------------------------------------------------ B Testhaus real
geb = em.Gebaeude()
WAHR = {"k_U": 0.80, "n0": 0.28, "theta": 20.0, "eta_h": 0.76, "q_ww": 6.0}
nutz = em.Nutzung()
E_real, HWB_aus = [], []
for j in JAHRE:
    E_real.append(float(em.simuliere(geb, W[j], WAHR, nutz)["E_jahr"][0]))
    HWB_aus.append(float(em.energieausweis_monatsbilanz(geb, W[j])["HWB"]))
E_real, HWB_aus = np.array(E_real), np.array(HWB_aus)


# Monatsbilanz mit Klimabasis verschiedener Perioden (Strahlung: Mittel 2007–2025)
def normwetter_periode(a, b):
    te_m = np.zeros(12)
    cnt = np.zeros(12)
    for y in range(a, b + 1):
        if y not in tl or len(tl[y]) < 360:
            continue
        for md, v in tl[y]:
            m = int(md[:2]) - 1
            te_m[m] += v
            cnt[m] += 1
    te_m /= cnt
    sol = {o: np.mean([W[j]["sol"][o] for j in JAHRE], axis=0) for o in em.ORIENT}
    sol_m = {o: np.array([sol[o][em.MONAT == m].mean() for m in range(12)])[em.MONAT] for o in sol}
    return {"te": te_m[em.MONAT], "sol": sol_m}


klimabasis = {}
for lab, (a, b) in {"1961–1990": (1961, 1990), "1991–2020": (1991, 2020),
                    "2016–2025": (2016, 2025)}.items():
    klimabasis[lab] = float(em.energieausweis_monatsbilanz(geb, normwetter_periode(a, b))["HWB"])
res["B_testhaus"] = {"jahre": JAHRE, "E_gas_kWh": E_real.round(0).tolist(),
                     "E_min": float(E_real.min()), "E_max": float(E_real.max()),
                     "E_mittel": float(E_real.mean()), "E_cv_prozent": float(100 * E_real.std() / E_real.mean()),
                     "HWB_monatsbilanz_je_jahr": HWB_aus.round(1).tolist(),
                     "HWB_klimabasis": klimabasis}
log(f"B Testhaus: Gas {E_real.min():.0f}–{E_real.max():.0f} kWh, HWB nach Klimabasis {klimabasis}")

# ------------------------------------------------------------------ C Erdreich
erd = {}
for z, k in [(0.1, "tb10"), (0.2, "tb20"), (0.5, "tb50")]:
    fehler, bias = [], []
    for j in JAHRE:
        m = W[j].get(k)
        if m is None:
            continue
        mod, d = sp_.erdreich(W[j]["te"], z)
        dm, mm = mod.reshape(365, 24).mean(1), m.reshape(365, 24).mean(1)
        fehler.append(np.sqrt(((dm - mm) ** 2).mean()))
        bias.append((dm - mm).mean())
    erd[k] = {"RMSE_Tagesmittel_K": float(np.mean(fehler)), "Bias_K": float(np.mean(bias)),
              "jahre": len(fehler)}
res["C_erdreich"] = erd | {"daempfungstiefe_m": float(d)}
log(f"C Erdreich: {erd}")

# ------------------------------------------------------------------ D Pufferräume
kel, kel_info = sp_.keller()
kel_g, _ = sp_.keller(gewinne=400)
varianten = {
    "Dachraum 35°, Dachflächen S/N": sp_.dachraum(35, 0),
    "Dachraum 35°, Dachflächen O/W": sp_.dachraum(35, 90),
    "Dachraum 15° (flach)": sp_.dachraum(15, 0),
    "Dachraum 45° (steil)": sp_.dachraum(45, 0),
    "Dachraum 35°, winddicht (n 0,5)": sp_.dachraum(35, 0, n_ue=0.5),
    "Dachraum 35°, sehr undicht (n 8)": sp_.dachraum(35, 0, n_ue=8.0),
    "Dachraum 35°, Dachhaut gedämmt U 0,25": sp_.dachraum(35, 0, n_ue=0.5, u_dach=0.25),
    "Keller unbeheizt": kel,
    "Keller + Kessel/Leitungen 400 W": kel_g,
    "Wintergarten Süd, 2-fach-Glas": sp_.wintergarten(),
    "Wintergarten Süd, Altglas U 2,8": sp_.wintergarten(u_glas=2.8, g=0.75),
    "Wintergarten Süd + Warmluftnutzung": sp_.wintergarten(koppel=150),
    "Wintergarten Nord": sp_.wintergarten(azimut=180),
    "Garage angebaut": sp_.garage(),
}
BEDARF = {j: em.heizlast_stuendlich(geb, W[j], WAHR, nutz) for j in JAHRE}   # Haus ohne Puffergewinn
puffer = {}
for name, p in varianten.items():
    rs = [sp_.simuliere_puffer(p, W[j], SP, bedarf=BEDARF[j]) for j in JAHRE]
    b = np.array([x["b_eff"] for x in rs])
    q = np.array([x["Q_kWh"] for x in rs])
    qref = np.mean([x["Q_ref_kWh"] for x in rs])
    puffer[name] = {"f_ausweis": p.f_ausweis, "b_13789": rs[0]["b_13789"],
                    "b_eff_mittel": float(b.mean()), "b_eff_min": float(b.min()),
                    "b_eff_max": float(b.max()), "Q_kWh_mittel": float(q.mean()),
                    "Q_ausweis_kWh": float(p.f_ausweis * qref), "Q_ohne_puffer_kWh": float(qref),
                    "theta_u_heizzeit": float(np.mean([x["theta_u_heizzeit"] for x in rs])),
                    "gewinn_kWh": float(np.mean([x["gewinn_kWh"] for x in rs])),
                    "gewinn_nutzbar_kWh": float(np.mean([x["gewinn_nutzbar_kWh"] for x in rs])),
                    "H_iu": p.h_iu}
    log(f"D {name}: b_eff {b.mean():.2f} ({b.min():.2f}–{b.max():.2f}), Ausweis {p.f_ausweis}")
# Ohne Strahlung/Wind (nur Temperatur) für den Dachraum: Anteil der Himmelsabstrahlung
rs0 = [sp_.simuliere_puffer(sp_.dachraum(35, 0), W[j], SP, mit_strahlung=False, mit_wind=False,
                            bedarf=BEDARF[j])
       for j in JAHRE]
puffer["Dachraum 35° ohne Strahlung/Wind (nur Lufttemperatur)"] = {
    "b_eff_mittel": float(np.mean([x["b_eff"] for x in rs0])), "f_ausweis": 0.9,
    "b_13789": rs0[0]["b_13789"]}
res["D_puffer"] = puffer
res["D_keller_erdreich"] = {k: float(v) for k, v in kel_info.items()}

# ------------------------------------------------------------------ E Exposition
V = geb.volumen
expo = {}
for n50 in (6.0, 1.5):
    for lab, kl, z0, topo in [("Kuppe/freies Feld (Klasse 1)", 1, 0.03, 1.3),
                              ("Siedlungsrand (Klasse 2)", 2, 0.1, 1.0),
                              ("Siedlung (Klasse 3)", 3, 0.3, 1.0),
                              ("dicht bebaut (Klasse 5)", 5, 1.0, 1.0)]:
        q, nm = [], []
        for j in JAHRE:
            v = sp_.wind_standort(W[j]["wind_ref"], z_geb=6, z0_geb=z0, z0_mess=0.03, topo=topo)
            n = sp_.infiltration_lbl(n50, V, W[j]["te"], v, klasse=kl)
            an = em.heizbetrieb(W[j]["te"])
            q.append((an * 0.34 * n * V * (20 - W[j]["te"])).sum() / 1000)
            nm.append(n[an].mean())
        expo[f"n50={n50:g}: {lab}"] = {"Q_inf_kWh": float(np.mean(q)), "n_mittel_heizzeit": float(np.mean(nm))}
q_aus = np.mean([(em.heizbetrieb(W[j]["te"]) * 0.34 * 0.4 * V * (20 - W[j]["te"])).sum() / 1000
                 for j in JAHRE])
expo["Ausweis: n = 0,4 konstant"] = {"Q_inf_kWh": float(q_aus), "n_mittel_heizzeit": 0.4}
res["E_exposition"] = expo
log("E Exposition fertig")

# ------------------------------------------------------------------ F Strahlung opak, Horizont, Wind
strahl = {}
for lab, neig, u in [("Wand ungedämmt U 1,2", 90, 1.2), ("Wand gedämmt U 0,2", 90, 0.2),
                     ("Dach ausgebaut ungedämmt U 0,9", 35, 0.9), ("Dach gedämmt U 0,15", 35, 0.15),
                     ("Flachdach U 0,15", 3, 0.15)]:
    for o, az in [("S", 0), ("N", 180), ("O", -90)] if neig >= 30 else [("–", 0)]:
        d_rel = []
        for j in JAHRE:
            w = W[j]
            dni, dhi, _ = sp_.erbs(w["ghi"], SP)
            th, _ = sp_.himmelstemperatur(w["te"], w["rf"], w["ghi"], SP)
            I = sp_.flaechenstrahlung(w["ghi"], dni, dhi, SP, neig, az)
            v = sp_.wind_standort(w["wind_ref"], z0_geb=0.3, z0_mess=0.03)
            fl = sp_.Flaeche("x", 1.0, u, neig, az, 0.6, 0.9, dach=neig < 60)
            tsa, ut = sp_.solair(fl, w, I, v, th, w["schnee"] / 100 if w["schnee"] is not None else None)
            an = em.heizbetrieb(w["te"])
            q_real = (an * ut * (20 - tsa)).sum()
            q_norm = (an * u * (20 - w["te"])).sum()
            d_rel.append(q_real / q_norm - 1)
        strahl[f"{lab}, {o}"] = float(np.mean(d_rel) * 100)
res["F_strahlung_opak_prozent"] = strahl
hor = {}
for hz in (0, 10, 20, 30):
    g = []
    for j in JAHRE:
        w = W[j]
        dni, dhi, _ = sp_.erbs(w["ghi"], SP)
        I = sp_.flaechenstrahlung(w["ghi"], dni, dhi, SP, 90, 0, 0.2, hz)
        g.append((em.heizbetrieb(w["te"]) * I).sum() / 1000)
    hor[f"{hz}°"] = float(np.mean(g))
res["F_horizont_Sued_kWh_m2_heizzeit"] = hor
log(f"F Strahlung: {strahl}\n   Horizont: {hor}")

# ------------------------------------------------------------------ G Tornado (Effekt auf HWB des Testhauses)
Qh_aus = float(np.mean(HWB_aus)) * geb.bgf     # Monatsbilanz mit echtem Wetter (Mittel)
eta_sol = 0.9
A_S = geb.fenster["S"]
f_s = geb.g_wert * geb.f_rahmen_versch * 0.9
op = {"S": 0.32, "N": 0.32, "O": 0.18, "W": 0.18}    # Wandflächenanteile
wand_eff = np.mean([strahl[f"Wand ungedämmt U 1,2, {o}"] for o in ("S", "N", "O")])
q_wand = 165 * 1.2 * np.mean([(em.heizbetrieb(W[j]["te"]) * (20 - W[j]["te"])).sum() / 1000 for j in JAHRE])
d = {
    "Klimabasis 1961–90 statt 2016–25": (klimabasis["1961–1990"] - klimabasis["2016–2025"]) * geb.bgf,
    "Standort Flughafen statt Stadt (Wärmeinsel)": Qh_aus * res["A_klima"]["waermeinsel"]["differenz_prozent"] / 100,
    "Dachraum: echt statt f = 0,9": puffer["Dachraum 35°, Dachflächen S/N"]["Q_kWh_mittel"]
    - puffer["Dachraum 35°, Dachflächen S/N"]["Q_ausweis_kWh"],
    "Keller: echt statt f = 0,5": puffer["Keller unbeheizt"]["Q_kWh_mittel"] - puffer["Keller unbeheizt"]["Q_ausweis_kWh"],
    "Keller mit Kessel/Leitungen": puffer["Keller + Kessel/Leitungen 400 W"]["Q_kWh_mittel"]
    - puffer["Keller unbeheizt"]["Q_ausweis_kWh"],
    "Exposition: Kuppe statt Siedlung (n50 = 6)": expo["n50=6: Kuppe/freies Feld (Klasse 1)"]["Q_inf_kWh"]
    - expo["n50=6: Siedlung (Klasse 3)"]["Q_inf_kWh"],
    "Exposition: dicht bebaut statt Siedlung (n50 = 6)": expo["n50=6: dicht bebaut (Klasse 5)"]["Q_inf_kWh"]
    - expo["n50=6: Siedlung (Klasse 3)"]["Q_inf_kWh"],
    "Sonne + Himmelsabstrahlung auf Außenwand": q_wand * wand_eff / 100,
    "Horizont 20° (Tal/Nachbarn), Südfenster": (hor["0°"] - hor["20°"]) * A_S * f_s * eta_sol,
}
res["G_tornado_kWh"] = {k: float(v) for k, v in d.items()}
res["G_basis_Qh_kWh"] = Qh_aus
(OUT / "standort_puffer.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
log("JSON geschrieben")

# ------------------------------------------------------------------ Diagramme
BLAU, ORANGE, AQUA, TINTE, GRAU = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "xtick.color": GRAU, "ytick.color": GRAU,
                     "axes.grid": True, "grid.color": "#eeeeee", "axes.axisbelow": True})

fig, ax = plt.subplots(1, 2, figsize=(13, 4.4), dpi=150, gridspec_kw={"width_ratios": [1.6, 1]})
a = ax[0]
a.bar(yy, hh, color=BLAU, width=0.8, alpha=0.75, edgecolor="white", linewidth=0.5)
for (p0, p1), c in [((1961, 1990), ORANGE), ((1991, 2020), TINTE), ((2016, 2025), AQUA)]:
    m, _ = mittel(p0, p1)
    a.hlines(m, p0 - 0.4, p1 + 0.4, color=c, lw=2.5)
    a.text(p1 + 0.8, m, f"Ø {p0}–{p1}: {m:,.0f}".replace(",", "."), va="center", fontsize=8.5,
           color=TINTE)
a.set_xlim(1935, 2040)
a.set_ylim(hh.min() * 0.85, hh.max() * 1.05)
a.set_ylabel("Heizgradtage 20/12 [Kd]")
a.set_title("Heizgradtage Linz Stadt (Messung GeoSphere Austria), je Kalenderjahr", loc="left")
a = ax[1]
a.bar(np.arange(len(JAHRE)), E_real, color=BLAU, edgecolor="white", linewidth=1)
a.set_xticks(np.arange(len(JAHRE))[::3], [str(j) for j in JAHRE][::3])
a.set_ylabel("Gas Testhaus [kWh/a]")
a.set_ylim(0, E_real.max() * 1.1)
a.set_title(f"Gleiches Haus, gleiche Nutzer, echtes Wetter: ±{100 * E_real.std() / E_real.mean():.0f} % (1σ)",
            loc="left")
fig.tight_layout()
fig.savefig(OUT / "klima.png")

# Pufferräume
names = [k for k in varianten]
fig, a = plt.subplots(figsize=(11, 6.8), dpi=150)
y = np.arange(len(names))[::-1]
for yi, n in zip(y, names):
    p = puffer[n]
    a.hlines(yi, p["b_eff_min"], p["b_eff_max"], color=BLAU, lw=6, alpha=0.3)
    a.plot(p["b_eff_mittel"], yi, "o", color=BLAU, ms=8, mec="white", mew=1.5)
    a.plot(p["f_ausweis"], yi, "s", color=ORANGE, ms=8, mec="white", mew=1.5)
    if p["b_13789"] is not None:
        a.plot(p["b_13789"], yi, "D", color=GRAU, ms=6, mec="white", mew=1)
    a.text(1.13, yi, f"{p['Q_kWh_mittel'] - p['Q_ausweis_kWh']:+,.0f} kWh/a".replace(",", "."),
           va="center", fontsize=8.5, color=TINTE)
a.set_yticks(y, names)
a.set_xlim(-0.25, 1.32)
a.axvline(1.0, color="#cccccc", lw=1)
a.set_xlabel("Wirksamer Temperaturkorrekturfaktor b = Verlust mit Puffer / Verlust direkt nach außen")
a.plot([], [], "o", color=BLAU, label="Stundenmodell, echtes Wetter 2007–2025 (Balken: Jahresspanne)")
a.plot([], [], "s", color=ORANGE, label="Pauschalwert (Annahme Ausweis)")
a.plot([], [], "D", color=GRAU, label="EN ISO 13789 stationär")
a.legend(frameon=False, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.45, -0.1), ncol=3)
a.text(1.13, len(names) - 0.4, "Δ zu Ausweis", fontsize=8.5, color=GRAU)
a.set_title("Pufferräume: was sie wirklich bringen (Testhaus, θi = 20 °C)", loc="left")
fig.tight_layout()
fig.savefig(OUT / "puffer.png")

# Tornado
items = sorted(d.items(), key=lambda kv: abs(kv[1]))
fig, a = plt.subplots(figsize=(10, 4.6), dpi=150)
for i, (k, v) in enumerate(items):
    a.barh(i, v / Qh_aus * 100, color=ORANGE if v > 0 else BLAU, height=0.6, edgecolor="white")
    a.text(v / Qh_aus * 100 + (0.3 if v > 0 else -0.3), i, f"{v / Qh_aus * 100:+.1f} %",
           va="center", ha="left" if v > 0 else "right", fontsize=8.5)
a.set_yticks(range(len(items)), [k for k, _ in items])
a.axvline(0, color=TINTE, lw=1)
lim = max(abs(v) for _, v in items) / Qh_aus * 100 * 1.3
a.set_xlim(-lim, lim)
a.set_xlabel("Änderung Heizwärmebedarf Testhaus [%]  (orange = mehr, blau = weniger als Annahme)")
a.set_title("Was die Pauschalannahmen verschieben – echtes Wetter Linz 2007–2025", loc="left")
fig.tight_layout()
fig.savefig(OUT / "einfluesse.png")
log("Diagramme fertig")
