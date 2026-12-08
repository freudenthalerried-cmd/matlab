# Pufferräume, Standort, Wind, Erdreich, Dach und echtes Klima

**Teil 2 zum Energiemodell. Gerechnet mit echten Messdaten von GeoSphere Austria (Linz, 1936–2025).**

> **Kurzfazit**
> 1. **Der größte vernachlässigte Faktor ist das Klima selbst.** Die Heizgradtage in Linz sind von 3.374 Kd (Mittel 1961–1990) auf 2.736 Kd (2016–2025) gefallen, also um −19 %. Eine Monatsbilanz mit alter Klimabasis überschätzt den Heizwärmebedarf des Testhauses um **22 %**.
> 2. **Der Standort im Kleinen** (Stadt oder freies Feld, Kuppe oder Mulde, Horizont) verschiebt den Bedarf um weitere ±5 bis 10 %.
> 3. **Pufferräume** rechnet der Ausweis bei Keller und Garage gut. Beim Dachraum ist er leicht zu pessimistisch, beim **Wintergarten deutlich zu pessimistisch**: real b ≈ 0,2 statt 0,7. Das gilt nur, wenn der Wintergarten nicht beheizt wird.
> 4. **Echte Wetterdaten über Jahrzehnte gehören zwingend ins Modell.** Allein die Schwankung von Jahr zu Jahr macht beim gleichen Haus ±7 % aus (29.300 bis 38.300 kWh Gas).

Daten: GeoSphere Austria Data Hub (CC BY 4.0). Linz Stadt: stündlich seit 1992 (Temperatur, Feuchte, Bodentemperatur 10/20/50 cm), Globalstrahlung seit 2007, Tagesmittel seit 1936. Linz-Hörsching: Wind (freies Flugfeld). Schneehöhe: Tageswerte Linz Stadt.

---

## 1. Was die bisherigen Methoden nicht oder nur pauschal berücksichtigen

Vollständige Liste, gruppiert. **Fett** markiert die Punkte, die hier mit echten Daten durchgerechnet sind. Bei den anderen steht eine Abschätzung oder eine Formel.

### Klima und Wetter
| Faktor | Ausweis | Wirkung | Größenordnung |
|---|---|---|---|
| **Klimaerwärmung / veraltete Klimabasis** | langjähriges Normklima | HGT sinken um etwa 136 Kd pro Jahrzehnt (Linz, Trend seit 1961) | **bis 22 %** |
| **Schwankung von Jahr zu Jahr** | Normjahr | kalte und milde Winter | **±7 % (1σ), Spanne −11/+16 %** |
| **Städtische Wärmeinsel** | Klimaregion | Stadt gegenüber Umland | **8,7 % HGT** (Linz Stadt vs. Hörsching) |
| Seehöhe | höhenkorrigiert | −0,6 K pro 100 m: ΔHGT ≈ 0,006·Δz·Heiztage (≈ 220 d) | etwa +4–5 % pro 100 m |
| Kaltluftsee / Mulde / Talboden | nicht berücksichtigt | nächtliche Inversion, Nebel (weniger Sonne) | lokal 3–8 % (Erfahrungswert, nicht berechnet) |
| **Bewölkung, Nebel, Strahlung des echten Jahres** | Monatsmittel | Sonnengewinne schwanken pro Jahr ±10 % | in den Jahreswerten enthalten |

### Strahlung
| Faktor | Ausweis | Wirkung | Größenordnung |
|---|---|---|---|
| **Sonne auf opake Flächen** (Sol-Air) | vernachlässigt (Monatsbilanz: nur Fenster) | Südwand und Süddach werden „mitgeheizt“ | **Südwand −14 %, Süddach −11 %** Transmissionsverlust |
| **Abstrahlung an den kalten Himmel** | pauschal oder vernachlässigt | Nordflächen und Dächer verlieren Wärme an den Himmel (T_Himmel bei klarem Himmel ≈ θe − 20 K) | **gedämmtes Norddach +8 %**, Nordwand +4 % |
| **Dachneigung und Ausrichtung** | nur über U·A | Neigung bestimmt Himmelssicht (1+cosβ)/2 und Einstrahlung | siehe Abschnitt 4 |
| **Horizont / Nachbarn / Berge** | Verschattungsfaktor pauschal | Wintersonne steht tief: 20° Horizont nimmt 30 % der Südstrahlung | **+1,6 % HWB** am Testhaus |
| **Schnee** | nein | Albedo 0,2 → 0,6 (mehr reflektiertes Licht ins Fenster), Schnee auf dem Dach dämmt | klein (Linz schneearm) |
| Laubbäume | nein | im Winter durchlässig, im Sommer Schatten | für den Heizbedarf meist positiv |

