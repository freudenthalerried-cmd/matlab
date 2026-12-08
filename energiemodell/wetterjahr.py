"""Echtes Wetterjahr im Modellformat (Linz Stadt + Wind Hörsching + Schnee), gemeinsam genutzt."""
import csv
from functools import lru_cache

import numpy as np

import energiemodell as em
import standort_puffer as sp_
import wetter_geosphere as wg

SP = sp_.sonnenstand(48.30)


@lru_cache(maxsize=1)
def schnee_tage():
    d = {}
    f = wg.RAW / "d_schnee_2007_2025.csv"
    if not f.exists():
        return d
    for x in csv.DictReader(open(f)):
        if x["station"] == "56" and x["time"][5:10] != "02-29":
            v = x["sh_manu"] or x["sh"]
            d.setdefault(int(x["time"][:4]), []).append(float(v) if v else 0.0)
    return d


def modellwetter(jahr, ghi_klima=None):
    """ghi_klima: stündliche mittlere Globalstrahlung (8760) als Ersatz für Jahre vor 2007."""
    w = wg.stundenjahr(3202, jahr)
    if w is None:
        return None
    w["ghi_ersatz"] = w["ghi"] is None
    if w["ghi"] is None:
        if ghi_klima is None:
            return None
        w["ghi"] = ghi_klima.copy()
    hw = wg.stundenjahr(5000, jahr)
    if hw is not None and hw["wind"] is not None:
        w["wind_ref"] = hw["wind"]           # Flughafen: freies Gelände, z0 ≈ 0,03 m
        w["te_hoersching"] = hw["te"]
    else:
        w["wind_ref"] = w["wind"] * 2.8      # Stadtstation abgeschattet (Mittelverhältnis)
    if w["rf"] is None:
        w["rf"] = np.full(em.H, 80.0)
    s = schnee_tage().get(jahr)
    w["schnee"] = np.repeat(np.array(s[:365] + [0] * (365 - len(s[:365]))), 24) if s else None
    dni, dhi, _ = sp_.erbs(w["ghi"], SP)
    alb = np.where(w["schnee"] > 2, 0.6, 0.2) if w["schnee"] is not None else 0.2
    w["sol"] = {o: sp_.flaechenstrahlung(w["ghi"], dni, dhi, SP, 90, az, alb)
                for o, az in em.ORIENT.items()}
    w["wind"] = sp_.wind_standort(w["wind_ref"], z_geb=6, z0_geb=0.3, z0_mess=0.03)
    return w
