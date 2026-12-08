# P4: Pufferräume, Strahlung auf opake Bauteile und Windexposition: statische Pauschalen gegen dynamische Physik

**Fachpublikation zur Diskussion mit Austrian Standards, Komitee 175**
Stand: 8. Dezember 2026 · Beweisstufe: **B** (physikalisches Stundenmodell mit gemessenem Wetter, **nicht** an Messungen in echten Gebäuden geprüft)

> **Ehrliche Einordnung vorweg:** Diese Publikation widerlegt nichts im strengen Sinn. Sie zeigt mit einer nachvollziehbaren, offengelegten Rechnung, wo statische Pauschalen physikalisch deutlich vom dynamischen Verhalten abweichen. Sie begründet damit **Prüffragen und einen Messvorschlag**. Gegenüber dem Ausschuss sollte sie genau so vorgetragen werden.

---

## Kurzfassung

| Thema | Statisch (EN ISO 13789 bzw. Pauschale) | Dynamisch, Stundenmodell Linz 2007–2025 | Bewertung |
|---|---|---|---|
| **Wintergarten Süd, 2-fach-Glas** | b = 0,68 | **b = 0,19** (0,13–0,25 je Jahr) | große Abweichung, Gewinne fehlen statisch |
| Wintergarten Nord | b = 0,68 | b = 0,29 | große Abweichung |
| Wintergarten Süd mit Warmluftnutzung | b = 0,68 | b ≈ −0,09 (Netto-Gewinn) | statisch nicht abbildbar |
| Dachraum 35°, ungedämmte Dachhaut | b = 0,88 | b = 0,85 (0,80–0,88) | kleine Abweichung |
| Unbeheizter Keller | (Normwert prüfen) | b = 0,49 (0,45–0,51) | ohne Wärmequellen gut |
| Keller mit Kessel/Leitungen 400 W | (Normwert prüfen) | b = 0,38 | Abwärme fehlt statisch |
| Angebaute Garage | b = 0,87 | b = 0,83 | kleine Abweichung |
| **Sonne + Himmelsabstrahlung, Südwand U 1,2** | meist vernachlässigt | **−14 %** Transmissionsverlust | relevant im Altbau |
| **Himmelsabstrahlung, gedämmtes Norddach U 0,15** | meist vernachlässigt | **+8 %** Transmissionsverlust | relevant im Neubau, auch für Tauwasser |
| **Windexposition, n50 = 6** | n = konstant | n_Heizzeit 0,47 (Kuppe) vs. 0,32 (Siedlung) | ±700 kWh/a im Altbau |

**Forderung:** Prüfen, wie die ÖNORM B 8110-6-1 diese Effekte heute abbildet. Wo nicht: Messkampagne in 10–20 Gebäuden und auf dieser Basis dynamische Korrekturfaktoren.

---

## 1. Methode

### 1.1 Statischer Vergleichswert: EN ISO 13789
$$b = \frac{H_{ue}}{H_{iu} + H_{ue}}$$
mit H_iu (Innen → Pufferraum) und H_ue (Pufferraum → außen, inkl. Lüftung). Sonne, Speichermasse und Wärmequellen im Pufferraum gehen nicht ein.

### 1.2 Dynamisches Modell (offengelegt in `standort_puffer.py`)
- Pufferraum als eigener thermischer Knoten mit Speichermasse, gekoppelt an das beheizte Haus (θi = 20 °C) und die Außenluft. Implizites Euler-Verfahren, Stundenschritt.
- **Wetter:** gemessene Stundenwerte GeoSphere Austria Linz Stadt (3202), Wind Linz-Hörsching (5000), Schnee aus Station 56, 2007–2025 (19 Jahre).
- **Strahlung:** Globalstrahlung gemessen, Aufteilung nach Erbs, geneigte Flächen nach Liu-Jordan, Schnee-Albedo.
- **Himmelstemperatur:** Berdahl-Martin, Bewölkung über Clark-Allen bzw. Kasten-Czeplak.
- **Sol-Air-Temperatur:** h_e = 4 + 4·v + h_r.
- **Infiltration:** Sherman-Grimsrud (LBL) mit ASHRAE-Koeffizienten, Windprofil nach EN 1991-1-4.
- **Wintergarten:** Gewinne in das Haus auf den stündlichen Heizbedarf begrenzt. Sommerliche Überwärmung wird ab 26 °C weggelüftet.
- **Ergebnis:** effektiver b-Faktor = (Verlust über Trennbauteil mit Pufferraum) / (Verlust ohne Pufferraum), über die Heizzeit summiert.

