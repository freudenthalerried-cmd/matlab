# P3: Wechselnde Rechenkonventionen machen HWB-Werte verschiedener Ausgaben unvergleichbar

**Fachpublikation zur Diskussion mit OIB und Austrian Standards, Komitee 175**
Stand: 8. Dezember 2026 · Beweisstufe: **A** (offizielle Dokumente) und **B** (eigene Nachrechnung mit Messdaten)

---

## Kurzfassung

1. Die Bemessungs-Innentemperatur und die Heizgrenze haben sich zweimal geändert: **20/12** bis März 2015, **22/14** in den Ausgaben 2019 und 2023, wieder **20/12** ab September 2025.
2. Ein und dasselbe Gebäude bekommt daher je nach Ausgabe einen um rund **ein Fünftel** unterschiedlichen HWB. Gemessen 2008–2025 an 9 Tieflandstationen liegen die HGT 22/14 um **20 bis 23 % über** den HGT 20/12. In der Monatsbilanz wächst der HWB um **19 bis 22 %** (unsaniert) bzw. **21 bis 25 %** (saniert).
3. **Das OIB rechnet selbst mit diesem Faktor:** Die Sanierungsschwellen für Nicht-Wohngebäude betragen 73·(1+2/ℓc) für die Ausgaben 2019/2023 und 60·(1+2/ℓc) für 2015 und 2025. Das ist ein Faktor von **1,22**.
4. **Widerspruch in amtlichen Unterlagen:** Dieselbe Informationsschrift des Landes Tirol (Februar 2026) nennt für die Umstellung einen um „**ca. 12 %**“ geringeren HWB. Die eigenen Schwellen der Schrift ändern sich aber um 18 %, und die Bilanz zeigt etwa 17 % weniger.
5. Folge: Energieausweise aus 2019–2025 und aus der Zeit davor bzw. danach lassen sich nicht direkt vergleichen. Das betrifft die Energieausweisdatenbank, Förderschwellen, Klassen und Kaufentscheidungen.

**Forderung:** Jeder Energieausweis muss die Konvention (θi/θHG) ausweisen, und es braucht einen amtlichen Umrechnungsfaktor bzw. ein Verfahren für Altbestände in der Datenbank.

---

## 1. Belege aus den Regelwerken

| Quelle | Wortlaut / Inhalt |
|---|---|
| Land Tirol, *Zentrale Änderungen der OIB-Richtlinie 6 im Jahr 2025* (19.02.2026), S. 14 | „In den Fassungen der OIB-Richtlinie 6 vor 2019 wird mit einer Bemessungs-Innentemperatur und Heizgrenze von 12/20 gerechnet. In den Ausgaben 2019 und 2023 werden hingegen Werte von 14/22 angesetzt. In der Version 2025 wird wieder auf die Annahmen 12/20 zurückgegriffen.“ |
| ebenda, Abschnitt Neubau | „Durch diese geänderten normativen Berechnungstemperaturen wird der berechnete Heizwärmebedarf um **ca. 12 %** geringer ausgewiesen (standortabhängig).“ |
| ebenda, Tabelle 6 | Schwelle 16 %: **73**·(1+2,0/ℓc), entspricht 129 kWh/m²a bei ℓc 2,6 (Ausgaben 2019/2023), gegenüber **60**·(1+2,0/ℓc), entspricht 106 kWh/m²a (bis 2015 und ab 2025). Schwelle 26 %: 66 gegenüber 54. |
| OIB-RL 6 Erläuterungen 2025, S. 2 | „Es wurde auf eine Bemessungs-Innentemperatur von 20 °C umgestellt. Dies dient insbesondere einer besseren Vergleichbarkeit im Europäischen Umfeld.“ |
| OIB-RL 6 Erläuterungen 2025, S. 12 | HGT 20 °C (2020) = 2.626 Kd, HGT 22 °C = 3.230 Kd, „bzw. 23 % mehr als für 20 °C“. µ-Linie 43 auf 53, Schwellen 54 auf 66 bzw. 60 auf 73. |

