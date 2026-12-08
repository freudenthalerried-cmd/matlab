"""
Wärmepumpe stündlich mit echtem Wetter: alle Effekte zwischen Datenblatt-COP und echter JAZ.

  COP_Carnot = T_K/(T_K − T_V)              T_K = θ_VL + 3 K,  T_V = θ_Quelle − ΔT_Verdampfer
  COP        = η_ex(θe)·COP_Carnot           η_ex = 0,55 − 0,004·max(0, 2 − θe)  (Luft), 0,60 (Sole)
  Heizkurve  θ_VL = θi + (θ_VL,N − θi)·((θi − θe)/(θi − θe,N))^(1/n)
  Leistung   Q_max(θe) = Q_A7·(1 + 0,02·(θe − 7))      (Luft; Sole: konstant)
  Takten     COP_TL = COP·CR/(C_d·CR + 1 − C_d),  CR = Q_Last/Q_min,  C_d = 0,9  (EN 14825)
  Abtauen    f_ab = 1 − 0,12·exp(−((θe − 1)/3,5)²)·(φ/100)²   für θe < 7 °C
  Heizstab   Q_HS = max(0, Q_Last − Q_max)  mit COP = 1
  Warmwasser 52 °C, tagsüber (13–15 Uhr, wärmste Stunden), Speicherverlust, Legionellen 60 °C (Stab)
  Hilfsstrom Heizkreispumpe 25 W, Regelung/Standby, Kurbelwannenheizung (Luft, θe < 10 °C, Verdichter aus)
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from energiemodell import H, STUNDE, TAG, heizbetrieb


@dataclass
class WP:
    art: str = "luft"                 # "luft" | "sonde" | "kollektor"
    vl_norm: float = 45.0             # Vorlauf bei Norm-Außentemperatur
    te_norm: float = -13.0
    exp_hk: float = 1.3               # Heizkörperexponent (Fußbodenheizung ≈ 1,1)
    q_a7_kw: float = 8.0              # Nennleistung bei A7 (Luft) bzw. B0 (Sole)
    mod_min: float = 0.30             # kleinste Modulation (Anteil Nennleistung)
    cd: float = 0.9
    ww_temp: float = 52.0
    ww_kwh_tag: float = 6.0
    ww_verlust_kwh_tag: float = 1.2
    legionellen_kwh_woche: float = 1.2
    p_pumpe_w: float = 25.0
    p_standby_w: float = 12.0
    p_kurbelwanne_w: float = 25.0
    # Schalter für die Zerlegung Datenblatt -> Realität
    mit_heizkurve: bool = True
    mit_quelle_real: bool = True
    mit_abtauen: bool = True
    mit_takten: bool = True
    mit_heizstab: bool = True
    mit_ww: bool = True
    mit_hilfsstrom: bool = True


def quelltemperatur(wp: WP, te, last_rel, t_erd_12):
    if wp.art == "luft":
        return te
    if wp.art == "sonde":                     # 100–150 m Tiefensonde, ungestört ≈ 10–11 °C
        return 10.0 - 5.0 * last_rel
    return t_erd_12 - 4.0 * last_rel          # Flachkollektor 1,2 m


def simuliere_wp(wp: WP, te, rf, q_heiz_w, t_erd_12=None, theta_i=20.0) -> dict:
    an = heizbetrieb(te)
    q_heiz = np.where(an, q_heiz_w, 0.0) / 1000.0              # kW je Stunde = kWh
    q_design = np.percentile(q_heiz[q_heiz > 0], 99.6)
    last_rel = np.clip(q_heiz / max(q_design, 1e-6), 0, 1)
    if t_erd_12 is None:
        t_erd_12 = np.full(H, 8.0)

    # Vorlauf
    if wp.mit_heizkurve:
        x = np.clip((theta_i - te) / (theta_i - wp.te_norm), 0, 1.2)
        vl = theta_i + (wp.vl_norm - theta_i) * x ** (1 / wp.exp_hk)
        vl = np.maximum(vl, 25.0)
    else:
        vl = np.full(H, 35.0)                                   # Datenblattpunkt W35

    # Quelle
    if wp.mit_quelle_real:
        tq = quelltemperatur(wp, te, last_rel, t_erd_12)
    else:
        tq = np.full(H, 7.0 if wp.art == "luft" else 0.0)       # Datenblattpunkt A7 / B0
    dtv = 7.0 if wp.art == "luft" else 4.0

    def cop_fn(t_vl, t_q, t_aussen):
        tk = t_vl + 3 + 273.15
        tv = t_q - dtv + 273.15
        eta = (0.55 - 0.004 * np.maximum(0, 2 - t_aussen)) if wp.art == "luft" else 0.60
        if not wp.mit_quelle_real:
            eta = 0.55 if wp.art == "luft" else 0.60
        return np.clip(eta * tk / np.maximum(tk - tv, 8), 1.2, 7.5)

    cop = cop_fn(vl, tq, te if wp.mit_quelle_real else tq)
    if wp.mit_abtauen and wp.art == "luft":
        f_ab = np.where(te < 7, 1 - 0.12 * np.exp(-((te - 1) / 3.5) ** 2) * (rf / 100) ** 2, 1.0)
        cop = cop * f_ab
    else:
        f_ab = np.ones(H)

    # Leistungsgrenze und Heizstab
    if wp.art == "luft" and wp.mit_quelle_real:
        q_max = wp.q_a7_kw * np.clip(1 + 0.02 * (te - 7), 0.45, 1.15)
    else:
        q_max = np.full(H, wp.q_a7_kw)
    q_wp = np.minimum(q_heiz, q_max) if wp.mit_heizstab else q_heiz
    q_hs = q_heiz - q_wp

    # Teillast / Takten
    q_min = wp.mod_min * wp.q_a7_kw
    cr = np.where(q_wp > 0, np.clip(q_wp / q_min, 0, 1), 1)
    plf = cr / (wp.cd * cr + 1 - wp.cd) if wp.mit_takten else np.ones(H)
    cop_eff = cop * plf
    w_heiz = np.where(q_wp > 0, q_wp / cop_eff, 0)

    # Warmwasser: tägliche Ladung 13–15 Uhr
    w_ww = np.zeros(H)
    q_ww = np.zeros(H)
    w_leg = 0.0
    if wp.mit_ww:
        lade = (STUNDE >= 13) & (STUNDE < 15)
        q_ww = np.where(lade, (wp.ww_kwh_tag + wp.ww_verlust_kwh_tag) / 2, 0)
        cop_ww = cop_fn(np.full(H, wp.ww_temp + 3), tq, te) * (f_ab if wp.art == "luft" else 1)
        w_ww = np.where(lade, q_ww / cop_ww, 0)
        w_leg = wp.legionellen_kwh_woche * 52

    # Hilfsstrom
    w_hilf = 0.0
    if wp.mit_hilfsstrom:
        w_hilf += (an * wp.p_pumpe_w).sum() / 1000
        w_hilf += H * wp.p_standby_w / 1000
        if wp.art == "luft":
            aus = (q_wp <= 0) & (te < 10)
            w_hilf += (aus * wp.p_kurbelwanne_w).sum() / 1000
        else:
            w_hilf += (q_wp > 0).sum() * 0.08              # Solepumpe 80 W im Betrieb

    q_nutz = q_heiz.sum() + (q_ww.sum() - wp.ww_verlust_kwh_tag * 365 * wp.mit_ww)
    q_erzeugt = q_heiz.sum() + q_ww.sum() + (w_leg if wp.mit_ww else 0)
    w_ges = w_heiz.sum() + q_hs.sum() + w_ww.sum() + w_leg + w_hilf
    takt_h = int(((q_wp > 0) & (cr < 1)).sum())
    return {"JAZ": q_erzeugt / w_ges, "JAZ_heizen": q_heiz.sum() / max(w_heiz.sum() + q_hs.sum(), 1e-9),
            "W_el_kWh": w_ges, "Q_heiz_kWh": q_heiz.sum(), "Q_ww_kWh": q_ww.sum(),
            "W_heizstab_kWh": q_hs.sum() + w_leg, "W_hilf_kWh": w_hilf, "W_ww_kWh": w_ww.sum(),
            "heizstab_anteil_prozent": 100 * q_hs.sum() / max(q_heiz.sum(), 1e-9),
            "taktstunden": takt_h, "q_design_kW": q_design, "cop_h": cop_eff, "vl": vl,
            "q_hs_h": q_hs, "q_heiz_h": q_heiz, "w_h": w_heiz + q_hs + w_ww}
