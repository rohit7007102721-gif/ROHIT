"""Build an editable InDesign letterhead (IDML) plus an SVG preview.

The standard InDesign resources (preferences, default styles, fonts list,
swatch inks) come from a real InDesign-exported package in ./base. This
script adds the letterhead's own swatches, paragraph/character styles,
master page, page items and text stories, then zips it all as IDML.

    python3 letterhead/build_letterhead.py

Page: 8.75 x 11.25 in (630 x 810 pt), margins top 0.5 in, others 0.6 in.
Every colour is a named swatch, so changing "Brand Navy" or "Brand Blue"
in the Swatches panel recolours the whole page.
"""
import math, pathlib, re, shutil, zipfile
from xml.sax.saxutils import escape

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE / "base"
OUT_IDML = HERE / "Letterhead_8.75x11.25.idml"
OUT_SVG = HERE / "letterhead_preview.svg"

W, H = 630.0, 810.0                       # page size in points
MT, MB, MI, MO = 36.0, 43.2, 43.2, 43.2   # margins: top, bottom, inside, outside

# ---------- swatches (CMYK, plus an RGB approximation for the preview) ----------
SWATCHES = {
    "Brand Navy": ((95, 72, 45, 45), "#0b2a45"),
    "Brand Blue": ((72, 12, 0, 0), "#1fa7e1"),
    "Text Dark":  ((0, 0, 0, 85), "#3a3a3a"),
}
PREVIEW_RGB = {"Paper": "#ffffff", "Black": "#000000", **{k: v[1] for k, v in SWATCHES.items()}}
def C(name):  # IDML reference to a swatch
    return "Color/" + name

# ---------- ids ----------
_n = [0x300]
def uid():
    _n[0] += 1
    return "u%x" % _n[0]

LAYER = "ua4"
PAGE_ID = "u2f0"
MASTER_ID = "ua5"

def f(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")

def to_spread(x, y):  # page coordinates -> spread coordinates (page sits right of spine, centred vertically)
    return x, y - H / 2

# ---------- geometry ----------
K = 0.5523
def shape_points(pts):
    """pts: list of (x, y, r) corners in page coords; r > 0 rounds that corner.
    Returns list of (anchor, left, right) in page coords."""
    out = []
    n = len(pts)
    for i, (x, y, r) in enumerate(pts):
        if r <= 0:
            out.append(((x, y), (x, y), (x, y)))
            continue
        px, py, _ = pts[i - 1]
        nx, ny, _ = pts[(i + 1) % n]
        din = (x - px, y - py); l = math.hypot(*din); din = (din[0] / l, din[1] / l)
        dout = (nx - x, ny - y); l = math.hypot(*dout); dout = (dout[0] / l, dout[1] / l)
        a1 = (x - r * din[0], y - r * din[1])
        a2 = (x + r * dout[0], y + r * dout[1])
        out.append((a1, a1, (a1[0] + K * r * din[0], a1[1] + K * r * din[1])))
        out.append((a2, (a2[0] - K * r * dout[0], a2[1] - K * r * dout[1]), a2))
    return out

def oval_points(cx, cy, rx, ry=None):
    ry = rx if ry is None else ry
    kx, ky = K * rx, K * ry
    return [((cx - rx, cy), (cx - rx, cy + ky), (cx - rx, cy - ky)),
            ((cx, cy - ry), (cx - kx, cy - ry), (cx + kx, cy - ry)),
            ((cx + rx, cy), (cx + rx, cy - ky), (cx + rx, cy + ky)),
            ((cx, cy + ry), (cx + kx, cy + ry), (cx - kx, cy + ry))]

def rect(x0, y0, x1, y1, r=0):
    return shape_points([(x0, y0, r), (x0, y1, r), (x1, y1, r), (x1, y0, r)])

ITEMS = []   # (kind, name, points, closed, fill, stroke, stroke_weight, extra)

def add(kind, name, pts, fill="Swatch/None", stroke="Swatch/None", sw=0, closed=True, **extra):
    ITEMS.append(dict(kind=kind, name=name, pts=pts, fill=fill, stroke=stroke, sw=sw, closed=closed, **extra))

# ---------- the design ----------
NAVY, BLUE = C("Brand Navy"), C("Brand Blue")

# frame shapes
add("Rectangle", "Left blue strip", rect(0, 0, 24, H), fill=BLUE)
add("Polygon", "Header blue edge", shape_points([(0, 0, 0), (424, 0, 0), (424, 112, 46), (106, 112, 0), (0, 34, 0)]), fill=BLUE)
add("Polygon", "Header navy", shape_points([(24, 0, 0), (410, 0, 0), (410, 98, 38), (104, 98, 0), (24, 40, 0)]), fill=NAVY)
add("Rectangle", "Top right blue band", rect(410, 0, W, 12), fill=BLUE)
add("Polygon", "Top right blue stripe", shape_points([(522, 12, 0), (542, 12, 0), (522, 40, 0), (502, 40, 0)]), fill=BLUE)
add("Polygon", "Top right navy block", shape_points([(552, 12, 0), (W, 12, 0), (W, 40, 0), (532, 40, 0)]), fill=NAVY)

# logo mark: white hexagon cube
cx, cy, r = 62, 50, 17
hexa = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)), 0) for a in (90, 150, 210, 270, 330, 30)]
add("Polygon", "Logo cube", shape_points(hexa), fill="Color/Paper")
for a in (150, 30, 270):
    ex, ey = cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))
    add("GraphicLine", "Logo cube line", [((cx, cy),) * 3, ((ex, ey),) * 3], stroke=NAVY, sw=2.2, closed=False)

