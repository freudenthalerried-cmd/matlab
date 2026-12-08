# Teil 6: Alt gegen neu – Normwerte vs. gemessene Werte

Programm: `alt_neu.py` (Aufruf `python alt_neu.py`). Ergebnisse: `ergebnisse/alt_neu.json`, `alt_neu_wasserfall.png`, `alt_neu_software.png`.

Das Programm macht zwei Dinge:

- **A:** Für 27 echte Ausweise vergleicht es den gedruckten Wert mit einer unabhängigen Nachrechnung (Encreo). Daten: `daten/ausweise_vergleich.csv`, vom Screenshot abgelesen.
- **B:** Es rechnet das Testhaus (Baujahr 1975, 140 m², Gas) einmal mit den Normannahmen („alt“). Dann tauscht es jede Annahme einzeln gegen einen gemessenen oder kalibrierten Wert („neu“). Rechenmethode bleibt dieselbe Monatsbilanz, nur die Eingaben ändern sich.

---

## A. Gleicher Ausweis, zwei Programme

| Kennwert | Ausweise | davon innerhalb ±1,5 % | größte Abweichung |
|---|---|---|---|
| HWB | 27 | 25 | 7,9 % |
| HEB | 20 | 15 | 18,7 % |
| EEB | 22 | 16 | 10,8 % |
| PEB | 22 | 16 | 11,2 % |
| CO₂ | 22 | 16 | 28,7 % |
| f GEE | 16 | 10 | 8,3 % |

| Programm / OIB-Fassung | Ausweise | größte Abw. | Ausweise > 3 % |
|---|---|---|---|
| ArchiPHYSIK 2015 / 2023 | 4 | 0,3 % | 0 |
| ECOTECH 2015 | 3 | 1,2 % | 0 |
| **ECOTECH 2019** | 3 | **18,7 %** | **3** |
| ECOTECH 2023 | 2 | 7,2 % | 1 |
| ETU 2011 / 2015 / 2019 | 4 | 28,7 % | 2 |
| GEQ 2011 / 2015 / 2019 / 2025 | 11 | 4,2 % | 2 |

**Unterschied erklärt:** Die Gebäudehülle (HWB) liefert in jedem Programm dasselbe Ergebnis. Die Haustechnik-Kette (HEB → EEB → PEB → CO₂) dagegen nicht. Dort setzt die Norm Speicher, Verteilung, Bereitstellung, Hilfsenergie und Konversionsfaktoren an. Die Programme legen diese Regeln unterschiedlich aus, besonders bei OIB-RL 6 2019. Das CO₂-Plus von 28,7 % bei gerade 6,5 % mehr EEB deutet auf einen anderen Konversionsfaktor hin.

## B. Normannahmen gegen Messwerte (Testhaus)

| Schritt: alt → neu | HWB kWh/m²a | Änderung | Quelle | Stufe |
|---|---|---|---|---|
| **Ausweis mit alten Normwerten** | **250,0** | | | |
| Klima 1961–90 (3.351 Kd) → 2016–25 (2.858 Kd) | 202,1 | −19,2 % | GeoSphere, Linz | A |
| Raumtemperatur 20,0 → 19,0 °C (3 K Nachtabsenkung) | 182,2 | −9,9 % | Prebound-Studien | A/B |
| Innere Gewinne 3,75 → 2,78 W/m² | 186,7 | +2,5 % | Haushaltsprofil | B |
| Luftwechsel 0,40 → 0,28 1/h | 180,4 | −3,4 % | Kalibrierung | B |
| U-Werte Katalog → 20 % besser | 147,5 | −18,2 % | Kalibrierung | B/C |
| Dachraum f 0,90 → 0,85 | 146,0 | −1,0 % | Pufferraummodell | B |
| Keller f 0,50 → 0,49 | 145,7 | −0,2 % | Erdreichmodell | B |
| **Modell mit neuen Werten** | **145,7** | **−41,7 %** | | |

**Unterschiede erklärt:**

