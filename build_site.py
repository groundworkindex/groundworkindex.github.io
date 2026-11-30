"""Build a standalone static website in ./docs from groundwork.html.

Run:  python3 build_site.py
The output folder `docs/` can be uploaded as-is to any static host
(Netlify, Cloudflare Pages, GitHub Pages, ...).
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"

DESCRIPTION = ("A minimalist index of real estate, infrastructure, capital and urban "
               "projects around the world, with an interactive globe.")
FAVICON = ("data:image/svg+xml,"
           "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='6' fill='%23000'/%3E"
           "%3Ccircle cx='16' cy='16' r='11' fill='none' stroke='%23ededeb' stroke-width='2'/%3E"
           "%3Cpath d='M5 16h22M16 5c-4 3-4 19 0 22M16 5c4 3 4 19 0 22' fill='none' stroke='%23ededeb' stroke-width='1.5'/%3E"
           "%3Ccircle cx='20.5' cy='11.5' r='2.6' fill='%238193ff'/%3E%3C/svg%3E")

# Base styles the Artifact viewer used to add around the page.
BASE_CSS = """<style>
:root { color-scheme: dark; padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; }
img { max-width: 100%; }
[hidden] { display: none !important; }
</style>"""

src = (ROOT / "groundwork.html").read_text(encoding="utf-8")
head_end = src.index("</style>") + len("</style>")
head, body = src[:head_end], src[head_end:]
head = head.replace('<meta charset="utf-8">\n', "").replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{DESCRIPTION}">
<meta property="og:title" content="Groundwork Index">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:type" content="website">
<meta property="og:image" content="images/battersea.jpg">
<meta name="theme-color" content="#000000">
<link rel="icon" href="{FAVICON}">
{BASE_CSS}
{head.strip()}
</head>
<body>
{body.strip()}
</body>
</html>
"""

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / "images").mkdir(parents=True)
(OUT / "index.html").write_text(page, encoding="utf-8")
shutil.copy(ROOT / "land-110m.json", OUT / "land-110m.json")
for img in sorted((ROOT / "images").glob("*.jpg")):
    shutil.copy(img, OUT / "images" / img.name)
(OUT / ".nojekyll").write_text("", encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
print(f"Built {OUT} with {len(list((OUT / 'images').iterdir()))} images")