### 1.3 Strahlung auf opake Bauteile
Physikalischer Rahmen nach EN ISO 13790:2008, 11.3.4 und 11.3.5 bzw. EN ISO 52016-1:2017:
$$\Phi_{sol,op} = \alpha \, R_{se}\, U\, A\, I_{sol}, \qquad \Phi_{r} = R_{se}\, U\, A\, h_r\, \Delta\theta_{er}\, F_r$$
mit Δθ_er ≈ 11 K im Mittel (Differenz Außenluft – Himmel). Hier stündlich mit gemessener Strahlung und berechneter Himmelstemperatur.

## 2. Ergebnisse im Detail

### 2.1 Pufferräume (Mittel 2007–2025, Spanne über die Jahre)

| Fall | b statisch (13789) | b dynamisch Mittel | Min–Max |
|---|---|---|---|
| Dachraum 35°, Dachflächen S/N | 0,88 | 0,85 | 0,80–0,88 |
| Dachraum 35°, Dachflächen O/W | 0,88 | 0,84 | 0,80–0,88 |
| Dachraum 15° | 0,83 | 0,80 | 0,73–0,84 |
| Dachraum 45° | 0,90 | 0,87 | 0,84–0,90 |
| Dachraum winddicht (n 0,5) | 0,85 | 0,81 | 0,74–0,85 |
| Dachraum sehr undicht (n 8) | 0,91 | 0,89 | 0,86–0,91 |
| Dachraum, Dachhaut gedämmt U 0,25 | 0,53 | 0,50 | 0,48–0,51 |
| Dachraum ohne Strahlung/Wind (Kontrolle) | 0,88 | 0,88 | – |
| Keller unbeheizt (EN ISO 13370) | – | 0,49 | 0,45–0,51 |
| Keller mit Kessel/Leitungen 400 W | – | 0,38 | 0,35–0,41 |
| Wintergarten Süd, 2-fach-Glas | 0,68 | **0,19** | 0,13–0,25 |
| Wintergarten Süd, Altglas U 2,8 | 0,82 | **0,44** | 0,38–0,49 |
| Wintergarten Süd + Warmluftnutzung | 0,68 | **−0,09** | −0,20 bis 0,00 |
| Wintergarten Nord | 0,68 | **0,29** | 0,24–0,34 |
| Garage angebaut | 0,87 | 0,83 | 0,81–0,86 |

**Kontrollrechnung:** Ohne Strahlung und Wind liefert das dynamische Modell genau den statischen Wert (0,88). Die Abweichungen kommen also aus Sonne, Himmel und Wind, nicht aus einem Modellfehler.

### 2.2 Strahlung auf opake Bauteile (Änderung des Transmissionsverlusts in der Heizzeit)

| Bauteil | Süd | Ost | Nord |
|---|---|---|---|
| Wand ungedämmt U 1,2 | −13,8 % | −0,4 % | +0,5 % |
| Wand gedämmt U 0,2 | −10,9 % | +2,9 % | +3,9 % |
| Dach ausgebaut ungedämmt U 0,9 | −10,9 % | +0,6 % | +2,7 % |
| Dach gedämmt U 0,15 | −6,0 % | +5,7 % | **+7,9 %** |
| Flachdach U 0,15 | +1,0 % (horizontal) | | |

Lesart: Südflächen gewinnen durch Sonne. Nord- und flach geneigte Flächen verlieren durch die Abstrahlung an den kalten Himmel zusätzlich Wärme. Je besser gedämmt, desto mehr überwiegt die Abstrahlung, weil die Oberfläche kälter wird.

### 2.3 Windexposition (Infiltration, n50 = 6 h⁻¹, Altbau)

| Lage (Geländeklasse) | n mittel Heizzeit [h⁻¹] | Q_Infiltration [kWh/a] |
|---|---|---|
| Kuppe / freies Feld (1) | 0,47 | 4.002 |
| Siedlungsrand (2) | 0,36 | 3.165 |
| Siedlung (3) | 0,32 | 2.869 |
| dicht bebaut (5) | 0,28 | 2.598 |