# bottom left contact panel
add("Polygon", "Contact panel navy", shape_points([(0, 588, 0), (64, 588, 26), (64, 764, 26), (0, 764, 0)]), fill=NAVY)
CONTACT_Y = [614, 648, 682, 716]
for y in CONTACT_Y:
    add("Oval", "Contact icon circle", oval_points(64, y, 11), fill=BLUE, stroke="Color/Paper", sw=2)
# icons (white, simple vector)
y0 = CONTACT_Y[0]   # phone
add("Rectangle", "Icon phone", rect(60.5, y0 - 6, 67.5, y0 + 6, 1.6), fill="Color/Paper")
add("Rectangle", "Icon phone screen", rect(61.8, y0 - 4.2, 66.2, y0 + 2.8), fill=BLUE)
y1 = CONTACT_Y[1]   # mail
add("Rectangle", "Icon mail", rect(58, y1 - 4.2, 70, y1 + 4.2), fill="Color/Paper")
add("GraphicLine", "Icon mail flap", [((58.6, y1 - 3.6),) * 3, ((64, y1 + 0.6),) * 3, ((69.4, y1 - 3.6),) * 3], stroke=BLUE, sw=1, closed=False)
y2 = CONTACT_Y[2]   # web
add("Oval", "Icon globe", oval_points(64, y2, 5.6), stroke="Color/Paper", sw=1.1)
add("Oval", "Icon globe meridian", oval_points(64, y2, 2.4, 5.6), stroke="Color/Paper", sw=0.9)
add("GraphicLine", "Icon globe equator", [((58.4, y2),) * 3, ((69.6, y2),) * 3], stroke="Color/Paper", sw=0.9, closed=False)
y3 = CONTACT_Y[3]   # location pin
add("Polygon", "Icon pin tail", shape_points([(60.6, y3 - 1.2, 0), (67.4, y3 - 1.2, 0), (64, y3 + 6.2, 0)]), fill="Color/Paper")
add("Oval", "Icon pin head", oval_points(64, y3 - 2.6, 4), fill="Color/Paper")
add("Oval", "Icon pin dot", oval_points(64, y3 - 2.6, 1.5), fill=BLUE)

# bottom band
add("Polygon", "Bottom blue band", shape_points([(0, 788, 0), (372, 788, 0), (352, H, 0), (0, H, 0)]), fill=BLUE)
add("Polygon", "Bottom navy stripe", shape_points([(381, 788, 0), (399, 788, 0), (379, H, 0), (361, H, 0)]), fill=NAVY)

# signature line
add("GraphicLine", "Signature line", [((448, 720),) * 3, ((570, 720),) * 3], stroke=NAVY, sw=0.75, closed=False)

