# Teil 3: Verbrauchsausweis vs. echter Verbrauch, Wärmepumpe im echten Winter

**Echtes Stundenwetter Linz 1993–2025 (GeoSphere Austria), 33 Winter.** Vor 2007 fehlt die gemessene Globalstrahlung, dort wird das stündliche Mittel 2007–2025 verwendet. Temperatur, Feuchte und Wind sind immer gemessen.

> **Kurzfazit**
> 1. **Der Bedarfsausweis** (Normnutzer) liegt beim Testhaus je nach Haushalt **−6 % bis +44 %** neben dem echten Verbrauch. Derselbe Ausweis gilt für einen sparsamen und einen „warmen“ Haushalt, deren Verbrauch sich um 53 % unterscheidet.
> 2. **Der Verbrauchsausweis** trifft den Verbrauch **desselben Haushalts** nach Witterungsbereinigung auf ±2 %. Ohne Bereinigung wären es ±11 %. Nach einem **Bewohnerwechsel** ist er aber genauso wertlos: Er misst die Bewohner, nicht das Haus.
> 3. **Wärmepumpe:** Vom Datenblatt (COP 4,5 bei A7/W35) zur echten Jahresarbeitszahl (JAZ) **3,0** bei Heizkörpern mit Vorlauf 55 °C. Der größte Verlust kommt aus der **Vorlauftemperatur** (−0,6), danach aus der **echten Außenluft** (−0,44), dann aus **Hilfsstrom**, **Abtauen** und **Takten**.
> 4. **Strenge Winter:** Pro 100 Heizgradtage mehr sinkt die JAZ um 0,03. Zwischen dem mildesten Winter (2014) und dem strengsten (1996) liegen **JAZ 3,19 vs. 2,83 und 3.380 vs. 5.290 kWh Strom (+57 %)**. In der kältesten Woche (Ende Dezember 1996, Ø −10,7 °C, Minimum −16,9 °C) braucht die Wärmepumpe 422 kWh Strom, also so viel wie in einem ganzen milden Monat.

---

## A. Bedarfsausweis, Verbrauchsausweis, echter Verbrauch

### A.1 Begriffe

| | **Bedarfsausweis** | **Verbrauchsausweis** |
|---|---|---|
| Grundlage | Berechnung, Normnutzer, Normklima | gemessener Verbrauch der letzten 3 Jahre |
| Österreich | **der einzige zulässige Ausweis** für Verkauf und Vermietung (EAVG / OIB-RL 6) | als Ausweis nicht vorgesehen, aber als Abgleich sehr wertvoll |
| Deutschland | wahlweise | zulässig für viele Bestandsgebäude (§ 82 GEG): Heizanteil witterungsbereinigt, Warmwasser nicht |
| Stärke | vergleicht Gebäude unabhängig von den Bewohnern | echte Zahlen, inklusive Haustechnik |
| Schwäche | Prebound/Rebound, Annahmen | misst die Bewohner, Leerstand, Abgrenzung der Ablesezeiträume |

**Witterungsbereinigung beim Verbrauchsausweis** (Prinzip): $KF = HGT_{Referenz}/HGT_{Jahr}$. In Deutschland liefert der DWD die Klimafaktoren bezogen auf den Referenzstandort Potsdam.

$$e_{V} = \frac{1}{3}\sum_{j=1}^{3}\Big[(E_j - E_{WW,j})\cdot KF_j + E_{WW,j}\Big]\Big/A$$

Warmwasser wird nicht bereinigt. Ist es nicht getrennt gemessen, wird es pauschal abgezogen.

### A.2 Ergebnis 1: Drei Haushalte im selben Haus

Testhaus aus Teil 1 (EFH 1975, 140 m², Gaskessel, k_U = 0,8), echtes Wetter 1993–2025:

| Haushalt | Ø Gas kWh/a | Spanne (Wetter) | Bedarfsausweis / Verbrauch |
|---|---|---|---|
| sparsam: 2 Pers., 19 °C, 4 K Absenkung | 30.077 | 25.192–36.555 | **1,44** |
| normal: 3 Pers., 20 °C, 3 K Absenkung | 34.451 | 29.288–41.387 | **1,25** |
| warm: 4 Pers., 22 °C, keine Absenkung, viel Lüften | 45.971 | 39.970–54.339 | **0,94** |
| **Bedarfsausweis** (Monatsbilanz, Klima 1991–2020) | **43.170** (HEB 308) | – | – |

![Verbrauch](ergebnisse/verbrauch.png)

