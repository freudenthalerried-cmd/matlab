# Lernblick – Businessplan & Launch (Stand 08.12.2026)

**Produkt:** Foto der Hausaufgabe → Schritt-für-Schritt-Erklärung (Tipps zuerst, dann Lösung, Probe, Merksatz).
**Zielgruppe:** Zahlende Eltern von Schüler:innen 10–19 J. in Österreich (später DACH). Nutzer = Kind, Käufer = Eltern.
**Positionierung:** „Nachhilfelehrer in der Hosentasche nach österreichischem Lehrplan“ – bewusst *nicht* „Abschreib-App“. Grund: Eltern zahlen nur für Lernen, Schulen/Medien schießen sonst dagegen.

## Ehrliche Einschätzung
- **Konkurrenz ist riesig und gratis:** Photomath (Google), Gauth (ByteDance), Brainly, ChatGPT/Gemini mit Kamera. Reiner „Löser“ verliert.
- **Eigene KI „trainieren“ ist unrealistisch** (Millionen €, schlechter als fertige Modelle). Wir bauen das Produkt *auf* Anthropic-Modellen + Lehrplan-Kontext + Didaktik. Das ist der Burggraben: Lokalisierung (AT-Lehrplan, SRDP-Matura, Dezimalkomma), Lernmodus, Elternvertrauen, Datenschutz.
- **Marge hängt an der Profi-KI.** Basis kostet ~0,2 ct/Lösung, Profi ~10–15 ct. Kontingente sind darauf kalibriert.

## KI-Architektur (zweistufig)
| Stufe | Modell | Einsatz | Kosten/Lösung (geschätzt) |
|---|---|---|---|
| Basis | Claude Haiku 5.5 | Schulstoff VS bis Matura, Standardaufgaben | ~0,002 $ |
| Profi | Claude Opus 5.5 (hohe Denktiefe, Fallback bei Filter-Ablehnung) | Matura-Spitzen, Studium, Spezialstoff | ~0,10–0,15 $ |

Ablauf: Basis löst → meldet sie `sicherheit=niedrig` oder `eskalieren=true`, übernimmt automatisch Profi (wenn Kontingent da), sonst Upsell „Mit Profi-KI nochmal lösen“. Strukturierte Ausgabe (JSON-Schema) → garantiert sauberes Rendering. Lehrplan-Kontext im gecachten System-Prompt.

## Preise & Unit Economics
| Tarif | Preis brutto | netto (−20 % USt, −Stripe) | KI-Kosten realistisch* | KI-Kosten Worst Case | 
|---|---|---|---|---|
| Gratis | 0 € | 0 € | ~0,15 €/Monat | 0,20 € |
| Plus | 6,99 €/M | ~5,40 € | ~1,30 € | ~4,30 € |
| Familie | 11,99 €/M | ~9,40 € | ~2,50 € | ~11 € (Fair Use beobachten!) |
| 10 Profi | 2,99 € einmalig | ~2,20 € | ~1,30 € | 1,50 € |

\*realistisch = 3 Basis/Tag + 8 Profi/Monat. **Break-even bei ~50 Plus-Abos** (Hosting ~20 €/M, Buchhaltung, Domain). Ziel Jahr 1: 1.000 zahlende Abos ≈ 4.000 € Deckungsbeitrag/Monat.
**Hebel, falls Kosten steigen:** Profi-Effort von `high` auf `medium`, Familien-Tageslimit senken, Jahresabo (59 €) für Cashflow.

## Go-to-Market
1. **Kinder/Jugendliche:** TikTok/Instagram-Reels „Foto → Lösung in 5 Sek.“ (Vorher/Nachher Mathe-Hausübung), Schulbeginn September und Schularbeitswochen als Peaks.
2. **Eltern (zahlen!):** Facebook-Elterngruppen, Elternvereine, Vergleich „6,99 € statt 30 € Nachhilfestunde“.
3. **SEO:** Landingpages je Thema („Bruchrechnen Hausübung Lösung“, „Matura Mathe Kurvendiskussion“).
4. **B2B (Phase 2):** Nachhilfeinstitute & Lernhäuser – Lizenz pro Schüler.

## Rechtliches (Österreich)
- Gewerbe: **Dienstleistungen in der automatischen Datenverarbeitung** (freies Gewerbe) anmelden – online über USP/GISA.
- **Impressum, AGB, Datenschutz** = Vorlagen in `public/rechtliches/` → **vor Livegang ausfüllen und prüfen lassen** (WKO-Muster/Anwalt).
- DSGVO: unter 14 nur mit Elternzustimmung (umgesetzt bei Registrierung). Anthropic als Auftragsverarbeiter → **AVV/DPA in der Anthropic Console abschließen.**
- FAGG: Rücktrittsrecht-Verzicht für digitale Leistungen → **im Stripe-Checkout Zustimmungs-Checkbox (Custom Field / Terms) aktivieren.**
- EU AI Act: Chatbot-Transparenz – Seite sagt klar, dass KI antwortet (erfüllt). Keine Bewertung/Benotung von Schülern → kein Hochrisiko-System.

## Launch-Checkliste
1. **Domain kaufen** (z. B. lernblick.at – Verfügbarkeit und Markenkollision beim ÖPA prüfen).
2. **Anthropic-Konto anlegen**, API-Key erzeugen, Ausgabenlimit setzen (z. B. 50 $/Monat am Start).
3. **Stripe-Konto anlegen**, 3 Preise anlegen (Plus, Familie wiederkehrend; 10er-Paket einmalig), Webhook auf `/api/stripe/webhook`.
4. **Hosting:** kleiner EU-Server (z. B. Hetzner) oder Render/Fly.io; Node ≥ 22.13; `.env` aus `.env.example` füllen; persistentes Volume für `data/`.
5. **Rechtstexte ausfüllen**, Gewerbe anmelden.
6. **Testlauf mit 20 echten Hausaufgaben** (alle Fächer/Stufen) – Fehlerquote dokumentieren, Prompt nachschärfen.
7. Soft-Launch im Bekanntenkreis → Feedback → Reels starten.

## Roadmap
- PWA/App-Icon (installierbar am Handy), Verlauf der letzten Lösungen (opt-in)
- Profi: Rechenkontrolle per Code-Ausführung (Anthropic Code Execution) für exakte Mathematik
- Eltern-Dashboard (Fächer-Statistik, Schwachstellen), Übungsaufgaben „Mach eine ähnliche Aufgabe“
- Schularbeits-Vorbereitung: Themen-Quiz aus den gelösten Aufgaben
- Login per E-Mail-Link, Passwort-Reset (aktuell fehlt Passwort-Reset → vor Livegang ergänzen)

## KPIs (Chef-Dashboard `GET /api/admin/kennzahlen`)
Nutzer je Tarif · Lösungen & KI-Kosten 30 Tage je Stufe · Top-Fächer. Zielwerte: Gratis→Plus-Conversion ≥ 3 %, KI-Kosten ≤ 25 % vom Netto-Umsatz, Churn ≤ 8 %/Monat.