Bei n50 = 1,5 h⁻¹ schrumpfen die Unterschiede auf etwa ein Viertel. Die Exposition ist also vor allem im **unsanierten Bestand** relevant.

## 3. Prüffragen an den Ausschuss

1. Welche Temperaturkorrekturfaktoren nennt die **ÖNORM B 8110-6-1:2025** für Dachraum, Keller, Wintergarten und Garage? Sind sie statisch nach EN ISO 13789 hergeleitet oder empirisch?
2. Gibt es für **verglaste Pufferräume** (Wintergarten, verglaste Loggia, Laubengang) ein Verfahren mit solaren Gewinnen? EN ISO 13790 Anhang E (Sonnenräume) bzw. EN ISO 52016-1 hätten eines.
3. Berücksichtigt die B 8110-6-1 **solare Gewinne über opake Bauteile** und die **Abstrahlung an den Himmel** (EN ISO 13790, 11.3.4/11.3.5)? Wenn ja, mit welchen Werten?
4. Wie wird die **Luftwechselrate** an Exposition (Wind) und Gebäudedichtheit gekoppelt? Gibt es einen Expositionsfaktor wie e/f-Koeffizienten in EN 12831 bzw. EN ISO 13789?

## 4. Vorschlag

1. **Messkampagne:** 10–20 Gebäude mit Dachraum, Wintergarten und Keller. Temperatur im Pufferraum stündlich über eine Heizperiode, Wetter von der nächsten GeoSphere-Station. Daraus effektive b-Faktoren und Vergleich mit Norm und Modell. Kosten: Datenlogger ~50 € je Raum.
2. Für **Wintergärten** ein Verfahren mit Sonnengewinn, z. B. EN ISO 52016-1 vereinfacht oder ein Tabellenwert nach Orientierung und Verglasung.
3. **Abstrahlung** auf gedämmten Nord- und Flachdächern zumindest im Tauwassernachweis berücksichtigen.
4. **Expositionsklasse** (z. B. 3 Stufen) als Eingabe für den Luftwechsel im Bestand.

## 5. Grenzen

- **Keine Messung in echten Gebäuden.** Das ist die entscheidende Schwäche. Die Modellteile sind etablierte Literaturmodelle, ihre Kombination ist hier aber nicht validiert.
- Ein Testhaus, ein Standort (Linz). Andere Lagen ändern die Zahlen, vermutlich nicht die Richtung.
- Der Wintergarten-Wert hängt stark von der Annahme ab, wie Gewinne ins Haus gelangen und wie gelüftet wird.
- Die in früheren Projektdokumenten genannten „Ausweis-Faktoren“ (0,9 / 0,5 / 0,7 / 0,8) sind übliche Pauschalwerte aus Praxis und Software und **nicht** aus dem Normtext geprüft. Sie werden hier deshalb nicht als Normwerte behauptet.
- Die Bodenplattenformel (EN ISO 13370) wurde im Projekt einmal korrigiert (ln(z/d_w + 1)). Die Werte oben verwenden die korrigierte Fassung.

## 6. Reproduktion

```bash
cd energiemodell
python3 wetter_geosphere.py        # Stundendaten 1993–2025 laden (einmalig, einige Minuten)
python3 analyse_standort.py        # schreibt ergebnisse/standort_puffer.json, puffer.png, einfluesse.png
```

## Quellen

- EN ISO 13789:2017, *Wärmetransferkoeffizienten durch Transmission und Lüftung.*
- EN ISO 13790:2008, *Berechnung des Energiebedarfs für Heizung und Kühlung*, Abschnitte 11.3.4, 11.3.5, Anhang E.
- EN ISO 52016-1:2017, *Energiebedarf für Heizung und Kühlung … stündliche Berechnung.*
- EN ISO 13370:2017, *Wärmeübertragung über das Erdreich.*
- Erbs, D. G., Klein, S. A., Duffie, J. A. (1982): Estimation of the diffuse radiation fraction … *Solar Energy* 28, 293–302.
- Berdahl, P., Martin, M. (1984): Emissivity of clear skies. *Solar Energy* 32, 663–664.
- Sherman, M. H., Grimsrud, D. T. (1980): Infiltration-pressurization correlation: simplified physical modeling. *ASHRAE Transactions* 86(2).
- GeoSphere Austria Data Hub, CC BY 4.0. https://data.hub.geosphere.at