## 2. Eigene Nachrechnung

**Daten:** GeoSphere Austria, Tagesmittel 2008–2025, 10 Stationen (wie in P1).
**Heizgradtage:** HGT θi/θHG = Σ (θi − θm) über Tage mit θm < θHG.
**HWB:** Monatsbilanz (Prinzip ÖNORM B 8110-6 / EN ISO 13790), Referenz-EFH unsaniert und saniert, θi = 20 bzw. 22 °C. Die Heizgrenze wirkt in der Monatsbilanz über den Ausnutzungsgrad, nicht als feste Grenze.

| Station | HGT 20/12 | HGT 22/14 | Δ HGT | HWB unsaniert 20 → 22 °C | HWB saniert 20 → 22 °C |
|---|---|---|---|---|---|
| Wien Hohe Warte | 2.665 | 3.257 | +22,2 % | 193 → 235 (+21,3 %) | 44,8 → 55,9 (+24,8 %) |
| Eisenstadt | 2.675 | 3.261 | +21,9 % | 194 → 235 (+21,2 %) | 45,2 → 56,2 (+24,5 %) |
| Graz | 2.749 | 3.352 | +22,0 % | 201 → 243 (+20,9 %) | 46,9 → 58,2 (+24,1 %) |
| Klagenfurt | 3.170 | 3.807 | +20,1 % | 231 → 275 (+18,6 %) | 56,0 → 67,8 (+21,0 %) |
| Linz Stadt | 2.801 | 3.412 | +21,8 % | 203 → 245 (+20,8 %) | 47,4 → 58,7 (+24,0 %) |
| Kremsmünster | 3.028 | 3.663 | +21,0 % | 219 → 263 (+20,1 %) | 51,7 → 63,5 (+22,9 %) |
| Salzburg | 3.064 | 3.708 | +21,0 % | 220 → 267 (+21,0 %) | 51,6 → 63,7 (+23,5 %) |
| Innsbruck | 2.780 | 3.417 | +22,9 % | 203 → 246 (+21,3 %) | 47,2 → 58,7 (+24,2 %) |
| Bregenz | 2.825 | 3.476 | +23,1 % | 205 → 249 (+21,8 %) | 47,1 → 58,9 (+25,0 %) |
| Sonnblick 3.109 m | 8.727 | 9.458 | +8,4 % | (Kontrolle) | |

**Gegenprobe:** OIB 3.230 / 2.626 = **+23,0 %**. Hier gemessen: +20,1 bis +23,1 %. Die Übereinstimmung ist gut.

Umgekehrt gerechnet: Der Wechsel von 22/14 auf 20/12 senkt den HWB um 1 − 1/1,21 ≈ **17 %** (unsaniert) bzw. bis **20 %** (saniert). Die Schwellen in Tabelle 6 sinken um 1 − 60/73 = **18 %**. Beides passt zusammen, die „ca. 12 %“ nicht.

## 3. Was daraus folgt

| Bereich | Folge |
|---|---|
| **Energieausweisdatenbank** (Statistik Austria, Länderdatenbanken) | Ausweise 2019–2025 liegen systematisch ~20 % höher als solche davor und danach. Auswertungen über die Zeit (Sanierungsfortschritt, Bestandsstatistik, EU-Schwellen) werden verzerrt, wenn die Ausgabe nicht berücksichtigt wird. |
| **HWB-Klassen** | Ein Gebäude kann allein durch die Ausgabe eine Klasse wechseln, ohne jede bauliche Maßnahme. |
| **Förderungen** mit festen HWB-Grenzen | Je nach Ausgabe sind sie bei gleichem Gebäude leichter oder schwerer zu erreichen. |
| **Immobilienmarkt** | Inserate nennen HWB und Klasse, in der Regel ohne Ausgabe. Käufer können nicht erkennen, welche Konvention zugrunde liegt. |
| **Nachweis von Sanierungserfolgen** | Ein Vorher-Ausweis von 2020 und ein Nachher-Ausweis von 2026 zeigen ~17 % „Einsparung“, die keine ist. |

