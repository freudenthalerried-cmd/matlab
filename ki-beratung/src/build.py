#!/usr/bin/env python3
"""Baut die statische Website aus src/pages/*.html in den Ordner ki-beratung/.

Jede Seite beginnt mit einem JSON-Kommentarblock (Meta-Daten), danach folgt der
HTML-Inhalt. Aufruf:  python3 ki-beratung/src/build.py
"""
import json, re, html, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "pages"
CFG = json.loads((ROOT / "src" / "site.json").read_text(encoding="utf-8"))
TODAY = datetime.date.today().isoformat()

META_RE = re.compile(r"^<!--\s*(\{.*?\})\s*-->\s*", re.S)


def load(path):
    raw = path.read_text(encoding="utf-8")
    m = META_RE.match(raw)
    meta = json.loads(m.group(1))
    meta["body"] = raw[m.end():]
    meta["out"] = path.relative_to(SRC).as_posix()
    return meta


def rel(out, target):
    """Relativer Link von Seite `out` zu `target` (beide relativ zur Root)."""
    depth = out.count("/")
    return "../" * depth + target


def nav(out):
    items = [("index.html", "Start"), ("index.html#leistungen", "Leistungen"),
             ("blog/index.html", "Ratgeber"), ("index.html#ablauf", "Ablauf"),
             ("index.html#faq", "FAQ")]
    links = "".join(f'<a href="{rel(out, h)}">{t}</a>' for h, t in items)
    cta = f'<a class="btn btn-sm" href="{rel(out, "angebot.html")}">Kostenloser KI-Check</a>'
    return links + cta


def jsonld(meta, url):
    blocks = []
    org = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": CFG["brand"], "url": CFG["domain"] + "/",
        "description": CFG["tagline"], "areaServed": CFG["areaServed"],
        "founder": {"@type": "Person", "name": CFG["owner"]},
        "address": {"@type": "PostalAddress", "addressRegion": CFG["region"],
                    "addressCountry": "AT"},
        "priceRange": "€€",
    }
    if meta.get("type") == "home":
        blocks.append(org)
    if meta.get("type") == "post":
        blocks.append({
            "@context": "https://schema.org", "@type": "BlogPosting",
            "headline": meta["h1"], "description": meta["description"],
            "datePublished": meta["date"], "dateModified": meta.get("updated", meta["date"]),
            "author": {"@type": "Person", "name": CFG["owner"]},
            "publisher": {"@type": "Organization", "name": CFG["brand"]},
            "mainEntityOfPage": url, "inLanguage": "de-AT",
            "keywords": ", ".join(meta.get("keywords", [])),
        })
        blocks.append({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Start", "item": CFG["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "Ratgeber", "item": CFG["domain"] + "/blog/"},
                {"@type": "ListItem", "position": 3, "name": meta["h1"], "item": url},
            ]})
    if meta.get("faq"):
        blocks.append({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in meta["faq"]]})
    return "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>'
                     for b in blocks)


def faq_html(meta):
    if not meta.get("faq"):
        return ""
    items = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>"
                    for q, a in meta["faq"])
    return f'<section class="faq" id="faq"><div class="wrap narrow"><h2>Häufige Fragen</h2>{items}</div></section>'


def cta_box(out, topic):
    return f'''<aside class="cta-box">
  <h2>Was würde das in <em>Ihrem</em> Büro sparen?</h2>
  <p>In einem kostenlosen 30-Minuten-KI-Check schauen wir uns Ihre Abläufe an und Sie bekommen
  eine ehrliche Einschätzung: was sich lohnt, was es kostet und wie schnell es läuft.</p>
  <a class="btn" href="{rel(out, "angebot.html")}?thema={topic}">Kostenlosen KI-Check anfragen</a>
  <p class="small">Unverbindlich · Antwort innerhalb von 24 h (werktags)</p>
</aside>'''


def related(out, posts, current):
    others = [p for p in posts if p["out"] != current][:3]
    cards = "".join(
        f'<a class="card" href="{rel(out, p["out"])}"><span class="tag">{p["tag"]}</span>'
        f'<h3>{p["h1"]}</h3><p>{p["description"]}</p></a>' for p in others)
    return f'<section class="related"><div class="wrap"><h2>Weiterlesen</h2><div class="cards">{cards}</div></div></section>'


