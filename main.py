# SPDX-License-Identifier: MIT
"""Shiba Barista Latte Art Sprint.

Draws one original picture with Pillow only: a focused Shiba Inu barista
in a teal apron and headband, tongue out in concentration, pouring a thin
stream of steamed milk from a steel pitcher into a big ceramic cup. The
latte art blooming in the foam is a tiny Shiba face. Writes
/output/entry.png (1024x1024, under the 1 MiB gate).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample factor; everything is authored in 1024-space
W = 1024

img = Image.new("RGB", (W * S, W * S), (247, 231, 205))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **kw)


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def line(pts, fill, width=4):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width=4):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def font(size):
    try:
        return ImageFont.load_default(size=sc(size))
    except TypeError:
        return ImageFont.load_default()


def text(x, y, s, size, fill, anchor="mm"):
    d.text((sc(x), sc(y)), s, font=font(size), fill=fill, anchor=anchor)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------- cafe wall ----------
for y in range(W):
    c = lerp((252, 238, 214), (244, 205, 158), y / W)
    d.line([(0, sc(y)), (sc(W), sc(y))], fill=c, width=S)
# wallpaper dots
rng = random.Random(7)
for _ in range(260):
    x, y = rng.uniform(0, W), rng.uniform(0, 760)
    r = rng.uniform(2, 5)
    ell(x - r, y - r, x + r, y + r, fill=(238, 196, 140, 90))

# arched window, left
rrect(48, 84, 352, 540, 150, fill=(255, 250, 238), outline=(146, 96, 58), width=sc(10))
rrect(70, 106, 330, 518, 128, fill=(186, 226, 232))
ell(96, 140, 196, 240, fill=(255, 214, 110))  # morning sun
for cx, cy, cw in [(150, 300, 150), (250, 210, 120), (120, 420, 170)]:
    ell(cx - cw / 2, cy - 26, cx + cw / 2, cy + 26, fill=(255, 255, 255, 215))
    ell(cx - cw / 3, cy - 44, cx + cw / 3, cy + 20, fill=(255, 255, 255, 215))
line([(200, 112), (200, 512)], (146, 96, 58), 8)
line([(74, 330), (326, 330)], (146, 96, 58), 8)
# striped awning over the window
for i in range(8):
    x0 = 40 + i * 40
    poly([(x0, 66), (x0 + 40, 66), (x0 + 30, 118), (x0 + 10, 118)],
         fill=(206, 84, 66) if i % 2 == 0 else (255, 244, 222))

# menu board, right
rrect(688, 70, 976, 318, 18, fill=(47, 74, 66), outline=(120, 78, 46), width=sc(10))
text(832, 112, "SHIBA CAFE", 34, (255, 226, 160))
line([(724, 142), (940, 142)], (255, 226, 160), 3)
for i, (item, price) in enumerate([("latte art", "5"), ("puppuccino", "3"),
                                   ("croissant", "4"), ("extra foam", "1")]):
    y = 176 + i * 36
    text(724, y, item, 24, (240, 244, 230), anchor="lm")
    text(940, y, price, 24, (255, 226, 160), anchor="rm")

# hanging lamps
for lx in (430, 610):
    line([(lx, 0), (lx, 92)], (90, 62, 40), 5)
    poly([(lx - 52, 150), (lx + 52, 150), (lx + 24, 92), (lx - 24, 92)], fill=(38, 110, 104))
    ell(lx - 20, 140, lx + 20, 176, fill=(255, 214, 120))
    ell(lx - 90, 120, lx + 90, 300, fill=(255, 220, 140, 46))

# bunting across the top
cols = [(206, 84, 66), (240, 170, 60), (38, 128, 116), (244, 130, 150)]
for i in range(16):
    x = 16 + i * 64
    y = 26 + 18 * math.sin(i / 15 * math.pi)
    poly([(x, y), (x + 44, y + 4), (x + 22, y + 52)], fill=cols[i % 4])

# shelf with cups, mid right
rrect(690, 430, 980, 448, 6, fill=(146, 96, 58))
for i, cc in enumerate([(206, 84, 66), (240, 170, 60), (38, 128, 116), (120, 90, 170)]):
    x = 716 + i * 66
    rrect(x, 392, x + 44, 432, 8, fill=cc)
    arc(x + 38, 400, x + 60, 426, 270, 90, cc, 6)

# ---------- the Shiba ----------
CX = 420  # head centre x
# tail curl peeking behind, right of body
arc(560, 560, 700, 700, 300, 140, (222, 140, 62), 34)
arc(585, 585, 675, 675, 300, 140, (252, 240, 220), 20)

# torso: white shirt + teal apron
poly([(CX - 190, 860), (CX - 150, 590), (CX + 150, 590), (CX + 190, 860)], fill=(255, 251, 242))
poly([(CX - 138, 860), (CX - 108, 612), (CX + 108, 612), (CX + 138, 860)], fill=(32, 116, 108))
line([(CX - 108, 612), (CX - 62, 540)], (32, 116, 108), 22)   # apron straps
line([(CX + 108, 612), (CX + 62, 540)], (32, 116, 108), 22)
rrect(CX - 70, 742, CX + 70, 826, 14, outline=(255, 226, 160), width=sc(5))  # pocket
ell(CX - 26, 764, CX + 26, 800, fill=(255, 226, 160))  # paw print on pocket
for dx, dy in [(-30, 756), (-10, 748), (12, 748), (30, 758)]:
    ell(CX + dx - 9, dy - 9, CX + dx + 9, dy + 9, fill=(255, 226, 160))
# name tag
rrect(CX + 52, 648, CX + 128, 684, 8, fill=(255, 244, 214), outline=(146, 96, 58), width=sc(3))
text(CX + 90, 667, "MAME", 22, (120, 70, 40))
# bow tie, below the chin on the apron bib
poly([(CX, 646), (CX - 58, 620), (CX - 58, 672)], fill=(206, 84, 66))
poly([(CX, 646), (CX + 58, 620), (CX + 58, 672)], fill=(206, 84, 66))
ell(CX - 14, 632, CX + 14, 660, fill=(168, 58, 44))

# ears (behind head)
for sgn in (-1, 1):
    ex = CX + sgn * 150
    poly([(ex - 78, 330), (ex + sgn * 34, 128), (ex + 82, 316)], fill=(222, 140, 62))
    poly([(ex - 44, 312), (ex + sgn * 26, 178), (ex + 52, 300)], fill=(250, 196, 170))

# head
ell(CX - 215, 205, CX + 215, 615, fill=(233, 152, 74))
# cream cheeks / muzzle mask
ell(CX - 168, 372, CX + 168, 612, fill=(253, 241, 220))
ell(CX - 215, 330, CX - 60, 560, fill=(253, 241, 220))
ell(CX + 60, 330, CX + 215, 560, fill=(253, 241, 220))
ell(CX - 120, 235, CX + 120, 430, fill=(233, 152, 74))  # orange crown back over mask
# small cream diamond on the crown, between the brow dots
poly([(CX, 262), (CX + 20, 306), (CX, 352), (CX - 20, 306)], fill=(253, 241, 220))

# teal headband with paw print, ears poking above it
arc(CX - 222, 180, CX + 222, 520, 195, 345, (32, 116, 108), 44)
ell(CX - 24, 196, CX + 24, 232, fill=(255, 226, 160))
for dx, dy in [(-34, 200), (-12, 190), (12, 190), (34, 202)]:
    ell(CX + dx - 8, dy - 8, CX + dx + 8, dy + 8, fill=(255, 226, 160))
# headband knot tails, left side
poly([(CX - 205, 300), (CX - 262, 392), (CX - 196, 398)], fill=(38, 128, 116))
poly([(CX - 196, 330), (CX - 238, 436), (CX - 178, 420)], fill=(28, 100, 94))

# focused face: brows angled down toward the pour (right)
line([(CX - 138, 392), (CX - 52, 416)], (120, 66, 30), 13)
line([(CX + 138, 392), (CX + 52, 416)], (120, 66, 30), 13)
# eyes looking down-right at the cup
for sgn in (-1, 1):
    ex = CX + sgn * 96
    ell(ex - 30, 424, ex + 30, 486, fill=(52, 32, 22))
    ell(ex + 2, 452, ex + 22, 474, fill=(20, 12, 8))       # pupil low-right
    ell(ex - 16, 432, ex + 2, 450, fill=(255, 255, 255))   # sparkle
    arc(ex - 34, 418, ex + 34, 492, 180, 330, (120, 66, 30), 7)
# cream brow dots (classic shiba)
ell(CX - 128, 356, CX - 66, 392, fill=(253, 241, 220))
ell(CX + 66, 356, CX + 128, 392, fill=(253, 241, 220))
# blush
ell(CX - 196, 486, CX - 118, 532, fill=(244, 140, 130, 150))
ell(CX + 118, 486, CX + 196, 532, fill=(244, 140, 130, 150))
# nose + mouth + concentrating tongue
ell(CX - 34, 500, CX + 34, 546, fill=(52, 32, 22))
ell(CX - 20, 506, CX - 2, 522, fill=(255, 255, 255, 170))
arc(CX - 52, 528, CX + 2, 578, 20, 130, (120, 66, 30), 7)
arc(CX - 2, 528, CX + 52, 578, 50, 160, (120, 66, 30), 7)
rrect(CX + 6, 556, CX + 46, 606, 18, fill=(244, 130, 150), outline=(206, 96, 116), width=sc(3))
line([(CX + 26, 566), (CX + 26, 596)], (206, 96, 116), 4)

# left arm bent down to a paw resting beside the croissant plate
line([(CX - 150, 660), (CX - 216, 782)], (233, 152, 74), 70)
ell(CX - 185, 625, CX - 115, 695, fill=(233, 152, 74))  # round shoulder
ell(CX - 272, 756, CX - 160, 830, fill=(253, 241, 220))
for i in range(3):
    line([(CX - 240 + i * 34, 782), (CX - 240 + i * 34, 810)], (190, 150, 110), 5)

# right arm reaching to the pitcher
line([(CX + 150, 650), (648, 596)], (233, 152, 74), 70)
ell(CX + 115, 615, CX + 185, 685, fill=(233, 152, 74))  # round shoulder

# ---------- counter ----------
rrect(-10, 848, 1034, 1034, 0, fill=(146, 96, 58))
rrect(-10, 848, 1034, 892, 0, fill=(176, 122, 76))
for i in range(9):  # wood grain
    y = 906 + i * 15
    line([(0, y), (W, y + (6 if i % 2 else -6))], (128, 82, 48), 3)
text(512, 962, "ONE  CAREFUL  POUR", 40, (255, 226, 160))

# croissant on a plate, left
ell(56, 806, 300, 862, fill=(255, 251, 242), outline=(200, 170, 140), width=sc(4))
for i, (x, y, r) in enumerate([(110, 796, 40), (150, 778, 48), (196, 778, 48), (234, 798, 38)]):
    ell(x - r, y - r * 0.72, x + r, y + r * 0.72, fill=(222, 160, 84), outline=(180, 116, 52), width=sc(4))

# ---------- big ceramic cup with latte art ----------
# saucer
ell(566, 838, 952, 902, fill=(255, 251, 242), outline=(200, 170, 140), width=sc(4))
ell(620, 852, 898, 890, fill=(240, 226, 204))
# cup body
poly([(604, 706), (914, 706), (878, 856), (640, 856)], fill=(206, 84, 66))
poly([(604, 706), (700, 706), (676, 856), (640, 856)], fill=(222, 108, 88))  # highlight side
arc(884, 726, 986, 836, 270, 90, (206, 84, 66), 26)  # handle
# paw-print decal on the cup
ell(726, 770, 792, 818, fill=(255, 240, 216))
for dx, dy in [(716, 762), (744, 748), (774, 748), (800, 764)]:
    ell(dx - 13, dy - 13, dx + 13, dy + 13, fill=(255, 240, 216))
# coffee surface
ell(604, 664, 914, 748, fill=(146, 92, 52))
ell(622, 672, 896, 740, fill=(170, 112, 64))
# latte art: a tiny Shiba face in the foam (the central gag)
FX, FY = 758, 706
poly([(FX - 58, FY - 16), (FX - 72, FY - 44), (FX - 26, FY - 32)], fill=(255, 246, 226))
poly([(FX + 58, FY - 16), (FX + 72, FY - 44), (FX + 26, FY - 32)], fill=(255, 246, 226))
ell(FX - 70, FY - 36, FX + 70, FY + 30, fill=(255, 246, 226))
ell(FX - 46, FY - 30, FX - 24, FY - 18, fill=(146, 92, 52))  # shiba brow dots
ell(FX + 24, FY - 30, FX + 46, FY - 18, fill=(146, 92, 52))
ell(FX - 40, FY - 8, FX - 18, FY + 8, fill=(146, 92, 52))   # eyes
ell(FX + 18, FY - 8, FX + 40, FY + 8, fill=(146, 92, 52))
ell(FX - 11, FY + 4, FX + 11, FY + 18, fill=(146, 92, 52))  # nose
arc(FX - 26, FY + 8, FX, FY + 30, 20, 130, (146, 92, 52), 4)
arc(FX, FY + 8, FX + 26, FY + 30, 50, 160, (146, 92, 52), 4)
# foam rosetta swirls around the face
for a in range(0, 360, 45):
    x = FX + 118 * math.cos(math.radians(a))
    y = FY + 26 * math.sin(math.radians(a))
    ell(x - 16, y - 7, x + 16, y + 7, fill=(255, 246, 226, 200))

# ---------- steel milk pitcher, tilted, mid-pour ----------
# stream first (behind pitcher lip, into the foam)
line([(700, 612), (724, 668), (740, 692)], (255, 250, 238), 9)
line([(700, 612), (724, 668), (740, 692)], (255, 255, 255), 4)
ell(724, 686, 756, 700, fill=(255, 250, 238))  # splash where it lands
# pitcher body, tilted toward the cup
poly([(612, 520), (726, 556), (700, 664), (596, 628)], fill=(196, 206, 214))
poly([(612, 520), (664, 538), (646, 646), (596, 628)], fill=(224, 232, 238))
ell(606, 500, 732, 562, fill=(238, 244, 248), outline=(150, 162, 172), width=sc(5))
ell(624, 512, 714, 550, fill=(255, 250, 238))  # milk surface
poly([(716, 540), (756, 592), (700, 612)], fill=(196, 206, 214))  # spout
arc(560, 528, 648, 640, 90, 270, (150, 162, 172), 16)  # handle
# paw gripping the handle
ell(584, 556, 668, 632, fill=(253, 241, 220))
for i in range(3):
    line([(606 + i * 24, 574), (606 + i * 24, 606)], (190, 150, 110), 5)
ell(612, 540, 660, 584, fill=(233, 152, 74))  # orange paw top over the grip

# steam curls + hearts rising from the cup
for sx in (680, 760, 840):
    pts = [(sx + 22 * math.sin(t / 26), 650 - t) for t in range(0, 130, 8)]
    line(pts, (255, 255, 255, 190), 8)


def heart(x, y, r, fill):
    ell(x - r, y - r * 0.7, x, y + r * 0.3, fill=fill)
    ell(x, y - r * 0.7, x + r, y + r * 0.3, fill=fill)
    poly([(x - r * 0.92, y), (x + r * 0.92, y), (x, y + r * 1.15)], fill=fill)


heart(648, 470, 26, (244, 130, 150, 220))
heart(880, 520, 20, (244, 130, 150, 200))
heart(828, 428, 15, (240, 170, 60, 220))
# sparkles
for x, y, r in [(596, 430, 20), (930, 640, 16), (330, 620, 15), (120, 600, 13)]:
    poly([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y), (x + r * 0.28, y + r * 0.28),
          (x, y + r), (x - r * 0.28, y + r * 0.28), (x - r, y), (x - r * 0.28, y - r * 0.28)],
         fill=(255, 214, 110))

# scattered coffee beans on the counter
for _ in range(46):
    x, y = rng.uniform(20, 1004), rng.uniform(856, 884)
    if 560 < x < 960:
        continue
    ell(x - 11, y - 7, x + 11, y + 7, fill=(104, 64, 36))
    line([(x - 8, y), (x + 8, y)], (70, 40, 22), 3)

# tip jar on the counter, clear of the cup handle
rrect(24, 742, 92, 848, 10, fill=(210, 232, 236, 190), outline=(150, 180, 186), width=sc(4))
ell(34, 812, 82, 840, fill=(240, 190, 80))
ell(40, 788, 78, 814, fill=(240, 190, 80))
text(58, 764, "TIPS", 19, (90, 62, 40))

# ---------- finish: downscale, grain, vignette ----------
img = img.resize((W, W), Image.LANCZOS)
noise = Image.effect_noise((W, W), 20).convert("RGB")
img = Image.blend(img, Image.blend(img, noise, 0.5), 0.045)
vig = Image.new("L", (W, W), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-260, -260, W + 260, W + 260], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(180))
img = Image.composite(img, Image.blend(img, Image.new("RGB", (W, W), (70, 40, 20)), 0.35), vig)

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", img.size, os.path.getsize("/output/entry.png"), "bytes")
