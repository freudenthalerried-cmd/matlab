"""
P1 – Klimadatenbasis des Energieausweises vs. gemessenes Klima (10 Stationen, GeoSphere Austria).

Prüfgegenstand: OIB-RL 6 (2019), Energieausweis-Vorlage: „Das Standortklima … wurde auf Basis der
Primärdaten (1970 bis 1999) der ZAMG für die Jahre 1978 bis 2007 … aktualisiert.“
Frage: Weicht das Klima seit 2008 signifikant von der Basis 1978–2007 ab, und was bedeutet das für den HWB?

Methode (alles reproduzierbar, Rohdaten frei: dataset.api.hub.geosphere.at, klima-v2-1d, tl_mittel):
  HGT20/12 = Σ (20 − θm) über Tage mit θm < 12 °C, Kalenderjahr
  Periodenvergleich A = 1978–2007 (Normbasis) vs. B = 2008–2025 (nicht überlappend): Welch-t-Test,
  95-%-KI, zusätzlich Permutationstest (10 000)
  Trend 1961–2025: Theil-Sen-Steigung, Mann-Kendall-Test, Lag-1-Autokorrelation der Residuen
  HWB-Wirkung: Monatsbilanz (Prinzip ÖNORM B 8110-6) mit Monatsmitteln der Station je Periode,
  Strahlung einheitlich Linz 2007–2025 (isoliert die Temperaturwirkung).
"""
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import energiemodell as em  # noqa: E402
from wetter_geosphere import tagesreihe  # noqa: E402

AUS = Path(__file__).resolve().parent.parent / "ergebnisse"
STATIONEN = {105: "Wien Hohe Warte", 22: "Eisenstadt", 30: "Graz Univ.", 48: "Klagenfurt Flugh.",
             56: "Linz Stadt", 204: "Kremsmünster", 131: "Salzburg Flugh.", 39: "Innsbruck Univ.",
             15: "Bregenz", 213: "Sonnblick (3109 m)"}
A, B = (1978, 2007), (2008, 2025)
rng = np.random.default_rng(1)


def mann_kendall(x):
    n = len(x)
    s = sum(np.sign(x[j] - x[i]) for i in range(n - 1) for j in range(i + 1, n))
    var = n * (n - 1) * (2 * n + 5) / 18
    z = (s - np.sign(s)) / np.sqrt(var) if s != 0 else 0.0
    return float(z), float(2 * (1 - stats.norm.cdf(abs(z))))


def perm_p(a, b, n=10000):
    d0 = b.mean() - a.mean()
    pool = np.concatenate([a, b])
    cnt = 0
    for _ in range(n):
        rng.shuffle(pool)
        cnt += abs(pool[len(a):].mean() - pool[:len(a)].mean()) >= abs(d0)
    return (cnt + 1) / (n + 1)


def solar_klima():
    f = AUS / "_sol_linz_2007_2025.npz"
    if f.exists():
        z = np.load(f)
        return {o: z[o] for o in em.ORIENT}
    from wetterjahr import modellwetter
    W = [modellwetter(j) for j in range(2007, 2026)]
    sol = {o: np.mean([w["sol"][o] for w in W], axis=0) for o in em.ORIENT}
    sol = {o: np.array([sol[o][em.MONAT == m].mean() for m in range(12)])[em.MONAT] for o in sol}
    np.savez(f, **sol)
    return sol


GEB_ALT = em.Gebaeude()
GEB_SAN = replace(GEB_ALT, bauteile=[replace(b, u=u) for b, u in zip(GEB_ALT.bauteile, [0.25, 0.15, 0.30])],
                  u_fenster=1.0, g_wert=0.5, du_wb=0.05)


