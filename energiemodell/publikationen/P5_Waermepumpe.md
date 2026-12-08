# P5: Wärmepumpen im Energieausweis: Validierung gegen Feldmessungen fehlt

**Fachpublikation zur Diskussion mit Austrian Standards (ÖNORM H 5056-1) und OIB**
Stand: 8. Dezember 2026 · Beweisstufe: **A** für die Feldwerte, **B** für die Zerlegung der Einflüsse

> **Einordnung:** Den Normtext der ÖNORM H 5056-1:2025 habe ich nicht eingesehen. Diese Publikation behauptet daher **nicht**, dass die Norm eine bestimmte falsche JAZ liefert. Sie zeigt, **welche Einflüsse** eine Wärmepumpen-Bilanz abbilden muss, **wie groß** sie sind und wie die Ergebnisse gegen Feldmessungen geprüft werden müssen.

---

## Kurzfassung

1. Feldmessungen an 77 Wärmepumpen in Bestandsgebäuden (Fraunhofer ISE, 2025) ergaben im Mittel **JAZ 3,4 für Luft/Wasser** und rund **4,3 für Sole/Wasser**, bei einer Spanne von 2,6 bis 5,4.
2. Ein stündliches Modell mit 33 echten Linzer Wintern zerlegt den Weg vom Datenblatt (A7/W35: 4,5) zur realen JAZ (3,0 bei Vorlauf 55 °C). Die größten Einzeleffekte sind **Vorlauftemperatur (−0,60)** und **reale Außenluft in den Stunden mit hoher Last (−0,44)**.
3. Die JAZ einer Luft-WP schwankt zwischen milden und strengen Wintern um etwa **±6 %** (2,83 bis 3,19), der Strombedarf um **−19 bis +27 %**.
4. Die OIB-RL 6 (2025) setzt für die **Referenz-Wärmepumpe** einen thermodynamischen Referenzgütegrad **f₀ = 0,36** (gemäß ÖNORM H 5056-1) an. Ob dieser Wert mit Feldmessungen in Österreich übereinstimmt, ist öffentlich nicht belegt.

**Forderung:** Die ÖNORM H 5056-1 an österreichischen Felddaten (Strom- und Wärmemengenzähler) validieren und die Abweichung je Wärmepumpenart veröffentlichen.

---

## 1. Belege

| Quelle | Inhalt |
|---|---|
| Fraunhofer ISE, Projekt „WP-QS im Bestand“, Abschluss 2025 | 77 Anlagen in Bestandsgebäuden, Messung mit Wärmemengen- und Stromzählern. Mittlere JAZ Luft/Wasser 3,4, Sole/Wasser ≈ 4,3, Spanne 2,6–5,4 |
| OIB-RL 6, Sept. 2025, Punkt 8 | „Für Wärmepumpensysteme stellt eine Luft/Wasser-Wärmepumpe mit einem thermodynamischen Referenzgütegrad f₀ = 0,36 (gemäß ÖNORM H 5056-1) die Referenzwärmepumpe dar.“ Die Referenzausstattung ist „nicht modulierend, gleitender Betrieb, Standort im nicht konditionierten Bereich, gebäudezentral“. |
| OIB-RL 6 Erläuterungen 2019 | Änderungen 2019 unter anderem: „Änderung der Ermittlung des Gesamtenergieeffizienz-Faktors bei WP-Systemen“, „Ergänzung der Defaultwerte für die thermodynamischen Gütegrade von Wärmepumpen“ |
| EN 14825 | Teillastverfahren (SCOP) mit Taktverlustfaktor C_d = 0,9, wenn kein Messwert vorliegt |

## 2. Zerlegung: vom Datenblatt zur realen JAZ (Stundenmodell, Stufe B)

Luft/Wasser-WP, saniertes EFH, Heizkörper bis 55 °C Vorlauf, gemessenes Stundenwetter Linz 1993–2025:

| Schritt | JAZ | Δ |
|---|---|---|
| Datenblatt A7/W35 | 4,50 | |
| + Vorlauf nach Heizkurve (bis 55 °C) | 3,90 | **−0,60** |
| + reale Außenluft (Quelle) stündlich | 3,46 | **−0,44** |
| + Abtauen (Luftfeuchte) | 3,30 | −0,16 |
| + Takten bei Teillast (C_d 0,9) | 3,22 | −0,08 |
| + Heizstab bei Kälte | 3,22 | ±0 |
| + Warmwasser 52 °C + Legionellenschaltung | 3,23 | +0,01 |
| + Pumpen, Standby, Kurbelwannenheizung | **3,04** | −0,19 |

**Plausibilität:** Das Modell liefert für Luft/Wasser 3,0 (VL 55) bis 3,7 (VL 35). Das liegt im Feldbereich 2,6–5,4 und um das Feldmittel 3,4. Sole/Wasser im Modell: 3,8, etwas unter dem Feldmittel von 4,3.

### Varianten

| Variante | JAZ Ø | Spanne über 33 Winter |
|---|---|---|
| Luft/Wasser, Fußbodenheizung VL 35 | 3,67 | 3,44–3,82 |
| Luft/Wasser, VL 45 | 3,30 | 3,08–3,45 |
| Luft/Wasser, Heizkörper VL 55 | 3,04 | 2,83–3,19 |
| Luft/Wasser VL 55, überdimensioniert | 2,89 | 2,72–3,01 |
| Sole/Wasser Tiefensonde, VL 45 | 3,82 | 3,75–3,88 |
| Luft/Wasser im unsanierten Haus, VL 65 | 2,97 | 2,74–3,17 |