### Wind, Exposition, Luft
| Faktor | Ausweis | Wirkung | Größenordnung |
|---|---|---|---|
| **Exposition / Abschirmung** | n = 0,4 fix | Infiltration ∝ √(C_s·ΔT + C_w·v²) | **Kuppe vs. Siedlung +3,8 % HWB** (undichtes Haus) |
| **Geländerauigkeit / Höhe** | nein | Windprofil v(z) = k_r·ln(z/z0)·v_b | im Expositionswert enthalten |
| **Wind auf den äußeren Wärmeübergang** | R_se = 0,04 fix | h_e = 4 + 4v + h_r | ±1–3 % beim Fenster, vernachlässigbar bei gedämmten Wänden |
| Schlagregen / Mauerfeuchte | nein | nasses Mauerwerk: λ steigt um 20–50 %, dazu Verdunstungskühlung | Wetterseite (W) im Bestand bis +10 % am Bauteil |
| Fensterlüftung nach Wetter | fix | bei Wind und Kälte wird weniger gelüftet | im Nutzermodell |

### Erdreich und Pufferräume
| Faktor | Ausweis | Wirkung | Größenordnung |
|---|---|---|---|
| **Erdreich dynamisch** (Dämpfung, Phasenverschiebung) | f-Faktor fix | Boden im Februar am wärmsten relativ zur Luft | in der Pufferrechnung enthalten |
| **Unbeheizter Keller** | f = 0,5 | Ausweis gut getroffen (b = 0,49) | ±0,3 % |
| **Kessel/Leitungen im Keller** | nein | Abwärme heizt den Puffer | **−2,7 % HWB** (Abwärme ist aber Systemverlust) |
| **Dachraum** | f = 0,9 | Dichtheit und Neigung entscheiden | **b 0,80–0,89** |
| **Wintergarten** | f = 0,7 (Annahme) | solar stark positiv | **b −0,1 bis 0,44** |
| Angebaute Garage, Stiegenhaus | f pauschal | gut getroffen | ±0,2 % |
| Nachbarhaus (Reihen-/Doppelhaus) | Trennwand adiabat | stimmt nur, wenn der Nachbar heizt (Leerstand!) | Abschätzung: bis +10 % bei Leerstand nebenan |

### Gebäude und Technik (Teil 1, siehe README)
Raumtemperatur und Teilbeheizung (±9 % pro K), Katalog-U-Werte (−16 %), Wärmebrücken (±5 %), Speichermasse und Nachtabsenkung (−7 %), Kesselnutzungsgrad, Wärmepumpen-JAZ über Vorlauftemperatur, Warmwasser, Nutzerverhalten.

---

## 2. Echte Wetterdaten über Jahrzehnte

### 2.1 Heizgradtage Linz 1936–2025

$$HGT_{20/12} = \sum_{d:\ \bar\theta_{e,d} < 12\,^\circ C} (20 - \bar\theta_{e,d})$$

![Klima](ergebnisse/klima.png)

| Periode | HGT 20/12 Linz Stadt | gegenüber 1961–1990 |
|---|---|---|
| 1961–1990 | 3.374 Kd | – |
| 1991–2020 (aktuelle WMO-Normalperiode) | 2.973 Kd | −11,9 % |
| 2016–2025 | 2.736 Kd | −18,9 % |
| Trend seit 1961 | **−136 Kd pro Jahrzehnt** | |
| kältestes Jahr | 1944: 3.935 Kd | |
| mildestes Jahr | 2014: 2.397 Kd | |

**Monatsbilanz des Testhauses mit unterschiedlicher Klimabasis** (Strahlung jeweils Mittel 2007–2025):

| Klimabasis | HWB [kWh/m²a] |
|---|---|
| 1961–1990 | 244,9 |
| 1991–2020 | 215,6 |
| 2016–2025 | 197,8 |

> **Ehrlich:** Auf welchem Zeitraum das Klimamodell der ÖNORM B 8110-5 genau beruht, habe ich nicht nachgeprüft. Die 22 % zeigen, **wie groß der Effekt sein kann**, wenn die Klimabasis 30 bis 50 Jahre alt ist. Die Richtung ist sicher: Jede feste Klimabasis veraltet um etwa 4 % HWB pro Jahrzehnt.

