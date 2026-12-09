# Verbrauchsnahes Energiemodell: Warum der Energieausweis danebenliegt und wie es genauer geht

**Prototyp, Methodik und Umsetzungsplan.** Ing. Stefan Freudenthaler, Dezember 2026

> **Kurzfazit**
> Der Energieausweis ist ein **Vergleichsmaßstab, keine Verbrauchsprognose**. Er rechnet mit einem Normnutzer, einem Normklima, Katalog-U-Werten und einer quasistationären Monatsbilanz. Deshalb weicht er bei Altbauten typischerweise um 20 bis 40 % nach oben ab (Prebound-Effekt). Bei Neubauten liegt er eher zu niedrig (Rebound).
> Ein **stündliches Gebäudemodell, das per Bayes-Kalibrierung an echte Abrechnungen angepasst wird**, trifft im Prototyp den Verbrauch des Folgejahres auf etwa 1 % genau. Die Sanierungsersparnis trifft es auf etwa 3,5 %. Der Ausweis liegt bei beidem rund 36 % zu hoch.
> Ehrlich dazu: Die „Wahrheit“ im Prototyp ist synthetisch. Ob das Verfahren in der Praxis hält, zeigt erst Phase 3 des Plans: die Prüfung an realen Gebäuden.

> **Teil 2:** [Pufferräume, Standort, Wind, Erdreich, Dach und echtes Klima (GeoSphere-Messdaten 1936–2025)](PUFFER_STANDORT.md)
>
> **Teil 3:** [Verbrauchsausweis vs. echter Verbrauch, Wärmepumpe in 33 echten Wintern](VERBRAUCH_WAERMEPUMPE.md)
>
> **Zusammenstellung:** [Was gegen die gängigen Normen und Berechnungen in Österreich spricht](NORMKRITIK_OESTERREICH.md)

---

## 1. Was der Energieausweis rechnet

Grundlage in Österreich: OIB-Richtlinie 6, ÖNORM B 8110-6-1 (Heizwärmebedarf), ÖNORM H 5056-1 (Heiztechnik), H 5057/5058/5059, B 8110-5 (Klima- und Nutzungsprofile). Der Kern ist ein **Monatsbilanzverfahren** (Prinzip EN ISO 13790).

**Transmissionsleitwert**

$$H_T = \sum_i A_i\,U_i\,f_{T,i} \;+\; \Delta U_{WB}\cdot A_{Hülle} \;+\; \sum_w A_w U_w \qquad [\mathrm{W/K}]$$

**Lüftungsleitwert** (Fensterlüftung, Normwert $n_L = 0{,}4\ \mathrm{h^{-1}}$)

$$H_V = \rho c_p \cdot n_L \cdot V = 0{,}34\cdot n_L\cdot V$$

**Verluste und Gewinne je Monat $m$**

$$Q_{L,m} = (H_T + H_V)(\theta_i - \theta_{e,m})\,t_m, \qquad \theta_i = 20\ ^\circ\mathrm{C}\ \text{konstant}$$

$$Q_{i,m} = q_i\cdot BGF\cdot t_m,\quad q_i = 3{,}75\ \mathrm{W/m^2}, \qquad Q_{s,m} = \sum_o A_{w,o}\, g\, F_F F_S\, 0{,}9\cdot \bar I_{o,m}\, t_m$$

**Ausnutzungsgrad der Gewinne**

$$\tau = \frac{C}{H_T + H_V},\qquad a = 1 + \frac{\tau}{15\,\mathrm h},\qquad \gamma = \frac{Q_i + Q_s}{Q_L},\qquad \eta = \frac{1-\gamma^{a}}{1-\gamma^{a+1}}$$

**Heizwärmebedarf und Endenergie**

$$Q_{h,m} = \max(0,\;Q_{L,m} - \eta_m (Q_{i,m}+Q_{s,m})),\qquad HWB = \frac{\sum_m Q_{h,m}}{BGF}$$

$$HEB \approx (HWB + WWWB)\cdot e_{sys},\qquad WWWB = 12{,}78\ \mathrm{kWh/m^2a}$$

Im Prototyp ergibt das für das Testhaus (EFH 1975, 140 m² BGF):
$H_T = 424\ \mathrm{W/K}$ (Wand 198, Fenster 74, Dach 71, Keller 44, Wärmebrücken 37), $H_V = 45\ \mathrm{W/K}$, $\tau = 9\ \mathrm h$, **HWB 254, HEB 360 kWh/m²a, 50.400 kWh/a**.

