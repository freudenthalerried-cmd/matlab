# Was gegen die gängigen Normen und Berechnungen in Österreich spricht

**Zusammenstellung: wo der Energieausweis (OIB-RL 6, ÖNORM B 8110-5/-6, H 5056) nachweislich danebenliegt, wo er nur vermutlich danebenliegt und wo er hält.**
Ing. Stefan Freudenthaler, Dezember 2026

---

## Vorweg: Was heißt „widerlegt“?

Fair muss man sagen: **Die Norm behauptet selbst nicht, den Verbrauch vorherzusagen.** Der Energieausweis ist ein Vergleichswert mit Normnutzer und Normklima, und auch die öffentliche Hand weist darauf hin, dass er keinen bestimmten Verbrauch garantiert. Widerlegt ist deshalb nicht „die Norm“ als Ganzes. Widerlegt sind

1. **die Verwendung als Verbrauchs- oder Einsparprognose**, die in Sanierungsberatung, Förderung, Wirtschaftlichkeitsrechnung und Immobilienwerbung üblich ist, und
2. **einzelne Annahmen**, die sich an Messdaten überprüfen lassen.

**Beweisstufen in dieser Zusammenstellung:**

| Stufe | Bedeutung |
|---|---|
| **A, belegt** | durch Messdaten oder Feldstudien an echten Gebäuden (Österreich oder vergleichbare Länder) |
| **B, nachgerechnet** | physikalisch nachgewiesen bzw. mit echten Messdaten (GeoSphere Austria) im eigenen Modell gerechnet, aber noch nicht an echten Abrechnungen geprüft |
| **C, plausibel** | gut begründet, Beleg fehlt noch |

> **Einschränkung:** Die Normtexte selbst (ÖNORM B 8110-5/-6, H 5056) sind kostenpflichtig, ich habe sie nicht im Wortlaut geprüft. Werte wie q_i = 3,75 W/m², n = 0,4 h⁻¹ oder die f-Faktoren für Pufferräume sind typische Werte aus der Praxis und **vor einer Veröffentlichung gegen die aktuelle Normfassung zu prüfen**.

---

## 1. Übersicht

| # | Annahme / Praxis | Befund | Stufe |
|---|---|---|---|
| 1 | Energieausweis bildet Unterschiede zwischen Gebäuden ab | Rechnerisch 1:10, gemessen nur 1:3,3 | **A** |
| 2 | Altbauten verbrauchen, was berechnet ist | Altbauten verbrauchen deutlich weniger (Prebound) | **A** |
| 3 | Neubauten / Niedrigenergiehäuser erreichen ihren HWB | 90 % verbrauchen mehr. Unter 30 kWh/m²a Mehrverbrauch +75 bis +120 % | **A** |
| 4 | Passivhaus spart gegenüber Niedrigenergiehaus 30 kWh/m²a | gemessen nur etwa die Hälfte (15 kWh/m²a) | **A** |
| 5 | Sanierungseinsparung laut Ausweis | real deutlich kleiner (Folge von Nr. 2) | **A** qualitativ, **B** quantitativ (+37 %) |
| 6 | Anlagen- und Leitungsverluste nach Norm | im Altbau zu hoch, im Neubau zu optimistisch | **A** qualitativ |
| 7 | Normklima / Referenzklima 3.400 Kd (20/12) | Linz gemessen: 2.973 Kd (1991–2020), 2.736 Kd (2016–2025) | **A** Messdaten |
| 8 | Ein Klimawert pro Standort | Stadt vs. Umland +8,7 %, Jahr zu Jahr ±7 % | **A** Messdaten |
| 9 | θi = 20 °C konstant, ganze Fläche beheizt | Hauptursache des Prebound-Effekts. ±1 K ≈ ±9 % | **A** Ursache, **B** Größe |
| 10 | Katalog-/Default-U-Werte im Bestand | konservativ, überhöhen den Bedarf | **C** (Hinweise), **B** Größe |
| 11 | Monatsbilanz quasistationär | Nachtabsenkung, Speichermasse, Sonnenspitzen fehlen (−7 %) | **B** |
| 12 | Pauschale Temperaturkorrektur für Pufferräume | Wintergarten real b ≈ 0,2 statt 0,7. Dachraum 0,85 statt 0,9. Keller passt. | **B** |
| 13 | Sonne auf opake Flächen, Himmelsabstrahlung vernachlässigt | Südwand −14 %, gedämmtes Norddach +8 % | **B** |
| 14 | Luftwechsel konstant, unabhängig von Lage und Wind | Kuppe vs. Siedlung ±700 kWh/a (Altbau) | **B** |
| 15 | Ein Einzelwert ohne Fehlerband | Eingangsdaten allein haben ±20–30 % Unsicherheit | **B** |
| 16 | Wärmepumpen-JAZ nach Datenblatt bzw. vereinfachtem Verfahren | Feldmessung: Luft/Wasser 3,4, Sole 4,3. Datenblatt A7/W35 typisch 4,5 und mehr | **A** |