### 2.2 Wärmeinsel Stadt vs. Umland

Linz Stadt hat im Mittel 2.948 Kd, Linz-Hörsching (Flughafen, 12 km westlich) 3.203 Kd: **+8,7 %**. Ein Haus am Stadtrand oder am Land braucht also spürbar mehr als eines im dicht verbauten Stadtgebiet, obwohl beide derselben Klimaregion zugeordnet sind.

### 2.3 Gleiches Haus, echte Jahre

Stundenmodell des Testhauses (wahre Parameter aus Teil 1), echtes Stundenwetter 2007–2025: **29.300 bis 38.300 kWh Gas, Mittel 33.100, ±6,8 %**. Wer eine einzelne Jahresabrechnung mit dem Ausweis vergleicht, hat also schon wegen des Wetters ±7 % Unschärfe.

**Empfehlung für das Modell:**
- **Kalibrieren** mit dem echten Wetter des Abrechnungszeitraums, nie mit einem Normjahr.
- **Prognostizieren** mit einem Ensemble der letzten 15–20 echten Jahre. Das ergibt Median und Band.
- Für Investitionen über 20–30 Jahre den Trend fortschreiben: etwa −4 % Heizbedarf pro Jahrzehnt, zusätzlich mehr Kühlbedarf im Sommer.

### 2.4 Strahlung aus Messdaten

GeoSphere misst nur die Globalstrahlung auf die Horizontale (GHI). Für Fassaden und Dächer wird sie zerlegt:

**Erbs-Modell:** $k_t = \dfrac{GHI}{G_0\sin\alpha}$,

$$k_d = \begin{cases} 1 - 0{,}09k_t & k_t \le 0{,}22 \\ 0{,}9511 - 0{,}1604k_t + 4{,}388k_t^2 - 16{,}638k_t^3 + 12{,}336k_t^4 & 0{,}22 < k_t \le 0{,}80 \\ 0{,}165 & k_t > 0{,}80 \end{cases}$$

$DHI = k_d\cdot GHI$, $DNI = (GHI - DHI)/\sin\alpha$.

**Geneigte Fläche** (Neigung β, Azimut γ), isotroper Himmel:

$$I_\beta = DNI\cdot\max(0,\cos\theta)\cdot\mathbb 1[\alpha > \alpha_{Hor}] + DHI\cdot\frac{1+\cos\beta}{2}\cos^2\alpha_{Hor} + \rho\cdot GHI\cdot\frac{1-\cos\beta}{2}$$

$\cos\theta = \sin\alpha\cos\beta + \cos\alpha\sin\beta\cos(\psi-\gamma)$, Albedo ρ = 0,2 bzw. 0,6 bei Schnee.

---

## 3. Pufferräume genau gerechnet

### 3.1 Wie der Ausweis rechnet

Ein unbeheizter Raum u zwischen beheiztem Bereich i und außen e. Stationär nach EN ISO 13789:

$$\theta_u = \frac{H_{iu}\theta_i + H_{ue}\theta_e}{H_{iu} + H_{ue}}\quad\Rightarrow\quad Q = H_{iu}(\theta_i - \theta_u) = b\cdot H_{iu}(\theta_i-\theta_e),\qquad b = \frac{H_{ue}}{H_{iu}+H_{ue}}$$

$H_{ue} = \sum A_k U_k + 0{,}34\,n_{ue}V_u$. Der Ausweis verwendet oft einen **pauschalen Temperaturkorrekturfaktor f** (hier angenommen: Dachraum 0,9, Keller 0,5, Wintergarten 0,7, Garage 0,8).

**Was dabei fehlt:** Sonne auf die Pufferhülle und durch Verglasungen, Himmelsabstrahlung des Daches, Speichermasse, Erdreich mit Phasenverschiebung, windabhängige Undichtheit, Abwärme (Kessel, Leitungen) und Nutzerverhalten (Wintergarten lüften, Warmluft hereinholen).

### 3.2 Das dynamische Puffermodell

Eigener thermischer Knoten, stündlich, implizit, θi = 20 °C fest. So bleibt der Puffereffekt isoliert:

