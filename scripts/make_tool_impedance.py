"""Draw toolbox card 9 (impedance spectroscopy) in the style of the other toolbox panels (2026-12-18)."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public/img/research/tools/t09.jpg"
S = 4                      # draw at 4x, then downsample
W, H = 250, 303
F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, int(size * S))

ORANGE = (240, 138, 85)
ORANGE_L = (240, 178, 140)
INK = (40, 40, 48)
GRAY = (90, 90, 100)
AX = (70, 70, 80)
BLUE = (70, 120, 200)

im = Image.new("RGB", (W * S, H * S), (255, 253, 252))
d = ImageDraw.Draw(im)
def P(x, y): return (x * S, y * S)
def line(pts, fill, w=1.3): d.line([P(*p) for p in pts], fill=fill, width=max(1, int(w * S)), joint="curve")
def arrow_axis(x0, y0, x1, y1):
    line([(x0, y0), (x1, y1)], AX, 1.1)
    ang = math.atan2(y1 - y0, x1 - x0); a = 6
    pts = [(x1, y1), (x1 - a * math.cos(ang - 0.45), y1 - a * math.sin(ang - 0.45)), (x1 - a * math.cos(ang + 0.45), y1 - a * math.sin(ang + 0.45))]
    d.polygon([P(*p) for p in pts], fill=AX)
def text(xy, s, f, fill, anchor="la"): d.text(P(*xy), s, font=f, fill=fill, anchor=anchor)

# header
d.ellipse([P(4, 4), P(37, 37)], fill=ORANGE_L)
text((20.5, 21), "9", font("segoeuisl.ttf", 22), (255, 255, 255), "mm")
text((46, 9), "Impedance spectroscopy", font("segoeui.ttf", 14.2), INK)
text((46, 31), "Charge transport & interfaces", font("segoeui.ttf", 10.6), GRAY)

# --- Nyquist plot (top left) ---
ox, oy = 24, 150
arrow_axis(ox, oy, ox, 70); arrow_axis(ox, oy, 132, oy)
text((ox + 4, 62), "−Z''", font("segoeui.ttf", 9.5), AX, "lb")
text((126, oy + 3), "Z'", font("segoeui.ttf", 9.5), AX, "ra")
cx, r = 72, 38
arc = [(cx + r * math.cos(t), oy - 2 - r * math.sin(t)) for t in [math.pi * i / 60 for i in range(61)]]
line(arc, ORANGE, 1.6)
line([(cx + r, oy - 2), (cx + r + 6, oy - 10), (cx + r + 14, oy - 22)], ORANGE, 1.6)  # diffusion tail
for i in range(0, 61, 6):
    x, y = arc[i]; d.ellipse([P(x - 2.1, y - 2.1), P(x + 2.1, y + 2.1)], fill=(255, 255, 255), outline=ORANGE, width=int(1.1 * S))
line([(cx, oy - 2), (cx, oy - 2 - r)], (200, 200, 210), 0.8)
text((cx + 3, oy - 2 - r / 2), "ω", font("segoeuii.ttf", 9), GRAY, "lm")

# --- Bode plot (top right) ---
bx, by = 150, 150
arrow_axis(bx, by, bx, 70); arrow_axis(bx, by, 240, by)
text((bx + 4, 62), "|Z|, θ", font("segoeui.ttf", 9.5), AX, "lb")
text((238, by + 3), "log f", font("segoeui.ttf", 9.5), AX, "ra")
mag = [(bx + 4 + t, 86 + 40 / (1 + math.exp(-(t - 40) / 7))) for t in range(0, 84, 2)]
line(mag, BLUE, 1.6)
ph = [(bx + 4 + t, 140 - 32 * math.exp(-((t - 40) / 14) ** 2)) for t in range(0, 84, 2)]
line(ph, ORANGE, 1.4)
text((236, 132), "θ", font("segoeuii.ttf", 9), ORANGE, "ra")

# --- equivalent circuit (bottom) ---
y0 = 222
line([(22, y0), (48, y0)], AX, 1.3)
d.rectangle([P(48, y0 - 6), P(78, y0 + 6)], outline=AX, width=int(1.3 * S), fill=(255, 255, 255))
text((63, y0 - 9), "Rs", font("segoeui.ttf", 9), GRAY, "mb")
line([(78, y0), (100, y0)], AX, 1.3)
line([(100, y0 - 20), (100, y0 + 20)], AX, 1.3)
line([(170, y0 - 20), (170, y0 + 20)], AX, 1.3)
line([(100, y0 - 20), (120, y0 - 20)], AX, 1.3)
d.rectangle([P(120, y0 - 26), P(150, y0 - 14)], outline=ORANGE, width=int(1.3 * S), fill=(255, 255, 255))
line([(150, y0 - 20), (170, y0 - 20)], AX, 1.3)
text((135, y0 - 29), "Rct", font("segoeui.ttf", 9), ORANGE, "mb")
line([(100, y0 + 20), (131, y0 + 20)], AX, 1.3)
line([(131, y0 + 12), (131, y0 + 28)], BLUE, 1.6); line([(139, y0 + 12), (139, y0 + 28)], BLUE, 1.6)
line([(139, y0 + 20), (170, y0 + 20)], AX, 1.3)
text((135, y0 + 31), "C", font("segoeui.ttf", 9), BLUE, "ma")
line([(170, y0), (228, y0)], AX, 1.3)
for x in (22, 228): d.ellipse([P(x - 2.4, y0 - 2.4), P(x + 2.4, y0 + 2.4)], fill=AX)

# labels
lab = font("segoeui.ttf", 11.5)
text((78, 170), "Nyquist", lab, ORANGE, "mm")
text((195, 170), "Bode", lab, ORANGE, "mm")
text((125, 285), "Equivalent circuit", lab, ORANGE, "mm")

im = im.resize((W, H), Image.LANCZOS)
im.save(OUT, quality=92)
print("saved", OUT, im.size)