---

## 2. Belegt durch echte Messungen (Stufe A)

### 2.1 Gemeinnütziger Wohnbau Österreich (GBV-Studie 2013)
Verglichen wurden Jahresabrechnungen zentral beheizter Häuser bzw. Fernwärmeabrechnungen mit dem Energieausweis. Wörtlich:

> „Während letztere [die kalkulierten Werte] eine Spanne von **1:10 (15 zu 150 kWh/m²BGFa)** aufweisen, zeigt der Verbrauch in Abhängigkeit vom energetischen Status eine Differenz von **1:3,3 (30 zu 100 kWh/m²BGFa)**. Dies liegt sowohl an der Überschreitung der ‚theoretischen‘ Werte in gut eingestuften, als auch an der Unterschreitung der errechneten Werte in schlechter eingestuften Gebäuden, wobei Letzterem das größere Gewicht zukommt.“

Weitere Befunde derselben Studie:
- Inklusive Warmwasser schrumpft der Abstand auf **50:120 kWh/m²a (1:2,4)**.
- **Passivhaus vs. Niedrigenergiehaus:** theoretisch rund 30 kWh/m²a Unterschied, gemessen **15 kWh/m²a, „gerade die Hälfte“**.
- **Haustechnik:** Die Ergebnisse „deuten darauf hin, dass Anlagen- und Leitungsverluste in schlechteren/älteren Gebäuden zu hoch eingestuft werden“. In hochwertigen Gebäuden verweist die Literatur dagegen auf zu optimistische Leitungsverluste.
- Genannte Ursachen: Prebound (Sparen in schlechten Gebäuden), Rebound (wirtschaftlich, psychologisch, **technisch durch zu groß dimensionierte Heizungsanlagen**) und Lüftungsverhalten in Niedrigstenergiegebäuden.

**Bewertung:** Das ist der klarste österreichische Beleg. Die **Rangfolge** der Gebäude stimmt, die **Größenordnung** nicht. Gute Gebäude verbrauchen mehr, schlechte deutlich weniger als berechnet.

### 2.2 TU Wien, Fleischhacker (2018): 15 Wohnanlagen, 1.348 Wohnungen
Energieabrechnungen 2011–2017 von 15 Objekten in und um Wien wurden mit 49 Energieausweisen verglichen, 40 Bauteile waren auswertbar:

- „**90 %** der Bauteile verbrauchten über den Zeitraum von den letzten sieben Jahren **mehr als der im Energieausweis angegebene Heizwärmebedarf**.“
- In den HWB-Klassen **unter 20 und 20–30 kWh/m²a** beträgt der Mehrverbrauch **„zwischen 75 und knapp 120 %“**, über 30 kWh/m²a „unter 50 %“.
- Der Verbrauch liegt damit „zwei bis drei Energieklassen“ über dem Ausweis.
- Schwankung der Jahreswerte zwischen den Jahren: 11,5 %.

**Bewertung:** Das bestätigt den Rebound bei modernen Gebäuden. **Achtung beim Vergleich:** Der HWB ist Nutzwärme ohne Verteilverluste, gemessen wurde an der Wohnungsabrechnung. Ein Teil der Abweichung ist daher methodisch (Verluste, Klimabasis, Abrechnungsabgrenzung) und nicht nur Nutzerverhalten. Die Größe von +75 bis +120 % lässt sich damit aber nicht wegerklären.

