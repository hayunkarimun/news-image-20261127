#!/usr/bin/env python3
"""Render the GLOBAL WIRE front page for 27 November 2026 (local only; PIL is NOT used by main.py)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (27, 42, 74)
RED = (179, 39, 30)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (180, 175, 160)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_mast = ImageFont.truetype(SERIF_B, 92)
f_date = ImageFont.truetype(SANS_B, 28)
f_kicker = ImageFont.truetype(SANS_B, 26)
f_head = ImageFont.truetype(SERIF_B, 34)
f_body = ImageFont.truetype(SANS, 25)
f_foot = ImageFont.truetype(SANS_B, 24)


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y + font.size + 4


# ---- Masthead ----
center(18, "GLOBAL WIRE", f_mast, INK)
d.line([(40, 128), (984, 128)], fill=INK, width=4)
center(140, "FRIDAY, 27 NOVEMBER 2026  •  WORLD NEWS", f_date, RED)
d.line([(40, 182), (984, 182)], fill=LINE, width=2)

# ---- Story cards, 2x2 grid ----
GX, GY, CW, CH, GAP = 24, 200, 476, 372, 24


def icon_gaza(x, y, s):
    # skyline + burst
    d.rectangle([x, y + s * 0.45, x + s, y + s], fill=INK)
    for bx, bw, bh in [(0.05, 0.18, 0.45), (0.28, 0.16, 0.62), (0.48, 0.2, 0.38), (0.72, 0.16, 0.55)]:
        d.rectangle([x + s * bx, y + s * (1 - bh - 0.1), x + s * (bx + bw), y + s * 0.9], fill=(60, 70, 95))
    cx, cy, r = x + s * 0.78, y + s * 0.22, s * 0.2
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(232, 164, 32))


def icon_storm(x, y, s):
    d.ellipse([x + s * 0.08, y + s * 0.28, x + s * 0.55, y + s * 0.62], fill=(70, 85, 110))
    d.ellipse([x + s * 0.38, y + s * 0.18, x + s * 0.85, y + s * 0.58], fill=(90, 105, 130))
    d.ellipse([x + s * 0.2, y + s * 0.4, x + s * 0.68, y + s * 0.7], fill=(60, 72, 95))
    bolt = [(x + s * 0.52, y + s * 0.6), (x + s * 0.38, y + s * 0.92), (x + s * 0.5, y + s * 0.92),
            (x + s * 0.44, y + s * 1.05), (x + s * 0.62, y + s * 0.68), (x + s * 0.5, y + s * 0.68)]
    d.polygon(bolt, fill=(232, 164, 32))


def icon_virus(x, y, s):
    import math
    cx, cy, r = x + s / 2, y + s / 2, s * 0.28
    for i in range(10):
        ang = 2 * math.pi * i / 10
        d.line([(cx + r * math.cos(ang), cy + r * math.sin(ang)),
                (cx + (r + s * 0.14) * math.cos(ang), cy + (r + s * 0.14) * math.sin(ang))],
               fill=RED, width=6)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    for dx, dy in [(-0.1, -0.08), (0.12, 0.05), (-0.02, 0.14)]:
        d.ellipse([cx + s * dx - 5, cy + s * dy - 5, cx + s * dx + 5, cy + s * dy + 5], fill=(255, 255, 255))


def icon_sat(x, y, s):
    d.ellipse([x + s * 0.05, y + s * 0.08, x + s * 0.95, y + s * 0.92], outline=(120, 130, 150), width=4)
    d.rectangle([x + s * 0.08, y + s * 0.42, x + s * 0.34, y + s * 0.58], fill=(40, 80, 160))
    d.rectangle([x + s * 0.66, y + s * 0.42, x + s * 0.92, y + s * 0.58], fill=(40, 80, 160))
    d.rectangle([x + s * 0.40, y + s * 0.38, x + s * 0.60, y + s * 0.62], fill=INK)
    d.ellipse([x + s * 0.47, y + s * 0.30, x + s * 0.53, y + s * 0.36], fill=(232, 164, 32))


STORIES = [
    ("GAZA", "Strikes kill 10 in Gaza, including a senior Hamas official",
     "Israeli strikes kill 10 Palestinians, among them senior Hamas official Khaled Abu Nada in Deir al-Balah.",
     icon_gaza, (179, 39, 30)),
    ("UNITED STATES", "Storms cut power for hundreds of thousands",
     "Thanksgiving storms across the eastern US leave hundreds of thousands of homes without power.",
     icon_storm, (70, 85, 110)),
    ("CONGO", "Ebola outbreak passes 12,000 cases",
     "Congo's Ebola outbreak reaches 12,021 infections and 5,904 deaths — the second-largest on record.",
     icon_virus, (179, 39, 30)),
    ("SPACE", "FCC clears SpaceX orbital data centres",
     "US regulators approve SpaceX's Starmind plan for up to one million AI data centres in orbit by 2040.",
     icon_sat, (40, 80, 160)),
]

for i, (kicker, head, body, icon, accent) in enumerate(STORIES):
    cx = GX + (i % 2) * (CW + GAP)
    cy = GY + (i // 2) * (CH + GAP)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=CARD, outline=LINE, width=2)
    d.rectangle([cx, cy, cx + CW, cy + 6], fill=accent)
    icon(cx + 18, cy + 22, 92)
    d.text((cx + 128, cy + 30), kicker, font=f_kicker, fill=accent)
    y = cy + 128
    for ln in wrap(d, head, f_head, CW - 36):
        d.text((cx + 18, y), ln, font=f_head, fill=INK)
        y += 40
    y += 8
    max_body = (cy + CH - 14 - y) // 32
    for ln in wrap(d, body, f_body, CW - 36)[:max_body]:
        d.text((cx + 18, y), ln, font=f_body, fill=(40, 40, 40))
        y += 32

# ---- Footer ----
d.line([(40, 976), (984, 976)], fill=LINE, width=2)
center(986, "GLOBAL WIRE  •  27 NOVEMBER 2026", f_foot, GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
