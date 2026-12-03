"""Build one page per season (e.g. /2024/index.html) from years.json.

Run from the repo root:  python3 tools/build_years.py
Edit years.json to change a write-up or caption, then re-run this script.
Photos live in img/years/YEAR/NN.jpg (full size) and NN-t.jpg (thumbnail).
"""
import json
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FB = "https://www.facebook.com/people/Midvale-Haunt/100064402195337/"

data = json.loads((ROOT / "years.json").read_text())
years = sorted(data, reverse=True)  # newest first


def esc(s):
    return html.escape(s, quote=True)


def gallery(year, items, label):
    if not items:
        return ""
    figs = []
    for it in items:
        cap = esc(it["caption"])
        credit = f'<span class="credit">{esc(it["credit"])}</span>' if it.get("credit") else ""
        figs.append(
            f'''      <figure>
        <a href="../img/years/{year}/{it["file"]}.jpg" class="zoom" data-caption="{cap}">
          <img src="../img/years/{year}/{it["file"]}-t.jpg" alt="{cap}" width="{it["w"]}" height="{it["h"]}" loading="lazy">
        </a>
        <figcaption>{cap}{credit}</figcaption>
      </figure>''')
    return f'''
  <section class="wrap-wide" aria-label="{label}">
    <h2>{label}</h2>
    <div class="gallery">
{chr(10).join(figs)}
    </div>
  </section>
'''


def page(year):
    d = data[year]
    i = years.index(year)
    newer = years[i - 1] if i > 0 else None
    older = years[i + 1] if i + 1 < len(years) else None
    award = '<p class="badge">WV Best Yard Haunt, 2026 Tri-State Haunt Awards</p>' if d.get("award") else ""
    nav = []
    if older:
        nav.append(f'<a class="older" href="../{older}/"><span>{older}</span>{esc(data[older]["theme"])}</a>')
    if newer:
        nav.append(f'<a class="newer" href="../{newer}/"><span>{newer}</span>{esc(data[newer]["theme"])}</a>')
    notes = ""
    if d.get("notes"):
        notes = '<ul class="notes">' + "".join(f"<li>{esc(n)}</li>" for n in d["notes"]) + "</ul>"
    audio = ""
    if d.get("audio"):
        a = d["audio"]
        audio = f'''\n    <div class="listen">
      <h2>{esc(a["title"])}</h2>
      <p>{esc(a["caption"])}</p>
      <audio controls preload="none" src="{esc(a["file"])}"></audio>
    </div>'''
    hero_cap = esc(d["show"][0]["caption"]) if d["show"] else ""
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{year}: {esc(d["theme"])} | Midvale Haunt</title>
  <meta name="description" content="Photos and behind-the-scenes from {year} at Midvale Haunt: {esc(d["theme"])}.">
  <meta property="og:title" content="Midvale Haunt {year}: {esc(d["theme"])}">
  <meta property="og:image" content="https://midvalehaunt.com/img/{year}.jpg">
  <meta name="theme-color" content="#0b0907">
  <link rel="icon" href="../favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@600;800;900&family=Grenze:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../styles.css">
</head>
<body class="year-page">

<nav class="topbar">
  <a href="../" class="home"><img src="../img/logo.svg" alt="" width="1167" height="964">Midvale Haunt</a>
  <a href="../#past-h">All seasons</a>
</nav>

<header class="year-hero">
  <img class="year-hero-img" src="../img/{year}.jpg" alt="{hero_cap}">
  <div class="year-hero-text">
    <p class="yr">{year}</p>
    <h1>{esc(d["theme"])}</h1>
    {award}
  </div>
</header>

<main>
  <section class="wrap about">
    <p>{esc(d["about"])}</p>
    {notes}{audio}
  </section>
{gallery(year, d["show"], "The show")}{gallery(year, d["bts"], "Behind the scenes")}
  <nav class="season-nav wrap" aria-label="Other seasons">
    {"".join(nav)}
  </nav>
</main>

<dialog class="lightbox" aria-label="Photo viewer">
  <button class="lb-close" aria-label="Close">&times;</button>
  <button class="lb-prev" aria-label="Previous photo">&lsaquo;</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" aria-label="Next photo">&rsaquo;</button>
</dialog>

<footer>
  <p><a href="../">midvalehaunt.com</a> &nbsp;&nbsp; <a href="{FB}">Facebook</a> &nbsp;&nbsp; <a href="../#support">Support the haunt</a></p>
</footer>

<script src="../lightbox.js" defer></script>
<script data-goatcounter="https://midvalehaunt.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''


for y in years:
    out = ROOT / y / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(y))
    print("wrote", out.relative_to(ROOT))