Gegenprobe: Das Stundenmodell liefert mit genau denselben Normannahmen HWB 256 kWh/m²a. **Beide Physik-Kerne sind also konsistent.** Der Unterschied zur Wirklichkeit kommt fast nur aus den **Eingangsannahmen**, nicht aus der Rechenmethode.

---

## 2. Was daran ungenau oder falsch ist

Die Prozentwerte unten sind Sensitivitäten am Testhaus, gerechnet mit `energiemodell.py`.

| # | Annahme im Ausweis | Wirklichkeit | Effekt am Testhaus |
|---|---|---|---|
| 1 | **θi = 20 °C konstant, ganze BGF beheizt** | Schlafzimmer, Gang, Keller kühler, Nachtabsenkung, Teilbeheizung. Im Altbau wird gespart, weil Heizen teuer ist. | **±1 K → ±9 %** HWB. Größter Einzelhebel. |
| 2 | **Katalog-U-Werte nach Baujahr** | Echter Wandaufbau, Feuchte, Putz, frühere Teilsanierung. Kataloge sind bewusst „auf der sicheren Seite“. | U × 0,8 → **−16 %** |
| 3 | **Pauschale Wärmebrücken** (ΔU 0,10) | Real 0,03 bis 0,15, je nach Detail | 0,10 → 0,05: **−5 %** |
| 4 | **n = 0,4 h⁻¹** Fensterlüftung | Gemessen (Blower-Door n₅₀/20…30) 0,1 bis 0,8. Abhängig von Wind und ΔT. | 0,4 → 0,6: **+6 %** |
| 5 | **q_i = 3,75 W/m²** | Hängt von Personen und Geräten ab, 2 bis 5 W/m² | 3,75 → 2,5: **+3 %** |
| 6 | **Normklima / Referenzklima** (langjährige Mittel) | Jedes Jahr anders: Heizgradtage schwanken um ±10 bis 15 % | Abrechnung und Ausweis sind nie direkt vergleichbar |
| 7 | **Monatsbilanz, quasistationär** | Speichermasse, Sonnenspitzen, Regelung, Absenkung wirken stündlich. η ist nur eine Näherung. | 3 K Nachtabsenkung: **−7 %** (die Monatsbilanz sieht das nicht) |
| 8 | **Haustechnik über Tabellen-Aufwandszahlen** | Kesselnutzungsgrad hängt von Taktung, Überdimensionierung und Rücklauftemperatur ab. WP-JAZ hängt stark von der Vorlauftemperatur ab. | JAZ 2,4 bis 3,1 im selben Haus (siehe Abschnitt 5) |
| 9 | **Ein Wert ohne Fehlerband** | Schon die Eingaben haben ±20 bis 30 % Unsicherheit | Scheingenauigkeit, die der Leser nicht erkennt |
| 10 | **Keine Rückkopplung mit Messdaten** | Abrechnungen liegen fast immer vor | Fehler bleiben unentdeckt |

**Prebound und Rebound.** Feldvergleiche zeigen: Altbauten verbrauchen im Mittel deutlich weniger als berechnet. In Deutschland waren es etwa 30 % (Sunikka-Blank & Galvin, *Building Research & Information* 2012). Neubauten verbrauchen eher mehr als berechnet. **Folge:** Sanierungen im Altbau werden mit dem Ausweis systematisch zu optimistisch bewertet. Die eingesparte kWh ist ja nie verbraucht worden. Im Prototyp sagt der Ausweis eine Einsparung von 27.200 kWh/a voraus, real sind es 19.900 kWh/a (**+37 % Überschätzung**). Das wirkt direkt auf die Amortisationsrechnung.

**Fairerweise:** Der Ausweis ist für Vergleichbarkeit gebaut. Würde er mit den echten Nutzern rechnen, hätte dasselbe Haus je nach Bewohner andere Ausweiswerte. Das Problem ist nicht die Methode an sich. Das Problem ist, dass er **als Verbrauchsprognose verwendet wird**: in der Sanierungsberatung, bei Förderungen, bei Wirtschaftlichkeitsrechnungen.

---

## 3. Das genauere Modell: vier Schichten

```
 Daten          Physik (stündlich)        Nutzer               Kalibrierung
 ─────          ──────────────────        ──────               ────────────
 Wetter real →  RC-Modell 2 Knoten   ←   Sollwert/Absenkung  ← Bayes: Prior × Likelihood
 Bauteile    →  Infiltration(Wind,ΔT) ←   Anwesenheit, q_i       MAP + MCMC
 Abrechnung  →  Sonne je Orientierung ←   Warmwasser          → Posterior → Prognose
 (Smart Meter)  Heizung/WP COP(t)         Urlaub, Lüften        mit 90-%-Band
```