**Vergleich mit echten Feldstudien:** Sunikka-Blank & Galvin werteten **3.400 deutsche Wohnungen** aus. Die Bewohner verbrauchen im Mittel **30 % weniger** Heizenergie als berechnet, und die Lücke wächst mit dem berechneten Bedarf (Prebound-Effekt). Das Modell mit dem „normalen“ Haushalt (Bedarf/Verbrauch 1,25, also −20 %) und dem sparsamen (1,44, also −31 %) liegt genau in diesem Bereich. Für Österreich gibt es von Statistik Austria nur Mittelwerte über alle Gebäude: etwa 148 kWh/m²a Endenergie für Raumwärme (2009/10). Eine Aufteilung nach Bauperiode für Einfamilienhäuser habe ich öffentlich nicht gefunden.

### A.3 Ergebnis 2: Wie gut ist der Verbrauchsausweis?

Alle 3-Jahres-Fenster 1993–2025, Haushalt „normal“, bezogen auf den Normverbrauch (Mittel 1993–2020):

| Methode | Abweichung |
|---|---|
| Mittel aus 3 Jahren, **nicht bereinigt** | −12 % bis +11 % |
| Verbrauchsausweis, Warmwasser **gemessen** | **−2,2 % bis +1,4 %** (σ 0,8 %) |
| Verbrauchsausweis, Warmwasser **pauschal** | −2,1 % bis +1,4 % |

**Die Witterungsbereinigung über Heizgradtage funktioniert also gut**, solange dieselben Bewohner drin sind. Die Restabweichung kommt aus Sonnenjahren (nicht bereinigt), Wind und der Verteilung der Kälte innerhalb des Winters.

**Wo der Verbrauchsausweis versagt:**
1. **Bewohnerwechsel:** Zieht der warme Haushalt in ein Haus, dessen Verbrauchsausweis vom sparsamen stammt, verbraucht er **+53 %**. Für Käufer und Mieter ist das die eigentliche Falle.
2. **Leerstand und Teilnutzung:** Ein halb leer stehendes Haus wirkt plötzlich effizient.
3. **Abrechnungsabgrenzung:** Ablesung im Februar statt im Dezember verschiebt Winteranteile zwischen den Jahren.
4. **Warmwasser:** Bei kleinem Haushalt und großer Pauschale wird zu viel abgezogen, der Heizanteil wirkt zu klein.
5. **Klimatrend:** Wird gegen eine alte Referenz bereinigt (z. B. 1961–90), erscheint jedes Haus um bis zu 20 % schlechter (siehe Teil 2).

### A.4 Die bessere Kombination

Das kalibrierte Modell aus Teil 1 vereint beide Ansätze:

$$\underbrace{p(\boldsymbol\theta_{Gebäude},\ \boldsymbol\theta_{Nutzer}\mid \text{Abrechnung, echtes Wetter})}_{\text{Kalibrierung}} \ \rightarrow\ \begin{cases}\text{Gebäude mit Normnutzer} & = \text{„ehrlicher“ Bedarfsausweis}\\ \text{Gebäude mit neuem Nutzer} & = \text{Prognose für Käufer/Mieter}\\ \text{Gebäude nach Sanierung} & = \text{realistische Einsparung}\end{cases}$$

Damit lassen sich Gebäude und Bewohner getrennt beurteilen. Das kann weder der Bedarfs- noch der Verbrauchsausweis.

> **Was hier fehlt:** **Echte Abrechnungen echter Häuser.** Die drei Haushalte sind modelliert. Der entscheidende Test ist der Abgleich mit deinen eigenen Abrechnungen aus Bauprojekten (Phase 3 im Plan). **Mit 3 Jahresabrechnungen, Ablesedaten, Ort und Baujahr kann ich jedes Haus sofort kalibrieren.**

---

## B. Wärmepumpe: alle Einflüsse

### B.1 Was die JAZ bestimmt