$$C_u\frac{\theta_u^{+}-\theta_u}{\Delta t} = \sum_k H_k(t)\,(\theta_{sa,k}-\theta_u^{+}) + H_v(t)(\theta_e-\theta_u^{+}) + H_{ug}(\theta_g(t)-\theta_u^{+}) + H_{iu}(\theta_i-\theta_u^{+}) + \Phi_{sol} + \Phi_{int}$$

**Sol-Air-Temperatur** jeder Außenfläche (Sonne und Himmelsabstrahlung):

$$\theta_{sa} = \theta_e + \frac{\alpha_s I_\beta - \varepsilon F_{Hi}\,h_r(\theta_e - \theta_{Himmel})}{h_e},\qquad F_{Hi} = \frac{1+\cos\beta}{2},\quad h_r = 4\varepsilon\sigma T_m^3,\quad h_e = 4 + 4v + h_r$$

**Wind- und schneeabhängiger U-Wert:** $\dfrac{1}{U'(t)} = \dfrac1U - 0{,}04 + \dfrac{1}{h_e(t)} + \dfrac{d_{Schnee}}{0{,}15}$. Liegt Schnee, gilt außerdem $\theta_{sa} = \min(\theta_e, 0)$.

**Himmelstemperatur:**

$$\varepsilon_{klar} = 0{,}711 + 0{,}56\frac{\theta_d}{100} + 0{,}73\Big(\frac{\theta_d}{100}\Big)^2,\quad \varepsilon = \varepsilon_{klar}(1 + 0{,}0224N - 0{,}0035N^2 + 0{,}00028N^3),\quad T_{Himmel} = \varepsilon^{1/4}T_e$$

Taupunkt θd nach Magnus aus der gemessenen Feuchte. Die Bedeckung N kommt aus dem Klarheitsverhältnis des Tages (Kasten-Czeplak invertiert): $G/G_{cs} = 1 - 0{,}75(N/8)^{3{,}4}$.

**Lüftung des Puffers windabhängig:** $n(t) = n_{ue}(0{,}6 + 0{,}4\,v/3)$. Überhitzt der Puffer (θu > 26 °C), lüften die Bewohner mit n = 8 h⁻¹.

**Gewinne zählen nur, wenn das Haus Wärme braucht:**

$$Q_{iu} = \sum_{Heizzeit}\Big[\max(0,q) - \min\big(\max(0,-q) + \Phi_{K},\ \Phi_{Bedarf}(t)\big)\Big],\qquad q = H_{iu}(\theta_i-\theta_u)$$

$\Phi_{Bedarf}$ ist die stündliche Heizlast des Hauses aus dem Stundenmodell. Ohne diese Begrenzung kam beim Wintergarten unrealistisch b = −0,5 heraus: Sonnenwärme an milden Tagen, die das Haus gar nicht braucht.

**Wirksamer Faktor:** $b_{eff} = Q_{iu} / \sum_{Heizzeit} H_{iu}(\theta_i - \theta_e)$

### 3.3 Erdreich (Keller)

**Kusuda-Achenbach**, angepasst an die Lufttemperatur des jeweiligen Jahres:

$$\theta_g(z,t) = \bar\theta + \Delta\theta_O - A_O\,e^{-z/d}\cos\!\Big(\omega(t-t_0) - \frac{z}{d}\Big),\qquad d = \sqrt{2a/\omega} = 2{,}65\ \mathrm m\ (a = 0{,}7\cdot 10^{-6}\ \mathrm{m^2/s})$$

**Prüfung an gemessener Bodentemperatur** (Linz Stadt, Tagesmittel, 16–19 Jahre):

| Tiefe | RMSE | Bias |
|---|---|---|
| 10 cm | 2,0 K | +0,6 K |
| 20 cm | 2,0 K | +0,5 K |
| 50 cm | **1,7 K** | +0,3 K |

Das ist gut genug für den Keller. Je tiefer, desto genauer, weil das Tageswetter gedämpft wird.

**Leitwert zum Erdreich** nach EN ISO 13370 (Keller 2 m tief, Umfang 37,6 m, 88 m², λ = 2,0):

$$U_{bf} = \frac{2\lambda}{\pi B' + d_t + z/2}\ln\Big(\frac{\pi B'}{d_t + z/2}+1\Big) = 0{,}51,\qquad U_{bw} = \frac{2\lambda}{\pi z}\Big(1 + \frac{0{,}5\,d_t}{d_t+z}\Big)\ln\Big(\frac{z}{d_w}+1\Big) = 1{,}05$$

