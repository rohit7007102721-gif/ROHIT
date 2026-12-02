"""Build the public website from the Claude artifact page in portfolio/.

portfolio/index.html is the artifact source (a page fragment; claude.ai wraps it).
A normal web host needs a full HTML document, so this script wraps the fragment,
adds link-preview tags and a favicon, and copies the images.

    # docs/ for GitHub Pages on this repository (images in docs/img/)
    python3 portfolio/build_site.py

    # a flat folder (all files side by side) for upload through GitHub's web page
    python3 portfolio/build_site.py --site https://NAME.github.io/ --out DIR --flat
"""
import argparse, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "portfolio"

ap = argparse.ArgumentParser()
ap.add_argument("--site", default="https://rohit7007102721-gif.github.io/ROHIT/")
ap.add_argument("--out", default=str(ROOT / "docs"))
ap.add_argument("--flat", action="store_true", help="put images next to index.html instead of in img/")
a = ap.parse_args()
SITE, OUT = a.site.rstrip("/") + "/", pathlib.Path(a.out)
IMG = OUT if a.flat else OUT / "img"
pre = "" if a.flat else "img/"

page = (SRC / "index.html").read_text(encoding="utf-8")
if a.flat:
    page = page.replace("img/", "")
split = page.index('<header class="nav">')
head, body = page[:split].strip(), page[split:].strip()
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")

desc = ("Graphic designer and AI video editor in Delhi. Exam-prep book covers, "
        "launch campaigns, Flipkart ads, thumbnails and branding.")
favicon = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%230b1f20'/%3E"
           "%3Ctext x='32' y='45' font-family='Arial' font-weight='700' font-size='38' "
           "text-anchor='middle' fill='%23dbeedc'%3EP%3C/text%3E"
           "%3Ccircle cx='50' cy='44' r='4' fill='%23f3d23a'/%3E%3C/svg%3E")

doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b1f20">
<link rel="icon" href="{favicon}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:title" content="Prince Yadav | Graphic Designer">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{pre}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{head}
</head>
<body>
{body}
</body>
</html>
"""
IMG.mkdir(parents=True, exist_ok=True)
(OUT / "index.html").write_text(doc, encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")
for f in (SRC / "img").iterdir():
    shutil.copy(f, IMG / f.name)
if (SRC / "og.jpg").exists():  # link-preview image for WhatsApp, LinkedIn, email
    shutil.copy(SRC / "og.jpg", IMG / "og.jpg")
print("built", OUT / "index.html", "for", SITE, "-", sum(1 for _ in OUT.rglob("*") if _.is_file()), "files")