| Einfluss | Wirkt über | im Modell |
|---|---|---|
| **Vorlauftemperatur** | Temperaturhub: COP ∝ T_K/(T_K − T_V) | Heizkurve 35/45/55/65 °C |
| **Aktuelle Außenluft** (Quelle) | stündlich. Kalte Stunden haben schlechten COP **und** hohe Last | gemessene Stundenwerte |
| **Luftfeuchte** | Vereisung des Verdampfers bei −7 bis +7 °C, Abtauzyklen | gemessene relative Feuchte |
| **Strenge des Winters** | mehr kalte Stunden, mehr Heizstab, schlechtere JAZ | 33 echte Winter |
| **Leistungsgrenze bei Kälte** | Luft-WP verliert Leistung, der Heizstab springt ein | Q_max(θe) |
| **Teillast / Takten** | kleinste Modulation zu groß für milde Tage | EN 14825, C_d = 0,9 |
| **Auslegung** | zu groß: Takten. Zu klein: Heizstab | knapp / passend / überdimensioniert |
| **Warmwasser** | 52–55 °C, also hoher Hub | 6 kWh/d, Ladung 13–15 Uhr, Legionellen per Stab |
| **Hilfsstrom** | Heizkreispumpe, Standby, Kurbelwannenheizung, Solepumpe | 25 / 12 / 25 / 80 W |
| **Quelle Erdreich** | Sonde ≈ 10 °C konstant, Kollektor folgt der Jahreszeit | Kusuda-Modell aus Teil 2 |
| Nicht im Modell | EVU-Sperrzeiten, Pufferspeicher-Verluste, hydraulischer Abgleich, Rücklauftemperatur, Vereisung bei Nebel, Schallreduzierter Nachtbetrieb | Abschnitt B.6 |

### B.2 Formeln

$$COP_{Carnot} = \frac{T_K}{T_K - T_V},\quad T_K = \theta_{VL} + 3\,\mathrm K,\quad T_V = \theta_{Quelle} - \Delta T_{Verd}\ (7\,\mathrm K\ \text{Luft},\ 4\,\mathrm K\ \text{Sole})$$

$$COP = \eta_{ex}\cdot COP_{Carnot}\cdot f_{ab}\cdot PLF,\qquad \eta_{ex} = 0{,}55 - 0{,}004\max(0, 2-\theta_e)\ \text{(Luft)},\quad 0{,}60\ \text{(Sole)}$$

Kalibrierpunkte typischer Datenblätter: A7/W35 = 4,5, A2/W35 ≈ 4,0, A−7/W35 ≈ 3,1, A2/W55 ≈ 2,9.

**Heizkurve:** $\theta_{VL} = \theta_i + (\theta_{VL,N}-\theta_i)\big(\tfrac{\theta_i-\theta_e}{\theta_i-\theta_{e,N}}\big)^{1/n}$, mit n = 1,3 für Heizkörper und 1,1 für Fußbodenheizung.

**Abtauen:** $f_{ab} = 1 - 0{,}12\,e^{-((\theta_e-1)/3{,}5)^2}(\varphi/100)^2$ für θe < 7 °C. Das Maximum liegt bei etwa +1 °C und hoher Luftfeuchte, typisch für Nebel im Linzer Becken.

**Leistung Luft-WP:** $Q_{max}(\theta_e) = Q_{A7}\,(1 + 0{,}02(\theta_e-7))$. Die Auslegung erfolgt so, dass $Q_{max}(-13\,^\circ C) = 0{,}9\cdot\Phi_{HL}$.

**Normheizlast** (Prinzip EN 12831): $\Phi_{HL} = (H_T + H_V)(\theta_i - \theta_{e,N})$. Saniert ergibt das 6,0 kW, unsaniert 12,7 kW.

**Takten** (EN 14825): $PLF = \dfrac{CR}{C_d\,CR + 1 - C_d}$ mit $CR = Q_{Last}/Q_{min}$ und $Q_{min} = 0{,}3\,Q_{A7}$.

**Heizstab:** $Q_{HS} = \max(0, Q_{Last} - Q_{max})$ mit COP = 1.

**JAZ:** $\dfrac{\sum Q_{Heiz} + \sum Q_{WW}}{\sum W_{Verdichter} + \sum W_{Stab} + \sum W_{Hilf}}$

### B.3 Vom Datenblatt zur echten JAZ

Luft/Wasser, saniertes Testhaus, Heizkörper mit Vorlauf 55 °C, Mittel über 33 Winter:

| Schritt | JAZ | Δ |
|---|---|---|
| Datenblatt A7/W35 | 4,50 | |
| + Vorlauf nach Heizkurve (bis 55 °C) | 3,90 | **−0,60** |
| + echte Außenluft (Quelle) | 3,46 | **−0,44** |
| + Abtauen (Luftfeuchte) | 3,30 | −0,16 |
| + Takten bei Teillast | 3,22 | −0,08 |
| + Heizstab bei Kälte | 3,22 | ±0 (richtig ausgelegt) |
| + Warmwasser 52 °C + Legionellen | 3,23 | +0,01* |
| + Pumpen, Standby, Kurbelwanne | **3,04** | −0,19 |

