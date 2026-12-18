"""Sites에서 받은 그림(_수집/img)과 Research 시안 그림을 public/img로 정리한다 (2026-12-18)."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_수집" / "img"
MOCK = ROOT.parent / "Research_페이지" / "시안" / "img"
OUT = ROOT / "public" / "img"

MAP = {
    "home_01": "home/banner1", "home_02": "home/banner2",
    "home_03": "home/pub_keldysh", "home_04": "home/pub_mithrene",
    "prof-soohyung-park_01": "prof/park",
    "people_01": "people/soohyung_park", "people_02": "people/seunghwan_kim",
    "people_03": "people/aelim_ha", "people_04": "people/eunki_yoon",
    "people_05": "people/seunghan_hong", "people_06": "people/sooyeon_pak",
    "people_07": "people/ahyoung_kim", "people_08": "people/geon_sim",
    "people_09": "people/habin_kang", "people_10": "people/dongguen_shin",
    "people_11": "people/wonsik_kim", "people_12": "people/mina_lim",
    "people_13": "people/namhee_kwon", "people_14": "people/kitae_kim",
    "people_15": "people/kist_group",
    "project_01": "project/nrf_jsps", "project_02": "project/samsung", "project_03": "project/nrf",
}

def save(im, dst, maxw=1600, logo=False):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    if logo:
        im.save(dst.with_suffix(".png"), optimize=True)
    else:
        im.convert("RGB").save(dst.with_suffix(".jpg"), quality=86, optimize=True)

for src, dst in MAP.items():
    im = Image.open(SRC / f"{src}.png")
    save(im, OUT / dst, logo=dst.startswith("project/"))
for f in MOCK.glob("*.jpg"):
    im = Image.open(f)
    if f.stem == "arpes":  # remove the panel letters "c" and "d" (2026-12-18 user request)
        from PIL import ImageDraw
        im = im.convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 34, 38), fill="white")
        d.rectangle((554, 0, 598, 38), fill="white")
    if f.stem == "topic3":  # drop the "AI" monitor on the left and re-center the rest (2026-12-18 user request)
        im = im.convert("RGB")
        x0, x1, y1 = 186, 824, 338
        part = im.crop((x0, 0, x1, y1))
        from PIL import ImageDraw
        ImageDraw.Draw(im).rectangle((8, 0, x1, y1), fill=(254, 254, 254))
        im.paste(part, (8 + (x1 - 8 - (x1 - x0)) // 2, 0))
    if f.stem == "oled":  # remove the panel letter "(a)" (2026-12-18 user request)
        from PIL import ImageDraw
        im = im.convert("RGB")
        ImageDraw.Draw(im).rectangle((15, 15, 62, 47), fill="white")
    save(im, OUT / "research" / f.stem)
import subprocess, sys
subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "split_toolbox.py")], check=True)
subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "make_tool_impedance.py")], check=True)  # card 9 replaced
print(sum(1 for _ in OUT.rglob("*.*")), "files")

# Trim white margins of the "Latest from the lab" images (2026-12-18 user request)
from PIL import ImageChops
for name in ["pub_keldysh", "pub_mithrene"]:
    p = ROOT / "public" / "img" / "home" / f"{name}.jpg"
    im = Image.open(p).convert("RGB")
    mask = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 18 else 0)
    x0, y0, x1, y1 = mask.getbbox()
    pad = 6
    im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad))).save(p, quality=92)

# Richer colour for the two home banners (2026-12-18 user request: colours looked washed out)
from PIL import ImageEnhance
for name in ["banner1", "banner2"]:
    p = ROOT / "public" / "img" / "home" / f"{name}.jpg"
    im = Image.open(p).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.45)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im.save(p, quality=92)