# ---------- styles ----------
PSTYLES = {  # name: (font, style, size, leading, colour, justification, extra attrs)
    "LH Logo":       ("Myriad Pro", "Bold", 19, 20, "Color/Paper", "LeftAlign", {"Tracking": "20"}),
    "LH Tagline":    ("Myriad Pro", "Regular", 6.5, 9, "Color/Paper", "LeftAlign", {"Tracking": "420"}),
    "LH Name":       ("Myriad Pro", "Bold", 11, 13, NAVY, "LeftAlign", {"Tracking": "40"}),
    "LH Position":   ("Myriad Pro", "Regular", 6.5, 9, C("Text Dark"), "LeftAlign", {"Tracking": "120", "SpaceAfter": "9"}),
    "LH Details":    ("Myriad Pro", "Regular", 8.5, 12.5, C("Text Dark"), "LeftAlign", {}),
    "LH Date":       ("Myriad Pro", "Regular", 10.5, 13, NAVY, "RightAlign", {"Tracking": "40"}),
    "LH Body":       ("Myriad Pro", "Regular", 9.5, 15, C("Text Dark"), "LeftJustified", {"SpaceAfter": "9", "Hyphenation": "false"}),
    "LH Contact":    ("Myriad Pro", "Regular", 9, 11, C("Text Dark"), "LeftAlign", {}),
    "LH Signature":  ("Minion Pro", "Italic", 19, 20, NAVY, "CenterAlign", {}),
    "LH Sign Label": ("Myriad Pro", "Regular", 11.5, 13, NAVY, "CenterAlign", {}),
    "LH Sign Title": ("Myriad Pro", "Regular", 7.5, 10, BLUE, "CenterAlign", {"Tracking": "160"}),
}
CSTYLES = {"LH Accent Blue": {"FillColor": BLUE}, "LH Accent Navy Bold": {"FillColor": NAVY, "FontStyle": "Bold"}}

# ---------- stories: frames in page coords and paragraphs ----------
# a paragraph = (style, [(char_style_or_None, text), ...])
P = lambda style, *runs: (style, [r if isinstance(r, tuple) else (None, r) for r in runs])
LOREM = [
    "Lorem ipsum dolor sit amet, consectetuer adipiscing elit, sed diam nonummy nibh euismod tincidunt ut laoreet dolore magna aliquam erat volutpat. Ut wisi enim ad minim veniam, quis nostrud exerci tation ullamcorper suscipit lobortis nisl ut aliquip ex ea commodo consequat.",
    "Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie consequat, vel illum dolore eu feugiat nulla facilisis at vero eros et accumsan et iusto odio dignissim qui blandit praesent luptatum zzril delenit augue duis dolore te feugait nulla facilisi.",
    "Lorem ipsum dolor sit amet, consectetuer adipiscing elit, sed diam nonummy nibh euismod tincidunt ut laoreet dolore magna aliquam erat volutpat. Ut wisi enim ad minim veniam, quis nostrud exerci tation ullamcorper suscipit lobortis nisl ut aliquip ex ea commodo consequat.",
    "Lorem ipsum dolor sit amet, consectetuer adipiscing elit, sed diam nonummy nibh euismod tincidunt ut laoreet dolore magna aliquam erat volutpat. Ut wisi enim ad minim veniam, quis nostrud exerci tation ullamcorper suscipit lobortis nisl ut aliquip ex ea commodo.",
]
STORIES = [
    dict(name="Logo text", box=(88, 31, 360, 72), vj="CenterAlign", paras=[
        P("LH Logo", "COMPANY ", ("LH Accent Blue", "LOGO")),
        P("LH Tagline", "TAGLINE HERE")]),
    dict(name="Name and details", box=(MI + 18, 148, 340, 236), vj="TopAlign", paras=[
        P("LH Name", "JOHN ", ("LH Accent Blue", "SMITH")),
        P("LH Position", "JOB POSITION"),
        P("LH Details", ("LH Accent Blue", "A : "), "Your Street, City - Zip Code 000000"),
        P("LH Details", ("LH Accent Blue", "W : "), "www.yourwebsitename.com"),
        P("LH Details", ("LH Accent Blue", "P : "), "+91 00000 00000")]),
    dict(name="Date", box=(420, 148, W - MO, 166), vj="TopAlign", paras=[P("LH Date", "DD / MM / YY")]),
    dict(name="Letter body", box=(MI + 18, 258, W - MO, 570), vj="TopAlign", paras=[
        P("LH Body", "Dear Sir / Madam,")] + [P("LH Body", t) for t in LOREM]),
    dict(name="Contact phone", box=(84, CONTACT_Y[0] - 10, 330, CONTACT_Y[0] + 10), vj="CenterAlign", paras=[P("LH Contact", "+91 00000 00000")]),
    dict(name="Contact email", box=(84, CONTACT_Y[1] - 10, 330, CONTACT_Y[1] + 10), vj="CenterAlign", paras=[P("LH Contact", "youremail@yourcompany.com")]),
    dict(name="Contact website", box=(84, CONTACT_Y[2] - 10, 330, CONTACT_Y[2] + 10), vj="CenterAlign", paras=[P("LH Contact", "www.yourwebsitename.com")]),
    dict(name="Contact address", box=(84, CONTACT_Y[3] - 12, 330, CONTACT_Y[3] + 12), vj="CenterAlign", paras=[P("LH Contact", "123 Your Company Street, City, State - 000000")]),
    dict(name="Signature name", box=(430, 690, W - MO, 718), vj="BottomAlign", paras=[P("LH Signature", "John Smith")]),
    dict(name="Signature label", box=(430, 724, W - MO, 754), vj="TopAlign", paras=[
        P("LH Sign Label", "Signature"), P("LH Sign Title", "MANAGER")]),
]
for s in STORIES:
    s["sid"], s["fid"] = uid(), uid()

