"""Alt gegen neu: Energieausweis-Werte nach Norm vs. gemessene/aktuelle Werte.

Teil A  Software-Vergleich: 27 echte Ausweise, gedruckter Wert vs. unabhängige Nachrechnung (Encreo).
Teil B  Normannahmen (alt) gegen Messwerte (neu), Schritt für Schritt am Testhaus (Bj. 1975, 140 m²).
        Gleiche Rechenmethode (Monatsbilanz), nur die Eingaben werden einzeln getauscht.
        Klima: echte Tagesmittel GeoSphere Austria, Station Linz (56).

Aufruf:  python alt_neu.py        -> ergebnisse/alt_neu.json, alt_neu_software.png, alt_neu_wasserfall.png
"""
import copy
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import energiemodell as em
import wetter_geosphere as wg

HIER = Path(__file__).parent
OUT = HIER / "ergebnisse"
KW = [("hwb", "HWB SK"), ("heb", "HEB SK"), ("eeb", "EEB SK"), ("peb", "PEB SK"), ("co2", "CO₂ SK"),
      ("fgee", "f GEE")]


# ============================================================ Teil A
def teil_a():
    rows = list(csv.DictReader(open(HIER / "daten" / "ausweise_vergleich.csv"), delimiter=";"))
    erg = []
    for r in rows:
        e = {"nr": int(r["nr"]), "ausweis": r["ausweis"], "programm": r["programm"], "oib": r["oib"]}
        for k, _ in KW:
            g, n = r[k + "_g"], r[k + "_e"]
            e[k] = round(100 * (float(n) / float(g) - 1), 1) if g and n else None
        erg.append(e)

    def stat(werte):
        w = np.array([v for v in werte if v is not None])
        return {"n": int(len(w)), "ok_1_5": int((np.abs(w) <= 1.5).sum()),
                "max_abs": float(np.abs(w).max()) if len(w) else None}

    gesamt = {k: stat([e[k] for e in erg]) for k, _ in KW}
    gruppen = {}
    for e in erg:
        g = f'{e["programm"]} / OIB {e["oib"]}'
        gruppen.setdefault(g, []).append(max([abs(e[k]) for k, _ in KW if e[k] is not None]))
    gruppen = {g: {"n": len(v), "max_abs": max(v), "ausreisser_gt3": sum(x > 3 for x in v)}
               for g, v in sorted(gruppen.items())}

    # Grafik: Abweichung je Ausweis und Kennwert
    fig, ax = plt.subplots(figsize=(11, 6.5))
    lab = [f'{e["nr"]} {e["programm"]} {e["oib"]}' for e in erg]
    M = np.array([[np.nan if e[k] is None else e[k] for k, _ in KW] for e in erg])
    im = ax.imshow(M, cmap="RdBu_r", vmin=-20, vmax=20, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if not np.isnan(M[i, j]):
                ax.text(j, i, f"{M[i, j]:+.1f}", ha="center", va="center", fontsize=7,
                        color="white" if abs(M[i, j]) > 12 else "black")
    ax.set_xticks(range(len(KW)), [t for _, t in KW])
    ax.set_yticks(range(len(lab)), lab, fontsize=7)
    ax.set_title("Gleicher Ausweis, zwei Programme: Abweichung der Nachrechnung vom gedruckten Wert [%]")
    fig.colorbar(im, ax=ax, label="Abweichung [%]")
    fig.tight_layout()
    fig.savefig(OUT / "alt_neu_software.png", dpi=130)
    plt.close(fig)
    return {"ausweise": erg, "gesamt": gesamt, "gruppen": gruppen}


# ============================================================ Teil B
def monatsklima(tr, a, b):
    m = np.array([int(d[5:7]) - 1 for d in tr["datum"]])
    y = np.array([int(d[:4]) for d in tr["datum"]])
    sel = (y >= a) & (y <= b) & ~np.isnan(tr["tl"])
    return np.array([tr["tl"][sel & (m == k)].mean() for k in range(12)])


def hgt(te_m, ti=20.0, grenze=12.0):
    return float(sum(d * (ti - t) for d, t in zip(em.MONATSTAGE, te_m) if t < grenze))


def rechne(s, sol):
    """Monatsbilanz mit Parametersatz s. Rückgabe HWB, HEB [kWh/m²a] und Endenergie [kWh/a]."""
    geb = em.Gebaeude()
    for b in geb.bauteile:
        b.u *= s["k_u"]
        if "Geschoßdecke" in b.name:
            b.f_t = s["f_dach"]
        if "Kellerdecke" in b.name:
            b.f_t = s["f_keller"]
    geb.du_wb *= s["k_u"]
    wetter = {"te": s["te_m"][em.MONAT], "sol": sol}
    r = em.energieausweis_monatsbilanz(geb, wetter, theta_i=s["theta"], n_l=s["n"], qi=s["qi"],
                                       e_sys=s["e_sys"], wwwb=s["wwwb"])
    return {"HWB": float(r["HWB"]), "HEB": float(r["HEB"]), "E_kWh": float(r["HEB"] * geb.bgf)}


def teil_b():
    tr = wg.tagesreihe(56, 1900, 2025)
    te_alt, te_neu = monatsklima(tr, 1961, 1990), monatsklima(tr, 2016, 2025)
    nw = em.wetter_synthetisch(0, rauschen=False)
    sol = {o: np.array([nw["sol"][o][em.MONAT == k].mean() for k in range(12)])[em.MONAT] for o in em.ORIENT}

    nutz = em.Nutzung()
    qi_real = float(nutz.innere_lasten(140.0).mean() / 140.0)             # W/m² BGF
    # tagesmittlere Raumtemperatur mit 3 K Nachtabsenkung 22–6 Uhr: 20 − 3·8/24 = 19,0 °C
    theta_eff = 20.0 + float(nutz.sollwert_offset().mean())

    alt = {"te_m": te_alt, "theta": 20.0, "qi": 3.75, "n": 0.40, "k_u": 1.0,
           "f_dach": 0.90, "f_keller": 0.50, "e_sys": 1.35, "wwwb": 12.78}
    schritte = [  # (Schlüssel, neuer Wert, Text alt -> neu, Quelle, Beweisstufe)
        ("te_m", te_neu, f"Klima 1961–90 ({hgt(te_alt):.0f} Kd) → 2016–25 ({hgt(te_neu):.0f} Kd)",
         "GeoSphere Austria, Linz, Tagesmittel", "A"),
        ("theta", theta_eff, f"Raumtemperatur 20,0 → {theta_eff:.1f} °C (Nachtabsenkung 3 K)",
         "Nutzerverhalten, Prebound-Studien", "A Ursache / B Größe"),
        ("qi", qi_real, f"Innere Gewinne 3,75 → {qi_real:.2f} W/m² (3 Personen, 140 m²)",
         "Haushaltsprofil im Modell", "B"),
        ("n", 0.28, "Luftwechsel 0,40 → 0,28 1/h", "kalibriert (Teil 1), Blower-Door nötig", "B"),
        ("k_u", 0.80, "U-Werte Katalog → 20 % besser", "kalibriert (Teil 1), typisch für Bestand", "B/C"),
        ("f_dach", 0.85, "Temperaturfaktor Dachraum 0,90 → 0,85", "dynamische Pufferraumrechnung (Teil 2)", "B"),
        ("f_keller", 0.49, "Temperaturfaktor Keller 0,50 → 0,49", "Erdreichmodell (Teil 2)", "B"),
    ]
    werte = copy.deepcopy(alt)
    basis = rechne(werte, sol)
    tab = [{"schritt": "Ausweis (alte Normwerte)", **basis}]
    for k, v, txt, q, st in schritte:
        werte[k] = v
        r = rechne(werte, sol)
        r["delta_HWB_prozent"] = round(100 * (r["HWB"] / tab[-1]["HWB"] - 1), 1)
        tab.append({"schritt": txt, "quelle": q, "stufe": st, **r})

    # Grafik Wasserfall HWB
    fig, ax = plt.subplots(figsize=(11, 5.5))
    x0 = tab[0]["HWB"]
    ax.bar(0, x0, color="#888")
    ax.text(0, x0 + 2, f"{x0:.0f}", ha="center")
    for i, t in enumerate(tab[1:], 1):
        d = t["HWB"] - tab[i - 1]["HWB"]
        ax.bar(i, d, bottom=tab[i - 1]["HWB"], color="#2a7" if d < 0 else "#c44")
        ax.text(i, max(t["HWB"], tab[i - 1]["HWB"]) + 2, f"{d:+.0f}", ha="center", fontsize=9)
    n = len(tab)
    ax.bar(n, tab[-1]["HWB"], color="#246")
    ax.text(n, tab[-1]["HWB"] + 2, f"{tab[-1]['HWB']:.0f}", ha="center")
    kurz = ["Ausweis\nalt", "Klima\naktuell", "Raum-\ntemperatur", "innere\nGewinne", "Luft-\nwechsel",
            "U-Werte", "Dach-\nraum", "Keller", "Modell\nneu"]
    ax.set_xticks(range(n + 1), kurz)
    ax.set_ylim(0, x0 * 1.12)
    ax.set_ylabel("HWB [kWh/m²a]")
    ax.set_title("Testhaus Bj. 1975: vom Ausweis (alte Normwerte) zu gemessenen Werten, gleiche Rechenmethode")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "alt_neu_wasserfall.png", dpi=130)
    plt.close(fig)
    return {"klima_te_monat": {"1961_1990": te_alt.round(2).tolist(), "2016_2025": te_neu.round(2).tolist()},
            "hgt": {"1961_1990": hgt(te_alt), "2016_2025": hgt(te_neu)}, "schritte": tab,
            "gesamt_HWB_prozent": round(100 * (tab[-1]["HWB"] / tab[0]["HWB"] - 1), 1)}


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    a, b = teil_a(), teil_b()
    json.dump({"A_software": a, "B_norm_alt_neu": b}, open(OUT / "alt_neu.json", "w"), indent=1,
              ensure_ascii=False)
    print("Teil A gesamt:", json.dumps(a["gesamt"], ensure_ascii=False))
    for g, v in a["gruppen"].items():
        print(f"  {g:24s} n={v['n']}  max {v['max_abs']:5.1f} %  >3 %: {v['ausreisser_gt3']}")
    print("\nTeil B:")
    for t in b["schritte"]:
        print(f"  {t['HWB']:6.1f} kWh/m²a  {t.get('delta_HWB_prozent', ''):>6}  {t['schritt']}")
    print("  gesamt", b["gesamt_HWB_prozent"], "%")
