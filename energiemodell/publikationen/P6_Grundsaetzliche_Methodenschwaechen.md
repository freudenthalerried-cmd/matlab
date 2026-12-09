# P6: Grundsätzliche Schwächen und Fehler im Rechenverfahren des Energieausweises (abseits der Klimadaten)

**Fachpublikation zur Diskussion mit OIB und Austrian Standards, Komitee 175**
Stand: 8. Dezember 2026

Grundlage sind fast ausschließlich die **eigenen Veröffentlichungen des OIB**. Die Erläuterungen zur OIB-RL 6 (Ausgabe September 2025) legen in einem Anhang offen, wie die Werte der ÖNORM B 8110-5 hergeleitet wurden (Nutzungsprofile) und wie die EU-Schwellenwerte entstanden sind. Diese Offenheit ist anzuerkennen. Sie macht die folgenden Punkte überhaupt erst nachprüfbar.

| Nr. | Schwäche / Fehler | Art | Beweisstufe | Wirkung |
|---|---|---|---|---|
| M1 | Der „Normnutzer“ ist ausdrücklich ein **Bemessungsfall** (24/7 Anwesenheit, Frischluft über dem vom OIB selbst genannten Durchschnitt), kein Durchschnittsnutzer | Konstruktion | **A** (Wortlaut OIB) | HWB saniert +10 %, Neubau +16 % allein durch die Frischluftannahme |
| M2 | Innere Gewinne: Nutzbarkeit wird **pauschal abgezogen**, obwohl die Monatsbilanz das über den Ausnutzungsgrad bereits tut. Die physikalische Begründung „nur 80 % werden Wärme“ ist falsch formuliert. | Methodenfehler (zu prüfen) | **A** Wortlaut, **B** Wirkung | HWB Neubau +7 bis +12 % |
| M3 | Alle personenbezogenen Größen (Warmwasser, innere Gewinne, Lüftung, Haushaltsstrom) skalieren mit der **Fläche**, nicht mit der Belegung | Konstruktion | **A** | große, gering belegte Häuser werden systematisch zu hoch bewertet |
| M4 | **Bezugsfläche BGF** (Außenmaße): Dämmstärke vergrößert die Fläche und senkt den HWB je m² ohne jede Energieeinsparung | Konstruktion | **A** (Geometrie) | −4 bis −11 % HWB je m² bei 10–30 cm Dämmung |
| M5 | **Vollbeheizung** als Standard, obwohl das OIB für ein nicht genutztes Obergeschoß selbst −27 % angibt | Konstruktion | **A** (Wortlaut OIB) | bis −27 % im realen EFH |
| M6 | **EU-Schwellenwerte für Nicht-Wohngebäude:** Herleitung mit Beschriftungsfehler, falschem Quantil, Vermischung von Endenergieverbrauch und Nutzwärmebedarf, angenommener Normalverteilung, Pandemiejahr 2020 und Wohn-Nutzungsprofil für Nicht-Wohngebäude | Rechen- und Methodenfehler | **A** | Sanierungspflicht trifft nicht nachweislich die schlechtesten 16 % bzw. 26 % |
| M7 | **Strom-Konversionsfaktor als Jahresmittel**, obwohl Heizstrom im Winter anfällt, wenn der fossile Anteil samt Importen am höchsten ist | Methodenschwäche | **A** (Messdaten) | WP-gewichteter fossiler Anteil das 1,37- bis 1,71-Fache des Jahresmittels |
| M8 | **Ein Einzelwert ohne Unsicherheit**, keine veröffentlichte Prüfung der Reproduzierbarkeit zwischen Ausstellern | Qualitätslücke | **C** (Lücke, kein Beleg gefunden) | unbekannt, deshalb zu prüfen |

Klimadaten und wechselnde Konventionen stehen in [P1](P1_Klimadatenbasis.md) und [P3](P3_Rechenkonventionen.md), der Abgleich mit dem Verbrauch in [P2](P2_Bedarf_und_Verbrauch.md).

---

## M1: Der Normnutzer ist ein Bemessungsfall, kein Durchschnitt

**Wortlaut OIB** (Erläuterungen 2025, Abschnitt zu maßgeschneiderten Nutzungsprofilen, S. 33–34), zur Herleitung der B-8110-5-Werte für das Einfamilienhaus:

