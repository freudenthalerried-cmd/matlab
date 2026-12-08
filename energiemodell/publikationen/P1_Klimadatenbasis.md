# P1: Die Klimadatenbasis des österreichischen Energieausweises ist veraltet

**Fachpublikation zur Diskussion mit OIB und Austrian Standards, Komitee 175**
Stand: 8. Dezember 2026 · Beweisstufe: **A** (amtliche Messdaten, offizielle Dokumente, Standard-Statistik)

---

## Kurzfassung

1. Die **OIB-Richtlinie 6, Ausgabe September 2025** (OIB-330.6-138/25), schreibt im Energieausweis-Muster wörtlich: *„Standortklima (SK): Klima am Gebäudestandort, das auf Basis der Primärdaten (1970 bis 1999) der Zentralanstalt für Meteorologie und Geodynamik für die Jahre 1978 bis 2007 aktualisiert wurde.“* Derselbe Satz stand schon in der Ausgabe 2019.
2. An **allen 10 untersuchten Klimastationen** Österreichs (GeoSphere Austria, Tagesmittel) liegen die Heizgradtage HGT 20/12 im Zeitraum **2008–2025 um 4,6 bis 13,2 % unter** dem Mittel 1978–2007. Bei 8 von 9 Tieflandstationen sind es **10 bis 13 %**.
3. Alle Unterschiede sind **statistisch hochsignifikant** (Welch-t-Test p ≤ 0,002, Permutationstest p ≤ 0,001). Der Trend 1961–2025 beträgt **−104 bis −159 Kd pro Jahrzehnt**, Mann-Kendall p < 10⁻⁶ an jeder Station.
4. Seit 2008 war an jeder Tieflandstation **höchstens in 3 von 18 Jahren** ein Winter so kalt wie das Mittel der Normbasis.
5. Für ein Referenz-Einfamilienhaus folgt daraus allein aus der Temperatur ein **um 8 bis 13 % (unsaniert) bzw. 10 bis 16 % (saniert) zu hoher HWB am Standortklima**.
6. **Das OIB bestätigt die Größenordnung selbst:** In den Erläuterungen 2025 (S. 12) nennt es für 2020 eine bevölkerungsgewichtete HGT-Zahl von **2.626 Kd** (20 °C, Trend 1990–2024) und rechnet mit dem Faktor **1,29** auf das Referenzklima von **3.400 Kd** hoch.

**Forderung:** Das Standortklima gehört auf eine aktuelle 30-jährige Periode (z. B. 1996–2025) mit regelmäßiger Fortschreibung.

---

## 1. Prüfgegenstand: was die Regelwerke wörtlich sagen

| Dokument | Wortlaut bzw. Inhalt | Fundstelle |
|---|---|---|
| OIB-RL 6, Sept. 2025 | „Standortklima (SK): Klima am Gebäudestandort, das auf Basis der Primärdaten (1970 bis 1999) der Zentralanstalt für Meteorologie und Geodynamik für die Jahre 1978 bis 2007 aktualisiert wurde.“ | Anhang, Muster Energieausweis (Erläuterungsseite, mehrfach) |
| OIB-RL 6, April 2019 | gleichlautend | Anhang, Muster Energieausweis |
| OIB-RL 6 Leitfaden, Sept. 2025 | „Die Werte für das Referenzklima und das Standortklima sind der ÖNORM B 8110-5 zu entnehmen.“ | Punkt 2.2 |
| OIB, Zitierte Normen, Sept. 2025 | ÖNORM B 8110-5 in der Fassung **2025-10-15** | Tabelle zu RL 6 und Leitfaden |
| OIB-RL 6 Erläuterungen 2019 | Die Überarbeitung des Klimas und der Nutzungsprofile „sollen dazu dienen, die Ergebnisse von Bedarfsberechnungen und Verbrauchsmessungen einander zu nähern.“ | S. 2 |
| OIB-RL 6 Erläuterungen 2025 | „Die bevölkerungsgewichtete HGT-Zahl für 20 °C im Jahr 2020 betrug 2.626 Kd im Trend von 1990 bis 2024. Um also eine 3.400 Kd bezogene Größe zu ermitteln ist mit 1,29 zu multiplizieren …“ | S. 12, zu Punkt 5 |