### 2.3 Prebound-Effekt international (Sunikka-Blank & Galvin 2012)
3.400 deutsche Wohnungen, berechneter Bedarf gegen gemessenen Verbrauch: im Mittel **30 % weniger Verbrauch** als berechnet, wachsend mit dem berechneten Bedarf. Als mögliche Ursachen nennen die Autoren Annahmen zu **Lüftungsverlusten** und zur **Norm-Innentemperatur**. Das deutsche Verfahren ist methodisch eng verwandt mit dem österreichischen (Monatsbilanz, Normnutzer).

### 2.4 Klima: GeoSphere-Messdaten Linz 1936–2025
| | HGT 20/12 |
|---|---|
| Referenzklima ÖNORM B 8110-5 (Ausgabe 2011, Basis 20/12, laut ArchiPHYSIK) | **3.400 Kd** |
| Linz Stadt, gemessen 1961–1990 | 3.374 Kd |
| Linz Stadt, gemessen 1991–2020 | 2.973 Kd (−12 %) |
| Linz Stadt, gemessen 2016–2025 | **2.736 Kd (−20 % gegenüber 3.400)** |
| Trend seit 1961 | −136 Kd pro Jahrzehnt |
| Linz Stadt vs. Flughafen Hörsching (Wärmeinsel) | +8,7 % am Land |

**Bewertung:**
- Das Referenzklima soll Gebäude österreichweit vergleichbar machen und nicht Linz abbilden. Den HWB_Ref selbst „widerlegt“ das also nicht.
- **Widerlegt ist aber jede Verwendung als Verbrauchsprognose:** Für einen Standort wie Linz entspricht das Referenzklima dem Klima von vor 40–50 Jahren.
- **Inzwischen geprüft:** Laut OIB-RL 6 (2019 und Sept. 2025) beruht das Standortklima auf den Jahren **1978–2007**. Die Auswertung mit 10 Stationen steht in [publikationen/P1](publikationen/P1_Klimadatenbasis.md): Standort-HWB 8–16 % zu hoch. Die Linz-Zahlen oben sind dort mit einheitlicher Lückenbehandlung neu gerechnet.
- Die Ausgaben 2019 und 2023 rechnen mit 22/14, davor und ab 2025 mit 20/12. Werte verschiedener Ausgaben sind daher nicht direkt vergleichbar, siehe [publikationen/P3](publikationen/P3_Rechenkonventionen.md).

### 2.5 Wärmepumpen in Bestandsgebäuden (Fraunhofer ISE, 77 Anlagen, Abschluss 2025)
Gemessen wurden im Mittel **JAZ 3,4 für Luft/Wasser** und **etwa 4,3 für Sole/Wasser**, bei einer Spanne von 2,6–5,4. Datenblattwerte und vereinfachte Ansätze liegen typisch deutlich darüber. In meinem Stundenmodell mit echtem Linzer Wetter liegt Luft/Wasser je nach Vorlauf bei 3,0–3,7 (Teil 3).

### 2.6 Land Oberösterreich, WAG-Studie (2019): nur indirekt geprüft
Die Studie vergleicht Verbrauch (Fernwärme, witterungsbereinigt über Heizgradtage) und Bedarf im mehrgeschossigen Wohnbau. Laut Suchzusammenfassung hält sie fest, dass **konservative Default-Annahmen in Bestandsausweisen den Bedarf überhöhen** und dass die **rechnerische Einsparung bei Sanierungen oft über der tatsächlichen liegt**. **Das Originaldokument ist derzeit nicht abrufbar (404), die Zahlen konnte ich nicht prüfen.**

---

## 3. Mit echten Messdaten nachgerechnet (Stufe B)

Testhaus: EFH 1975, 140 m², Gaskessel, Linz. Echtes Stundenwetter GeoSphere 1993–2025. Details in [README](README.md), [Teil 2](PUFFER_STANDORT.md), [Teil 3](VERBRAUCH_WAERMEPUMPE.md).

