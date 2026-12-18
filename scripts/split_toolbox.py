"""Cut the 10-panel toolbox figure into one image per technique (2026-12-18)."""
from pathlib import Path
from PIL import Image
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
src = Image.open(ROOT / "public/img/research/toolbox.jpg").convert("RGB")
out = ROOT / "public/img/research/tools"
out.mkdir(parents=True, exist_ok=True)
a = np.asarray(src).astype(int)
ink = (255 * 3 - a.sum(2)) > 45          # anything not near-white

boxes = [(0, 0, 246, 318), (246, 0, 563, 318), (563, 0, 828, 318), (828, 0, 1103, 318), (1103, 0, 1400, 318),
         (0, 328, 246, 661), (246, 328, 551, 661), (551, 328, 845, 661), (845, 328, 1108, 661)]  # card 10 (BET / PXRD / H2 sorption) removed 2026-12-18

def inner(x0, y0, x1, y1):
    m = ink[y0:y1, x0:x1]
    h, w = m.shape
    cols = m.sum(0) > 0.5 * h
    rows = m.sum(1) > 0.5 * w
    E = 22  # borders sit within this many pixels of each edge
    cx = np.where(cols)[0]; ry = np.where(rows)[0]
    l = cx[cx < E].max() + 1 if (cx < E).any() else 0
    r = cx[cx > w - E].min() if (cx > w - E).any() else w
    t = ry[ry < E].max() + 1 if (ry < E).any() else 0
    b = ry[ry > h - E].min() if (ry > h - E).any() else h
    pad = 6
    return (x0 + l + pad, y0 + t + pad, x0 + r - pad, y0 + b - pad)

for i, bx in enumerate(boxes, 1):
    c = inner(*bx)
    im = src.crop(c)
    im.save(out / f"t{i:02d}.jpg", quality=90)
    print(i, c, im.size)