def main():
    sol = solar_klima()
    res, reihen = {}, {}
    for sid, name in STATIONEN.items():
        r = tagesreihe(sid, 1961, 2025)
        y = np.array([int(d[:4]) for d in r["datum"]])
        m = np.array([int(d[5:7]) - 1 for d in r["datum"]])
        t = r["tl"]
        jahre = np.arange(1961, 2026)
        hgt = np.array([np.nansum(np.where(t[y == j] < 12, 20 - t[y == j], 0))
                        * (y == j).sum() / max((~np.isnan(t[y == j])).sum(), 1) for j in jahre])
        reihen[name] = hgt
        ia = (jahre >= A[0]) & (jahre <= A[1])
        ib = (jahre >= B[0]) & (jahre <= B[1])
        a, b = hgt[ia], hgt[ib]
        tt = stats.ttest_ind(b, a, equal_var=False)
        ci = tt.confidence_interval(0.95)
        sen = stats.theilslopes(hgt, jahre)
        resid = hgt - (sen.intercept + sen.slope * jahre)
        z, p_mk = mann_kendall(hgt)
        hwb = {}
        for lab, geb in (("unsaniert", GEB_ALT), ("saniert", GEB_SAN)):
            for per, (j0, j1) in (("A", A), ("B", B)):
                sel = (y >= j0) & (y <= j1)
                te_m = np.array([np.nanmean(t[sel & (m == k)]) for k in range(12)])
                hwb[f"{lab}_{per}"] = em.energieausweis_monatsbilanz(geb, {"te": te_m[em.MONAT], "sol": sol})["HWB"]
            hwb[f"{lab}_diff_prozent"] = 100 * (hwb[f"{lab}_B"] / hwb[f"{lab}_A"] - 1)
        res[name] = {
            "station_id": sid, "HGT_A_1978_2007": a.mean(), "HGT_B_2008_2025": b.mean(),
            "diff_Kd": b.mean() - a.mean(), "diff_prozent": 100 * (b.mean() / a.mean() - 1),
            "KI95_Kd": [ci.low, ci.high], "p_welch": tt.pvalue, "p_perm": perm_p(a, b),
            "HGT_1961_1990": hgt[(jahre >= 1961) & (jahre <= 1990)].mean(),
            "HGT_1996_2025": hgt[jahre >= 1996].mean(),
            "sen_Kd_pro_Jahrzehnt": 10 * sen.slope, "sen_KI95": [10 * sen.low_slope, 10 * sen.high_slope],
            "mk_z": z, "mk_p": p_mk, "lag1_resid": float(np.corrcoef(resid[:-1], resid[1:])[0, 1]),
            "jahre_ueber_A_mittel_seit_2008": int((b > a.mean()).sum()), "n_B": int(len(b)),
            "HWB": hwb}
    AUS.mkdir(exist_ok=True)
    (AUS / "p1_klimabasis.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    np.save(AUS / "_p1_hgt_reihen.npy", {"jahre": np.arange(1961, 2026), **reihen}, allow_pickle=True)
    print(f"{'Station':20s} {'A':>6s} {'B':>6s} {'Δ%':>6s} {'KI95 Kd':>15s} {'p':>8s} {'Sen/10a':>8s} "
          f"{'p_MK':>8s} {'r1':>5s} {'HWBalt Δ%':>9s} {'HWBsan Δ%':>9s} {'>A':>5s}")
    for k, v in res.items():
        print(f"{k:20s} {v['HGT_A_1978_2007']:6.0f} {v['HGT_B_2008_2025']:6.0f} {v['diff_prozent']:6.1f} "
              f"{v['KI95_Kd'][0]:7.0f}..{v['KI95_Kd'][1]:6.0f} {v['p_welch']:8.1e} {v['sen_Kd_pro_Jahrzehnt']:8.0f} "
              f"{v['mk_p']:8.1e} {v['lag1_resid']:5.2f} {v['HWB']['unsaniert_diff_prozent']:9.1f} "
              f"{v['HWB']['saniert_diff_prozent']:9.1f} {v['jahre_ueber_A_mittel_seit_2008']:2d}/{v['n_B']}")


if __name__ == "__main__":
    main()
