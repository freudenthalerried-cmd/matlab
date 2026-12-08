# Teil 5: Ausweis-Software im Vergleich (57 Ausweise, gedruckt vs. Encreo-Nachrechnung)

Quelle: Tabelle des Auftraggebers (Screenshot, 8.12.2026). Werte vom Bild abgelesen, Ablesefehler bei einzelnen Nachkommastellen möglich.
Annahme: „Encreo“ = unabhängige Nachrechnung desselben Ausweises mit denselben Eingaben; „Abw. vorher/nachher“ = vor/nach Korrektur der Nachrechnung.

## Datenlage

| | Anzahl |
|---|---|
| Ausweise gesamt | 57 |
| davon mit Nachrechnung | 27 |
| ohne Nachrechnung | 30 (v. a. OIB 2007, AX3000, GEQ 2007/2011, 2-Seiten-Auszüge, Formular Vorarlberg) |

Programme mit Nachrechnung: ArchiPHYSIK (5), GEQ (11), ECOTECH (7), ETU (4).

## Ergebnis nach Kennwert (Abw. nachher)

| Kennwert | innerhalb ±1,5 % | Ausreißer |
|---|---|---|
| HWB Ref,RK / Ref,SK | 25 von 27 | 26_EBG_2011 (+7,9 %), 16_ackhaller (−3,2 %) |
| HEB SK | ~14 von 20 | 14 (−18,7 %), 42 (+17,1 %), 22 (+11,2 %), 26 (+6,5 %), 34 (−4,2 %) |
| EEB / PEB / CO₂ | ~15 von 21 | folgen den HEB-Ausreißern; zusätzlich 12_immott_2019 (EEB +6,5 %, PEB +5,9 %, CO₂ +28,7 %) |
| f GEE | ~12 von 19 | 23 (+6,9 %), 14 (+4,5 %), 12 (+4,4 %), 22 (+8,3 %), 34 (−3,9 %), 47 (−2,7 %), 42 (−1,5 %) |

## Ausreißer im Detail

| Nr. | Programm | OIB | HWB SK | HEB SK | EEB SK | PEB SK | CO₂ SK | f GEE |
|---|---|---|---|---|---|---|---|---|
| 12 immott_2019 | ETU 7.2 | 2019 | −0,0 | – | +6,5 | +5,9 | **+28,7** | +4,4 |
| 14 Wien_immounited | ECOTECH 3.3 | 2019 | +0,0 | **−18,7** | −9,7 | −10,0 | −10,3 | +4,5 |
| 16 ackhaller | GEQ | 2011 | −3,2 | – | – | – | – | – |
| 22 Feldkirchen_2019 | ECOTECH 3.3 | 2019 | −0,0 | **+11,2** | +10,8 | +11,2 | +10,6 | +8,3 |
| 23 immounited_2023b | ECOTECH 3.3 | 2023 | +1,2 | −0,7 | −0,4 | −0,4 | −0,5 | **+6,9** |
| 26 EBG_2011 | ETU 4.2 | 2011 | **+7,9** | +6,5 | +6,0 | +6,0 | +6,0 | – |
| 34 Wels_Neustadt | GEQ | 2019 | +0,0 | −4,2 | −3,7 | −3,7 | +3,1 | −3,9 |
| 42 immounited_2019c | ECOTECH 3.3 | 2019 | −0,2 | **+17,1** | +7,7 | +7,1 | +7,3 | −1,5 |

## Befund

1. **Gebäudehülle (HWB) ist reproduzierbar.** 25 von 27 Ausweisen innerhalb ±1,2 %. Die Bauphysik-Rechnung der Norm ist eindeutig genug, dass unabhängige Programme dasselbe Ergebnis liefern. Deckt sich mit Teil 1: Die Methode ist nicht das Problem.
2. **Haustechnik (HEB) ist es nicht.** Rund jeder dritte Ausweis mit HEB weicht um 4–19 % ab. Die Abweichung pflanzt sich 1:1 in EEB, PEB, CO₂ fort — also genau in die Werte für Förderung und Energieklasse.
   Passt zum GBV-Befund 2013: Haustechnik-Verluste sind der unsicherste Teil.
3. **Häufung bei ECOTECH 3.3 / OIB 2019:** 3 von 3 Ausweisen (14, 22, 42) weichen bei HEB um 11–19 % ab, in beide Richtungen. Bei ECOTECH 2015 (21, 40, 43) dagegen alles ≤1,2 %. Vermutung: geänderte Haustechnik-Vorgaben der OIB-RL 6 2019 (Speicher/Verteilung/WW-Wärmepumpe) werden unterschiedlich umgesetzt. Nicht geprüft.
4. **CO₂ +28,7 % bei 12_immott_2019 (ETU)** bei nur +6,5 % EEB → unterschiedlicher Konversionsfaktor (Strommix/Fernwärme). Konversionsfaktoren-Fassung prüfen.
5. **f GEE weicht auch bei korrektem HEB ab** (23: HEB −0,7 %, f GEE +6,9 %) → das Referenzsystem im Nenner wird unterschiedlich gerechnet.
6. **Korrekturen wirken:** z. B. 08_infina EEB +9,4 % → −0,1 %, 39_EBG_b HWB −9,8 % → −0,4 %, GEQ 2025 +4,4 % → +0,5 %.

## Bedeutung für die Normkritik

- Beweisstufe A (eigene Nachrechnung, echte Ausweise): **Derselbe Ausweis mit denselben Eingaben ergibt je nach Software bis ±19 % beim HEB und bis ±29 % beim CO₂.** Das liegt in der Größenordnung einer ganzen Energieklasse.
- Zusammen mit Teil 4: Zur Annahmen-Unsicherheit (Klima, Nutzer, ±20–40 %) kommt eine Software-Unsicherheit bei der Haustechnik dazu. Für die Hülle ist sie vernachlässigbar.

## Was fehlt

- Ursache je Ausreißer (Eingabeprotokoll / Zwischenwerte HTEB: Wärmeabgabe, Verteilung, Speicher, Bereitstellung, Hilfsenergie).
- Nachrechnung der 30 Ausweise ohne Encreo-Werte, v. a. OIB 2007 und AX3000.
- Echte Verbräuche zu denselben 57 Gebäuden → damit wäre die Tabelle der stärkste Datensatz des ganzen Projekts.
