"""Build the "For fellow haunters" pages from haunters/notes/*.md.

To add an article: create haunters/notes/some-name.md that starts with these lines,
then a blank line, then the article in Markdown:

    title: Article title
    date: 2025
    summary: One sentence for the list page.
    image: ../img/years/2025/01-t.jpg   (optional)

Then run:  python3 tools/build_haunters.py
"""
import html
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "haunters" / "notes"
FB = "https://www.facebook.com/people/Midvale-Haunt/100064402195337/"


def parse(path):
    head, _, body = path.read_text(encoding="utf-8").partition("\n\n")
    meta = {}
    for line in head.splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    meta["slug"] = path.stem
    meta["html"] = markdown.markdown(body)
    return meta


def shell(title, desc, depth, body):
    up = "../" * depth
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} | Midvale Haunt</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="theme-color" content="#0b0907">
  <link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@600;800;900&family=Grenze:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}styles.css">
</head>
<body class="year-page">
<nav class="topbar">
  <a href="{up}" class="home"><img src="{up}img/logo.svg" alt="" width="1167" height="964">Midvale Haunt</a>
  <a href="{up}haunters/">Build notes</a>
</nav>
<main>
{body}
</main>
<footer>
  <p><a href="{up}">midvalehaunt.com</a> &nbsp;&nbsp; <a href="{FB}">Facebook</a> &nbsp;&nbsp; <a href="{up}#support">Support the haunt</a></p>
</footer>
<script data-goatcounter="https://midvalehaunt.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''


notes = sorted((parse(p) for p in NOTES.glob("*.md")), key=lambda n: n["slug"], reverse=True)

cards = []
for n in notes:
    img = f'<img src="{n["image"]}" alt="" loading="lazy">' if n.get("image") else ""
    cards.append(f'''    <a class="note-card" href="{n["slug"]}/">{img}
      <span class="note-date">{html.escape(n.get("date", ""))}</span>
      <h2>{html.escape(n["title"])}</h2>
      <p>{html.escape(n.get("summary", ""))}</p>
    </a>''')

index_body = f'''  <section class="wrap note-intro">
    <h1>For fellow haunters</h1>
    <p>Everything in our yard is built by hand, and we learned most of it by trying, failing and trying again. These are our build notes. Take what's useful, and if you're building your own yard haunt, we'd love to see it.</p>
  </section>
  <section class="wrap-wide notes">
{chr(10).join(cards)}
  </section>'''
(ROOT / "haunters" / "index.html").write_text(shell("For fellow haunters", "Build notes and how-tos from Midvale Haunt.", 1, index_body), encoding="utf-8")

for n in notes:
    # images inside articles are written relative to haunters/; articles live one level deeper
    art = n["html"].replace('src="../', 'src="../../')
    hero = f'<img class="note-hero" src="../{n["image"]}" alt="">' if n.get("image") else ""
    body = f'''  <article class="wrap note">
    <p class="note-date">{html.escape(n.get("date", ""))}</p>
    <h1>{html.escape(n["title"])}</h1>
    {hero}
    {art}
    <p class="note-back"><a href="../">More build notes</a></p>
  </article>'''
    out = ROOT / "haunters" / n["slug"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(shell(n["title"], n.get("summary", ""), 2, body), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