mit $B' = A/(0{,}5P)$, $d_t = w + \lambda(R_{si}+R_f+R_{se})$. Daraus folgt $H_{ug} = 124\ \mathrm{W/K}$.

### 3.4 Ergebnisse (echtes Wetter 2007–2025)

![Pufferräume](ergebnisse/puffer.png)

| Pufferraum | Ausweis f | EN 13789 b | **dynamisch b_eff** (Spanne) | θu Heizzeit | Δ zum Ausweis |
|---|---|---|---|---|---|
| Dachraum 35°, Dachflächen S/N | 0,90 | 0,88 | **0,85** (0,80–0,88) | 8,1 °C | −308 kWh/a |
| Dachraum 35°, Dachflächen O/W | 0,90 | 0,88 | 0,84 (0,80–0,88) | 8,2 °C | −335 kWh/a |
| Dachraum 15° (flach) | 0,90 | 0,83 | 0,80 (0,73–0,84) | 8,8 °C | −587 kWh/a |
| Dachraum 45° (steil) | 0,90 | 0,90 | 0,87 (0,84–0,90) | 7,8 °C | −184 kWh/a |
| Dachraum winddicht (n 0,5) | 0,90 | 0,85 | 0,81 | 8,6 °C | −515 kWh/a |
| Dachraum sehr undicht (n 8) | 0,90 | 0,91 | 0,89 | 7,5 °C | −66 kWh/a |
| Dachraum, Dachhaut gedämmt U 0,25 | 0,90 | 0,53 | **0,50** | 13,0 °C | −2.389 kWh/a |
| Keller unbeheizt | 0,50 | – | **0,49** (0,45–0,51) | 13,1 °C | −82 kWh/a |
| Keller + Kessel/Leitungen 400 W | 0,50 | – | 0,38 | 14,7 °C | −801 kWh/a |
| **Wintergarten Süd, 2-fach-Glas** | 0,70 | 0,68 | **0,19** (0,13–0,25) | 19,8 °C | **−983 kWh/a** |
| Wintergarten Süd, Altglas U 2,8 | 0,70 | 0,82 | 0,44 | 16,0 °C | −503 kWh/a |
| Wintergarten Süd + Warmluftnutzung | 0,70 | 0,68 | **−0,09** (netto Gewinn) | 21,2 °C | −1.514 kWh/a |
| Wintergarten Nord | 0,70 | 0,68 | 0,29 | 17,5 °C | −796 kWh/a |
| Garage angebaut | 0,80 | 0,87 | 0,83 | 8,4 °C | +44 kWh/a |

**Was man daraus lernt:**
1. **Dachraum:** Die Differenz zwischen stationär (0,88) und dynamisch (0,85) kommt aus der Strahlung. Ohne Strahlung und Wind rechnet das Modell exakt 0,88 und bestätigt sich damit selbst. Sonne auf die Ziegel wiegt mehr als die Abstrahlung in klaren Nächten. **Ein flaches Dach** hat weniger Volumen und Oberfläche, der Dachraum ist wärmer und b = 0,80. **Ein steiles Dach** hat mehr Fläche und Volumen bei mehr Luftwechsel, b = 0,87. Die **Dichtheit der Dachhaut** wirkt stärker als die Neigung. Am stärksten wirkt **die gedämmte Dachhaut**: Aus dem Dachraum wird ein echter Puffer (b 0,5), und das spart 2.400 kWh/a.
2. **Keller:** f = 0,5 passt sehr gut. Die Abwärme von Kessel und Leitungen drückt b auf 0,38. **Achtung:** Das ist kein Gratis-Gewinn, sondern ein Verlust der Haustechnik, der nur zum Teil zurückkommt. Nach Dämmung der Leitungen oder einem Kesseltausch steigt b wieder.
3. **Wintergarten:** Hier liegt der Ausweis am weitesten daneben. Ein **unbeheizter** Süd-Wintergarten mit gutem Glas halbiert bis drittelt die Verluste der Wand dahinter. Mit Warmluftnutzung (Tür auf, wenn es drinnen wärmer ist) wird er netto zur Heizung. Von 1.873 kWh Gewinn sind aber **nur 786 kWh nutzbar**, der Rest fällt an, wenn das Haus keine Wärme braucht. **Die große Falle: ein beheizter Wintergarten** (Frostschutz für Pflanzen oder als Wohnraum genutzt). Dann wird er zur größten Verlustfläche des Hauses: Glas U 1,1 gegenüber gedämmter Wand U 0,2.
4. **Jahresspanne:** b_eff schwankt von Jahr zu Jahr um ±0,03 bis 0,06. Beim Wintergarten ist das Sonnenjahr entscheidend.

