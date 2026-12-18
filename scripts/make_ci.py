"""APSL lab CI (logo mark) — hexagon of 6 atoms, from the old APS-NE logo.

Chosen 2026-12-18: "R1" = T3 thin version, pointy top, no rotation.
Colours match the CV (01_이력서/CV_Soohyung Park_Eng.html): gold #A88A4E, navy #14284B, light gold #F3EEE3.

Writes to D:/02_개인자료/09_홈페이지/APSL_CI/:
  svg/  vector SVG of every variant
  pdf/  vector PDF of every variant (for Illustrator, PowerPoint, Word, print)
  png/  PNG 64–2048 px (transparent where the variant has no tile)
  favicon/  favicon.svg, favicon.ico (16/32/48), apple-touch-icon.png (180)
Run:  python -I scripts/make_ci.py
"""
import io, math, shutil
from pathlib import Path
import pymupdf
from PIL import Image

OUT = Path(r"D:/02_개인자료/09_홈페이지/APSL_CI")
SITE = Path(__file__).resolve().parents[1]

GOLD, NAVY, TILE, WHITE, BLACK = "#A88A4E", "#14284B", "#F3EEE3", "#FFFFFF", "#000000"
R, ATOM, SW = 9.6, 2.5, 1.2          # ring radius, atom radius, stroke (viewBox 32)

pts = [(16 + R * math.cos(math.radians(-90 + 60 * k)), 16 + R * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]


def mark(colour):
    """Bonds stop at the atom edge, so the atoms are hollow on any background (works without a tile)."""
    bonds = []
    for i in range(6):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % 6]
        L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
        bonds.append(f'<line x1="{x0 + ux * ATOM:.3f}" y1="{y0 + uy * ATOM:.3f}" x2="{x1 - ux * ATOM:.3f}" y2="{y1 - uy * ATOM:.3f}"/>')
    atoms = "".join(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{ATOM}"/>' for x, y in pts)
    return (f'<g fill="none" stroke="{colour}" stroke-width="{SW}" stroke-linecap="butt">'
            + "".join(bonds) + atoms + "</g>")


def svg(inner, box="0 0 32 32"):
    w, h = (float(v) for v in box.split()[2:])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" '
            f'width="{512 * w / max(w, h):.0f}" height="{512 * h / max(w, h):.0f}">{inner}</svg>\n')


tile = lambda fill: f'<rect width="32" height="32" rx="8" fill="{fill}"/>'
TIGHT = "4.2 2.9 23.6 26.2"   # mark only, cropped close (atoms reach 3.3–28.7 vertically, 4.6–27.4 across)

variants = {
    "APSL_logo_tile":                svg(tile(TILE) + mark(GOLD)),          # = site favicon
    "APSL_logo_tile_navy":           svg(tile(NAVY) + mark(GOLD)),          # dark tile version
    "APSL_logo_gold_transparent":    svg(mark(GOLD)),
    "APSL_logo_navy_transparent":    svg(mark(NAVY)),
    "APSL_logo_white_transparent":   svg(mark(WHITE)),                      # for dark backgrounds / photos
    "APSL_logo_black_transparent":   svg(mark(BLACK)),                      # one-colour print
    "APSL_logo_gold_transparent_tight": svg(mark(GOLD), TIGHT),
    "APSL_logo_navy_transparent_tight": svg(mark(NAVY), TIGHT),
}

for d in ("svg", "pdf", "png", "favicon"):
    (OUT / d).mkdir(parents=True, exist_ok=True)

for name, text in variants.items():
    (OUT / "svg" / f"{name}.svg").write_text(text, encoding="utf-8")
    doc = pymupdf.open(stream=text.encode(), filetype="svg")
    (OUT / "pdf" / f"{name}.pdf").write_bytes(doc.convert_to_pdf())
    page = doc[0]
    for px in (64, 256, 512, 1024, 2048):
        z = px / max(page.rect.width, page.rect.height)
        page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True).save(OUT / "png" / f"{name}_{px}.png")

# favicon set (from the tile version)
fav = variants["APSL_logo_tile"]
(OUT / "favicon" / "favicon.svg").write_text(fav, encoding="utf-8")
page = pymupdf.open(stream=fav.encode(), filetype="svg")[0]
def raster(px):
    z = px / page.rect.width
    return Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True).tobytes("png")))
raster(256).save(OUT / "favicon" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
raster(180).save(OUT / "favicon" / "apple-touch-icon.png")

# keep the website in step
shutil.copy(OUT / "favicon" / "favicon.svg", SITE / "public" / "favicon.svg")
shutil.copy(OUT / "favicon" / "favicon.ico", SITE / "public" / "favicon.ico")
shutil.copy(OUT / "favicon" / "apple-touch-icon.png", SITE / "public" / "apple-touch-icon.png")
print("done:", OUT)
