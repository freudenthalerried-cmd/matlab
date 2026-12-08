"""
Prototyp: verbrauchskalibriertes Stundenmodell vs. Energieausweis-Monatsbilanz
==============================================================================

Bausteine
  1. wetter_synthetisch()          stündliches Testwetter (Temperatur, Sonne, Wind)
  2. Gebaeude                      Bauteile, Fenster, Speichermasse
  3. energieausweis_monatsbilanz() vereinfachte Nachbildung der Monatsbilanz
                                   (Prinzip ÖNORM B 8110-6 / EN ISO 13790), Normnutzung
  4. simuliere()                   stündliches 2-Knoten-RC-Modell (Prinzip EN ISO 52016-1 /
                                   13790 5R1C), reale Nutzung, vektorisiert über N Parametersätze
  5. kalibriere()                  Bayes-Kalibrierung gegen Monatsabrechnung:
                                   MAP (least_squares) + Ensemble-MCMC (Stretch-Move)
  6. waermepumpe_jaz()             stündliche COP über Heizkurve -> echte JAZ

Einheiten: Leistung W, Energie Wh/kWh, Leitwert W/K, Kapazität Wh/K, Zeitschritt 1 h.
Keine normkonforme Energieausweis-Software. Das hier ist ein Methodenvergleich.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace

import numpy as np
from scipy.optimize import least_squares

H = 8760
MONATSTAGE = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])
MONAT = np.repeat(np.arange(12), MONATSTAGE * 24)        # Monatsindex je Stunde
STUNDE = np.tile(np.arange(24), 365)
TAG = np.arange(H) // 24
RHO_CP_LUFT = 0.34                                         # Wh/(m³K)
ORIENT = {"S": 0.0, "O": -90.0, "W": 90.0, "N": 180.0}     # Azimut, Süd = 0, West positiv


# --------------------------------------------------------------------------- Wetter
def wetter_synthetisch(seed: int, breite: float = 48.3, t_mittel: float = 9.5,
                       t_amp: float = 10.5, rauschen: bool = True) -> dict:
    """Stündliches Testjahr (Klima ähnlich dem oberösterreichischen Zentralraum).

    θe(t) = θm − A·cos(2π(d−15)/365) + a_d(d)·cos(2π(h−15)/24) + ε(t),  ε: AR(1)
    Sonne: Sonnenstand + Klarhimmel  DNI_cs = G0·0.7^(AM^0.678), Bewölkung als
    Klarheitsindex k(d). Vertikale Flächen isotrop: I = DNI·max(0,cosθ) + DHI/2 + ρ·GHI/2.
    rauschen=False liefert das „Normjahr“ (langjährige Mittel, für die Monatsbilanz).
    """
    rng = np.random.default_rng(seed)
    t = np.arange(H)
    d = t / 24.0
    h = t % 24
    saison = -np.cos(2 * np.pi * (d - 15) / 365)
    a_d = 3.5 + 1.5 * saison                       # Tagesamplitude: Winter 2 K, Sommer 5 K
    te = t_mittel + t_amp * saison + a_d * np.cos(2 * np.pi * (h - 15) / 24)

    k_mittel = 0.55 + 0.12 * saison                # Winter trüber (Nebel, Inversion)
    if rauschen:
        phi = 0.985                                 # Wetterlagen halten Tage
        eps = np.zeros(H)
        z = rng.normal(0.0, 3.6 * np.sqrt(1 - phi**2), H)
        for i in range(1, H):
            eps[i] = phi * eps[i - 1] + z[i]
        te = te + eps
        kd = np.zeros(365)
        zk = rng.normal(0, 0.22, 365)
        for i in range(1, 365):
            kd[i] = 0.6 * kd[i - 1] + zk[i]
        k = np.clip(k_mittel + kd[TAG] - 0.02 * eps, 0.08, 1.0)   # kalt-trüb gekoppelt
        wind = np.repeat(rng.lognormal(np.log(2.6), 0.45, 365), 24)
    else:
        k = k_mittel
        wind = np.full(H, 2.9)

    # Sonnenstand (wahre Ortszeit = Stunde + 0,5)
    n = TAG + 1
    phi_b = np.radians(breite)
    dekl = np.radians(23.45) * np.sin(2 * np.pi * (284 + n) / 365)
    omega = np.radians(15.0 * (h + 0.5 - 12))
    sin_alt = np.sin(phi_b) * np.sin(dekl) + np.cos(phi_b) * np.cos(dekl) * np.cos(omega)
    sin_alt = np.clip(sin_alt, 0.0, 1.0)
    alt = np.arcsin(sin_alt)
    az = np.arctan2(np.sin(omega), np.cos(omega) * np.sin(phi_b) - np.tan(dekl) * np.cos(phi_b))
    g0 = 1361 * (1 + 0.033 * np.cos(2 * np.pi * n / 365))
    with np.errstate(divide="ignore", over="ignore"):
        am = np.where(sin_alt > 0.02, 1 / np.maximum(sin_alt, 0.02), 50)
        dni_cs = np.where(sin_alt > 0.02, g0 * 0.7 ** (am**0.678), 0.0)
    dni = dni_cs * k**1.5
    dhi = dni_cs * sin_alt * (0.12 + 0.30 * (1 - k))
    ghi = dni * sin_alt + dhi
    sol = {}
    for o, gam in ORIENT.items():
        cos_t = np.cos(alt) * np.cos(az - np.radians(gam))
        sol[o] = dni * np.maximum(cos_t, 0) + 0.5 * dhi + 0.5 * 0.2 * ghi
    return {"te": te, "sol": sol, "ghi": ghi, "wind": wind}


# --------------------------------------------------------------------------- Gebäude
@dataclass
class Bauteil:
    name: str
    flaeche: float          # m²
    u: float                # W/(m²K)
    f_t: float = 1.0        # Temperaturkorrektur (Keller, Dachraum)
    bestand: bool = True    # True: U-Wert aus Katalog geschätzt -> wird kalibriert (k_U)


@dataclass
class Gebaeude:
    bgf: float = 140.0                       # Brutto-Grundfläche m²
    volumen: float = 330.0                   # beheiztes Netto-Luftvolumen m³
    bauteile: list = field(default_factory=lambda: [
        Bauteil("Außenwand 30 cm Hochlochziegel", 165.0, 1.20),
        Bauteil("Oberste Geschoßdecke", 88.0, 0.90, 0.90),
        Bauteil("Kellerdecke", 88.0, 1.00, 0.50),
    ])
    fenster: dict = field(default_factory=lambda: {"S": 11.0, "O": 6.0, "W": 6.0, "N": 3.5})
    u_fenster: float = 2.8
    g_wert: float = 0.75
    f_rahmen_versch: float = 0.55            # Rahmenanteil × Verschattung × Verschmutzung
    du_wb: float = 0.10                      # Wärmebrückenzuschlag W/(m²K) auf Hüllfläche
    wb_bestand: bool = True
    c_m_spez: float = 60.0                   # wirksame Speicherkapazität Wh/(m²K) BGF
    p_max: float = 15000.0                   # Kesselleistung W

    @property
    def a_fenster(self) -> float:
        return sum(self.fenster.values())

    @property
    def a_huelle(self) -> float:
        return sum(b.flaeche for b in self.bauteile) + self.a_fenster

    def leitwerte(self, k_u=1.0):
        """H_op+wb (opak inkl. Wärmebrücken, über Speicherknoten) und H_w (Fenster, direkt).
        H_T = Σ A_i·U_i·f_i·(k_U falls Bestand) + ΔU_WB·A_Hülle + A_w·U_w"""
        k_u = np.asarray(k_u, float)
        h_op = sum(b.flaeche * b.u * b.f_t * (k_u if b.bestand else 1.0) for b in self.bauteile)
        h_wb = self.du_wb * self.a_huelle * (k_u if self.wb_bestand else 1.0)
        return h_op + h_wb, self.a_fenster * self.u_fenster

    def solar_gewinn(self, sol: dict) -> np.ndarray:
        """Φ_s(t) = Σ_o A_w,o · g · F_F · F_S · 0,9 · I_o(t)   [W]  (0,9: Winkelabhängigkeit g)"""
        return sum(a * self.g_wert * self.f_rahmen_versch * 0.9 * sol[o]
                   for o, a in self.fenster.items())


# --------------------------------------------------------------------------- Nutzung
@dataclass
class Nutzung:
    personen: int = 3
    absenkung_k: float = 3.0                 # Nachtabsenkung 22–6 Uhr
    urlaub_tage: tuple = ()                  # Tage im Jahr (0..364) mit 12 °C Frostschutz
    qi_faktor: float = 1.0                   # Skalierung innere Lasten
    fenster_sommer_n: float = 1.5            # Zusatzlüftung, wenn θi > 24 °C (1/h)

    def innere_lasten(self, bgf: float) -> np.ndarray:
        """Φ_int(t) [W]: Grundlast Geräte + Personen (≈ 80 W sensibel) mit Anwesenheitsprofil."""
        anwesend = np.select([(STUNDE >= 7) & (STUNDE < 17), (STUNDE >= 17) & (STUNDE < 23)],
                             [0.45, 1.0], 0.9)
        geraete = 150 + 250 * ((STUNDE >= 17) & (STUNDE < 22)) + 120 * ((STUNDE >= 6) & (STUNDE < 8))
        phi = (geraete + self.personen * 80 * anwesend) * self.qi_faktor
        if self.urlaub_tage:
            phi = np.where(np.isin(TAG, self.urlaub_tage), 60.0, phi)
        return phi

    def sollwert_offset(self) -> np.ndarray:
        nacht = (STUNDE >= 22) | (STUNDE < 6)
        return -self.absenkung_k * nacht


# --------------------------------------------------------------------------- Methode A
def energieausweis_monatsbilanz(geb: Gebaeude, normwetter: dict, theta_i=20.0, n_l=0.4,
                                qi=3.75, c_spez=30.0, e_sys=1.35, wwwb=12.78) -> dict:
    """Vereinfachte Monatsbilanz mit Normnutzung (Prinzip ÖNORM B 8110-6 / EN ISO 13790).

    Q_L,m = (H_T + H_V)·(θi − θe,m)·t_m                Verluste
    Q_g,m = Q_i,m + Q_s,m,  Q_i = q_i·BGF·t_m           Gewinne
    τ = C/(H_T + H_V),  a = 1 + τ/15                    Zeitkonstante, numerischer Parameter
    γ = Q_g/Q_L,  η = (1 − γ^a)/(1 − γ^(a+1))           Ausnutzungsgrad
    Q_h,m = max(0, Q_L,m − η·Q_g,m)
    HWB = ΣQ_h/BGF,   HEB ≈ (HWB + WWWB)·e_sys          (e_sys: pauschale Aufwandszahl)
    """
    te_m = np.array([normwetter["te"][MONAT == m].mean() for m in range(12)])
    qs_w = geb.solar_gewinn(normwetter["sol"])
    qs_m = np.array([qs_w[MONAT == m].mean() for m in range(12)])
    h_opwb, h_w = geb.leitwerte(1.0)
    h_t = float(h_opwb + h_w)
    h_v = RHO_CP_LUFT * n_l * geb.volumen
    t_m = MONATSTAGE * 24.0
    q_l = np.maximum((h_t + h_v) * (theta_i - te_m) * t_m / 1000, 0)
    q_g = (qi * geb.bgf + qs_m) * t_m / 1000
    tau = c_spez * geb.bgf / (h_t + h_v)
    a = 1 + tau / 15
    gam = np.where(q_l > 0, q_g / np.maximum(q_l, 1e-9), 99)
    eta = np.where(np.abs(gam - 1) < 1e-6, a / (a + 1), (1 - gam**a) / (1 - gam ** (a + 1)))
    q_h = np.maximum(q_l - eta * q_g, 0)
    hwb = q_h.sum() / geb.bgf
    heb_m = (q_h + wwwb * geb.bgf / 12) * e_sys                     # kWh je Monat
    return {"H_T": h_t, "H_V": h_v, "tau_h": tau, "eta": eta, "gamma": gam, "Q_h_m": q_h,
            "HWB": hwb, "HEB": (hwb + wwwb) * e_sys, "E_monat": heb_m, "E_jahr": heb_m.sum()}


# --------------------------------------------------------------------------- Methode B
PARAM = ["k_U", "n0", "theta", "eta_h", "q_ww"]
PARAM_TXT = {"k_U": "U-Wert-Faktor Bestand [-]", "n0": "Luftwechsel Infiltration+Lüftung [1/h]",
             "theta": "Raum-Sollwert tagsüber, effektiv [°C]", "eta_h": "Nutzungsgrad Heizung [-]",
             "q_ww": "Warmwasser-Nutzwärme [kWh/d]"}


def heizbetrieb(te: np.ndarray, grenze=14.0) -> np.ndarray:
    """Sommerabschaltung wie in der Praxis: Heizung aus, wenn 48-h-Mittel θe > Heizgrenze."""
    k = np.ones(48) / 48
    gl = np.convolve(np.r_[np.full(47, te[0]), te], k, mode="valid")
    return gl < grenze


def simuliere(geb: Gebaeude, wetter: dict, p: dict, nutzung: Nutzung,
              temperaturen: bool = False) -> dict:
    """Stündliches 2-Knoten-RC-Modell, implizites Euler-Verfahren, N Parametersätze parallel.

    Knoten i (Luft+Möbel, C_i) und m (Bauteilmasse, C_m):
      C_i·(θi⁺ − θi)/Δt = H_ms(θm⁺ − θi⁺) + H_ea(t)(θe − θi⁺) + Φ_ia + Φ_h
      C_m·(θm⁺ − θm)/Δt = H_ms(θi⁺ − θm⁺) + H_em(θe − θm⁺) + Φ_m
    H_ea = H_w + 0,34·n(t)·V,  n(t) = n0·(0,75 + 0,05·v_wind + 0,012·|20 − θe|) (+ Sommerlüftung)
    H_ms = 9,1·A_m, A_m = 3,5·BGF (schwer),  H_em = 1/(1/H_op − 1/H_ms)
    Regler ideal: Φ_h = clip((θset − θi,frei)/s, 0, P_max),  s = ∂θi⁺/∂Φ_h = a22/det
    Endenergie: E = Q_h/η_h + Q_ww/(0,85·η_h)
    """
    k_u, n0, th, eta_h, q_ww = np.broadcast_arrays(*[np.atleast_1d(np.asarray(p[k], float))
                                                     for k in PARAM])
    N = k_u.size
    h_opwb, h_w = geb.leitwerte(k_u)
    h_ms = 9.1 * 3.5 * geb.bgf
    h_em = 1.0 / (1.0 / h_opwb - 1.0 / h_ms)
    c_i = RHO_CP_LUFT * geb.volumen + 8.0 * geb.bgf
    c_m = geb.c_m_spez * geb.bgf
    te = wetter["te"]
    n_prof = 0.75 + 0.05 * wetter["wind"] + 0.012 * np.abs(20 - te)
    phi_s = geb.solar_gewinn(wetter["sol"])
    phi_int = nutzung.innere_lasten(geb.bgf)
    phi_a = 0.5 * phi_int + 0.1 * phi_s
    phi_m = 0.5 * phi_int + 0.9 * phi_s
    off = nutzung.sollwert_offset()
    urlaub = np.isin(TAG, nutzung.urlaub_tage) if nutzung.urlaub_tage else np.zeros(H, bool)
    an = heizbetrieb(te)
    a22 = c_m + h_ms + h_em
    vv = RHO_CP_LUFT * geb.volumen

    ti = np.full(N, 20.0)
    tm = np.full(N, 19.0)
    qh = np.zeros((12, N))
    ti_h = np.empty((H, N)) if temperaturen else None
    for t in range(H):
        n = n0 * n_prof[t] + np.where(ti > 24.0, nutzung.fenster_sommer_n, 0.0)
        h_ea = h_w + vv * n
        a11 = c_i + h_ms + h_ea
        det = a11 * a22 - h_ms * h_ms
        b1 = c_i * ti + h_ea * te[t] + phi_a[t]
        b2 = c_m * tm + h_em * te[t] + phi_m[t]
        ti0 = (b1 * a22 + h_ms * b2) / det
        if an[t]:
            tset = 12.0 if urlaub[t] else th + off[t]
            s = a22 / det
            ph = np.clip((tset - ti0) / s, 0.0, geb.p_max)
        else:
            s, ph = 0.0, 0.0
        ti = ti0 + s * ph
        tm = (a11 * b2 + h_ms * (b1 + ph)) / det
        qh[MONAT[t]] += ph
        if temperaturen:
            ti_h[t] = ti
    qh = qh.T / 1000.0                                                   # (N,12) kWh
    ww_saison = 1 + 0.12 * np.cos(2 * np.pi * (np.cumsum(MONATSTAGE) - MONATSTAGE / 2 - 15) / 365)
    qww = q_ww[:, None] * MONATSTAGE[None, :] * ww_saison[None, :]
    e = qh / eta_h[:, None] + qww / (0.85 * eta_h[:, None])
    out = {"Q_h_m": qh, "Q_ww_m": qww, "E_monat": e, "E_jahr": e.sum(1)}
    if temperaturen:
        out["theta_i"] = ti_h
    return out


# --------------------------------------------------------------------------- Kalibrierung
PRIOR_MU = np.array([1.00, 0.40, 21.0, 0.80, 5.0])
PRIOR_SD = np.array([0.25, 0.15, 1.5, 0.08, 3.0])
LB = np.array([0.40, 0.10, 16.0, 0.50, 0.5])
UB = np.array([1.60, 1.20, 24.0, 0.98, 15.0])


def _sim_vec(geb, wetter, nutzung, X):
    return simuliere(geb, wetter, dict(zip(PARAM, np.atleast_2d(X).T)), nutzung)["E_monat"]


def kalibriere(geb: Gebaeude, wetter: dict, nutzung: Nutzung, messung: np.ndarray,
               walkers: int = 32, schritte: int = 300, burn: int = 120, seed: int = 1,
               log=print) -> dict:
    """Bayes: p(θ|y) ∝ exp(−½Σ((E_m(θ) − y_m)/σ_m)²) · Π N(θ_j; μ_j, s_j²) · 1[LB ≤ θ ≤ UB]
    σ_m = 3 % · y_m + 40 kWh  (Ablesefehler, Abgrenzung, Modellfehler)
    1) MAP über Gauss-Newton/Trust-Region (scipy least_squares), Jacobi-Matrix
       vektorisiert per Vorwärtsdifferenz,
    2) Laplace-Näherung Σ ≈ (JᵀJ)⁻¹,
    3) Posterior-Stichprobe mit affin-invariantem Ensemble-Sampler (Goodman & Weare 2010):
       Stretch-Move  Y = X_j + z·(X_k − X_j),  z ~ g(z) ∝ 1/√z auf [1/a, a], a = 2,
       Annahme mit min(1, z^(d−1)·p(Y)/p(X_k))."""
    sig = 0.03 * messung + 40.0

    def res(X):
        X = np.atleast_2d(X)
        r_d = (_sim_vec(geb, wetter, nutzung, X) - messung) / sig
        r_p = (X - PRIOR_MU) / PRIOR_SD
        return np.hstack([r_d, r_p])

    cache = {}

    def fun(x):
        cache["x"], cache["r"] = x.copy(), res(x)[0]
        return cache["r"]

    def jac(x):
        hstep = 1e-3 * (UB - LB)
        X = np.vstack([x, x + np.diag(hstep)])
        R = res(X)
        return ((R[1:] - R[0]) / hstep[:, None]).T

    log("  MAP-Schätzung ...")
    opt = least_squares(fun, PRIOR_MU.copy(), jac=jac, bounds=(LB, UB), x_scale=PRIOR_SD,
                        xtol=1e-6, ftol=1e-8)
    J = opt.jac
    cov = np.linalg.pinv(J.T @ J)
    log(f"  MAP fertig ({opt.nfev} Auswertungen): " +
        ", ".join(f"{k}={v:.3f}" for k, v in zip(PARAM, opt.x)))

    def logp(X):
        X = np.atleast_2d(X)
        lp = np.full(len(X), -np.inf)
        ok = np.all((X >= LB) & (X <= UB), axis=1)
        if ok.any():
            r = res(X[ok])
            lp[ok] = -0.5 * (r**2).sum(1)
        return lp

    rng = np.random.default_rng(seed)
    d = len(PARAM)
    sd0 = np.sqrt(np.clip(np.diag(cov), 1e-8, None))
    X = np.clip(opt.x + rng.normal(0, 1, (walkers, d)) * 0.5 * sd0, LB + 1e-6, UB - 1e-6)
    lp = logp(X)
    kette, akzeptiert = [], 0
    half = walkers // 2
    log(f"  MCMC: {walkers} Walker × {schritte} Schritte ...")
    for it in range(schritte):
        for s0 in (0, 1):
            idx = np.arange(s0 * half, (s0 + 1) * half)
            other = np.setdiff1d(np.arange(walkers), idx)
            z = ((2.0 - 1) * rng.random(half) + 1) ** 2 / 2.0      # g(z) ∝ 1/√z, a = 2
            partner = X[rng.choice(other, half)]
            Y = partner + z[:, None] * (X[idx] - partner)
            lpy = logp(Y)
            acc = np.log(rng.random(half)) < (d - 1) * np.log(z) + lpy - lp[idx]
            X[idx[acc]], lp[idx[acc]] = Y[acc], lpy[acc]
            akzeptiert += acc.sum()
        if it >= burn:
            kette.append(X.copy())
        if (it + 1) % 50 == 0:
            log(f"    Schritt {it + 1}/{schritte}")
    post = np.concatenate(kette)
    return {"map": opt.x, "cov_laplace": cov, "posterior": post, "sigma": sig,
            "akzeptanz": akzeptiert / (schritte * walkers)}


def ashrae14(sim: np.ndarray, mess: np.ndarray, p: int = 1) -> dict:
    """ASHRAE Guideline 14: NMBE = Σ(y−ŷ)/((n−p)·ȳ),  CV(RMSE) = √(Σ(y−ŷ)²/(n−p))/ȳ.
    Kalibriert (Monatswerte): |NMBE| ≤ 5 %, CV(RMSE) ≤ 15 %."""
    n = len(mess)
    yb = mess.mean()
    nmbe = (mess - sim).sum() / ((n - p) * yb)
    cv = np.sqrt(((mess - sim) ** 2).sum() / (n - p)) / yb
    return {"NMBE_%": 100 * nmbe, "CVRMSE_%": 100 * cv,
            "erfuellt": bool(abs(nmbe) <= 0.05 and cv <= 0.15)}


# --------------------------------------------------------------------------- Wärmepumpe
def waermepumpe_jaz(te: np.ndarray, qh_h: np.ndarray, an: np.ndarray, theta_i=20.0,
                    te_norm=-13.0, vl_norm=55.0, exp_heizk=1.3, eta_carnot=0.45) -> dict:
    """Luft/Wasser-WP stündlich.
    Heizkurve: θ_VL = θi + (θ_VL,N − θi)·((θi − θe)/(θi − θe,N))^(1/n)  (Heizkörper n ≈ 1,3)
    COP = η_C · T_VL/(T_VL − T_Quelle) (T in K, Quelle = Außenluft − 5 K Verdampfer-ΔT,
          Senke = VL + 3 K), begrenzt auf [1,5; 6]; Abtauverlust −8 % bei −2…+5 °C
    JAZ = ΣQ_h / ΣW_el"""
    x = np.clip((theta_i - te) / (theta_i - te_norm), 0, 1.2)
    vl = theta_i + (vl_norm - theta_i) * x ** (1 / exp_heizk)
    t_senke = vl + 273.15 + 3
    t_quelle = te + 273.15 - 5
    cop = np.clip(eta_carnot * t_senke / np.maximum(t_senke - t_quelle, 5), 1.5, 6.0)
    cop = np.where((te > -2) & (te < 5), cop * 0.92, cop)
    w = np.where(an, qh_h / cop, 0)
    return {"JAZ": qh_h.sum() / max(w.sum(), 1e-9), "cop": cop, "vl": vl, "W_el": w.sum() / 1000}


def heizlast_stuendlich(geb, wetter, p_einzel: dict, nutzung) -> np.ndarray:
    """Stündliche Heizleistung für einen Parametersatz (für WP-Auswertung)."""
    # Kurze Wiederholung der Simulation mit Rückgabe der Stundenwerte
    k_u, n0, th = (float(p_einzel[k]) for k in ("k_U", "n0", "theta"))
    h_opwb, h_w = (float(v) for v in geb.leitwerte(k_u))
    h_ms = 9.1 * 3.5 * geb.bgf
    h_em = 1 / (1 / h_opwb - 1 / h_ms)
    c_i = RHO_CP_LUFT * geb.volumen + 8 * geb.bgf
    c_m = geb.c_m_spez * geb.bgf
    te = wetter["te"]
    n_prof = 0.75 + 0.05 * wetter["wind"] + 0.012 * np.abs(20 - te)
    phi_s = geb.solar_gewinn(wetter["sol"])
    phi_int = nutzung.innere_lasten(geb.bgf)
    off = nutzung.sollwert_offset()
    an = heizbetrieb(te)
    a22 = c_m + h_ms + h_em
    ti, tm = 20.0, 19.0
    out = np.zeros(H)
    for t in range(H):
        n = n0 * n_prof[t] + (nutzung.fenster_sommer_n if ti > 24 else 0)
        h_ea = h_w + RHO_CP_LUFT * geb.volumen * n
        a11 = c_i + h_ms + h_ea
        det = a11 * a22 - h_ms**2
        b1 = c_i * ti + h_ea * te[t] + 0.5 * phi_int[t] + 0.1 * phi_s[t]
        b2 = c_m * tm + h_em * te[t] + 0.5 * phi_int[t] + 0.9 * phi_s[t]
        ti0 = (b1 * a22 + h_ms * b2) / det
        s = a22 / det
        ph = min(max((th + off[t] - ti0) / s, 0), geb.p_max) if an[t] else 0.0
        ti = ti0 + s * ph
        tm = (a11 * b2 + h_ms * (b1 + ph)) / det
        out[t] = ph
    return out