---

## 4. Dach, Dachneigung und Ausrichtung: Strahlungsbilanz beheizter Flächen

Änderung des Transmissionsverlusts in der Heizzeit durch Sonne, Himmelsabstrahlung, Wind und Schnee, gegenüber der Rechnung U·A·(θi − θe):

| Bauteil | Süd | Nord | Ost | Horizontal (3°) |
|---|---|---|---|---|
| Wand ungedämmt U 1,2 | **−13,8 %** | +0,5 % | −0,4 % | |
| Wand gedämmt U 0,2 | −10,9 % | +3,9 % | +2,9 % | |
| Dach 35° ungedämmt U 0,9 | −10,9 % | +2,7 % | +0,6 % | |
| Dach 35° gedämmt U 0,15 | −6,0 % | **+7,9 %** | +5,7 % | |
| Flachdach gedämmt U 0,15 | | | | +1,0 % |

**Erklärung:** Ein Süddach bekommt Sonne, ein Norddach fast keine. Beide „sehen“ aber zum kalten Himmel, das Dach mit $F_{Hi} = (1+\cos 35°)/2 = 0{,}91$, eine Wand nur mit 0,5. Bei **gut gedämmten** Bauteilen ist der Wärmestrom klein, deshalb wiegt die Himmelsabstrahlung relativ schwer. Nordseitige gedämmte Dächer verlieren real etwa 8 % mehr, als der U-Wert sagt. Bei Holzkonstruktionen ist das auch ein **Feuchte- und Schimmelthema**: Die Oberfläche kühlt nachts unter die Lufttemperatur, es bildet sich Tau und Reif.

**Horizont (Tal, Berge, Nachbarhäuser):** Strahlung auf ein Südfenster in der Heizzeit:

| Horizont | kWh/m² | Verlust |
|---|---|---|
| 0° (freie Lage) | 444 | – |
| 10° | 399 | −10 % |
| 20° (enges Tal, Nachbarhaus) | 312 | −30 % |
| 30° | 228 | −49 % |

In alpinen Tallagen (Ennstal, Salzkammergut) ist das ein wesentlicher Faktor, der in pauschalen Verschattungsfaktoren kaum steckt.

---

## 5. Exposition und Wind: Infiltration

**Sherman-Grimsrud-Modell (LBL)**, Koeffizienten nach ASHRAE Fundamentals:

$$\dot V = A_L\sqrt{C_s\,|\theta_i-\theta_e| + C_w\,v^2}\quad[\mathrm{L/s}],\qquad A_L = \frac{\dot V_{50}\,(4/50)^{0{,}65}}{\sqrt{2\cdot 4/\rho}}\quad(\text{Leckfläche bei 4 Pa aus Blower-Door } n_{50})$$

**Wind am Gebäude** aus der Messung (Hörsching, 10 m, freies Gelände z0 = 0,03 m) nach EN 1991-1-4:

$$v_{Geb} = v_{Mess}\cdot\frac{k_r(z_{0,G})\ln(z_G/z_{0,G})}{k_r(z_{0,M})\ln(10/z_{0,M})}\cdot c_o,\qquad k_r = 0{,}19\Big(\frac{z_0}{0{,}05}\Big)^{0{,}07}$$

$c_o$ ist der Topografiefaktor, für eine Kuppe ≈ 1,3.

| Lage | n50 = 6 (Altbau) | | n50 = 1,5 (saniert) | |
|---|---|---|---|---|
| | n Heizzeit | Q_inf kWh/a | n | Q_inf |
| Kuppe / freies Feld (Klasse 1) | 0,47 | 4.002 | 0,12 | 1.000 |
| Siedlungsrand (Klasse 2) | 0,36 | 3.165 | 0,09 | 791 |
| Siedlung (Klasse 3) | 0,32 | 2.869 | 0,08 | 717 |
| dicht bebaut (Klasse 5) | 0,28 | 2.598 | 0,07 | 649 |
| *Ausweis: n = 0,4 fix* | 0,40 | 3.365 | | |