### 3.1 Wetter (stündlich, reales Jahr)

$$\theta_e(t) = \bar\theta - A\cos\!\Big(\tfrac{2\pi(d-15)}{365}\Big) + a_d\cos\!\Big(\tfrac{2\pi(h-15)}{24}\Big) + \varepsilon(t),\qquad \varepsilon(t) = 0{,}985\,\varepsilon(t-1) + z_t$$

Sonnenstand: $\sin\alpha = \sin\varphi\sin\delta + \cos\varphi\cos\delta\cos\omega$, $\delta = 23{,}45^\circ\sin\!\big(2\pi\tfrac{284+n}{365}\big)$.
Klarhimmel: $DNI_{cs} = G_0\cdot 0{,}7^{AM^{0{,}678}}$, $AM = 1/\sin\alpha$. Bewölkung über den Klarheitsindex $k$: $DNI = DNI_{cs}\,k^{1{,}5}$.
Vertikalfläche mit Azimut $\gamma$: $I = DNI\cdot\max(0,\cos\alpha\cos(\psi-\gamma)) + \tfrac12 DHI + \tfrac12\rho_g\,GHI$.

> Im Prototyp ist das Wetter **synthetisch**: Linz-ähnlich, 1.090 kWh/m²a Globalstrahlung, etwa 3.400 Heizgradtage (20/12). **Im Echtbetrieb kommen Stundenwerte von GeoSphere Austria (Messstationen bzw. INCA-Raster) hinein.**

### 3.2 Gebäudephysik: RC-Modell mit 2 Knoten (Prinzip EN ISO 52016-1 / 13790-5R1C)

Knoten $i$ (Raumluft und Möbel, $C_i$) und Knoten $m$ (Bauteilmasse, $C_m$), implizites Euler-Verfahren mit $\Delta t = 1$ h:

$$C_i\frac{\theta_i^{+}-\theta_i}{\Delta t} = H_{ms}(\theta_m^{+}-\theta_i^{+}) + H_{ea}(t)\,(\theta_e-\theta_i^{+}) + \Phi_{ia} + \Phi_h$$

$$C_m\frac{\theta_m^{+}-\theta_m}{\Delta t} = H_{ms}(\theta_i^{+}-\theta_m^{+}) + H_{em}(\theta_e-\theta_m^{+}) + \Phi_m$$

mit
$H_{ea} = H_w + 0{,}34\,n(t)\,V$,
$H_{ms} = 9{,}1\cdot A_m$, $A_m = 3{,}5\cdot BGF$ (schwere Bauweise),
$H_{em} = \big(1/H_{op} - 1/H_{ms}\big)^{-1}$,
$C_m = 60\ \mathrm{Wh/(m^2K)}\cdot BGF$,
$C_i = 0{,}34V + 8\cdot BGF$.

Gewinne: $\Phi_{ia} = 0{,}5\,\Phi_{int} + 0{,}1\,\Phi_s$, $\Phi_m = 0{,}5\,\Phi_{int} + 0{,}9\,\Phi_s$.

Lineares 2×2-System: $a_{11} = C_i + H_{ms} + H_{ea}$, $a_{22} = C_m + H_{ms} + H_{em}$, $\det = a_{11}a_{22} - H_{ms}^2$:

$$\theta_i^{+} = \frac{b_1 a_{22} + H_{ms} b_2}{\det},\qquad \theta_m^{+} = \frac{a_{11}b_2 + H_{ms}b_1}{\det}$$

**Idealer Regler:** Die Heizleistung geht linear in $\theta_i^+$ ein, mit $s = \partial\theta_i^+/\partial\Phi_h = a_{22}/\det$:

$$\Phi_h = \mathrm{clip}\Big(\frac{\theta_{set}(t) - \theta_{i,frei}^{+}}{s},\ 0,\ P_{max}\Big)$$

**Infiltration** (wind- und auftriebsabhängig, Mittelwert ≈ $n_0$):

$$n(t) = n_0\,(0{,}75 + 0{,}05\,v_{Wind} + 0{,}012\,|20-\theta_e|) + n_{Sommer}\cdot[\theta_i > 24\,^\circ\mathrm C]$$

**Heizgrenze** wie in der Praxis: Heizung aus, wenn das 48-h-Mittel der Außentemperatur über 14 °C liegt.

