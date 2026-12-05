# Goldfall – Pin-Puzzle (Arbeitstitel)

Pin-Puzzle: Pins ziehen, Gold in die Truhe leiten, Lava mit Wasser löschen.
Läuft als Web-App (index.html öffnen) und wird mit Capacitor zur iOS-/Android-App.

## 1. Warum dieses Spiel? (Marktanalyse, Kurzfassung)

**Bedarf:** Pin-Puzzles („pull the pin“) wurden über Jahre in Werbung für große Spiele
(z. B. Homescapes/Gardenscapes, Hero Wars, Evony) gezeigt. Die Spiele selbst enthielten das
kaum. Folge: hohe Downloads, aber 1-Stern-Reviews („Fake-Werbung“). In Großbritannien hat die
Werbeaufsicht ASA 2020 solche Homescapes-Anzeigen verboten. Der Bedarf an genau diesem Spielprinzip
ist also durch Milliarden Werbe-Impressionen nachgewiesen. Ein Spiel, das *genau das* liefert,
hat eine fertige Zielgruppe und einen klaren Store-Slogan.

**Häufigste Beschwerden in schlecht bewerteten Casual-/Puzzle-Games** (Branchenanalysen, Zahlen nur als Richtwert):
| Beschwerde | Lösung in Goldfall |
|---|---|
| Werbung zeigt etwas anderes als das Spiel | Store-Screenshots = echtes Gameplay, Slogan „Kein Fake“ |
| Zwangswerbung nach jedem Level | **Null** Interstitials. Optionale Videos nur auf Knopfdruck (oder gar keine) |
| Energie/Leben, Wartezeiten | Gibt es nicht. Unbegrenzt spielen |
| Pay-to-win | Plus kauft nur Komfort (Tipps, Pakete, Skins), keine Siege |
| Unfaire/unlösbare Level, „hängt vom Glück ab“ | **Jedes Level wurde vom Löser durchgespielt**, Lösung mit 5 verschiedenen Tipp-Geschwindigkeiten geprüft. Timing-empfindliche Level werden aussortiert |
| Steckt fest, kommt nicht weiter | Tipp-Funktion zeigt den nächsten richtigen Pin; nach 2 Fehlversuchen „Überspringen“ gratis |
| Fortschritt weg / Konto-Zwang | Kein Konto, lokales Speichern (iCloud-Sync als nächster Schritt) |
| Braucht Internet | Komplett offline |
| Akku/Hitze | Rendering schläft, sobald nichts mehr fällt; Sprites vorgerendert |
| Riesiger Download | < 100 KB Spielcode, keine Asset-Dateien |
| Tracking/Datenschutz-Popups | Kein Tracking → App-Store-Label „Keine Daten erfasst“ |
| Barrierefreiheit | Farbenblind-Modus mit Symbolen, große Touch-Ziele (≥ 44 pt) |

## 2. Monetarisierung (ehrlich)

- **Gratis-Download**, Level 1–60 von aktuell 151 komplett frei und werbefrei.
- **Goldfall Plus – 3,99 € einmalig (Non-Consumable):** alle weiteren Level-Pakete, unbegrenzte Tipps, Gold-Skins.
- **Optional:** Rewarded Video „+2 Tipps“ nur auf Knopfdruck. Empfehlung für Version 1: **weglassen**
  (dann Datenschutz-Label „Keine Daten erfasst“, kein ATT-Popup, beste Bewertungen). Später testen.
- Realistisch: 2–5 % der aktiven Spieler kaufen einmalig. Das bringt weniger pro Nutzer als aggressive
  Modelle. Dafür gibt es bessere Bewertungen, mehr Empfehlungen und ein besseres Ranking in der App-Store-Suche.
  Das ist genau der organische Kanal, den du willst.
- Danach: neue Level-Pakete per Update (Generator erzeugt beliebig viele, geprüfte Level), Tages-Puzzle.

## 3. Technik

| Datei | Zweck |
|---|---|
| `engine.js` | Deterministische Kugel-Physik (Gold, Lava, Wasser, Stein), identisch in Browser und Node |
| `game.js` | Darstellung, Eingabe, Menüs, Speicher, Sound (synthetisch), Shop-Hooks |
| `levels.js` | Erzeugte und geprüfte Level |
| `tools/solve.js` | Löser: probiert alle Pin-Reihenfolgen, prüft Robustheit |
| `tools/gen.js` | Generator: `node tools/gen.js <seed> <anzahl> tools/out/x.json` |
| `tools/build-levels.js` | Tutorial + generierte Level → `levels.js`, nach Schwierigkeit sortiert |

Shop-Anbindung in der App: `window.GF_STORE = {buy(), restore()}` (StoreKit, z. B. über RevenueCat-Capacitor-Plugin)
und optional `window.GF_ADS = {rewarded()}`. Ohne diese Hooks läuft der Shop im Demo-Modus.

## 4. In den App Store bringen – was DU brauchst

Das kann ich von hier aus **nicht** selbst hochladen. Dafür braucht es deine Konten und deine Signatur:

1. **Apple Developer Program** (99 USD/Jahr), auf deinen Namen oder deine Firma.
2. **Mac mit Xcode** *oder* Cloud-Build (z. B. Codemagic / GitHub-Actions-macOS) mit App-Store-Connect-API-Key.
3. Im Ordner `goldfall/`:
   ```bash
   npm install
   npm run build        # kopiert Spiel nach www/
   npx cap add ios
   npx cap open ios     # Xcode: Team wählen, Icon setzen, Archive → Upload
   ```
4. App Store Connect: App anlegen, IAP `goldfall.plus` (Non-Consumable, 3,99 €), Texte aus `STORE.md`,
   Datenschutz „Keine Daten erfasst“, Altersfreigabe 4+.
5. Vor Abgabe: **Namensprüfung** „Goldfall“ (Markenregister + App-Store-Suche). Ich habe das nicht geprüft.

Google Play geht ähnlich (`npx cap add android`), braucht ein Entwicklerkonto (25 USD einmalig) und kann auch unter Linux gebaut werden.