# ---------- XML writers ----------
def path_xml(pts, closed, tabs="\t\t\t\t\t\t"):
    rows = []
    for a, l, r in pts:
        A, L, R = (to_spread(*p) for p in (a, l, r))
        rows.append(f'{tabs}<PathPointType Anchor="{f(A[0])} {f(A[1])}" LeftDirection="{f(L[0])} {f(L[1])}" RightDirection="{f(R[0])} {f(R[1])}" />')
    return ("\t\t\t<Properties>\n\t\t\t\t<PathGeometry>\n\t\t\t\t\t<GeometryPathType PathOpen=\"%s\">\n\t\t\t\t\t\t<PathPointArray>\n%s\n"
            "\t\t\t\t\t\t</PathPointArray>\n\t\t\t\t\t</GeometryPathType>\n\t\t\t\t</PathGeometry>\n\t\t\t</Properties>\n") % (
        "false" if closed else "true", "\n".join("\t" + r for r in rows))

WRAP = ('\t\t\t<TextWrapPreference Inverse="false" ApplyToMasterPageOnly="false" TextWrapSide="BothSides" TextWrapMode="None">\n'
        '\t\t\t\t<Properties>\n\t\t\t\t\t<TextWrapOffset Top="0" Left="0" Bottom="0" Right="0" />\n\t\t\t\t</Properties>\n'
        '\t\t\t</TextWrapPreference>\n')
COMMON = 'ItemLayer="%s" Locked="false" Visible="true" ItemTransform="1 0 0 1 0 0"' % LAYER

def item_xml(it):
    i = uid()
    kind = it["kind"]
    ctype = ' ContentType="Unassigned"' if kind != "GraphicLine" else ' ContentType="Unassigned"'
    return (f'\t\t<{kind} Self="{i}"{ctype} StoryTitle="$ID/" Name="{escape(it["name"])}" {COMMON} '
            f'AppliedObjectStyle="ObjectStyle/$ID/[None]" FillColor="{it["fill"]}" FillTint="-1" StrokeColor="{it["stroke"]}" '
            f'StrokeWeight="{f(it["sw"])}" StrokeTint="-1" StrokeType="StrokeStyle/$ID/Solid" StrokeAlignment="CenterAlignment" '
            f'EndJoin="MiterEndJoin" EndCap="ButtEndCap" CornerRadius="0" CornerOption="None">\n'
            + path_xml(it["pts"], it["closed"]) + WRAP + f"\t\t</{kind}>\n")

def frame_xml(s):
    x0, y0, x1, y1 = s["box"]
    return (f'\t\t<TextFrame Self="{s["fid"]}" ParentStory="{s["sid"]}" PreviousTextFrame="n" NextTextFrame="n" ContentType="TextType" '
            f'Name="{escape(s["name"])}" {COMMON} AppliedObjectStyle="ObjectStyle/$ID/[Normal Text Frame]" '
            f'FillColor="Swatch/None" StrokeColor="Swatch/None" StrokeWeight="0">\n'
            + path_xml(rect(x0, y0, x1, y1), True)
            + f'\t\t\t<TextFramePreference TextColumnCount="1" TextColumnFixedWidth="{f(x1 - x0)}" TextColumnMaxWidth="0" '
              f'AutoSizingType="Off" AutoSizingReferencePoint="CenterPoint" UseMinimumHeightForAutoSizing="false" MinimumHeightForAutoSizing="0" '
              f'UseMinimumWidthForAutoSizing="false" MinimumWidthForAutoSizing="0" UseNoLineBreaksForAutoSizing="false" '
              f'VerticalJustification="{s["vj"]}" FirstBaselineOffset="AscentOffset" InsetSpacing="0 0 0 0" />\n'
            + WRAP + "\t\t</TextFrame>\n")

