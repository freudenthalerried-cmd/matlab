"""
Standort-, Strahlungs-, Erdreich- und Pufferraum-Physik mit echten Stundenwetterdaten.

Was die Monatsbilanz NICHT (oder nur pauschal) abbildet und hier berechnet wird:
  • Strahlungszerlegung GHI -> DNI/DHI (Erbs 1982), geneigte Flächen (Liu-Jordan, isotrop)
  • Horizontverschattung (Tal, Berge, Nachbarn), Schnee-Albedo
  • Langwellige Abstrahlung an den Himmel: Himmelstemperatur (Berdahl-Martin + Bewölkung)
  • Sol-Air-Temperatur opaker Flächen, windabhängiger Wärmeübergang h_e = 4 + 4·v + h_r
  • Schnee auf dem Dach als Dämmschicht
  • Erdreichtemperatur in der Tiefe (Kusuda; Validierung an gemessenen Bodentemperaturen)
  • Infiltration nach Wind- und Auftriebsmodell (Sherman-Grimsrud/LBL) mit Abschirmungsklasse
  • Windprofil am Standort nach Geländerauigkeit (EN 1991-1-4)
  • Pufferräume (Dachraum, Keller, Wintergarten, Garage) als eigener thermischer Knoten
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from energiemodell import H, STUNDE, TAG, heizbetrieb

SIGMA = 5.670e-8


# --------------------------------------------------------------------------- Sonne
def sonnenstand(breite=48.30):
    """Sonnenhöhe/Azimut in wahrer Ortszeit (Wetterreihen sind darauf verschoben)."""
    n = TAG + 1
    phi = np.radians(breite)
    B = 2 * np.pi * (n - 1) / 365
    dekl = (0.006918 - 0.399912 * np.cos(B) + 0.070257 * np.sin(B) - 0.006758 * np.cos(2 * B)
            + 0.000907 * np.sin(2 * B) - 0.002697 * np.cos(3 * B) + 0.00148 * np.sin(3 * B))
    omega = np.radians(15.0 * (STUNDE + 0.5 - 12))       # Stundenmitte
    sin_a = np.sin(phi) * np.sin(dekl) + np.cos(phi) * np.cos(dekl) * np.cos(omega)
    sin_a = np.clip(sin_a, 0, 1)
    alt = np.arcsin(sin_a)
    az = np.arctan2(np.sin(omega), np.cos(omega) * np.sin(phi) - np.tan(dekl) * np.cos(phi))
    g0 = 1361 * (1 + 0.033 * np.cos(2 * np.pi * n / 365))
    return {"sin_a": sin_a, "alt": alt, "az": az, "g0": g0}


def erbs(ghi, sp):
    """Erbs-Zerlegung: k_t = GHI/(G0·sin α), Diffusanteil k_d(k_t) stückweise Polynom."""
    g0h = sp["g0"] * sp["sin_a"]
    kt = np.where(g0h > 20, np.clip(ghi / np.maximum(g0h, 1), 0, 1.0), 0)
    kd = np.where(kt <= 0.22, 1 - 0.09 * kt,
                  np.where(kt <= 0.80, 0.9511 - 0.1604 * kt + 4.388 * kt**2 - 16.638 * kt**3
                           + 12.336 * kt**4, 0.165))
    dhi = np.where(g0h > 20, kd * ghi, ghi)
    dni = np.where(sp["sin_a"] > 0.05, (ghi - dhi) / np.maximum(sp["sin_a"], 0.05), 0)
    return np.clip(dni, 0, 1100), dhi, kt


def flaechenstrahlung(ghi, dni, dhi, sp, neigung, azimut, albedo=0.2, horizont=0.0):
    """I = DNI·max(0,cosθ)·[α > Horizont] + DHI·(1+cosβ)/2·F_hor + ρ·GHI·(1−cosβ)/2
    cosθ = sinα·cosβ + cosα·sinβ·cos(ψ−γ);  F_hor ≈ cos²(Horizontwinkel) für den Diffusanteil."""
    b, g = np.radians(neigung), np.radians(azimut)
    cos_t = sp["sin_a"] * np.cos(b) + np.cos(sp["alt"]) * np.sin(b) * np.cos(sp["az"] - g)
    frei = sp["alt"] > np.radians(horizont)
    beam = dni * np.maximum(cos_t, 0) * frei
    diff = dhi * (1 + np.cos(b)) / 2 * np.cos(np.radians(horizont)) ** 2
    refl = albedo * ghi * (1 - np.cos(b)) / 2
    return beam + diff + refl


# --------------------------------------------------------------------------- Himmel
def taupunkt(te, rf):
    """Magnus: γ = ln(rf/100) + 17,62·θ/(243,12+θ),  θ_d = 243,12·γ/(17,62 − γ)"""
    gam = np.log(np.clip(rf, 5, 100) / 100) + 17.62 * te / (243.12 + te)
    return 243.12 * gam / (17.62 - gam)


def bewoelkung_zehntel(ghi, sp):
    """Bedeckung N (0…10) aus dem Tages-Klarheitsverhältnis (Kasten-Czeplak invertiert):
    G/G_cs = 1 − 0,75·(N/8)^3,4.  Nachts gilt der Tageswert (Näherung)."""
    g0h = sp["g0"] * sp["sin_a"]
    gcs = 0.75 * g0h                                       # einfacher Klarhimmel
    tg = np.bincount(TAG, ghi, 365)
    tc = np.bincount(TAG, gcs, 365)
    r = np.clip(tg / np.maximum(tc, 1), 0, 1)
    n8 = 8 * np.clip((1 - r) / 0.75, 0, 1) ** (1 / 3.4)
    return (n8 * 10 / 8)[TAG]


def himmelstemperatur(te, rf, ghi, sp):
    """ε_klar = 0,711 + 0,56(θ_d/100) + 0,73(θ_d/100)²  (Berdahl-Martin)
    ε = ε_klar·(1 + 0,0224N − 0,0035N² + 0,00028N³)   (Clark-Allen, N in Zehnteln)
    T_Himmel = ε^¼ · T_e"""
    td = taupunkt(te, rf)
    e0 = 0.711 + 0.56 * td / 100 + 0.73 * (td / 100) ** 2
    N = bewoelkung_zehntel(ghi, sp)
    eps = np.clip(e0 * (1 + 0.0224 * N - 0.0035 * N**2 + 0.00028 * N**3), 0.5, 1.0)
    return eps**0.25 * (te + 273.15) - 273.15, N


# --------------------------------------------------------------------------- Wind
def wind_standort(v_mess, z_geb=6.0, z0_geb=0.3, z0_mess=0.3, z_mess=10.0, topo=1.0):
    """EN 1991-1-4: v(z) = k_r·ln(z/z0)·v_b,  k_r = 0,19·(z0/0,05)^0,07,  c_o = Topografie.
    Umrechnung Messstation -> Gebäude: v_geb = v_mess·[k_r,g ln(z_g/z0_g)]/[k_r,m ln(z_m/z0_m)]·c_o"""
    kr = lambda z0: 0.19 * (z0 / 0.05) ** 0.07           # noqa: E731
    f = kr(z0_geb) * np.log(max(z_geb, 2 * z0_geb) / z0_geb) / (kr(z0_mess) * np.log(z_mess / z0_mess))
    return v_mess * f * topo


# Sherman-Grimsrud (LBL) Koeffizienten, ASHRAE Fundamentals, Einheiten (L/s)², cm⁴, K, m/s
C_STACK = {1: 0.000145, 2: 0.000290, 3: 0.000435}
C_WIND = {1: {1: 0.000319, 2: 0.000420}, 2: {1: 0.000246, 2: 0.000325},
          3: {1: 0.000174, 2: 0.000231}, 4: {1: 0.000104, 2: 0.000137},
          5: {1: 0.000032, 2: 0.000042}}


def infiltration_lbl(n50, volumen, te, v_geb, theta_i=20.0, geschosse=2, klasse=3, exp=0.65):
    """Q = A_L·√(C_s·|ΔT| + C_w·v²)  [L/s]
    A_L (wirksame Leckfläche bei 4 Pa) aus Blower-Door: Q_4 = Q_50·(4/50)^n,  A_L = Q_4/√(2·4/ρ)
    Rückgabe: Luftwechsel n(t) [1/h]"""
    q50 = n50 * volumen / 3600
    q4 = q50 * (4 / 50) ** exp
    al_cm2 = q4 / np.sqrt(2 * 4 / 1.2) * 1e4
    q = al_cm2 * np.sqrt(C_STACK[geschosse] * np.abs(theta_i - te) + C_WIND[klasse][geschosse] * v_geb**2)
    return q / 1000 * 3600 / volumen


# --------------------------------------------------------------------------- Erdreich
def kusuda_fit(te):
    """Harmonische Anpassung θe(t) ≈ θm + a·cos ωt + b·sin ωt  ->  θm, Amplitude A, Phase t0."""
    t = np.arange(len(te))
    w = 2 * np.pi / len(te)
    X = np.c_[np.ones_like(t), np.cos(w * t), np.sin(w * t)]
    c, *_ = np.linalg.lstsq(X, te, rcond=None)
    amp = np.hypot(c[1], c[2])
    t0 = (np.arctan2(-c[2], -c[1]) / w) % len(te)        # Zeitpunkt des Minimums
    return c[0], amp, t0


def erdreich(te, tiefe, a=0.7e-6, d_oberfl=1.0, amp_faktor=0.85):
    """Kusuda-Achenbach: θ(z,t) = θm + Δθ_O − A_O·e^(−z/d)·cos(ω(t − t0) − z/d),  d = √(2a/ω)
    a: Temperaturleitfähigkeit Boden [m²/s] (lehmig-feucht ≈ 0,5…0,9·10⁻⁶),
    Δθ_O: Oberfläche wärmer als Luft (Schnee, Bewuchs), A_O = amp_faktor·A_Luft."""
    tm, amp, t0 = kusuda_fit(te)
    w = 2 * np.pi / (H * 3600)
    d = np.sqrt(2 * a / w)
    t = np.arange(H)
    return (tm + d_oberfl - amp_faktor * amp * np.exp(-tiefe / d)
            * np.cos(2 * np.pi * (t - t0) / H - tiefe / d)), d


# --------------------------------------------------------------------------- Pufferraum
@dataclass
class Flaeche:
    """Hüllfläche des Pufferraums nach außen."""
    name: str
    a: float
    u: float
    neigung: float = 90.0
    azimut: float = 0.0
    alpha_s: float = 0.6          # solarer Absorptionsgrad (opak)
    eps: float = 0.9              # langwelliger Emissionsgrad
    glas: bool = False
    g: float = 0.0
    dach: bool = False            # Schnee kann liegen bleiben


@dataclass
class Pufferraum:
    name: str
    h_iu: float                   # Leitwert beheizt -> Puffer [W/K] (Trennbauteil U·A)
    flaechen: list
    volumen: float
    n_ue: float                   # Luftwechsel Puffer <-> außen [1/h] (bei 3 m/s Wind)
    c_u: float                    # Speicherkapazität [Wh/K]
    h_ug: float = 0.0             # Leitwert zum Erdreich [W/K]
    tiefe_erdreich: float = 1.5
    gewinne_heizzeit: float = 0.0  # z. B. Kessel/Leitungen im Keller [W]
    koppel_m3h: float = 0.0       # Warmluft nutzen (Tür auf), wenn θu > θi + 1 K, tagsüber
    f_ausweis: float = 0.9        # pauschaler Temperaturkorrekturfaktor (Annahme)
    v_faktor: float = 1.0


def solair(fl: Flaeche, w, I, v_geb, t_himmel, schnee_m):
    """θ_sa = θe + (α_s·I − ε·F_Himmel·h_r·(θe − θ_Himmel))/h_e,   F_Himmel = (1+cosβ)/2
    h_e = h_c + h_r,  h_c = 4 + 4·v,  h_r = 4·ε·σ·T_m³ ≈ 4,6·ε (bei 0 °C)
    Schnee am Dach (> 2 cm): keine Absorption, Oberfläche ≈ min(0, θe) und R_Schnee = d/0,15"""
    te = w["te"]
    f_h = (1 + np.cos(np.radians(fl.neigung))) / 2
    tm = (te + 273.15 + t_himmel + 273.15) / 2
    hr = 4 * fl.eps * SIGMA * tm**3
    hc = 4 + 4 * v_geb
    he = hc + hr
    a_eff = 0.0 if fl.glas else fl.alpha_s
    tsa = te + (a_eff * I - fl.eps * f_h * hr * (te - t_himmel)) / he
    r_schnee = np.zeros(H)
    if fl.dach and schnee_m is not None:
        liegt = schnee_m > 0.02
        tsa = np.where(liegt, np.minimum(te, 0.0), tsa)
        r_schnee = np.where(liegt, np.minimum(schnee_m, 0.4) / 0.15, 0.0)
    # wind- und schneeabhängiger U-Wert: 1/U' = 1/U − R_se,norm + 1/h_e + R_Schnee
    u_t = 1.0 / (1.0 / fl.u - 0.04 + 1.0 / he + r_schnee)
    return tsa, u_t


def simuliere_puffer(p: Pufferraum, w: dict, sp: dict, theta_i=20.0, z0_geb=0.3,
                     horizont=0.0, albedo_schnee=True, mit_strahlung=True, mit_wind=True,
                     bedarf=None, t_lueften=26.0, n_lueften=8.0):
    """Pufferknoten u, beheizter Raum fest auf θi (isoliert den Puffereffekt):
    C_u(θu⁺ − θu) = Σ_k H_k(t)(θ_sa,k − θu⁺) + H_v(t)(θe − θu⁺) + H_ug(θg − θu⁺)
                    + H_iu(θi − θu⁺) + Φ_sol + Φ_int
    Verlust des beheizten Bereichs:  Q_iu = Σ_Heizzeit [H_iu(θi − θu) − 0,34·V̇_K·(θu − θi)⁺]
    Gewinne (θu > θi) zählen nur bis zum stündlichen Heizbedarf des Hauses (bedarf [W]):
      Q_iu = Σ_Heizzeit [max(0, q) − min(max(0, −q), Φ_Bedarf)]
    Überhitzung: ab θu > t_lueften öffnen die Bewohner (n_lueften).
    Wirksamer Faktor:  b_eff = Q_iu / Σ_Heizzeit H_iu(θi − θe)"""
    te = w["te"]
    v = wind_standort(w["wind"], z0_geb=z0_geb) * p.v_faktor if mit_wind else np.full(H, 3.0)
    dni, dhi, _ = erbs(w["ghi"], sp)
    schnee = w.get("schnee")
    schnee_m = None if schnee is None else schnee / 100
    alb = np.where((schnee_m is not None) and albedo_schnee and True, 0.2, 0.2)
    if schnee_m is not None and albedo_schnee:
        alb = np.where(schnee_m > 0.02, 0.6, 0.2)
    if mit_strahlung:
        t_h, _ = himmelstemperatur(te, w["rf"], w["ghi"], sp)
    else:
        t_h = te.copy()
    tsa_l, h_l, phi_sol = [], [], np.zeros(H)
    for fl in p.flaechen:
        I = flaechenstrahlung(w["ghi"], dni, dhi, sp, fl.neigung, fl.azimut, alb, horizont) \
            if mit_strahlung else np.zeros(H)
        tsa, u_t = solair(fl, w, I, v, t_h, schnee_m if mit_strahlung else None)
        if not mit_strahlung:
            tsa, u_t = te, np.full(H, fl.u)
        tsa_l.append(tsa)
        h_l.append(fl.a * u_t)
        if fl.glas:
            phi_sol += fl.a * fl.g * 0.9 * 0.85 * I            # 0,85: Rahmen/Sprossen
    tsa_a, h_a = np.array(tsa_l), np.array(h_l)
    sum_h = h_a.sum(0)
    sum_ht = (h_a * tsa_a).sum(0)
    n_t = p.n_ue * (0.6 + 0.4 * v / 3.0) if mit_wind else np.full(H, p.n_ue)
    h_v = 0.34 * n_t * p.volumen
    tg, _ = erdreich(te, p.tiefe_erdreich) if p.h_ug > 0 else (np.zeros(H), 0)
    an = heizbetrieb(te)
    phi_int = np.where(an, p.gewinne_heizzeit, 0.0)
    hk = 0.34 * p.koppel_m3h
    tu = np.empty(H)
    x = theta_i - 5
    for t in range(H):
        num = p.c_u * x + sum_ht[t] + h_v[t] * te[t] + p.h_ug * tg[t] + p.h_iu * theta_i \
            + phi_sol[t] + phi_int[t]
        den = p.c_u + sum_h[t] + h_v[t] + p.h_ug + p.h_iu
        x = num / den
        if x > t_lueften:                                   # Bewohner lüften den Puffer
            hx = 0.34 * n_lueften * p.volumen
            x = (num + hx * te[t]) / (den + hx)
        if hk and an[t] and x > theta_i + 1 and 9 <= STUNDE[t] < 17:   # Warmluft hereinholen
            x = (num + hk * theta_i) / (den + hk)
        tu[t] = x
    q_tr = np.where(an, p.h_iu * (theta_i - tu), 0)
    koppel = np.where(an & (tu > theta_i + 1) & (STUNDE >= 9) & (STUNDE < 17),
                      hk * (tu - theta_i), 0) if hk else np.zeros(H)
    gewinn = np.maximum(-q_tr, 0) + koppel
    if bedarf is not None:
        gewinn_nutz = np.minimum(gewinn, bedarf)
    else:
        gewinn_nutz = gewinn
    q = (np.maximum(q_tr, 0) - gewinn_nutz).sum() / 1000
    q_ref = np.where(an, p.h_iu * (theta_i - te), 0).sum() / 1000
    # stationär EN ISO 13789 (ohne Sonne, Speicher, Erdreich-Dynamik)
    h_ue = sum(f.a * f.u for f in p.flaechen) + 0.34 * p.n_ue * p.volumen
    b_13789 = (h_ue + p.h_ug * 0) / (p.h_iu + h_ue + p.h_ug) if p.h_ug == 0 else None
    return {"theta_u": tu, "Q_kWh": q, "Q_ref_kWh": q_ref, "b_eff": q / q_ref,
            "Q_ausweis_kWh": p.f_ausweis * q_ref, "b_13789": b_13789,
            "theta_u_heizzeit": float(tu[an].mean()), "koppel_kWh": koppel.sum() / 1000,
            "gewinn_kWh": gewinn.sum() / 1000, "gewinn_nutzbar_kWh": gewinn_nutz.sum() / 1000,
            "solar_kWh": phi_sol[an].sum() / 1000}


# --------------------------------------------------------------------------- Testhaus-Puffer
def dachraum(neigung=35.0, first_az=0.0, n_ue=3.0, u_dach=3.5, spannweite=9.4, laenge=9.4):
    """Kaltdach über oberster Geschoßdecke (88 m², U 0,9). first_az: 0 -> Dachflächen S/N,
    90 -> Dachflächen O/W. Ziegeldeckung ohne Dämmung, U_Dachhaut ≈ 3,5 (inkl. Hinterlüftung)."""
    b = np.radians(neigung)
    a_dach = spannweite / np.cos(b) * laenge / 2              # je Dachseite
    h_first = spannweite / 2 * np.tan(b)
    a_giebel = spannweite * h_first / 2
    az1 = first_az
    fl = [Flaeche("Dach 1", a_dach, u_dach, neigung, az1, 0.7, 0.9, dach=True),
          Flaeche("Dach 2", a_dach, u_dach, neigung, az1 + 180, 0.7, 0.9, dach=True),
          Flaeche("Giebel 1", a_giebel, 1.2, 90, az1 + 90),
          Flaeche("Giebel 2", a_giebel, 1.2, 90, az1 - 90)]
    vol = spannweite * laenge * h_first / 2
    return Pufferraum(f"Dachraum {neigung:.0f}°", h_iu=88 * 0.9, flaechen=fl, volumen=vol,
                      n_ue=n_ue, c_u=88 * 25 + 2 * a_dach * 15, f_ausweis=0.9)


def keller(gewinne=0.0, n_ue=0.3, tiefe=2.0, umfang=37.6, flaeche=88.0):
    """Unbeheizter Keller: Kellerdecke 88 m² U 1,0; Kellerwände 30 cm Beton/Stein ungedämmt,
    0,4 m über Terrain; Fußboden auf Erdreich. Erdreich-Leitwert nach EN ISO 13370 (Näherung):
    U_bw ≈ 2λ/(πz)·(1 + 0,5·d_t/(d_t+z))·ln(z/d_w + 1),  U_bf ≈ 2λ/(πB'+d_t)·ln(πB'/d_t + 1)"""
    lam = 2.0
    bq = flaeche / (0.5 * umfang)
    dt = 0.3 + lam * (0.17 + 0.15 + 0.04)
    dw = lam * (0.13 + 0.15 + 0.04)
    u_bf = 2 * lam / (np.pi * bq + dt + 0.5 * tiefe) * np.log(np.pi * bq / (dt + 0.5 * tiefe) + 1)
    u_bw = 2 * lam / (np.pi * tiefe) * (1 + 0.5 * dt / (dt + tiefe)) * np.log(tiefe / dw + 1)
    h_ug = flaeche * u_bf + tiefe * umfang * u_bw
    fl = [Flaeche("Sockel über Terrain", 0.4 * umfang, 1.6, 90, 0, 0.6)]
    return Pufferraum("Keller unbeheizt" + (" + Kessel/Leitungen" if gewinne else ""),
                      h_iu=88 * 1.0, flaechen=fl, volumen=flaeche * 2.3, n_ue=n_ue,
                      c_u=flaeche * 60, h_ug=h_ug, tiefe_erdreich=tiefe * 0.75,
                      gewinne_heizzeit=gewinne, f_ausweis=0.5), {"U_bf": u_bf, "U_bw": u_bw,
                                                                  "H_ug": h_ug}


def wintergarten(u_glas=1.1, g=0.6, koppel=0.0, n_ue=0.8, azimut=0.0):
    """Unbeheizter Wintergarten 4 × 3 m vor der Südfassade.
    Trennwand 12 m² (U 1,2) + Tür/Fenster 4 m² (U 2,8): H_iu = 25,6 W/K"""
    fl = [Flaeche("Front", 4 * 2.6, u_glas, 90, azimut, glas=True, g=g),
          Flaeche("Seite O", 3 * 2.6, u_glas, 90, azimut - 90, glas=True, g=g),
          Flaeche("Seite W", 3 * 2.6, u_glas, 90, azimut + 90, glas=True, g=g),
          Flaeche("Glasdach", 12.4, u_glas + 0.3, 15, azimut, glas=True, g=g, dach=True)]
    return Pufferraum("Wintergarten" + (" + Warmluftnutzung" if koppel else ""),
                      h_iu=12 * 1.2 + 4 * 2.8, flaechen=fl, volumen=12 * 2.7, n_ue=n_ue,
                      c_u=12 * 40, koppel_m3h=koppel, f_ausweis=0.7)


def garage():
    """Angebaute Garage 6 × 3 m, gemeinsame Wand 15 m² U 1,2, Tor undicht."""
    fl = [Flaeche("Wände", 30, 1.4, 90, 90), Flaeche("Tor", 7, 3.0, 90, 180),
          Flaeche("Dach", 18, 1.5, 5, 0, 0.8, dach=True)]
    return Pufferraum("Garage angebaut", h_iu=15 * 1.2, flaechen=fl, volumen=18 * 2.5,
                      n_ue=2.0, c_u=18 * 30, f_ausweis=0.8)
