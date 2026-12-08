# Lernblick – Hausaufgaben per Foto lösen

Webseite + Backend: Foto hochladen → KI erklärt den Lösungsweg. Zweistufige KI (Basis: Claude Haiku 5.5, Profi: Claude Opus 5.5), Konten, Kontingente, Stripe-Abos. Businessplan: [LAUNCH.md](LAUNCH.md).

## Lokal starten
```bash
npm install
npm run dev          # DEMO-Modus: Beispiel-Lösung, Käufe ohne Zahlung → http://localhost:3000
```
Mit echter KI: `.env.example` → `.env` kopieren, `ANTHROPIC_API_KEY` setzen, dann `node --env-file=.env server.js`.

## Prüfen
```bash
npm test             # Kontingent- und Router-Tests
npm run check        # Typprüfung gegen Anthropic-/Stripe-SDK
```

## Aufbau
| Datei | Inhalt |
|---|---|
| `server.js` | Express-API: Registrierung/Login, `/api/loesen`, Checkout, Webhook, Admin-Kennzahlen |
| `src/solver.js` | KI-Router Basis → Profi, strukturierte Ausgabe, Kostenberechnung, Demo-Antwort |
| `src/lehrplan.js` | Lehrplan-Kontext Österreich (VS bis Matura) |
| `src/plans.js` | Tarife & Kontingente |
| `src/db.js` | SQLite (node:sqlite): Nutzer, Verbrauch, Kosten-Log (keine Bilder) |
| `src/billing.js` | Stripe Checkout, Kundenportal, Webhook |
| `public/` | Landingpage, App, Rechtstexte (Vorlagen), KaTeX selbst gehostet |

Anforderung: Node ≥ 22.13.