## 4. Einwände und Antworten

| Einwand | Antwort |
|---|---|
| „Die Anforderungen wurden ja angepasst.“ | Für **Anforderungen** stimmt das. Die Tabelle 6 zeigt es. Für **Ist-Werte** (Klasse, Inserat, Datenbank, Vorher/Nachher) gibt es keine Umrechnung. |
| „Die ca. 12 % gelten für das Standortklima und hängen vom Standort ab.“ | Möglich. Dann müsste das Verfahren erklären, warum die Schwellen um 18 % sinken, die Ausweiswerte aber nur um 12 %. **Frage an das Komitee** (Abschnitt 5). |
| „Die Monatsbilanz hier ist nicht die Norm-Monatsbilanz.“ | Richtig, sie ist vereinfacht (Abschnitt 6). Die HGT-Verhältnisse sind davon unabhängig und decken sich mit den OIB-Zahlen. |

## 5. Fragen an den Ausschuss

1. Wie groß ist die HWB-Änderung durch den Wechsel 22/14 → 20/12 nach ÖNORM B 8110-6-1:2025, aufgeschlüsselt nach Gebäudequalität (ℓc, HWB-Klasse) und Standort?
2. Woher stammen die „ca. 12 %“, wenn die OIB-Schwellenwerte um 18 % sinken?
3. Gibt es einen amtlichen Umrechnungsfaktor für Ausweise der Ausgaben 2019/2023, z. B. für die Energieausweisdatenbank und für Förderstellen?
4. Wird die Konvention auf dem Ausweis vermerkt?

## 6. Vorschlag

1. **Pflichtfeld** auf dem Ausweis: „Bemessungs-Innentemperatur/Heizgrenze: 20/12“ oder „22/14“.
2. **Amtlicher Umrechnungsfaktor** (bzw. Formel in Abhängigkeit von ℓc und Standort) für Bestandsausweise, veröffentlicht vom OIB.
3. **Datenbankfeld** „Ausgabe der OIB-RL 6“ verpflichtend, damit Statistiken bereinigt werden können.
4. Künftig Konventionen nur noch mit Übergangsregel und Umrechnung ändern.

## 7. Grenzen

- Die Normmonatsbilanz nach B 8110-6-1 mit allen Detailregeln (Heiztage, Nutzungsprofile, Verschattung) wurde nicht nachgebaut. Die HWB-Prozente sind daher eine Größenordnung (±3 Prozentpunkte), keine Normwerte.
- Die Heizgrenze geht nur über die Monatsbilanz ein. Eine Norm mit expliziter Heiztagezählung kann etwas anders reagieren.

## 8. Reproduktion

```bash
cd energiemodell
python3 publikationen/p1_klimabasis.py     # einmalig (lädt Daten, Solar-Cache)
python3 publikationen/p3_konventionen.py   # schreibt ergebnisse/p3_konventionen.json
```

## Quellen

- Land Tirol (2026): *Zentrale Änderungen der OIB-Richtlinie 6 im Jahr 2025*, 19.02.2026. https://www.tirol.gv.at/fileadmin/themen/bauen-wohnen/baupolizei/20260219_Zentrale_%C3%84nderungen_der_OIB_Richtlinie_6_im_Jahr_2025.pdf
- OIB (2025): *OIB-Richtlinie 6, Erläuterungen, Ausgabe September 2025*, OIB-330.6-140/25, S. 2 und 12. https://www.oib.or.at/wp-content/uploads/erlaeuterungen_oib-rl_6_ausgabe_september_2025.pdf
- GeoSphere Austria Data Hub, `klima-v2-1d`, CC BY 4.0. https://data.hub.geosphere.at