**Was ich nicht prüfen konnte:** den Normtext der ÖNORM B 8110-5:2025-10-15 (kostenpflichtig). Ob die Norm 2025 neue Klimadaten enthält, die das OIB-Muster nur nicht nachgezogen hat, muss das Komitee beantworten. **Das ist die erste Frage an den Ausschuss** (Abschnitt 7).

---

## 2. Daten

- **Quelle:** GeoSphere Austria Data Hub, Datensatz `klima-v2-1d`, Parameter `tl_mittel` (Tagesmittel der Lufttemperatur), Lizenz CC BY 4.0. Frei abrufbar, ohne Anmeldung.
- **Stationen:** Die 10 Hauptstationen mit langen Reihen, alle 9 Bundesländer plus Hochgebirge:

| ID | Station | Seehöhe | Bundesland |
|---|---|---|---|
| 105 | Wien Hohe Warte | 198 m | W |
| 22 | Eisenstadt Nordost | 184 m | B |
| 30 | Graz Universität | 366 m | St |
| 48 | Klagenfurt Flughafen | 450 m | K |
| 56 | Linz Stadt | 262 m | OÖ |
| 204 | Kremsmünster | 382 m | OÖ |
| 131 | Salzburg Flughafen | 430 m | S |
| 39 | Innsbruck Universität | 578 m | T |
| 15 | Bregenz | 424 m | V |
| 213 | Sonnblick | 3.109 m | S (Kontrolle ohne Stadteinfluss) |

- **Zeitraum:** 1961–2025, 23.741 Tage je Station.
- **Vollständigkeit:** 9 Stationen lückenlos (jedes Jahr < 5 % Fehltage). Linz Stadt: 1971, 1973 und 1974 mit mehr als 5 % Fehltagen. Diese Jahre liegen **außerhalb** beider Vergleichsperioden. Sie beeinflussen nur den Trend, der Jahreswert wird dort auf 365 Tage hochgerechnet.

## 3. Methode

**Heizgradtage** (Definition wie in der ÖNORM B 8110-5 bis 2015 und wieder ab 2025):

$$HGT_{20/12} = \sum_{\text{Tage mit } \theta_m < 12\,°C} (20 - \theta_m)\quad [\mathrm{Kd/a}]$$

**Periodenvergleich**, nicht überlappend:
- A = 1978–2007 (30 Jahre, laut OIB Basis des Standortklimas)
- B = 2008–2025 (18 Jahre, alles seither)
- Tests: Welch-t-Test (ungleiche Varianzen) mit 95-%-Konfidenzintervall der Differenz. Zusätzlich ein verteilungsfreier Permutationstest mit 10.000 Permutationen.

**Trend 1961–2025:** Theil-Sen-Steigung mit 95-%-KI (robust gegen Ausreißer), Mann-Kendall-Test. Die Lag-1-Autokorrelation der Residuen liegt bei allen Stationen zwischen −0,14 und +0,26. Die Unabhängigkeitsannahme des Mann-Kendall-Tests ist damit vertretbar.

**HWB-Wirkung:** Monatsbilanz nach dem Prinzip ÖNORM B 8110-6 / EN ISO 13790 (Verluste minus Ausnutzungsgrad × Gewinne). Für jede Station gehen die gemessenen Monatsmittel der Periode A bzw. B ein. Die Solarstrahlung ist bewusst für alle Stationen gleich (Linz, Mittel 2007–2025). So bleibt nur die Temperaturwirkung übrig.

Zwei Referenzgebäude, jeweils EFH mit 140 m² BGF:
- **unsaniert:** Wand U 1,2, Decke 0,9, Kellerdecke 1,0, Fenster 2,8 W/m²K
- **saniert:** Wand 0,25, Decke 0,15, Kellerdecke 0,30, Fenster 1,0 W/m²K

## 4. Ergebnisse

![HGT-Änderung je Station und Zeitreihe](../ergebnisse/p1_klimabasis.png)

### 4.1 Heizgradtage HGT 20/12 [Kd/a]