### 3.3 Nutzer

- Sollwert $\theta_{set}(t) = \theta_{Tag} - \Delta\theta_{Nacht}\cdot[22\text{–}6\ \mathrm{Uhr}]$, Urlaub 12 °C
- Innere Lasten: Geräte-Grundlast 150 W, Abendspitze +250 W, Personen 80 W sensibel × Anwesenheitsprofil
- Warmwasser: $Q_{WW,m} = q_{WW}\cdot d_m\cdot(1 + 0{,}12\cos(\ldots))$, im Winter mehr wegen kälteren Kaltwassers

### 3.4 Haustechnik

$$E_{End} = \frac{Q_h}{\eta_h} + \frac{Q_{WW}}{0{,}85\,\eta_h}$$

Wärmepumpe stündlich:

$$\theta_{VL} = \theta_i + (\theta_{VL,N} - \theta_i)\Big(\frac{\theta_i-\theta_e}{\theta_i-\theta_{e,N}}\Big)^{1/n},\ n \approx 1{,}3 \qquad COP = \eta_C\frac{T_{VL}+3}{(T_{VL}+3)-(T_e-5)},\ \eta_C = 0{,}45$$

Abtauverlust −8 % bei −2 bis +5 °C. Jahresarbeitszahl: $JAZ = \sum Q_h / \sum W_{el}$.

### 3.5 Kalibrierung (Bayes)

Unbekannt sind 5 Parameter: $\boldsymbol\theta = (k_U,\ n_0,\ \theta_{Tag},\ \eta_h,\ q_{WW})$.

| Parameter | Prior μ ± σ | Bedeutung |
|---|---|---|
| $k_U$ | 1,00 ± 0,25 | Faktor auf Katalog-U-Werte der Bestandsbauteile |
| $n_0$ | 0,40 ± 0,15 h⁻¹ | mittlerer Luftwechsel |
| $\theta_{Tag}$ | 21,0 ± 1,5 °C | effektiver Sollwert inkl. Teilbeheizung |
| $\eta_h$ | 0,80 ± 0,08 | Jahresnutzungsgrad Heizung |
| $q_{WW}$ | 5 ± 3 kWh/d | Warmwasser-Nutzwärme |

**Posterior:**

$$p(\boldsymbol\theta\,|\,\mathbf y) \propto \exp\Big(-\tfrac12\sum_{m=1}^{12}\Big(\frac{E_m(\boldsymbol\theta)-y_m}{\sigma_m}\Big)^2\Big)\prod_j \mathcal N(\theta_j;\mu_j,s_j^2)\cdot\mathbb 1[\boldsymbol\theta\in\Omega], \qquad \sigma_m = 0{,}03\,y_m + 40\ \mathrm{kWh}$$

1. **MAP** über Trust-Region-Least-Squares. Die Jacobi-Matrix wird per Vorwärtsdifferenz bestimmt, alle Parameter in einem vektorisierten Simulationslauf.
2. **Laplace-Näherung:** $\Sigma \approx (J^\top J)^{-1}$
3. **MCMC**, affin-invarianter Ensemble-Sampler (Goodman & Weare 2010), 32 Walker × 300 Schritte, Stretch-Move:
   $\mathbf Y = \mathbf X_j + z(\mathbf X_k - \mathbf X_j)$, $z\sim g(z)\propto 1/\sqrt z$ auf $[1/2,\,2]$, Annahme mit $\min\big(1,\ z^{d-1}\,p(\mathbf Y)/p(\mathbf X_k)\big)$. Akzeptanzrate 0,55.
4. **Prognose:** 400 Posterior-Stichproben werden mit dem neuen Wetter bzw. der Sanierungsvariante durchgerechnet. Ergebnis ist ein Median mit 5- und 95-%-Quantil.

**Gütekriterium ASHRAE Guideline 14** (Monatswerte):

$$NMBE = \frac{\sum(y-\hat y)}{(n-p)\,\bar y} \le \pm 5\,\%,\qquad CV(RMSE) = \frac{\sqrt{\sum(y-\hat y)^2/(n-p)}}{\bar y} \le 15\,\%$$

---

## 4. Ergebnisse des Prototyps

![Vergleich](ergebnisse/vergleich.png)

**Testfall:** Das Gebäude ist verdeckt „wahr“ besser als der Katalog: $k_U = 0{,}80$, $n_0 = 0{,}28$, effektiv 20 °C, 3 K Nachtabsenkung, Kessel $\eta_h = 0{,}76$, 6 kWh/d Warmwasser. Dazu kommen Störungen, die **das Modell nicht kennt**: 10 Tage Urlaub im Februar, 15 % höhere innere Lasten und 2 % Messrauschen auf den Abrechnungen.

