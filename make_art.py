"""Draws every image in the profile README. Run: python3 make_art.py (needs Pillow).

The Earth, stars and satellite are ported from Orbit() in the portfolio's Title.tsx.
Colours are its Pocket theme. Letters are Press Start 2P and VT323 (both OFL).
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).parent / "assets"

C = dict(void="#14141f", outline="#26283a", white="#ffffff", grass="#8fd16a", grassDark="#62b04c",
         water="#57a3e6", waterLight="#a8d8ff", metal="#bcc6d0", metalDark="#76828f", glow="#ffdf5a",
         ring="#33579e", panel="#4f80d9", accent="#d8433a",
         cream="#fbfaf3", border="#33385f", inner="#7fb2e0", text="#26283a", muted="#62657a", green="#1d5f2c")

PRESS = dict(A="386cc6c6fec6c600", C="3c66c0c0c0663c00", D="f8ccc6c6c6ccf800", E="fec0c0fcc0c0fe00",
             G="3e60c0cec6663e00", H="c6c6c6fec6c6c600", I="7e18181818187e00", J="0606060606c67c00",
             K="c6ccd8f0f8dcce00", L="6060606060607e00", M="c6eefed6d6c6c600", N="c6e6f6decec6c600",
             O="7cc6c6c6c6c67c00", P="fcc6c6c6fcc0c000", Q="7cc6c6c6decc7a00", R="fcc6c6cef8dcce00",
             S="7cc6c07c06c67c00", T="7e18181818181800", U="c6c6c6c6c6c67c00", V="c6c6c6ee7c381000",
             W="d6d6d6d6feee4400", X="c6c66c386cc6c600", Y="6666663c18181800")
VT = {"0": "0000000000182424666666666624181800000000", "3": "00000000003c3666061e1c0606663c3c00000000",
      "a": "00000000000000003c3c067e7e667e7e00000000", "b": "00000000006060607c7c66666666787800000000",
      "c": "00000000000000003e3e666060663e3e00000000", "d": "00000000000606063e3e664646663e3e00000000",
      "e": "00000000000000003e3e667e7e603c3e00000000", "g": "00000000000000003e3e666666663e3e061c3c00",
      "h": "00000000006060607c7e66666666666600000000", "i": "00000000001800003838181818183c7e00000000",
      "l": "00000000003818181818181818183c7e00000000", "n": "00000000000000007c7e66666666666600000000",
      "o": "00000000000000003c3c666666663c3c00000000", "p": "00000000000000007c7c666666667c7c60606000",
      "s": "00000000000000003e7c603c3c063c7c00000000", "t": "00000000003030307e7c303030301c1e00000000",
      "u": "00000000000000006666666666667e3e00000000", "v": "00000000000000006666663c3c3c181800000000",
      "y": "0000000000000000c666663c3c3c181818307000", ",": "0000000000000000000000000018181808181000"}


def text(d, s, x, y, color, px=1, font=PRESS):
    for k, ch in enumerate(s):
        if ch == " ":
            continue
        for j, row in enumerate(bytes.fromhex(font[ch])):
            for i in range(8):
                if row >> (7 - i) & 1:
                    X, Y = x + (k * 8 + i) * px, y + j * px
                    d.rectangle([X, Y, X + px - 1, Y + px - 1], fill=color)


def save(img, name, scale=2):
    img.resize((img.width * scale, img.height * scale), Image.NEAREST).save(OUT / name, optimize=True)


# ── banner ──────────────────────────────────────────────────────────────

FRAMES, MS = 200, 120
W, H = 212, 105            # Earth pixels
R, CX, CY = 34, W // 2, 41
UNIT = 2                   # one Earth pixel = 2 units, one name pixel = 3 units
NAMES = list(C)
IDX = {n: i for i, n in enumerate(NAMES)}


def hash01(x, y):
    h = (x * 374761393 + y * 668265263) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return (h ^ (h >> 16)) / 4294967296


def land(lon, lat):
    return (math.sin(lon * 2 + 1.3) * math.cos(lat * 2.2) + 0.55 * math.sin(lon * 5 + lat * 3 + 2)
            + 0.35 * math.cos(lon * 9 - lat * 4)) > 0.55


def cloud(lon, lat):
    return math.sin(lon * 6 + lat * 9) + math.sin(lon * 3 - lat * 5 + 1) > 1.3


def frame(n):
    turn = 2 * math.pi * n / FRAMES     # exactly one turn, so the GIF loops with no jump
    im = Image.new("P", (W, H), IDX["void"])
    pal = [int(C[k][i:i + 2], 16) for k in NAMES for i in (1, 3, 5)]
    im.putpalette(pal)
    d = ImageDraw.Draw(im)
    for i in range(140):
        on = math.sin(turn * 10 + i) > 0.7
        x, y = int(hash01(i, 1) * W), int(hash01(i, 2) * H)
        if not (12 < x < 200 and 84 < y < 100):     # keep stars off the name
            d.point((x, y), IDX["white" if on else "metalDark"])
    for y in range(-R, R + 1):
        for x in range(-R, R + 1):
            if x * x + y * y > R * R:
                continue
            nx, ny = x / R, y / R
            nz = math.sqrt(max(0, 1 - nx * nx - ny * ny))
            lat, lon = math.asin(ny), math.atan2(nx, nz) + turn
            light = -nx * 0.55 - ny * 0.35 + nz * 0.75
            if land(lon, lat):
                col = "grass" if light > 0.45 else "grassDark"
            else:
                col = "waterLight" if light > 0.5 else "water"
            # clouds drift 2/3 of a turn faster than the land (their pattern repeats every 1/3)
            if abs(lat) > 1.2 or cloud(lon + turn * 2 / 3, lat):
                col = "white"
            if light < 0.05:
                col = "metalDark" if col == "white" else "outline"
            d.point((CX + x, CY + y), IDX[col])
    for a in range(0, 360, 2):
        r = math.radians(a)
        d.point((round(CX + math.cos(r) * (R + 1)), round(CY + math.sin(r) * (R + 1))), IDX["ring"])
    sa = turn * 2
    sx, sy = round(CX + math.cos(sa) * R * 1.6), round(CY + math.sin(sa) * R * 0.45)
    if math.sin(sa) > -0.2 or abs(sx - CX) > R:
        d.rectangle([sx - 3, sy, sx - 2, sy], fill=IDX["panel"])
        d.rectangle([sx + 2, sy, sx + 3, sy], fill=IDX["panel"])
        d.rectangle([sx - 1, sy - 1, sx + 1, sy + 1], fill=IDX["metal"])
        d.point((sx, sy - 2), IDX["glow"])

    im = im.resize((W * UNIT, H * UNIT), Image.NEAREST)
    d = ImageDraw.Draw(im)
    name = "AAKASH RAJPUT"
    x, y = (W * UNIT - len(name) * 24 + 3) // 2, 172
    text(d, name, x + 2, y + 2, IDX["accent"], 3)
    text(d, name, x, y, IDX["white"], 3)
    if n % 10 < 5:
        for sx in (x - 24, x + len(name) * 24 + 19):
            sy = y + 11
            d.rectangle([sx - 1, sy - 7, sx + 1, sy + 7], fill=IDX["glow"])
            d.rectangle([sx - 7, sy - 1, sx + 7, sy + 1], fill=IDX["glow"])
            d.rectangle([sx - 3, sy - 3, sx + 3, sy + 3], fill=IDX["glow"])
    return im


def banner(scale):
    fs = [frame(n) for n in range(FRAMES)]
    fs = [f.resize((f.width * scale, f.height * scale), Image.NEAREST) for f in fs]
    fs[0].save(OUT / "title.gif", save_all=True, append_images=fs[1:], duration=MS, loop=0, optimize=False)


# ── menu buttons, section signs, quest badges ───────────────────────────

def button(name, label, hint, cursor=False):
    w, h = 246, 76
    im = Image.new("RGBA", (w + 4, h + 4))
    d = ImageDraw.Draw(im)
    d.rectangle([4, 4, w + 3, h + 3], fill="#00000060")
    for inset, col in ((0, "border"), (4, "cream"), (7, "inner"), (9, "cream")):
        d.rectangle([inset, inset, w - 1 - inset, h - 1 - inset], fill=C[col])
    text(d, label, 42, 20, C["text"], 2)
    text(d, hint, 42, 41, C["muted"], 1, VT)
    if cursor:
        for i in range(7):
            d.rectangle([19, 20 + i, 19 + min(i, 12 - i) * 2 + 1, 20 + i], fill=C["accent"])
            d.rectangle([19, 32 - i, 19 + min(i, 12 - i) * 2 + 1, 32 - i], fill=C["accent"])
    save(im, name)


def sign(name, label, fill, ink, px, pad, edge, scale=2):
    w, h = len(label) * 8 * px - px + 2 * (pad + edge), 7 * px + 2 * (pad + edge)
    im = Image.new("RGB", (w, h), C["border"])
    d = ImageDraw.Draw(im)
    d.rectangle([edge, edge, w - 1 - edge, h - 1 - edge], fill=C[fill])
    text(d, label, edge + pad, edge + pad, C[ink], px)
    save(im, name, scale)
    print(name, im.width * scale // 2, "css px wide")


button("quick-view.png", "QUICK VIEW", "one page, 30 seconds", cursor=True)
button("explore.png", "EXPLORE", "visit the lab and house")
button("email.png", "EMAIL", "say hello")
sign("quest-log.png", "QUEST LOG", "accent", "white", 2, 8, 3)
sign("working-on.png", "WORKING ON", "accent", "white", 2, 8, 3)
sign("past-projects.png", "PAST PROJECTS", "accent", "white", 2, 8, 3)
sign("silver-medal.png", "SILVER MEDAL", "metal", "text", 3, 9, 3, scale=1)
sign("cleared.png", "CLEARED", "green", "white", 3, 9, 3, scale=1)
sign("active.png", "ACTIVE", "glow", "text", 3, 9, 3, scale=1)
banner(2)