\* Warmwasser wird in den wärmsten Stunden (13–15 Uhr) geladen. Im Sommer liegt der COP dann höher als im Heizbetrieb, das gleicht den höheren Hub aus. **Nachts geladen wäre es schlechter.** Das ist ein günstiger, einfacher Regelungshebel.

![Wärmepumpe](ergebnisse/wp_jaz.png)

### B.4 Varianten (33 Winter)

| Variante | JAZ Ø | JAZ Spanne | Strom Ø kWh/a | Strom Spanne | Heizstab max |
|---|---|---|---|---|---|
| Luft/Wasser, Fußbodenheizung VL 35 | **3,67** | 3,44–3,82 | 3.447 | 2.831–4.345 | 0,9 % |
| Luft/Wasser, VL 45 | 3,30 | 3,08–3,45 | 3.832 | 3.127–4.847 | 0,9 % |
| Luft/Wasser, Heizkörper VL 55 | 3,04 | 2,83–3,19 | 4.163 | 3.378–5.286 | 0,9 % |
| Luft/Wasser VL 55, **knapp** ausgelegt | 3,05 | 2,77–3,23 | 4.155 | 3.339–5.388 | **2,4 %** |
| Luft/Wasser VL 55, **überdimensioniert** | **2,89** | 2,72–3,01 | 4.379 | 3.581–5.497 | 0,2 % |
| Sole/Wasser **Tiefensonde**, VL 45 | **3,82** | 3,75–3,88 | 3.299 | 2.847–3.867 | 1,2 % |
| Sole/Wasser Flachkollektor, VL 45 | 3,79 | 3,64–3,90 | 3.336 | 2.797–4.102 | 1,2 % |
| Luft/Wasser im **unsanierten** Haus, VL 65 | 2,97 | 2,74–3,17 | **9.468** | 7.550–12.250 | 0,3 % |

**Plausibilitätsprüfung mit echten Messungen:** Fraunhofer ISE hat 77 Wärmepumpen in Bestandsgebäuden gemessen (Hauptauswertung 2024). Ergebnis: Luft/Wasser im Mittel **JAZ 3,4**, Sole etwa **4,3**, Spanne 2,6–5,4. Das Modell liegt mit 3,0–3,7 (Luft) im Messbereich. Sole liegt mit 3,8 etwas unter dem gemessenen Mittel. Wahrscheinliche Gründe: Mein Hilfsstrom für die Solepumpe ist mit 80 W konservativ, und gemessene Anlagen haben oft Fußbodenheizung.

**Was man daraus lernt:**
1. **Vorlauftemperatur ist der wichtigste Hebel:** von 55 auf 35 °C ergibt +0,63 JAZ und **−17 % Strom**. Einzelne Heizkörper zu vergrößern ist oft billiger als jede andere Maßnahme.
2. **Überdimensionieren schadet** (−0,15 JAZ durch Takten), **knapp auslegen** schadet im Mittel kaum. In strengen Wintern läuft dann aber der Heizstab, im Modell bis 2,4 % der Wärme.
3. **Unsaniert geht auch:** Die JAZ ist mit 2,97 kaum schlechter, weil Hilfsstrom und Warmwasser bei großer Heizlast weniger ins Gewicht fallen. **Der Strom verdoppelt sich aber** (9.470 statt 4.160 kWh). Entscheidend sind also die Kosten, nicht die JAZ.
4. **Sole** ist fast unabhängig vom Winter und braucht bei gleichem Vorlauf (45 °C) rund 14 % weniger Strom als Luft. Die Investition ist aber deutlich höher.

### B.5 Strenge vs. milde Winter

- Pro **100 Kd mehr** sinkt die JAZ einer Luft-WP um **0,031**. Das gilt für VL 35 und VL 55 gleich.
- Mildester Winter **2014** (2.562 Kd): JAZ 3,19. Strengster Winter **1996** (3.724 Kd): JAZ 2,83 (VL 55).
- **Der Strom steigt überproportional:** +45 % Heizgradtage ergeben **+57 % Strom**, weil mehr Wärme bei schlechterem COP erzeugt werden muss: $W \approx Q/\text{JAZ}$, beide Faktoren wirken in dieselbe Richtung.
- Bei Sole fällt das Modell leicht steigend aus. Das ist eine **Modellgrenze**: Die Sondentemperatur hängt hier nur von der momentanen Last ab. In Wirklichkeit kühlt eine Sonde über einen langen, kalten Winter aus. Für eine echte Planung braucht es eine Sondensimulation (z. B. nach VDI 4640 oder mit EED).

