# KI fürs Büro – Website (KI-Beratung, SEO-Blog, Lead-Formular)

Statische Website, läuft auf jedem Webspace (Netlify, Cloudflare Pages, World4You, …).

## Vor dem Livegang
1. `assets/config.js` → `formEndpoint` eintragen (z. B. kostenloses Formular bei formspree.io mit Ihrer E-Mail). Optional `calendlyUrl`.
2. `src/site.json` → echte Domain, Firmenname.
3. `src/pages/impressum.html` + `datenschutz.html` → `[TODO]` ausfüllen.
4. Bauen: `python3 src/build.py` (erzeugt HTML, sitemap.xml, robots.txt).
5. Ordner hochladen (ohne `src/`), in Google Search Console Domain bestätigen und `sitemap.xml` einreichen.

## Neuen Blogartikel anlegen
Datei in `src/pages/blog/` kopieren, JSON-Kopf anpassen (title, description, topic, faq), Text schreiben, Build ausführen.
`topic` (email|rechnung|angebot|buero|dsgvo) wählt das Thema im Anfrageformular vor.