| Station | 1961–1990 | **1978–2007 (Norm)** | **2008–2025** | 1996–2025 | Differenz B−A, 95-%-KI | Δ % | p (Welch / Perm.) |
|---|---|---|---|---|---|---|---|
| Wien Hohe Warte | 3.143 | 2.998 | 2.665 | 2.761 | −333 (−483 bis −183) | **−11,1** | 7·10⁻⁵ / < 0,001 |
| Eisenstadt | 3.128 | 3.081 | 2.675 | 2.779 | −406 (−554 bis −258) | **−13,2** | 2·10⁻⁶ / < 0,001 |
| Graz Univ. | 3.362 | 3.123 | 2.749 | 2.832 | −374 (−515 bis −233) | **−12,0** | 3·10⁻⁶ / < 0,001 |
| Klagenfurt | 3.853 | 3.645 | 3.170 | 3.279 | −476 (−620 bis −332) | **−13,0** | 4·10⁻⁸ / < 0,001 |
| Linz Stadt | 3.460 | 3.192 | 2.801 | 2.911 | −391 (−535 bis −247) | **−12,2** | 3·10⁻⁶ / < 0,001 |
| Kremsmünster | 3.640 | 3.454 | 3.028 | 3.157 | −426 (−586 bis −266) | **−12,3** | 4·10⁻⁶ / < 0,001 |
| Salzburg Flugh. | 3.533 | 3.315 | 3.064 | 3.157 | −251 (−400 bis −101) | **−7,6** | 2·10⁻³ / 0,001 |
| Innsbruck Univ. | 3.398 | 3.179 | 2.780 | 2.892 | −399 (−533 bis −264) | **−12,5** | 7·10⁻⁷ / < 0,001 |
| Bregenz | 3.349 | 3.152 | 2.825 | 2.913 | −328 (−471 bis −184) | **−10,4** | 5·10⁻⁵ / < 0,001 |
| Sonnblick 3.109 m | 9.374 | 9.153 | 8.727 | 8.854 | −425 (−572 bis −278) | **−4,6** | 1·10⁻⁶ / < 0,001 |

### 4.2 Trend und Häufigkeit

| Station | Theil-Sen [Kd/Jahrzehnt], 95-%-KI | Mann-Kendall p | Jahre seit 2008 mit HGT ≥ Normbasis-Mittel |
|---|---|---|---|
| Wien | −124 (−154 bis −90) | 8·10⁻¹⁰ | 1 von 18 |
| Eisenstadt | −104 (−139 bis −72) | 1·10⁻⁷ | 1 von 18 |
| Graz | −151 (−177 bis −120) | 1·10⁻¹² | 1 von 18 |
| Klagenfurt | −158 (−184 bis −131) | 2·10⁻¹³ | 0 von 18 |
| Linz | −139 (−170 bis −109) | 6·10⁻¹² | 1 von 18 |
| Kremsmünster | −148 (−179 bis −111) | 1·10⁻¹⁰ | 1 von 18 |
| Salzburg | −125 (−158 bis −90) | 5·10⁻⁹ | 3 von 18 |
| Innsbruck | −152 (−178 bis −127) | 9·10⁻¹⁵ | 0 von 18 |
| Bregenz | −138 (−166 bis −107) | 3·10⁻¹¹ | 3 von 18 |
| Sonnblick | −159 (−188 bis −132) | 5·10⁻¹⁴ | 1 von 18 |

### 4.3 Wirkung auf den Heizwärmebedarf (Standortklima)

| Station | HWB-Änderung unsaniert | HWB-Änderung saniert |
|---|---|---|
| Wien | −11,5 % | −13,8 % |
| Eisenstadt | −13,4 % | −15,8 % |
| Graz | −12,0 % | −14,1 % |
| Klagenfurt | −13,0 % | −14,8 % |
| Linz | −12,3 % | −14,3 % |
| Kremsmünster | −12,9 % | −14,5 % |
| Salzburg | −7,9 % | −9,5 % |
| Innsbruck | −12,2 % | −14,0 % |
| Bregenz | −10,1 % | −11,2 % |