- „Anwesenheit: x_AWH = 7d/7d x 24h/24h“
- „Frischluftbedarf (Bemessungswert): 36,00 m³/h.cap (≡ 10 ℓ/s)“
- „Kategorie I … 10 ℓ/s (‚bemessungskonformer Frischluftbedarf') · Kategorie II … 7 ℓ/s (‚**durchschnittlicher** Frischluftbedarf') · Kategorie III … 4 ℓ/s (‚geringer Frischluftbedarf')“
- „Bemessungsfall: x_AWH = 1,00 (dies bedeutet 24/7-Anwesenheit), n_L,Kat.I = 10 ℓ/s“ → n_L = **0,28 h⁻¹** (MFH: **0,38 h⁻¹**)
- Beispielfall des OIB: 12 h Anwesenheit, 7 l/s → **0,10 h⁻¹**

**Befund:** Das OIB bezeichnet 7 l/s selbst als durchschnittlich, der Normwert liegt mit 10 l/s um 43 % darüber. Dazu kommt die Annahme ständiger Anwesenheit. Die Norm rechnet also bewusst mit einem Bemessungsnutzer.

**Wirkung** (Monatsbilanz, Linz, Klima 1978–2007):

| Gebäude | HWB Norm (0,28 h⁻¹) | 7 l/s, 24/7 (0,20 h⁻¹) | OIB-Beispiel (0,10 h⁻¹) |
|---|---|---|---|
| unsaniert | 232 | −2 % | −5 % |
| saniert | 54,7 | **−10 %** | −21 % |
| Neubau | 30,8 | **−16 %** | −34 % |

**Einordnung:** Für einen Nachweis (Anforderungen, Schimmelvermeidung) ist ein Bemessungswert vertretbar. Dann darf der Wert aber nicht als „normiertes Benutzerverhalten“ (Formulierung auf dem Ausweis) beschrieben werden, und er erklärt einen Teil des Prebound-Effekts. Das OIB schrieb 2019 selbst, die Profile seien überarbeitet worden, um Bedarf und Verbrauch „einander zu nähern“. **Ein Bemessungsnutzer nähert nicht an den Verbrauch an.**

## M2: Innere Gewinne werden doppelt abgemindert

**Wortlaut OIB** (Erläuterungen 2025, S. 34):

> „Bemessungswert: Elektrische Energie verrichtet i.A. Arbeit und ‚erzeugt' Wärme. Annahme 1: nur 80 % werden Wärme, aber Annahme 2: nur 80 % dieser Wärme ist nutzbar (teilweise bleibt Wärme ungenutzt)“
> q_i,h,G = 2.663 / 8.760 / (122,27 × 1,25) × 0,64 = 1,27 W/m²BGF; Personen 70 W/cap mit „80 % Nutzbarkeit“ → 0,88 W/m²BGF; gesamt **2,15 W/m²BGF**.

**Zwei Probleme:**
1. **Begründung physikalisch falsch:** Mechanische „Arbeit“ eines Geräts im Raum wird ebenfalls zu Wärme (Reibung, Dissipation). Strom, der in der Wohnung verbraucht wird, wird praktisch vollständig zu Raumwärme. Ausnahmen sind vor allem Warmwasser von Wasch- und Spülmaschine, das in den Kanal fließt. Ein Abschlag von 20 % ließe sich damit eventuell begründen, das OIB tut es aber nicht, und ein Nachweis fehlt.
2. **Nutzbarkeit doppelt:** Die Monatsbilanz (EN ISO 13790 und B 8110-6-1) multipliziert alle Gewinne mit dem Ausnutzungsgrad η. Genau dieser bildet ab, dass „teilweise Wärme ungenutzt“ bleibt. Ein zusätzlicher Faktor 0,8 vorab zählt denselben Effekt zweimal. **Prüffrage an das Komitee:** Wendet die B 8110-6-1 η auf diese bereits abgeminderten 2,15 W/m² an? Wenn ja, ist der Abschlag doppelt.

**Wirkung:**

| innere Gewinne [W/m²BGF] | unsaniert | saniert | Neubau |
|---|---|---|---|
| Norm 2,15 | 232 | 54,7 | 30,8 |
| ohne Nutzbarkeitsabschlag 2,69 | −1 % | −4 % | **−7 %** |
| physikalisch vollständig 3,08 | −2 % | −7 % | **−12 %** |

Der Fehler wächst mit der Gebäudequalität. Er trifft also gerade die Gebäude, bei denen der Verbrauch laut TU Wien (P2) ohnehin über dem Ausweis liegt. Hier wirkt er in die Gegenrichtung (HWB zu hoch). Das zeigt: Die Abweichungen in P2 haben mehrere, sich teils kompensierende Ursachen. **Ohne Validierung lässt sich nicht sagen, welche überwiegt.**

## M3: Personenbezogene Größen skalieren mit der Fläche

Laut OIB-Herleitung (S. 33–34) werden Warmwasser (21 Wh/m²BGF·d im EFH), innere Gewinne (2,15 W/m²BGF), hygienische Lüftung (aus 51,10 m²/Person) und Haushaltsstrom (2.663 kWh je Haushalt, umgerechnet auf m²) **auf die Fläche** bezogen. Ein EFH mit 250 m² BGF bekommt so rechnerisch 250 × 0,8 / 51,10 = **3,9 Personen**, egal ob dort zwei Menschen wohnen.

**Folgen:**
- Warmwasser- und Haushaltsstrombedarf großer, gering belegter Häuser werden überschätzt, die kleiner, dicht belegter Wohnungen unterschätzt.
- Der **Haushaltsstrombedarf** ist Teil des Endenergiebedarfs (EEB_RK = HEB_RK + HHSB, Erläuterungen 2025, S. 8). Damit enthält die Gebäudekennzahl eine Größe, die mit dem Gebäude nichts zu tun hat und durch keine bauliche Maßnahme änderbar ist. Das verdünnt das Signal der Gebäudequalität.

**Vorschlag:** Haushaltsstrom aus dem Gebäudeindikator herausnehmen (oder getrennt ausweisen). Personenbezogene Größen mit einer degressiven Belegungsfunktion (Personen = f(Fläche)) statt linear rechnen.

## M4: Der Flächenbezug belohnt dicke Wände

Der Ausweis gibt den „Jahresbedarf pro Quadratmeter beheizter **Brutto-Grundfläche**“ an (OIB-RL 6 2025, Muster). Die BGF wird nach ÖNORM B 1800 über Außenmaße bestimmt. Eine Außendämmung vergrößert daher die BGF, die nutzbare Fläche aber nicht.

OIB-Referenzgebäude „worst-case-EFH“ 10,30 × 10,00 m (Erläuterungen 2025, S. 41):

| Dämmstärke außen | BGF | HWB je m² BGF, nur durch die Fläche |
|---|---|---|
| 10 cm | +4,0 % | −3,8 % |
| 16 cm | +6,4 % | −6,0 % |
| 20 cm | +8,0 % | −7,4 % |
| 30 cm | +12,2 % | −10,9 % |

**Folge:** Ein Teil der ausgewiesenen „Verbesserung“ nach einer Fassadendämmung ist ein Rechenartefakt. Beim Vergleich von Bauweisen (Holzbau mit schlanker Wand vs. Massivbau mit dicker Dämmung) verschiebt der Flächenbezug das Ergebnis zugunsten dicker Wände. Zusätzlich setzt die RL 6 pauschal NGF = 0,80 × BGF (Abschnitt Gebäudekategorien), unabhängig von der Wandstärke.

**Vorschlag:** Kennwerte zusätzlich auf die Netto-Grundfläche bzw. Nutzfläche beziehen oder die Brutto-Fläche ohne Dämmschicht definieren.

## M5: Vollbeheizung als Standard

**Wortlaut OIB** (Erläuterungen 2025, S. 41) zur Teilbeheizung: Grundlage ist das „worst-case-EFH der Epoche 3 (ab 1945)“, 10,30 × 10,00 m, 2 Geschoße. „Das ober Geschoß wird nicht genutzt (bzw. nur außerhalb der Heizperiode). Dann reduziert sich der HWB_Ref,RK um ca. **27 %**.“ Das vereinfachte Verfahren darf „ausschließlich im Falle von Einfamilienhäusern“ angewendet werden.

**Befund:** Das OIB beziffert selbst, dass Teilbeheizung den Bedarf um ein Viertel senkt. Der Standard-Ausweis rechnet trotzdem jedes Gebäude vollbeheizt. Teilbeheizung ist im Bestand die häufigste Ursache des Prebound-Effekts (P2). Für Ausweis und Sanierungsrechnung (Einsparprognose) ist das relevant: Die Einsparung wird vom überhöhten vollbeheizten Ausgangswert berechnet.

## M6: Die Herleitung der EU-Schwellenwerte für Nicht-Wohngebäude enthält Fehler

Die Richtlinie (EU) 2024/1275 verlangt, dass bis 2030 die schlechtesten 16 % und bis 2033 die schlechtesten 26 % der Nicht-Wohngebäude saniert sind. Das OIB leitet dafür HWB-Schwellen her (Erläuterungen 2025, S. 12–13). Die Kette lautet wörtlich:

1. Dienstleistungsgebäude 2020: Verbrauch für Raumklima und Warmwasser 17.772 GWh auf 406,8 Mio. m² BGF → 65,2 kWh/m²a, minus Warmwasser 11,2 → „mittlerer **Raumheizenergieverbrauch** … 54 kWh/m²a“
2. mittlere BGF je Gebäude 1.516 m² → ℓc = 2,96 → „Die … HWB-Linie wäre also die 33er-Linie“
3. HGT 2020: 2.626 Kd → ×1,29 auf 3.400 Kd → „µ = 43er-Linie“
4. „unterstellt man dabei, dass 99 % der Verbrauchswerte oberhalb von 0,0 kWh/m²a liegen, so ergibt sich unter der Annahme einer Normalverteilung σ = 16,7“
5. „Damit erhält man für den **84 %-Fraktilwert** (16 %-Schwellenwert) die **54er-Linie** bzw. für den **74 %-Fraktilwert** (26 %-Schwellenwert) die **60er-Linie**.“
6. Tabelle: bis 2030 (16 %) **60**·(1+2/ℓc), bis 2033 (26 %) **54**·(1+2/ℓc)

**Nachrechnung** (`p6_profil_flaeche.py`):

| Prüfpunkt | Befund |
|---|---|
| Schritt 5, Beschriftung | 84-%-Quantil = µ + 0,994σ = 43 + 16,6 = **59,6 → 60**. 74-%-Quantil = µ + 0,643σ = **53,7 → 54**. Der Text vertauscht die Werte, die Tabelle ist richtig. Der gleiche Tausch steht auch beim 22-°C-Fall (66/73). **Redaktioneller Fehler** in einem amtlichen Begründungsdokument. |
| Schritt 4, Quantil | „99 % oberhalb 0“ heißt einseitig z = 2,326 → σ = 43/2,326 = **18,5**. Das OIB rechnet mit σ = 16,7, also z = 2,575 (das ist 99,5 % bzw. zweiseitig 99 %). Mit dem korrekten σ: 61,4 statt 60 bzw. 54,9 statt 54. **Rechenfehler, Wirkung klein.** |
| Schritt 2–3, Rundung | 54/(1+2/2,96) = **32,2**, nicht 33. 32,2 × 1,29 = **41,7**, nicht 43. Beide Rundungen gehen nach oben. |
| Schritt 1–2, Größenart | Ein **Endenergie-Verbrauch** (inkl. Verluste von Erzeugung, Speicherung, Verteilung) wird gleichgesetzt mit dem **Nutzwärme-Bedarf** HWB_Ref. Bei Aufwandszahlen von 1,2–1,4 läge µ bei 31–36 statt 43, die Schwellen bei 44–51 statt 60. **Methodenfehler.** |
| Schritt 1–3, Bedarf vs. Verbrauch | Ein realer Verbrauch (reale Nutzung, reales Klima, Prebound) wird mit einem Normbedarf verglichen. Genau diesen Vergleich lehnt das OIB an anderer Stelle ab („keinesfalls als Verbrauchsprognose“). Zudem wird HWB_Ref für Nicht-Wohngebäude mit dem **Wohn-Nutzungsprofil** gerechnet (Leitfaden 2025, 2.3), der Verbrauch stammt aber aus echter Büro- und Handelsnutzung. |
| Schritt 1, Bezugsjahr | **2020** war ein Pandemiejahr mit Lockdowns im Dienstleistungssektor. Ob der Raumwärmeverbrauch dadurch untypisch war, ist nicht belegt. Ein einzelnes Ausnahmejahr ist jedenfalls keine robuste Basis. |
| Schritt 4, Verteilung | Die Streuung ist **nicht gemessen, sondern angenommen** (Normalverteilung, 99 % > 0). Verbrauchs- und Bedarfsverteilungen sind erfahrungsgemäß rechtsschief. Die Energieausweisdatenbanken der Länder enthalten die echten HWB_Ref-Werte von Nicht-Wohngebäuden. |

**Folge:** Ob die Schwellen 60 bzw. 54 tatsächlich die schlechtesten 16 % bzw. 26 % treffen, ist **nicht nachgewiesen**. Die Fehler wirken in verschiedene Richtungen (Endenergie statt Nutzwärme: Schwellen zu lasch; Verbrauch statt Bedarf: eher zu streng). Für eine Rechtspflicht mit erheblichen Kosten ist das zu unsicher.

**Vorschlag:** Die Schwellen direkt als 84- und 74-%-Quantil der HWB_Ref,RK-Verteilung aus der Energieausweisdatenbank bestimmen (gewichtet nach Fläche, mit Konfidenzintervall), getrennt nach Gebäudekategorie.

## M7: Der Strom-Konversionsfaktor ist ein Jahresmittel, Heizstrom fällt aber im Winter an

**Wortlaut OIB** (Erläuterungen 2025, S. 14–15): Strom 2026–2035: f_PE = 1,43, f_CO2eq = **74 g/kWh**. Hergeleitet aus Jahreswerten 2005–2023 und einer Annäherung „mittels der Methode der kleinsten Fehler-Quadrate“ an angenommene Zielwerte ab 2050 (f_CO2 = 0). Netto-Importe werden als fossil gedeckt bewertet.

**Prüfung mit Messdaten** (Energy-Charts, Fraunhofer ISE, Österreich, 15-min-Werte; `p6_strom_saison.py`). Kennzahl im Sinne der OIB-Methode: (Erdgasstrom + Netto-Import) / Last.

| Jahr | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez | Jahresmittel | **WP-gewichtet** | Faktor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023 | 44 | 39 | 32 | 21 | 6 | 5 | 12 | 5 | 17 | 36 | 21 | 27 | 23,1 % | **31,6 %** | **1,37** |
| 2024 | 26 | 18 | 16 | 5 | 0 | 1 | 1 | 10 | 10 | 10 | 41 | 42 | 16,2 % | **27,7 %** | **1,71** |

(WP-gewichtet: Monatswerte gewichtet mit den Heizgradtagen Linz desselben Jahres als Näherung für das Heizstromprofil.)

**Befund:** Der fossile Anteil (inkl. Importen) des Stroms, den eine Wärmepumpe tatsächlich bezieht, ist **37–71 % höher** als das Jahresmittel. Ein Jahresmittelfaktor unterschätzt daher die Emissionen und den nicht erneuerbaren Primärenergiebedarf aller Heizstromanwendungen (Wärmepumpe, Direktheizung) systematisch. Umgekehrt wird Strom aus PV auf dem Dach, der vor allem im Sommer anfällt, mit dem Jahresmittel überbewertet, wenn er gegengerechnet wird.

**Einordnung:** Die Absolutwerte 2023/24 sind nicht der Faktor 2026–2035. Die **Saisonalität** ist aber ein struktureller Effekt des österreichischen Systems (Wasserkraft im Sommer, Importe und Gas im Winter) und bleibt bestehen, solange Winterstrom knapp ist.

**Vorschlag:** Monatliche Konversionsfaktoren für Strom (die Monatsbilanz liefert ohnehin Monatswerte) oder ein Saisonfaktor für Heizstrom.

## M8: Ein Einzelwert ohne Unsicherheit und ohne Reproduzierbarkeitsprüfung

Der Ausweis nennt HWB, HEB, PEB und CO2 als Einzelwerte mit einer Nachkommastelle. Eingabeunsicherheiten (Bestands-U-Werte, Flächen, Wärmebrücken, Anlagenparameter) erzeugen nach eigener Rechnung (Teil 1 dieses Projekts) ±20–30 %. Eine **öffentliche Untersuchung, wie stark Ausweise verschiedener Aussteller für dasselbe Gebäude streuen** (Ringversuch), habe ich für Österreich nicht gefunden.

**Vorschlag:** Ringversuch mit 20–30 Ausstellern an 3–5 realen Gebäuden, organisiert durch OIB bzw. Länder. Ergebnis veröffentlichen und daraus eine Toleranz bzw. Klassengrenzen mit Unsicherheitsband ableiten.

## Was nicht kritisiert wird (Fairness)

- Die **Monatsbilanz** als Rechenkern ist bei gleichen Eingaben gleichwertig zu einem Stundenmodell (254 vs. 256 kWh/m²a, Teil 1). Die Probleme liegen in Eingaben und Konventionen.
- **Konventionen sind nötig**, damit Gebäude vergleichbar sind. Kritisiert wird, dass sie als „normiertes Benutzerverhalten“ bzw. „reales Klima“ bezeichnet werden, obwohl sie Bemessungs- bzw. Altwerte sind, und dass sie nicht validiert sind.
- Das OIB legt seine Herleitungen offen. Das ist vorbildlich und Grundlage dieser Arbeit.

## Fragen an den Ausschuss bzw. das OIB

1. Wendet die ÖNORM B 8110-6-1 den Ausnutzungsgrad auf die bereits mit 0,8 bzw. 0,64 abgeminderten inneren Gewinne an (M2)?
2. Warum verwendet der Standard-Ausweis den Bemessungs-Frischluftbedarf (10 l/s, 24/7), wenn das OIB 7 l/s als durchschnittlich bezeichnet (M1)?
3. Wird die Beschriftung im Begründungstext der Schwellenwerte (84 %/74 %) korrigiert, und wird die Schwelle aus der tatsächlichen HWB-Verteilung der Datenbank nachgeprüft (M6)?
4. Sind monatliche Konversionsfaktoren für Strom geplant (M7)?
5. Gibt es einen Ringversuch zur Reproduzierbarkeit von Energieausweisen (M8)?

## Grenzen

- Die Normtexte B 8110-5:2025 und B 8110-6-1:2025 wurden nicht eingesehen. Die Profilwerte stammen aus der Herleitung des OIB in den Erläuterungen. Sollte die Norm davon abweichen, gilt die Norm.
- Die Wirkungen (Prozentwerte) stammen aus einer vereinfachten Monatsbilanz mit drei Beispielgebäuden (Stufe B). Die Befunde selbst (Wortlaut, Rechenwege, Geometrie, Messdaten) sind Stufe A.
- M7 nähert das Heizstromprofil über Heizgradtage an. Ein stündliches WP-Profil würde den Effekt eher vergrößern (kälteste Stunden, niedrigste COP).

## Reproduktion

```bash
cd energiemodell
python3 publikationen/p1_klimabasis.py           # einmalig (Daten, Solar-Cache)
python3 publikationen/p6_profil_flaeche.py       # M1, M2, M4, M6 → ergebnisse/p6_profil_flaeche.json
# M7: Energy-Charts-Daten laden, dann auswerten
mkdir -p daten/raw && for y in 2023 2024; do curl -s -o daten/raw/pp_$y.json "https://api.energy-charts.info/public_power?country=at&start=$y-01-01T00:00Z&end=$y-12-31T23:59Z"; done
python3 publikationen/p6_strom_saison.py daten/raw   # → ergebnisse/p6_strom_saison.json
```

## Quellen

- OIB (2025): *OIB-Richtlinie 6, Erläuterungen, Ausgabe September 2025*, OIB-330.6-140/25, S. 3, 8, 12–15, 33–34, 41. https://www.oib.or.at/wp-content/uploads/erlaeuterungen_oib-rl_6_ausgabe_september_2025.pdf
- OIB (2025): *OIB-Richtlinie 6, Ausgabe September 2025*, OIB-330.6-138/25, Abschnitt Gebäudekategorien und Muster Energieausweis. https://www.oib.or.at/wp-content/uploads/oib-rl_6_september_2025.pdf
- OIB (2025): *OIB-Richtlinie 6, Leitfaden, Ausgabe September 2025*, OIB-330.6-139/25, Punkt 2.3. https://www.oib.or.at/wp-content/uploads/oib-rl_6-leitfaden_september_2025.pdf
- Richtlinie (EU) 2024/1275 über die Gesamtenergieeffizienz von Gebäuden (Neufassung), Art. 9.
- Energy-Charts, Fraunhofer ISE: Öffentliche Nettostromerzeugung Österreich, API `public_power`, CC BY 4.0. https://api.energy-charts.info
- EN ISO 13790:2008, Abschnitt 12 (Ausnutzungsgrad).
- GeoSphere Austria Data Hub, CC BY 4.0. https://data.hub.geosphere.at