**Erkenntnis:** Beim undichten Altbau macht die Lage **±700 kWh/a** aus, also etwa ±4 % HWB. Nach einer Sanierung mit dichter Hülle schrumpft das auf ±200 kWh. **Je dichter das Haus, desto unwichtiger der Standortwind.** Dazu kommt Fensterlüftung durch die Nutzer, die unabhängig vom Wind ist. Für Hygiene sind etwa 0,3–0,4 h⁻¹ nötig, das gilt auch für dichte Häuser.

---

## 6. Gesamtbild: Was die Pauschalannahmen verschieben

![Einflüsse](ergebnisse/einfluesse.png)

Bezug: Heizwärmebedarf des Testhauses (Monatsbilanz, echtes Wetter 2007–2025) = 29.900 kWh/a. Die Effekte sind einzeln gerechnet und nur näherungsweise addierbar.

| Effekt | kWh/a | % |
|---|---|---|
| Klimabasis 1961–90 statt 2016–25 | +6.604 | +22,1 |
| Standort Flughafen/Umland statt Stadt | +2.605 | +8,7 |
| Exposition Kuppe statt Siedlung (Altbau) | +1.132 | +3,8 |
| Kessel und Leitungen im Keller | −801 | −2,7 |
| Sonne und Himmelsabstrahlung auf Außenwände | −684 | −2,3 |
| Horizont 20° | +485 | +1,6 |
| Dachraum echt statt f = 0,9 | −308 | −1,0 |
| Exposition dicht bebaut statt Siedlung | −272 | −0,9 |
| Keller echt statt f = 0,5 | −82 | −0,3 |

**Rangfolge der Hebel für ein genaueres Modell:**
1. **Echtes Wetter / aktuelle Klimabasis** (größter Hebel, kostet nichts, Daten sind frei)
2. Nutzer und Raumtemperatur (Teil 1)
3. Mikrostandort: Stadt oder Land, Höhe, Mulde, Horizont
4. Hülle: U-Werte, Wärmebrücken, Dichtheit (Teil 1)
5. Pufferräume und Strahlung opaker Flächen (je 1–3 %, beim Wintergarten mehr)

---

## 7. Grenzen (ehrlich)

- **Pauschalwerte des Ausweises:** Die f-Faktoren (0,9 / 0,5 / 0,7 / 0,8) sind typische Annahmen und nicht aus der aktuellen ÖNORM B 8110-6 abgeschrieben. Den Vergleich bitte mit den Faktoren der eigenen Ausweis-Software nachrechnen.
- **Strahlung erst ab 2007** an der Station verfügbar. Ältere Jahre gingen nur mit Sonnenscheindauer (Ångström-Formel), das ist nicht umgesetzt.
- Bewölkung nachts = Tageswert. Das ist eine Näherung, die Himmelstemperatur ist dadurch nachts unsicherer (±3–5 K).
- Ein Pufferknoten mit ideal durchmischter Luft. Ein Dachraum mit Schichtung (warm oben, kalt unten) und ein Wintergarten mit Strahlungsasymmetrie sind vereinfacht.
- Erdreich: homogener Boden, keine Grundwasserströmung, keine Gebäudewärme im Boden unter dem Haus (EN ISO 13370 hat dafür einen eigenen Ansatz).
- Mauerfeuchte und Schlagregen sind nur abgeschätzt, nicht berechnet. Dafür gibt es hygrothermische Simulation (WUFI, EN 15026).
- Exposition: Die LBL-Koeffizienten stammen aus US-Feldmessungen an Holzhäusern. Für Massivbau in Österreich müssten sie an Blower-Door-Messungen nachkalibriert werden.

---

## 8. Bedienung

```bash
python3 wetter_geosphere.py     # Messdaten laden (ca. 30 MB, einmalig, Cache in daten/raw/)
python3 analyse_standort.py     # ca. 10 s: ergebnisse/klima.png, puffer.png, einfluesse.png, standort_puffer.json
```

| Datei | Inhalt |
|---|---|
| `wetter_geosphere.py` | Download und Aufbereitung GeoSphere Austria (Stunden- und Tageswerte) |
| `standort_puffer.py` | Sonne (Erbs, geneigte Flächen, Horizont), Himmelstemperatur, Sol-Air, Wind (EN 1991-1-4), Infiltration (LBL), Erdreich (Kusuda, EN ISO 13370), Pufferraum-Modell |
| `analyse_standort.py` | alle Auswertungen dieses Dokuments |