**Lesart:** Ein Energieausweis mit Klimabasis 1978–2007 weist für das heutige Klima einen um diese Prozentsätze **zu hohen** Standort-HWB aus. Beim sanierten Haus ist der relative Fehler größer, weil die Gewinne einen größeren Anteil decken und die Heizzeit stärker schrumpft.

## 5. Gegenprobe mit den eigenen Zahlen des OIB

| Größe | Wert | Quelle |
|---|---|---|
| Bevölkerungsgewichtete HGT 20 °C, 2020, Trend 1990–2024 | **2.626 Kd** | OIB-Erläuterungen 2025, S. 12 |
| Wien Hohe Warte, gemessen 2008–2025 (diese Arbeit) | 2.665 Kd | Tab. 4.1 |
| Referenzklima | **3.400 Kd** | OIB-Erläuterungen 2025, S. 12 |
| Verhältnis 3.400 / 2.626 | **1,29** | OIB selbst |
| Verhältnis HGT 22/14 zu 20/12 laut OIB (3.230 / 2.626) | +23 % | OIB-Erläuterungen 2025, S. 12 |
| Dasselbe Verhältnis gemessen 2008–2025, 9 Tieflandstationen | +20 bis +23 % | P3, `p3_konventionen.py` |

Die unabhängig gerechneten Heizgradtage stimmen mit den OIB-Zahlen überein. **Das stützt beide Rechnungen.**

## 6. Einwände und Antworten

| Möglicher Einwand | Antwort |
|---|---|
| „Das Referenzklima soll gar nicht real sein, sondern Gebäude vergleichbar machen.“ | Richtig, und **das bestreitet diese Arbeit nicht.** Sie betrifft das **Standortklima**, das laut OIB-Muster „das reale Klima am Gebäudestandort“ abbildet. Dieses Klima ist nachweislich nicht mehr real. |
| „Der Energieausweis ist keine Verbrauchsprognose.“ (OIB-Erläuterungen 2025, S. 3) | Das Standortklima wird aber ausdrücklich als *reales* Klima bezeichnet. Das OIB will Bedarf und Verbrauch „einander nähern“ (Erläuterungen 2019). Ein Klima, das seit 18 Jahren in 15 bis 18 von 18 Wintern wärmer war, verfehlt beide Ansprüche. |
| „Stadtwärme verfälscht die Stationen.“ | Der Hochgebirgsstation Sonnblick fehlt jeder Stadteinfluss. Ihr absoluter Trend (−159 Kd/Jahrzehnt) ist **gleich groß** wie in den Städten. Auch die Flughafen- und Landstationen (Klagenfurt, Salzburg, Kremsmünster) zeigen ihn. |
| „Die Reihen sind nicht homogenisiert.“ | Stimmt, das sind Rohdaten. Stationsverlegungen können Sprünge von einigen Zehntel Grad erzeugen. Der Effekt hier entspricht aber +1,1 bis +1,8 K im Winterhalbjahr Oktober–April (Wien +1,36, Linz +1,47, Klagenfurt +1,75, Sonnblick +1,10 K), gleichgerichtet an 10 Stationen mit unterschiedlicher Geschichte. Das ist durch Inhomogenitäten nicht erklärbar. **Empfehlung:** Mit dem homogenisierten Datensatz SPARTACUS bzw. HISTALP (GeoSphere) wiederholen. |
| „18 Jahre sind keine Klimaperiode.“ | Deshalb gibt es zusätzlich den Trend über 65 Jahre und die WMO-nahe Periode 1996–2025. Auch diese liegt 7 bis 10 % unter der Normbasis (Tab. 4.1). |
| „Ein wärmerer Winter ändert die Anforderungen nicht.“ | Richtig. Anforderungen werden am Referenzklima geprüft. Diese Arbeit betrifft die Angaben am **Standortklima**: Kennzahlen für Käufer, Förderungen, Wirtschaftlichkeit und Sanierungsfahrplan. |

## 7. Fragen an den Ausschuss

