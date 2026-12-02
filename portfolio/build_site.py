"""Build the public website in docs/ from the Claude artifact page in portfolio/.

portfolio/index.html is the artifact source (a page fragment; claude.ai wraps it).
GitHub Pages needs a full HTML document, so this script wraps the fragment,
adds link-preview tags, and copies the images. Run it after every change:

    python3 portfolio/build_site.py
"""
import pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "portfolio"
OUT = ROOT / "docs"
SITE = "https://rohit7007102721-gif.github.io/ROHIT/"

page = (SRC / "index.html").read_text(encoding="utf-8")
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
<meta property="og:image" content="{SITE}img/og.jpg">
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
OUT.mkdir(exist_ok=True)
(OUT / "index.html").write_text(doc, encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")
shutil.copytree(SRC / "img", OUT / "img", dirs_exist_ok=True)
if (SRC / "og.jpg").exists():  # link-preview image for WhatsApp, LinkedIn, email
    shutil.copy(SRC / "og.jpg", OUT / "img" / "og.jpg")
print("built", OUT / "index.html", len(doc), "bytes;", len(list((OUT / "img").iterdir())), "images")