| Thema | Norm / übliche Annahme | Stundenmodell, echtes Wetter | Wirkung |
|---|---|---|---|
| Bedarf vs. Verbrauch (3 Haushalte) | 43.170 kWh/a | 30.100 / 34.500 / 46.000 | Ausweis **−6 % bis +44 %** daneben |
| Sanierungseinsparung (Fassade + Fenster) | 27.200 kWh/a | 19.900 kWh/a | **+37 % überschätzt** |
| Innentemperatur ±1 K | 20 °C fix | – | **±9 %** HWB |
| Nachtabsenkung 3 K | nicht abgebildet | – | **−7 %** |
| Klimabasis 1961–90 statt 2016–25 | – | HWB 245 statt 198 | **+22 %** |
| Wintergarten Süd, unbeheizt | f ≈ 0,7 (Annahme) | b = 0,19 | Verlust der Trennwand −70 % |
| Dachraum, 35° | f ≈ 0,9 | b = 0,85 (0,80–0,88) | −1 % HWB |
| Keller | f ≈ 0,5 | b = 0,49 | **passt** |
| Sonne auf Südwand (U 1,2) | vernachlässigt | −14 % Transmissionsverlust | −2,3 % HWB |
| Gedämmtes Norddach (U 0,15) | vernachlässigt | +8 % Verlust durch Himmelsabstrahlung | auch ein Tauwasserthema |
| Exposition Kuppe vs. Siedlung (n50 = 6) | n = 0,4 fix | n = 0,47 vs. 0,32 | +3,8 % HWB |
| Horizont 20° (Tal, Nachbarn) | pauschaler Verschattungsfaktor | −30 % Wintersonne am Südfenster | +1,6 % HWB |
| Witterung von Jahr zu Jahr | Normjahr | 29.300–41.400 kWh | **±7 %** |
| Wärmepumpe Luft/Wasser VL 55 | Datenblatt 4,5 | JAZ 3,04 (2,83–3,19 je nach Winter) | Strom +48 % gegenüber Datenblatt |

---

## 4. Wo die Normen halten (Fairness)

| Punkt | Befund |
|---|---|
| **Physikalischer Kern** der Monatsbilanz | Mit gleichen Eingaben liefern Monatsbilanz und Stundenmodell praktisch dasselbe (254 vs. 256 kWh/m²a). **Das Problem sind die Eingaben, nicht die Rechenmethode.** |
| **Rangfolge** der Gebäude | stimmt in der Richtung: Ein schlechtes Gebäude verbraucht mehr als ein gutes, nur weniger extrem (GBV). |
| **Unbeheizter Keller**, angebaute **Garage** | Pauschalfaktoren treffen gut (b 0,49 bzw. 0,83). |
| **Witterungsbereinigung über Heizgradtage** | funktioniert bei gleichen Bewohnern auf ±2 %. |
| **Vergleichbarkeit** | Für den Zweck „Gebäude A vs. Gebäude B“ ist der Normnutzer richtig. Mit echten Nutzern wäre der Ausweis bewohnerabhängig. |

---

## 5. Konsequenzen und Vorschläge

**Für die Praxis (sofort umsetzbar):**
1. **Sanierungsberatung und Wirtschaftlichkeit nie allein mit dem Ausweis-HWB rechnen.** Immer mit dem echten Verbrauch der letzten 3 Jahre kalibrieren. Sonst wird die Einsparung im Altbau um 30–40 % überschätzt.
2. **Bei Neubau und Niedrigenergiehaus den Bauherren ehrlich sagen**, dass der reale Verbrauch typisch 50–100 % über dem HWB liegt (Lüftung, Raumtemperatur, Verteilverluste).
3. **Wärmepumpe nach Vorlauftemperatur und Feldwerten planen**, nicht nach Datenblatt-COP. Kosten mit JAZ 3,0–3,4 (Luft) bzw. 4,0–4,3 (Sole) rechnen.
4. **Aktuelle Klimadaten** (z. B. letzte 15–20 Jahre GeoSphere) für jede Verbrauchsprognose verwenden.