def story_xml(s):
    parts = []
    paras = s["paras"]
    for pi, (style, runs) in enumerate(paras):
        last_para = pi == len(paras) - 1
        rows = []
        for ri, (cs, text) in enumerate(runs):
            cstyle = "CharacterStyle/" + (cs if cs else "$ID/[No character style]")
            br = "" if (last_para or ri != len(runs) - 1) else "\n\t\t\t\t<Br />"
            rows.append(f'\t\t\t<CharacterStyleRange AppliedCharacterStyle="{cstyle}">\n\t\t\t\t<Content>{escape(text)}</Content>{br}\n\t\t\t</CharacterStyleRange>')
        parts.append(f'\t\t<ParagraphStyleRange AppliedParagraphStyle="ParagraphStyle/{style}">\n' + "\n".join(rows) + "\n\t\t</ParagraphStyleRange>")
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<idPkg:Story xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="10.0">\n'
            f'\t<Story Self="{s["sid"]}" AppliedTOCStyle="n" TrackChanges="false" StoryTitle="{escape(s["name"])}" AppliedNamedGrid="n">\n'
            '\t\t<StoryPreference OpticalMarginAlignment="false" OpticalMarginSize="12" FrameType="TextFrameType" StoryOrientation="Horizontal" StoryDirection="LeftToRightDirection" />\n'
            '\t\t<InCopyExportOption IncludeGraphicProxies="true" IncludeAllResources="false" />\n'
            + "\n".join(parts) + "\n\t</Story>\n</idPkg:Story>\n")

def pstyle_xml(name, spec):
    font, fstyle, size, lead, color, just, extra = spec
    attrs = " ".join(f'{k}="{v}"' for k, v in extra.items())
    return (f'\t\t<ParagraphStyle Self="ParagraphStyle/{name}" Name="{name}" Imported="false" NextStyle="ParagraphStyle/{name}" '
            f'KeyboardShortcut="0 0" FontStyle="{fstyle}" PointSize="{f(size)}" FillColor="{color}" Justification="{just}" '
            f'AppliedLanguage="$ID/English: USA" {attrs}>\n'
            '\t\t\t<Properties>\n\t\t\t\t<BasedOn type="string">$ID/[No paragraph style]</BasedOn>\n'
            '\t\t\t\t<PreviewColor type="enumeration">Nothing</PreviewColor>\n'
            f'\t\t\t\t<Leading type="unit">{f(lead)}</Leading>\n'
            f'\t\t\t\t<AppliedFont type="string">{font}</AppliedFont>\n'
            '\t\t\t</Properties>\n\t\t</ParagraphStyle>\n')

def cstyle_xml(name, attrs):
    a = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    return (f'\t\t<CharacterStyle Self="CharacterStyle/{name}" Imported="false" KeyboardShortcut="0 0" Name="{name}" {a}>\n'
            '\t\t\t<Properties>\n\t\t\t\t<BasedOn type="string">$ID/[No character style]</BasedOn>\n'
            '\t\t\t\t<PreviewColor type="enumeration">Nothing</PreviewColor>\n\t\t\t</Properties>\n\t\t</CharacterStyle>\n')

PAGE_PROPS = ('\t\t\t<Properties>\n\t\t\t\t<PageColor type="enumeration">UseMasterColor</PageColor>\n\t\t\t</Properties>\n'
              f'\t\t\t<MarginPreference ColumnCount="1" ColumnGutter="12" Top="{f(MT)}" Bottom="{f(MB)}" Left="{f(MI)}" Right="{f(MO)}" '
              f'ColumnDirection="Horizontal" ColumnsPositions="0 {f(W - MI - MO)}" />\n')

def page_xml(pid, name, tx, master_attrs=""):
    return (f'\t\t<Page Self="{pid}" AppliedAlternateLayout="u9b" LayoutRule="Off" SnapshotBlendingMode="IgnoreLayoutSnapshots" OptionalPage="false" '
            f'GeometricBounds="0 0 {f(H)} {f(W)}" ItemTransform="1 0 0 1 {f(tx)} {f(-H / 2)}" Name="{name}" '
            f'AppliedTrapPreset="TrapPreset/$ID/kDefaultTrapStyleName" OverrideList="" {master_attrs}TabOrder="" GridStartingPoint="TopOutside" UseMasterGrid="true">\n'
            + PAGE_PROPS + "\t\t</Page>\n")