1. **Klima (−19 %), belegt.** Das alte Normklima entspricht Linz 1961–1990. Seitdem ist es messbar wärmer geworden. Dieser Punkt allein reicht, um den Ausweis im Altbau um ein Fünftel zu hoch zu machen.
   (Die Heizgradtage hier sind aus Monatsmitteln gerechnet und deshalb etwas höher als in Teil 2, wo Tageswerte verwendet wurden.)
2. **Raumtemperatur (−10 %).** Die Norm rechnet mit 20 °C rund um die Uhr. Tatsächlich wird nachts abgesenkt und nicht jeder Raum geheizt. Die Monatsbilanz überschätzt den Effekt etwas: Das Stundenmodell kommt auf 7 %.
3. **Innere Gewinne (+2,5 %).** Hier liegt die Norm auf der **günstigen** Seite. Ein Haushalt mit 3 Personen auf 140 m² hat weniger Abwärme als angenommen. Das gehört zur Ehrlichkeit dazu: Die Norm irrt nicht nur in eine Richtung.
4. **U-Werte (−18 %), nur für dieses Haus.** Katalogwerte nach Baujahr sind absichtlich vorsichtig angesetzt. Wie viel besser ein echtes Haus ist, schwankt von Haus zu Haus. Messen lässt es sich mit Thermografie, U-Wert-Messung oder Kalibrierung an der Abrechnung.
5. **Luftwechsel, Pufferräume (−1 bis −3 %).** Kleine Effekte.

**Achtung, Reihenfolge:** Die einzelnen Prozentwerte hängen davon ab, in welcher Reihenfolge getauscht wird, weil sich die Effekte gegenseitig beeinflussen. Die Summe −41,7 % ist davon unabhängig. Sie liegt am oberen Rand des Prebound-Bands (20–40 %) aus den Feldstudien, vor allem wegen der Annahme „U-Werte 20 % besser“.

---

## Zusammenstellung

| Fehlerquelle | Größe | Richtung | Belegt durch |
|---|---|---|---|
| Veraltetes Normklima | −19 % | Ausweis zu hoch | Messdaten (A) |
| Raumtemperatur / Teilbeheizung | −7 bis −10 % | zu hoch | Feldstudien (A), Größe gerechnet (B) |
| Katalog-U-Werte Bestand | 0 bis −20 % | zu hoch | Kalibrierung (B/C), je Haus verschieden |
| Luftwechsel | ±3 % | meist zu hoch | Kalibrierung (B) |
| Innere Gewinne | +2,5 % | Ausweis zu niedrig | Modell (B) |
| Pufferräume Dach/Keller | ±1 % | gering | Modell (B) |
| Wintergarten | Faktor 0,7 statt 0,19 | stark zu hoch | Modell (B), Teil 2 |
| Software-Auslegung Haustechnik | bis ±19 % HEB, ±29 % CO₂ | beide Richtungen | 27 echte Ausweise (A) |
| Software Gebäudehülle | ±1 % | vernachlässigbar | 27 echte Ausweise (A) |

**Fazit:** Die Rechenmethode der Norm ist reproduzierbar und physikalisch in Ordnung. Ungenau sind die Eingaben: Klima, Nutzer, Katalogwerte. Dazu kommt die uneinheitliche Auslegung der Haustechnik-Regeln durch die Programme. Für Verbrauchs- und Einsparprognosen reicht der Ausweis nicht. Dafür braucht es ein kalibriertes Modell mit aktuellem Klima.

## Offene Punkte

- Normalt-Werte (3,75 W/m², n = 0,4, f-Faktoren, Aufwandszahl 1,35, WWWB 12,78) sind Praxiswerte. **Gegen den Normtext prüfen**: ÖNORM B 8110-5/-6, H 5056, OIB-RL 6 samt Leitfaden.
- Teil B gilt für ein einziges Testhaus. Belastbar wird er erst mit echten Abrechnungen von 20–50 Gebäuden, z. B. den 57 Ausweisen aus Teil A.