| Größe | Energieausweis | Kalibriertes Modell | Wahrheit |
|---|---|---|---|
| Jahr 1 (Kalibrierung), kWh | 50.432 | 37.051 | 37.246 |
| ASHRAE 14 Jahr 1: NMBE / CV(RMSE) | −35,4 % / 46,4 % ❌ | **0,6 % / 7,7 % ✅** | – |
| **Jahr 2, Blindprognose**, kWh | 50.432 (+36 %) | **36.743 (−0,6 %)**, 90 %: 35.974–37.698 | 36.983 |
| **Einsparung** Fassade 16 cm EPS + Fenster U 0,9, kWh/a | 27.217 (+37 %) | **19.173 (−3,5 %)**, 90 %: 18.240–20.085 | 19.863 |

**Gelernte Parameter** (Posterior-Mittel ± Standardabweichung, im Vergleich zum Prior):

| | wahr | Prior | Posterior | Was die Abrechnung hergibt |
|---|---|---|---|---|
| $k_U$ | 0,80 | 1,00 ± 0,25 | 0,79 ± 0,10 | gut |
| $n_0$ | 0,28 | 0,40 ± 0,15 | 0,39 ± 0,14 | **praktisch nichts** |
| $\theta_{Tag}$ | 20,0 | 21,0 ± 1,5 | 20,2 ± 0,6 | gut |
| $\eta_h$ | 0,76 | 0,80 ± 0,08 | 0,82 ± 0,06 | wenig |
| $q_{WW}$ | 6,0 | 5 ± 3 | 6,3 ± 0,8 | gut (Sommermonate = Grundlast) |

**Die wichtigste Erkenntnis (Diagramm 4):** $k_U$ und $\eta_h$ sind mit r = 0,76 korreliert. Eine schlechte Hülle mit gutem Kessel ergibt dieselbe Gasrechnung wie eine gute Hülle mit schlechtem Kessel. Für die **Summe** (Prognose Verbrauch, Hüllsanierung) ist das egal, denn die Fehler kompensieren sich und das Band bleibt eng. Für einen **Systemwechsel** (Kessel → Wärmepumpe) muss man die beiden aber trennen. Dafür braucht es eine Zusatzmessung (Abschnitt 6, Phase 2).

![Winterwoche](ergebnisse/winterwoche.png)

---

## 5. Wärmepumpe: JAZ stündlich statt pauschal

Wärmebedarf nach Sanierung (MAP-Parameter): 11.860 kWh/a.

| Variante | Normvorlauf | JAZ (stündlich) | Strom kWh/a |
|---|---|---|---|
| unsaniert, Heizkörper | 70 °C | 2,42 | – |
| saniert, alte Heizkörper | 55 °C | 2,77 | 4.290 |
| saniert, größere Heizkörper | 45 °C | 3,11 | ≈ 3.810 |

Jedes Grad Vorlauf weniger bringt etwa 1,2 % JAZ. Pauschale JAZ-Werte verdecken genau diese Entscheidung: Heizkörper tauschen oder nicht. **Achtung:** Das COP-Modell ist Carnot-basiert ($\eta_C = 0{,}45$). Für echte Projekte gehören die Kennfelder des Herstellers nach EN 14825 hinein.

---

## 6. Konkreter Umsetzungsplan