**Für Norm und Gesetzgebung (Diskussionsvorschläge):**
1. **Klimadatenbasis regelmäßig aktualisieren**, etwa alle 10 Jahre auf die jeweils letzten 30 Jahre.
2. **Bandbreite statt Einzelwert** angeben (z. B. HWB 120 kWh/m²a, realistischer Verbrauch 80–140 je nach Nutzung).
3. **Verbrauchsabgleich als Beiblatt im Bestand** (wie der deutsche Verbrauchsausweis, aber zusätzlich zum Bedarf): macht Default-Fehler sichtbar.
4. **Realistische Nutzungsprofile für Förderungen und Sanierungskonzepte**, Normprofil nur für den Vergleich.
5. **Stündliches Verfahren** (ÖNORM EN ISO 52016-1) als Option für Gebäude mit Wintergarten, großer Speichermasse oder Wärmepumpe.

---

## 6. Was noch fehlt, um es „wasserdicht“ zu machen

1. **Normtexte im Wortlaut prüfen:** B 8110-5 (Klimamodell, Datenbasis, Nutzungsprofile), B 8110-6-1, H 5056-1. Vor allem die f-Faktoren für Pufferräume und die Klimaperiode des Standortklimas.
2. **WAG-Studie OÖ im Original lesen** (aktuell offline), dazu weitere Studien von Energieinstitut Vorarlberg und e7.
3. **Eigene Stichprobe:** 20–50 Gebäude aus eigenen Projekten mit Ausweis und 3 Jahresabrechnungen. Das wäre der stärkste Beleg, weil österreichisch, aktuell und mit derselben Methode ausgewertet.

---

## Quellen

**Österreich**
- GBV, Gemeinnützige Bauvereinigungen (2013): *Energieeffizienz und Wirtschaftlichkeit*, Kap. 3.2.4 und Zusammenfassung. [PDF](https://cms.gbv.at/DE/repos/files/GBV/Intranet_downloads/PDF/Verbandsstatistik/Studien_Publikationen_GBV/GBV_2013_Energieeffizienz_Wirtschaftlichkeit.pdf)
- Fleischhacker, M. (2018): *Vergleich der Heizenergiebedarfswerte mit den …* (Diplomarbeit TU Wien), Kap. Resultate. [PDF](https://repositum.tuwien.at/bitstream/20.500.12708/7924/2/Fleischhacker%20Martin%20-%202018%20-%20Vergleich%20der%20Heizenergiebedarfswerte%20mit%20den...pdf), [Eintrag](https://repositum.tuwien.at/handle/20.500.12708/7924)
- Land Oberösterreich (2019): *Energieverbrauch und Energiebedarf* (WAG-Studie), [Link](https://www.land-oberoesterreich.gv.at/files/publikationen/201905_wag_studie_energieverbrauch_und_energiebedarf.PDF) (derzeit 404)
- ArchiPHYSIK: *Heiztage (HT) und Heizgradtage (HGT)*, zu den Fassungen der ÖNORM B 8110-5. [Link](https://archiphysik.at/heiztage-ht-und-heizgradtage-hgt/)
- oesterreich.gv.at: *Inhalt eines Energieausweises*. [Link](https://www.oesterreich.gv.at/themen/bauen_und_wohnen/wohnen/1/Seite.210460.html)
- GeoSphere Austria Data Hub: Stationen Linz Stadt und Linz-Hörsching (CC BY 4.0). https://data.hub.geosphere.at
- Statistik Austria: *Energieeinsatz der Haushalte*. [Link](https://www.statistik.at/statistiken/energie-und-umwelt/energie/energieeinsatz-der-haushalte)

**International**
- Sunikka-Blank, M. & Galvin, R. (2012): *Introducing the prebound effect*, Building Research & Information 40(3). [PDF](https://www.arct.cam.ac.uk/system/files/documents/introducing-the-prebound-effect-the-gap-between-performance-and-actual-energy-consumption-minna-sunikka-blank-and-ray-galvin.pdf), [Zusammenfassung](https://www.cam.ac.uk/research/news/the-prebound-effect)
- Fraunhofer ISE (2025): *Wärmepumpen heizen auch im Altbau klimafreundlich*, Projekt WP-QS im Bestand. [Presseinformation](https://www.ise.fraunhofer.de/de/presse-und-medien/presseinformationen/2025/waermepumpen-heizen-auch-im-altbau-klimafreundlich-forschungsprojekt-des-fraunhofer-ise-abgeschlossen.html)