def page(meta, posts):
    out = meta["out"]
    canonical_path = out.replace("index.html", "")
    url = f'{CFG["domain"]}/{canonical_path}'
    body = meta["body"]
    body = body.replace("{{ROOT}}", rel(out, ""))
    if "{{BLOGLIST}}" in body:
        cards = "".join(
            f'<a class="card" href="{rel(out, p["out"])}"><span class="tag">{p["tag"]}</span>'
            f'<h3>{p["h1"]}</h3><p>{p["description"]}</p><span class="more">Artikel lesen →</span></a>'
            for p in posts)
        body = body.replace("{{BLOGLIST}}", f'<div class="cards">{cards}</div>')

    if meta.get("type") == "post":
        d = datetime.date.fromisoformat(meta["date"]).strftime("%d.%m.%Y")
        body = f'''<article class="post">
<header class="post-head"><div class="wrap narrow">
  <nav class="crumbs"><a href="{rel(out, "index.html")}">Start</a> › <a href="{rel(out, "blog/index.html")}">Ratgeber</a></nav>
  <span class="tag">{meta["tag"]}</span>
  <h1>{meta["h1"]}</h1>
  <p class="lead">{meta["lead"]}</p>
  <p class="meta">{CFG["owner"]} · {d} · Lesezeit ca. {meta["read"]} Min.</p>
</div></header>
<div class="wrap narrow prose">
{body}
{cta_box(out, meta["topic"])}
</div>
</article>
{faq_html(meta)}
{related(out, posts, out)}'''
    else:
        body += faq_html(meta) if meta.get("type") != "home" else ""

    robots = "noindex,follow" if meta.get("noindex") else "index,follow"
    return f'''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(meta["title"])}</title>
<meta name="description" content="{html.escape(meta["description"])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{"article" if meta.get("type") == "post" else "website"}">
<meta property="og:title" content="{html.escape(meta["title"])}">
<meta property="og:description" content="{html.escape(meta["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="de_AT">
<meta name="theme-color" content="#0f3d3e">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>⚙️</text></svg>">
<link rel="stylesheet" href="{rel(out, "assets/style.css")}">
{jsonld(meta, url)}
</head>
<body>
<header class="site-head"><div class="wrap">
  <a class="logo" href="{rel(out, "index.html")}"><span class="logo-mark">KI</span>{CFG["brand"]}</a>
  <button class="menu-btn" aria-label="Menü" aria-expanded="false">☰</button>
  <nav class="main-nav">{nav(out)}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <div><strong>{CFG["brand"]}</strong><br>{CFG["tagline"]}<br>{CFG["owner"]} · {CFG["region"]}, Österreich</div>
  <div><a href="{rel(out, "blog/index.html")}">Ratgeber</a><br><a href="{rel(out, "angebot.html")}">KI-Check anfragen</a></div>
  <div><a href="{rel(out, "impressum.html")}">Impressum</a><br><a href="{rel(out, "datenschutz.html")}">Datenschutz</a></div>
</div></footer>
<a class="sticky-cta" href="{rel(out, "angebot.html")}">Kostenloser KI-Check →</a>
<script src="{rel(out, "assets/config.js")}"></script>
<script src="{rel(out, "assets/main.js")}"></script>
</body>
</html>
'''


def main():
    pages = [load(p) for p in sorted(SRC.rglob("*.html"))]
    posts = sorted([p for p in pages if p.get("type") == "post"], key=lambda p: p["date"], reverse=True)
    for meta in pages:
        target = ROOT / meta["out"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(meta, posts), encoding="utf-8")
    urls = "".join(
        f'<url><loc>{CFG["domain"]}/{p["out"].replace("index.html", "")}</loc>'
        f'<lastmod>{p.get("updated", p.get("date", TODAY))}</lastmod></url>\n'
        for p in pages if not p.get("noindex"))
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CFG['domain']}/sitemap.xml\n", encoding="utf-8")
    print(f"{len(pages)} Seiten gebaut ({len(posts)} Blogartikel).")


if __name__ == "__main__":
    main()
