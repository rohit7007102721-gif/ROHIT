"""Build the public website from the Claude artifact page in portfolio/.

portfolio/index.html is the artifact source (a page fragment; claude.ai wraps it).
A normal web host needs a full HTML document, so this script wraps the fragment,
adds search-engine and link-preview tags, and copies the images.

    # docs/ for GitHub Pages on this repository (images in docs/img/)
    python3 portfolio/build_site.py

    # one single index.html whose images load from a public CDN copy of this repo,
    # for upload to another GitHub account (only one file to upload)
    python3 portfolio/build_site.py --site https://NAME.github.io/ --out DIR \
        --cdn https://cdn.jsdelivr.net/gh/OWNER/REPO@COMMIT/docs/img/

    --sheet URL    published Google Sheet (CSV) that feeds the "Latest work" section
    --google CODE  Google Search Console verification code (content of the meta tag)
"""
import argparse, json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "portfolio"

ap = argparse.ArgumentParser()
ap.add_argument("--site", default="https://rohit7007102721-gif.github.io/ROHIT/")
ap.add_argument("--out", default=str(ROOT / "docs"))
ap.add_argument("--cdn", default="", help="load images from this base URL instead of copying them")
ap.add_argument("--sheet", default="", help="published Google Sheet CSV link for Latest work")
ap.add_argument("--google", default="", help="Google Search Console verification code")
ap.add_argument("--flat", action="store_true", help="(old) put images next to index.html")
a = ap.parse_args()
SITE, OUT = a.site.rstrip("/") + "/", pathlib.Path(a.out)

page = (SRC / "index.html").read_text(encoding="utf-8")
if a.cdn:
    base = a.cdn.rstrip("/") + "/"
    page = page.replace("img/", base)
    og = base + "og.jpg"
elif a.flat:
    page = page.replace("img/", "")
    og = SITE + "og.jpg"
else:
    og = SITE + "img/og.jpg"
split = page.index('<header class="nav">')
head, body = page[:split].strip(), page[split:].strip()
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")

TITLE = "Prince Yadav | Graphic Designer & AI Video Editor in Delhi"
desc = ("Prince Yadav, graphic designer and AI video editor in Mukundpur, Delhi. "
        "Book covers, AI videos, launch campaigns, Flipkart ads, YouTube thumbnails, "
        "social media posts and branding. WhatsApp +91 95199 00905.")
head = head.replace("<title>Prince Yadav Portfolio</title>", f"<title>{TITLE}</title>")
head = head.replace(head[head.index('<meta name="description"'):head.index(">", head.index('<meta name="description"')) + 1],
                    f'<meta name="description" content="{desc}">')

person = {
    "@context": "https://schema.org", "@type": "Person",
    "name": "Prince Yadav", "jobTitle": ["Graphic Designer", "AI Video Editor"], "url": SITE, "image": og,
    "email": "mailto:jiy827845@gmail.com", "telephone": "+91-95199-00905",
    "address": {"@type": "PostalAddress", "addressLocality": "Mukundpur, Delhi", "addressCountry": "IN"},
    "worksFor": {"@type": "Organization", "name": "Selection Way Publication"},
    "knowsAbout": ["Graphic design", "Book cover design", "Social media design", "YouTube thumbnails",
                   "Branding", "AI video editing", "AI image generation", "Adobe Photoshop", "Adobe Illustrator", "CorelDRAW"],
}
favicon = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%230b1f20'/%3E"
           "%3Ctext x='32' y='45' font-family='Arial' font-weight='700' font-size='38' "
           "text-anchor='middle' fill='%23dbeedc'%3EP%3C/text%3E"
           "%3Ccircle cx='50' cy='44' r='4' fill='%23f3d23a'/%3E%3C/svg%3E")
verify = f'<meta name="google-site-verification" content="{a.google}">\n' if a.google else ""
sheet = f"<script>window.PORTFOLIO_SHEET={json.dumps(a.sheet)};</script>\n" if a.sheet else ""

doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b1f20">
<meta name="robots" content="index, follow">
{verify}<link rel="canonical" href="{SITE}">
<link rel="icon" href="{favicon}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:title" content="Prince Yadav | Graphic Designer & AI Video Editor">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
{sheet}{head}
</head>
<body>
{body}
</body>
</html>
"""
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "index.html").write_text(doc, encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"  <url><loc>{SITE}</loc></url>\n</urlset>\n", encoding="utf-8")
if not a.cdn:
    IMG = OUT if a.flat else OUT / "img"
    IMG.mkdir(exist_ok=True)
    for f in (SRC / "img").iterdir():
        shutil.copy(f, IMG / f.name)
    if (SRC / "og.jpg").exists():  # link-preview image for WhatsApp, LinkedIn, email
        shutil.copy(SRC / "og.jpg", IMG / "og.jpg")
print("built", OUT / "index.html", "for", SITE, "-", sum(1 for _ in OUT.rglob("*") if _.is_file()), "files")