1. Beruht das Standortklima der **ÖNORM B 8110-5:2025-10-15** weiterhin auf den Jahren 1978–2007, wie es das OIB-Muster 2025 angibt? Falls nicht: auf welchen?
2. Wie wurden die „Primärdaten 1970 bis 1999“ auf „1978 bis 2007“ übertragen (Trendverschiebung, Regression, anderes)?
3. Warum wird für das Standortklima keine aktuelle Periode verwendet, wenn das OIB selbst 2.626 Kd (2020) angibt?
4. Ist eine regelmäßige Fortschreibung geplant, z. B. alle 10 Jahre gleitende 30 Jahre?

## 8. Vorschlag

1. **Standortklima** auf eine gleitende 30-Jahres-Periode umstellen, aktuell 1996–2025, aus homogenisierten GeoSphere-Daten (SPARTACUS). Fortschreibung alle 5 Jahre zusammen mit dem OIB-Rhythmus.
2. **Referenzklima** unverändert lassen oder bewusst festschreiben: Es dient der Vergleichbarkeit der Anforderungen.
3. Im Energieausweis **Basisperiode und HGT des Standortklimas angeben**. Das Muster 2025 hat bereits ein HGT-Feld.
4. Optional ein Band (z. B. 10./90. Perzentil der Jahre) statt eines Einzelwerts.

## 9. Grenzen dieser Arbeit

- Die Norm selbst (B 8110-5:2025) wurde nicht eingesehen. Die Klimabasis stammt aus dem OIB-Dokument.
- Rohdaten, nicht homogenisiert (siehe Abschnitt 6).
- Die HWB-Wirkung stammt aus einer vereinfachten Monatsbilanz mit zwei Beispielgebäuden, nicht aus einer normgemäßen Software. Die Größenordnung ist robust, Nachkommastellen sind es nicht.
- Strahlung: einheitlich Linz. Regionale Strahlungsunterschiede ändern den absoluten HWB, kaum aber die Differenz zwischen den Perioden.
- Diese Werte ersetzen die Linz-Zahlen im Dokument `NORMKRITIK_OESTERREICH.md`. Abweichungen im Bereich 1961–1990 kommen von der jetzt einheitlichen Lückenbehandlung.

## 10. Reproduktion

```bash
cd energiemodell
pip install numpy scipy matplotlib
python3 publikationen/p1_klimabasis.py      # lädt Daten, rechnet, schreibt ergebnisse/p1_klimabasis.json
python3 publikationen/p1_grafik.py          # ergebnisse/p1_klimabasis.png
```

Laufzeit unter 2 Minuten. Die Rohdaten werden unter `daten/raw/` zwischengespeichert. Jede Zahl dieser Publikation stammt aus `ergebnisse/p1_klimabasis.json`.

## Quellen

- OIB (2025): *OIB-Richtlinie 6, Ausgabe September 2025*, OIB-330.6-138/25. https://www.oib.or.at/wp-content/uploads/oib-rl_6_september_2025.pdf
- OIB (2025): *OIB-Richtlinie 6, Erläuterungen, Ausgabe September 2025*, OIB-330.6-140/25. https://www.oib.or.at/wp-content/uploads/erlaeuterungen_oib-rl_6_ausgabe_september_2025.pdf
- OIB (2025): *OIB-Richtlinie 6, Leitfaden, Ausgabe September 2025*, OIB-330.6-139/25. https://www.oib.or.at/wp-content/uploads/oib-rl_6-leitfaden_september_2025.pdf
- OIB (2025): *Zitierte Normen und sonstige technische Regelwerke, Ausgabe September 2025*. https://www.oib.or.at/wp-content/uploads/oib-rl_zitierte-normen-und-sonstige-technische-regelwerke_ausgabe_september_2025.pdf
- OIB (2019): *OIB-Richtlinie 6* und *Erläuterungen*, Ausgabe April 2019, OIB-330.6-026/19 und -027/19 (Kopie Land Tirol). https://www.tirol.gv.at/fileadmin/themen/bauen-wohnen/baupolizei/downloads/OIB-RL_6/Ausgabe_2019/
- GeoSphere Austria Data Hub, `klima-v2-1d`, CC BY 4.0. https://data.hub.geosphere.at
- Sen, P. K. (1968): Estimates of the regression coefficient based on Kendall's tau. *JASA* 63, 1379–1389.
- Mann, H. B. (1945): Nonparametric tests against trend. *Econometrica* 13, 245–259.