| Phase | Inhalt | Ergebnis | Aufwand (Schätzung) |
|---|---|---|---|
| **0 ✅** | Prototyp: Monatsbilanz vs. Stundenmodell, Bayes-Kalibrierung, WP-JAZ | dieser Ordner | erledigt |
| **1 Daten** | Wetter-Import GeoSphere Austria (Stundenwerte je Station); Eingabe von Gebäudedaten (wenn möglich XML-Export der Ausweis-Software); Abrechnungen samt Ablesedaten (nicht auf Kalendermonate verteilt, sondern Ablesezeitraum gegen Ablesezeitraum); Smart-Meter-Viertelstundenwerte bei WP | Importer + Datenmodell | 2–3 Wochen |
| **2 Messungen** (gezielt, nach Informationswert) | ① **Raumtemperatur-Logger** 3–5 Stück, 4 Wochen (≈ 100 €) → θ_Tag und Absenkung, der größte Hebel. ② **Kessel-Laufzeit** bzw. Wärmemengenzähler 2 Wochen → trennt η_h von k_U. ③ Blower-Door → n₀. ④ Thermografie oder U-Wert-Messung nach ISO 9869 → k_U je Bauteil | Priors schrumpfen; Sensitivität zeigt, welche Messung sich lohnt | je Objekt 0,5–1 Tag |
| **3 Validierung** | 20–50 reale Gebäude aus eigenen Bauprojekten: Kalibrierung auf Jahr 1, Prognose von Jahr 2 bzw. Messung nach Sanierung. Kennzahlen: Trefferquote der 90-%-Bänder, NMBE, CV(RMSE) | **Nachweis, ob das Verfahren real hält** (der kritische Schritt) | 3–6 Monate (nebenbei) |
| **4 Physik ausbauen** | Mehrzonenmodell (beheizt/unbeheizt/Keller), Erdreich nach EN ISO 13370, Verschattung durch Horizont und Nachbarn, Hydraulik und Taktverluste, WP-Kennfelder, Sommerkomfort (Überhitzungsstunden) | ≥ 52016-Detailtiefe | 1–2 Monate |
| **5 Produkt** | Web-Tool: Ausweisdaten + 3 Abrechnungen + kurzer Fragebogen → Verbrauchsprognose mit Band, Sanierungsvarianten mit realistischer Amortisation | „Energieausweis+“ als Beratungsleistung | 2–3 Monate |

**Kosten-Nutzen ehrlich bewertet:**
- **Großer Hebel bei kleinem Aufwand:** Abrechnung + Raumtemperatur-Logger. Damit sind die Hauptfehler (Sollwert, Nutzer, Prebound) erfasst.
- Blower-Door und U-Wert-Messung lohnen sich nur, wenn die Sanierungsentscheidung davon abhängt.
- **Risiko:** Nutzerwechsel. Ein kalibriertes Modell gilt für **diese** Bewohner. Für Verkauf oder Vermietung bleibt der Normausweis nötig, denn er ist gesetzlich vorgeschrieben. Das Modell ist eine Ergänzung, kein Ersatz.
- **Rebound nach Sanierung** (es wird danach wärmer geheizt, typisch +0,5 bis 1 K) ist im Prototyp nicht enthalten. Er sollte in Phase 4 als eigener Unsicherheitsparameter dazukommen.

---

## 7. Grenzen des Prototyps (ehrlich)

1. **Die Wahrheit ist synthetisch** und mit derselben Modellstruktur erzeugt. Eingebaut sind nur einige Störungen, die das Modell nicht kennt (Urlaub, innere Lasten, Rauschen). In der Realität ist der Modellfehler größer. Die ±1 bis 3 % sind ein **Bestfall**, realistisch erwarte ich ±5 bis 10 %.
2. Das Wetter ist synthetisch. Kalibrierjahr und Prognosejahr haben fast gleiche Heizgradtage (3.481 bzw. 3.392). Bei einem extremeren Jahr wird es schwieriger.
3. Die Monatsbilanz ist eine **vereinfachte Nachbildung** und keine normkonforme ÖNORM-B-8110-6-Berechnung. Aufwandszahl, Klimadaten und Speicherkapazität sind pauschal.
4. Ein Zonenmodell mit idealem Regler: keine Hydraulik, keine Trägheit der Heizkörper, keine Taktverluste.
5. Die Priors sind plausibel gewählt, aber nicht empirisch abgeleitet. Das ist eine Aufgabe für Phase 3.

---

## 8. Bedienung

```bash
pip install numpy scipy matplotlib
python3 demo.py        # ca. 1,5 min, schreibt ergebnisse/vergleich.png, winterwoche.png, ergebnisse.json
```

Eigenes Gebäude: In `demo.py` werden `Gebaeude(...)` (Bauteile, Fenster), `Nutzung(...)` und `mess1` (12 Monatswerte kWh) angepasst. Das Wetter kommt bis Phase 1 aus `wetter_synthetisch`.

| Datei | Inhalt |
|---|---|
| `energiemodell.py` | Wetter, Gebäude, Monatsbilanz, RC-Stundenmodell, Bayes-Kalibrierung, ASHRAE 14, WP-JAZ |
| `demo.py` | kompletter Durchlauf und Diagramme |
| `ergebnisse/` | Diagramme und alle Kennzahlen als JSON |


## Publikationen für OIB und Normenausschuss
Fünf Einzelpublikationen mit Belegen, Fragen und Vorschlägen: [publikationen/README.md](publikationen/README.md)