# ---------- assemble ----------
def build():
    tmp = HERE / "_build"
    if tmp.exists():
        shutil.rmtree(tmp)
    shutil.copytree(BASE, tmp)

    # Graphic.xml: add swatches
    g = (tmp / "Resources/Graphic.xml").read_text(encoding="utf-8")
    colors = "".join(
        f'\t<Color Self="Color/{n}" Model="Process" Space="CMYK" ColorValue="{" ".join(map(str, cmyk))}" ColorOverride="Normal" '
        f'AlternateSpace="NoAlternateColor" AlternateColorValue="" Name="{n}" ColorEditable="true" ColorRemovable="true" Visible="true" SwatchCreatorID="7937" />\n'
        for n, (cmyk, _) in SWATCHES.items())
    g = g.replace('\t<Color Self="Color/C=0 M=0 Y=100 K=0"', colors + '\t<Color Self="Color/C=0 M=0 Y=100 K=0"', 1)
    (tmp / "Resources/Graphic.xml").write_text(g, encoding="utf-8")

    # Styles.xml: add styles
    st = (tmp / "Resources/Styles.xml").read_text(encoding="utf-8")
    st = st.replace("\t</RootCharacterStyleGroup>", "".join(cstyle_xml(n, a) for n, a in CSTYLES.items()) + "\t</RootCharacterStyleGroup>", 1)
    st = st.replace("\t</RootParagraphStyleGroup>", "".join(pstyle_xml(n, s) for n, s in PSTYLES.items()) + "\t</RootParagraphStyleGroup>", 1)
    (tmp / "Resources/Styles.xml").write_text(st, encoding="utf-8")

    # Preferences.xml: page size, margins, inches
    pr = (tmp / "Resources/Preferences.xml").read_text(encoding="utf-8")
    pr = re.sub(r'PageHeight="[^"]*" PageWidth="[^"]*"', f'PageHeight="{f(H)}" PageWidth="{f(W)}"', pr, count=1)
    pr = re.sub(r'(<MarginPreference ColumnCount="1" ColumnGutter="12") Top="36" Bottom="36" Left="36" Right="36"',
                rf'\1 Top="{f(MT)}" Bottom="{f(MB)}" Left="{f(MI)}" Right="{f(MO)}"', pr, count=1)
    pr = pr.replace('HorizontalMeasurementUnits="Millimeters" VerticalMeasurementUnits="Millimeters"',
                    'HorizontalMeasurementUnits="Inches" VerticalMeasurementUnits="Inches"')
    pr = pr.replace('PrintDialogMeasurementUnits="Millimeters"', 'PrintDialogMeasurementUnits="Inches"')
    (tmp / "Resources/Preferences.xml").write_text(pr, encoding="utf-8")

    # Master spread: two facing master pages at the new size
    for old in (tmp / "MasterSpreads").glob("*.xml"):
        old.unlink()
    (tmp / f"MasterSpreads/MasterSpread_{MASTER_ID}.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<idPkg:MasterSpread xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="10.0">\n'
        f'\t<MasterSpread Self="{MASTER_ID}" ItemTransform="1 0 0 1 0 0" OverriddenPageItemProps="" Name="A-Master" NamePrefix="A" BaseName="Master" ShowMasterItems="true" PageCount="2" PrimaryTextFrame="n">\n'
        '\t\t<Properties>\n\t\t\t<PageColor type="enumeration">UseMasterColor</PageColor>\n\t\t</Properties>\n'
        + page_xml("uaa", "A", -W) + page_xml("uab", "A", 0)
        + "\t</MasterSpread>\n</idPkg:MasterSpread>\n", encoding="utf-8")

    # Spread with the page and every item
    spread_id = "u2e0"
    body = "".join(item_xml(it) for it in ITEMS) + "".join(frame_xml(s) for s in STORIES)
    page = page_xml(PAGE_ID, "1", 0, f'AppliedMaster="{MASTER_ID}" MasterPageTransform="1 0 0 1 0 0" ').replace(
        "\t\t\t<Properties>\n\t\t\t\t<PageColor", '\t\t\t<Properties>\n\t\t\t\t<Descriptor type="list">\n'
        '\t\t\t\t\t<ListItem type="string"></ListItem>\n\t\t\t\t\t<ListItem type="enumeration">Arabic</ListItem>\n'
        '\t\t\t\t\t<ListItem type="boolean">true</ListItem>\n\t\t\t\t\t<ListItem type="boolean">false</ListItem>\n'
        '\t\t\t\t\t<ListItem type="long">1</ListItem>\n\t\t\t\t\t<ListItem type="string"></ListItem>\n'
        '\t\t\t\t</Descriptor>\n\t\t\t\t<PageColor', 1)
    (tmp / "Spreads").mkdir(exist_ok=True)
    (tmp / f"Spreads/Spread_{spread_id}.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<idPkg:Spread xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="10.0">\n'
        f'\t<Spread Self="{spread_id}" FlattenerOverride="Default" AllowPageShuffle="true" ItemTransform="1 0 0 1 0 0" ShowMasterItems="true" PageCount="1" BindingLocation="0" PageTransitionType="None" PageTransitionDirection="NotApplicable" PageTransitionDuration="Medium">\n'
        '\t\t<FlattenerPreference LineArtAndTextResolution="300" GradientAndMeshResolution="150" ClipComplexRegions="false" ConvertAllStrokesToOutlines="false" ConvertAllTextToOutlines="false">\n'
        '\t\t\t<Properties>\n\t\t\t\t<RasterVectorBalance type="double">50</RasterVectorBalance>\n\t\t\t</Properties>\n\t\t</FlattenerPreference>\n'
        + page + body + "\t</Spread>\n</idPkg:Spread>\n", encoding="utf-8")

    # Stories
    (tmp / "Stories").mkdir(exist_ok=True)
    for s in STORIES:
        (tmp / f'Stories/Story_{s["sid"]}.xml').write_text(story_xml(s), encoding="utf-8")

    # Backing story: empty XML structure
    (tmp / "XML/BackingStory.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<idPkg:BackingStory xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="10.0">\n'
        '\t<XmlStory Self="u83" AppliedTOCStyle="n" TrackChanges="false" StoryTitle="$ID/" AppliedNamedGrid="n">\n'
        '\t\t<ParagraphStyleRange AppliedParagraphStyle="ParagraphStyle/$ID/NormalParagraphStyle">\n'
        '\t\t\t<CharacterStyleRange AppliedCharacterStyle="CharacterStyle/$ID/[No character style]">\n'
        '\t\t\t\t<XMLElement Self="di3" MarkupTag="XMLTag/Root" />\n'
        '\t\t\t</CharacterStyleRange>\n\t\t</ParagraphStyleRange>\n\t</XmlStory>\n</idPkg:BackingStory>\n', encoding="utf-8")

    # Minimal XMP metadata
    (tmp / "META-INF/metadata.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<x:xmpmeta xmlns:x="adobe:ns:meta/">\n <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">\n'
        '  <rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmp="http://ns.adobe.com/xap/1.0/">\n'
        '   <dc:format>application/x-indesign</dc:format>\n   <xmp:CreatorTool>Letterhead template</xmp:CreatorTool>\n'
        '  </rdf:Description>\n </rdf:RDF>\n</x:xmpmeta>\n', encoding="utf-8")

    # designmap.xml
    d = (tmp / "designmap.xml").read_text(encoding="utf-8")
    story_ids = " ".join(s["sid"] for s in STORIES) + " u83"
    d = re.sub(r'StoryList="[^"]*"', f'StoryList="{story_ids}"', d, count=1)
    d = d.replace('Name="Layer 1"', 'Name="Letterhead"', 1)
    d = re.sub(r'<idPkg:MasterSpread src="[^"]*" />', f'<idPkg:MasterSpread src="MasterSpreads/MasterSpread_{MASTER_ID}.xml" />', d, count=1)
    d = re.sub(r'<idPkg:Spread src="[^"]*" />', f'<idPkg:Spread src="Spreads/Spread_{spread_id}.xml" />', d, count=1)
    d = re.sub(r'\s*<idPkg:Story src="[^"]*" />', "", d)
    d = re.sub(r'\s*<idPkg:Mapping src="[^"]*" />', "", d)
    d = d.replace('<idPkg:BackingStory src="XML/BackingStory.xml" />',
                  '<idPkg:BackingStory src="XML/BackingStory.xml" />' + "".join(
                      f'\n\t<idPkg:Story src="Stories/Story_{s["sid"]}.xml" />' for s in STORIES), 1)
    d = d.replace('PageStart="udb"', f'PageStart="{PAGE_ID}"', 1)
    d = d.replace('AlternateLayout="Personnalisées V"', 'AlternateLayout="Letter V"', 1)
    swatch_rows = "".join(f'\n\t\t<ColorGroupSwatch Self="u207ColorGroupSwatch{10 + i}" SwatchItemRef="Color/{n}" />' for i, n in enumerate(SWATCHES))
    d = d.replace('SwatchItemRef="Color/C=75 M=5 Y=100 K=0" />', 'SwatchItemRef="Color/C=75 M=5 Y=100 K=0" />' + swatch_rows, 1)
    (tmp / "designmap.xml").write_text(d, encoding="utf-8")

    # zip: mimetype first and uncompressed
    if OUT_IDML.exists():
        OUT_IDML.unlink()
    with zipfile.ZipFile(OUT_IDML, "w") as z:
        z.write(tmp / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        order = ["designmap.xml", "META-INF/container.xml", "META-INF/metadata.xml", "Resources/Graphic.xml",
                 "Resources/Fonts.xml", "Resources/Styles.xml", "Resources/Preferences.xml", "XML/Tags.xml"]
        rest = sorted(str(p.relative_to(tmp)) for p in tmp.rglob("*") if p.is_file()
                      and str(p.relative_to(tmp)) not in order + ["mimetype"])
        for name in order + rest:
            z.write(tmp / name, name, compress_type=zipfile.ZIP_DEFLATED)
    return tmp

# ---------- SVG preview from the same model ----------
def svg_path(pts, closed):
    d = "M %s %s" % (f(pts[0][0][0]), f(pts[0][0][1]))
    seq = pts[1:] + ([pts[0]] if closed else [])
    prev = pts[0]
    for p in seq:
        d += " C %s %s %s %s %s %s" % (f(prev[2][0]), f(prev[2][1]), f(p[1][0]), f(p[1][1]), f(p[0][0]), f(p[0][1]))
        prev = p
    return d + (" Z" if closed else "")

def colour(ref):
    return "none" if ref == "Swatch/None" else PREVIEW_RGB[ref.split("/", 1)[1]]

def build_svg():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="#fff"/>']
    for it in ITEMS:
        out.append(f'<path d="{svg_path(it["pts"], it["closed"])}" fill="{colour(it["fill"])}" stroke="{colour(it["stroke"])}" stroke-width="{f(it["sw"])}"/>')
    out.append(f'<foreignObject x="0" y="0" width="{W}" height="{H}"><div xmlns="http://www.w3.org/1999/xhtml" style="position:relative;width:{W}px;height:{H}px;font-family:\'Myriad Pro\',\'Source Sans 3\',\'Source Sans Pro\',Arial,sans-serif">')
    for s in STORIES:
        x0, y0, x1, y1 = s["box"]
        jc = {"TopAlign": "flex-start", "CenterAlign": "center", "BottomAlign": "flex-end"}[s["vj"]]
        out.append(f'<div style="position:absolute;left:{x0}px;top:{y0}px;width:{x1 - x0}px;height:{y1 - y0}px;display:flex;flex-direction:column;justify-content:{jc}">')
        for style, runs in s["paras"]:
            font, fstyle, size, lead, col, just, extra = PSTYLES[style]
            ta = {"LeftAlign": "left", "RightAlign": "right", "CenterAlign": "center", "LeftJustified": "justify"}[just]
            css = (f"margin:0 0 {extra.get('SpaceAfter', '0')}px;font-size:{size}px;line-height:{lead}px;text-align:{ta};"
                   f"color:{colour(col)};letter-spacing:{float(extra.get('Tracking', 0)) / 1000}em;"
                   f"font-weight:{700 if 'Bold' in fstyle else 400};font-style:{'italic' if 'Italic' in fstyle else 'normal'};"
                   + ("font-family:'Minion Pro',Georgia,serif;" if font == "Minion Pro" else ""))
            spans = "".join(f'<span style="color:{colour(CSTYLES[cs]["FillColor"])}">{escape(t)}</span>' if cs else escape(t) for cs, t in runs)
            out.append(f'<p style="{css}">{spans}</p>')
        out.append("</div>")
    out.append("</div></foreignObject></svg>")
    OUT_SVG.write_text("\n".join(out), encoding="utf-8")

if __name__ == "__main__":
    tmp = build()
    build_svg()
    print("wrote", OUT_IDML, OUT_IDML.stat().st_size, "bytes;", len(ITEMS), "shapes,", len(STORIES), "text frames")
    print("build folder", tmp)