Zusammenhang mit dem Winter: pro 100 Kd mehr sinkt die JAZ einer Luft-WP um **0,031**. Mildester Winter 2014 (2.562 Kd): 3,19, strengster Winter 1996 (3.724 Kd): 2,83.

## 3. Was eine Normbilanz deshalb abbilden muss

| Einfluss | Größe | Warum eine Monatsbilanz hier an Grenzen stößt |
|---|---|---|
| Vorlauftemperatur / Wärmeabgabesystem | −0,6 JAZ von 35 auf 55 °C | in Monatsbilanzen gut abbildbar, wenn die Heizkurve eingeht |
| **Gleichzeitigkeit kalter Stunden und hoher Last** | −0,44 | Ein Monatsmittel der Außentemperatur überschätzt den COP, weil die kältesten Stunden die meiste Wärme liefern (Jensen-Ungleichung: Mittel des COP ≠ COP des Mittels). Hilfsweise über eine Temperatur-Häufigkeitsverteilung (Bin-Verfahren) lösbar. |
| Abtauen | −0,16 | hängt von Feuchte und Temperatur um 0 bis +3 °C ab, im Monatsmittel unscharf |
| Überdimensionierung, Takten | bis −0,15 | hängt von Auslegung und Modulationsgrenze ab |
| Hilfsstrom | −0,19 | als Pauschale gut abbildbar, wenn die Werte realistisch sind |
| Jahr-zu-Jahr-Schwankung | ±6 % JAZ, −19 bis +27 % Strom | ein Normjahr kann das nicht zeigen, ein Band schon |

## 4. Einwände und Antworten

| Einwand | Antwort |
|---|---|
| „Die Referenz-WP ist nur ein Maßstab für Anforderungen.“ | Richtig für die Referenzausstattung. Für die **tatsächlich eingebaute** WP rechnet der Ausweis aber den HEB/EEB, und dieser fließt in Klassen, Förderung und Betriebskostenerwartung ein. |
| „Fraunhofer misst in Deutschland.“ | Gleiche Technik, ähnliches Klima. Österreichische Feldmessungen mit vergleichbarer Methodik sind mir nicht öffentlich bekannt. Das ist Teil der Forderung. |
| „Das Modell ist nicht die Norm.“ | Richtig. Es zeigt, welche Effekte wie groß sind. Ob die Norm sie abbildet, kann nur das Komitee mit dem Normtext beantworten (Abschnitt 5). |

## 5. Fragen an den Ausschuss

1. Wie bildet die ÖNORM H 5056-1:2025 die Gleichzeitigkeit von niedriger Quelltemperatur und hoher Last ab (Monatsmittel, Bin-Verfahren, stündlich)?
2. Wie ist der Gütegrad f₀ definiert (Bezugstemperaturen, inklusive Abtauen, Takten, Hilfsenergie?) und woher stammt der Referenzwert 0,36?
3. Gibt es eine veröffentlichte Validierung der mit H 5056-1 berechneten JAZ gegen Feldmessungen?
4. Gehen Überdimensionierung bzw. Modulationsgrenze in die Bilanz ein?

## 6. Vorschlag

1. **Feldvalidierung Österreich:** 50–100 Anlagen mit Wärmemengen- und Stromzähler (viele geförderte Anlagen haben diese bereits). Normberechnung je Anlage gegenüberstellen und veröffentlichen.
2. **Bin- oder Stundenverfahren** für Luft/Wasser-WP mit Temperaturhäufigkeiten aus aktuellen GeoSphere-Daten (vgl. P1).
3. **JAZ-Band** im Energieausweis (mildes/strenges Jahr) statt eines Einzelwerts.
4. Vorlauftemperatur und Heizkurve als **Pflichteingabe** mit Plausibilitätsprüfung.

## 7. Grenzen

- Das Modell verwendet einen Carnot-Ansatz mit exergetischem Wirkungsgrad statt Herstellerkennfeldern. Für eine konkrete Anlagenplanung reicht das nicht.
- Ein Testhaus, ein Standort.
- Die Fraunhofer-Werte stammen aus der Presseinformation bzw. Projektseite, nicht aus dem vollständigen Abschlussbericht.

## 8. Reproduktion

```bash
cd energiemodell
python3 verbrauch_wp.py     # schreibt ergebnisse/verbrauch_wp.json, wp_jaz.png, wp_kaeltewelle.png
```

## Quellen

- Fraunhofer ISE (2025): *Wärmepumpen heizen auch im Altbau klimafreundlich.* Presseinformation und Projektseite „WP-QS im Bestand“. https://www.ise.fraunhofer.de/de/forschungsprojekte/wp-qs-im-bestand.html
- OIB (2025): *OIB-Richtlinie 6, Ausgabe September 2025*, Punkt 8. https://www.oib.or.at/wp-content/uploads/oib-rl_6_september_2025.pdf
- OIB (2019): *OIB-Richtlinie 6, Erläuterungen*, OIB-330.6-027/19.
- EN 14825:2022, *Luftkonditionierer, Flüssigkeitskühlsätze und Wärmepumpen … Prüfung und Leistungsbemessung unter Teillastbedingungen.*
- GeoSphere Austria Data Hub, CC BY 4.0. https://data.hub.geosphere.at