**Kältewelle Ende Dezember 1996** (7-Tage-Mittel −10,7 °C, Minimum −16,9 °C):

![Kältewelle](ergebnisse/wp_kaeltewelle.png)

- Vorlauf bis 58 °C, COP fällt auf 1,9–2,3 (Wochenmittel 2,24).
- **Strom 422 kWh in einer Woche**, davon 34 kWh Heizstab.
- Für das Stromnetz und eine PV-Anlage ist das die kritische Situation: kaum Sonne, höchste Last. **Die Auslegung von Speicher, Netzanschluss und Tarif sollte sich an so einer Woche orientieren, nicht am Jahresmittel.**

### B.6 Was noch fehlt (ehrlich)

- **Herstellerkennfelder** (EN 14511/14825-Daten des konkreten Geräts) statt Carnot mit η_ex. Für eine echte Planung zwingend nötig.
- **EVU-Sperrzeiten** (bis 3 × 2 h pro Tag): Die Wärmepumpe muss vorher stärker laden, der Vorlauf steigt, die JAZ sinkt etwas. Mit Pufferspeicher entstehen zusätzlich Speicherverluste.
- **Rücklauftemperatur und hydraulischer Abgleich:** Ein schlecht abgeglichenes Heizkörpersystem braucht in der Praxis 5–10 K mehr Vorlauf.
- **Sondenauskühlung** über mehrere Jahre und **Regeneration** im Sommer.
- **Schallreduzierter Nachtbetrieb:** weniger Leistung nachts, mehr tagsüber.
- **PV-Eigenverbrauch und Stromtarif:** Wann gelaufen wird, ist für die Kosten wichtiger als die JAZ allein.

---

## Bedienung

```bash
python3 wetter_geosphere.py   # einmalig: Messdaten laden
python3 verbrauch_wp.py       # ca. 20 s: ergebnisse/verbrauch.png, wp_jaz.png, wp_kaeltewelle.png, verbrauch_wp.json
```

| Datei | Inhalt |
|---|---|
| `waermepumpe.py` | WP-Modell stündlich: Heizkurve, Quelle Luft/Sonde/Kollektor, Abtauen, Leistungsgrenze, Takten, Heizstab, Warmwasser, Hilfsstrom |
| `wetterjahr.py` | echtes Wetterjahr im Modellformat (gemeinsam für Teil 2 und 3) |
| `verbrauch_wp.py` | alle Auswertungen dieses Dokuments |

## Quellen

- GeoSphere Austria Data Hub, Stationen Linz Stadt und Linz-Hörsching (CC BY 4.0): https://data.hub.geosphere.at
- Sunikka-Blank, M. & Galvin, R. (2012): *Introducing the prebound effect.* Building Research & Information 40(3). [PDF Cambridge](https://www.arct.cam.ac.uk/system/files/documents/introducing-the-prebound-effect-the-gap-between-performance-and-actual-energy-consumption-minna-sunikka-blank-and-ray-galvin.pdf), [Zusammenfassung](https://www.cam.ac.uk/research/news/the-prebound-effect)
- Fraunhofer ISE, Projekt „WP-QS im Bestand“, Abschluss 2025: [Presseinformation](https://www.ise.fraunhofer.de/de/presse-und-medien/presseinformationen/2025/waermepumpen-heizen-auch-im-altbau-klimafreundlich-forschungsprojekt-des-fraunhofer-ise-abgeschlossen.html), [Projektseite](https://www.ise.fraunhofer.de/de/forschungsprojekte/wp-qs-im-bestand.html)
- Verbrauchsausweis § 82 GEG / Witterungsbereinigung: [dena-Leitfaden Energieausweis](https://www.gebaeudeforum.de/fileadmin/gebaeudeforum/Downloads/Leitfaden-Handbuch/dena_Leitfaden_Energieausweis_3.pdf), [DWD Klimafaktoren](https://opendata.dwd.de/climate_environment/CDC/derived_germany/techn/monthly/climate_correction_factor/recent/BESCHREIBUNG_derivgermany_techn_monthly_climate_correction_factor_recent_de.pdf)
- Statistik Austria, Energieeinsatz der Haushalte: https://www.statistik.at/statistiken/energie-und-umwelt/energie/energieeinsatz-der-haushalte
