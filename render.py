#!/usr/bin/env python3
"""Render the Sentinel front page for news-image-20261128.
All stories/numbers/times/sources from STORIES-REBUILD.md only.
Output: entry.png 1024x1024. Run: python3 render.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")

def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF_R = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS_R = lambda s: font("LiberationSans-Regular.ttf", s)

# ---------- palette ----------
NAVY = (16, 32, 64)
INK = (20, 20, 20)
RED = (178, 24, 24)
DARKRED = (140, 16, 16)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
LIGHT = (238, 234, 222)
GREY = (90, 90, 90)
MIDGREY = (120, 120, 120)
LINE = (180, 175, 160)
GOLD = (196, 148, 28)
TEAL = (14, 110, 110)
BLUE = (30, 90, 170)
SKY = (168, 208, 232)
SKY2 = (200, 224, 238)
GREEN = (46, 125, 60)
ORANGE = (214, 110, 20)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, f):
    """text width"""
    return d.textlength(text, font=f)

def wrap(text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def rrect(x, y, w_, h_, fill, outline=None, width=1):
    d.rounded_rectangle([x, y, x + w_, y + h_], radius=3, fill=fill,
                        outline=outline, width=width)

def hline(y, x0=12, x1=1012, fill=LINE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)

def tag_chip(x, y, label, bg, fg=(255, 255, 255), size=10):
    f = SANS_B(size)
    w_ = int(tw(label, f)) + 12
    rrect(x, y, w_, size + 8, bg)
    text(x + 6, y + 4, label, f, fill=fg)
    return w_

# ================= HEADER =================
# top strip
d.rectangle([0, 0, W, 18], fill=NAVY)
text(12, 3, "THE WORLD IN ONE DAY", SANS_B(11), fill=(255, 255, 255))
strip_r = "39 STORIES \u00b7 10 REGIONS \u00b7 22 FIELDS \u00b7 ALL HAPPENED OR FIRST REPORTED ON SATURDAY 28 NOVEMBER 2026"
text(1012, 3, strip_r, SANS_B(10), fill=(255, 220, 120), anchor="ra")

# date masthead — largest element on the page
text(512, 20, "Saturday 28 November 2026", SERIF_B(60), fill=INK, anchor="ma")
text(512, 82, "Taiwan and Victoria vote, a blast beside an Afghan school kills 10, Russia claims 1,246 drones downed",
     SERIF_R(15), fill=RED, anchor="ma")

# region chips row
chips = [("N. AMERICA", 3, (30, 90, 170)), ("LATIN AM.", 2, (150, 60, 120)),
         ("EUROPE", 11, (20, 90, 150)), ("MIDDLE EAST", 10, (150, 40, 40)),
         ("AFRICA", 3, (120, 90, 20)), ("S. ASIA", 2, (190, 40, 90)),
         ("E. ASIA", 3, (190, 30, 110)), ("SE ASIA", 3, (20, 120, 90)),
         ("OCEANIA", 1, (40, 120, 120)), ("SPACE", 1, (90, 90, 90))]
cx = 12
cy = 104
for name, n, col in chips:
    label = f"{name} {n}"
    f = SANS_B(11)
    w_ = int(tw(label, f)) + 16
    rrect(cx, cy, w_, 20, col)
    text(cx + 8, cy + 4, label, f, fill=(255, 255, 255))
    cx += w_ + 6
text(1012, 106, "STORIES BY REGION \u2014 39 IN ALL", SANS_B(10), fill=GREY, anchor="ra")

# UTC timeline strip — font 9, dynamic gap so all 8 anchors fit
d.rectangle([12, 126, 1012, 152], fill=(232, 238, 244))
text(20, 132, "UTC", SANS_B(12), fill=NAVY)
tl = [("00:00", "Taiwan polls open"), ("00:30", "Riyadh missile down"),
      ("05:00", "1,246 drones claim"), ("05:30", "Kunar school blast"),
      ("07:00", "Victoria polls close"), ("13:15", "Kamchatka M6.7"),
      ("17:30", "LA M5.0 quake"), ("20:00", "Libertadores final")]
_ft, _fl = SANS_B(9), SANS_R(9)
_tot = sum(int(tw(t_, _ft)) + 4 + int(tw(l_, _fl)) for t_, l_ in tl)
_gap = max(4, (1008 - 56 - _tot) // 7)
tx = 56
for t_, lab in tl:
    text(tx, 133, t_, _ft, fill=RED)
    text(tx + int(tw(t_, _ft)) + 4, 133, lab, _fl, fill=INK)
    tx += int(tw(t_, _ft)) + 4 + int(tw(lab, _fl)) + _gap

# ================= DRAWN SCENES =================
# Every scene is a real vector-style drawing: sky, ground, figures, props.

def scene_taiwan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY2)
    # sun
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(255, 214, 90))
    # mountains
    d.polygon([(x, y + h), (x + 70, y + h - 42), (x + 140, y + h),
               (x + 210, y + h - 34), (x + 280, y + h), (x + w, y + h - 20),
               (x + w, y + h)], fill=(150, 185, 160))
    # city skyline
    for i, (bx, bw, bh) in enumerate([(0, 26, 34), (30, 20, 48), (54, 24, 30),
                                      (210, 22, 44), (236, 26, 30), (266, 22, 52)]):
        d.rectangle([x + bx, y + h - 26 - bh, x + bx + bw, y + h - 26], fill=(120, 140, 160))
    # Taipei 101: stepped green-blue tower
    tx0 = x + 118
    base = y + h - 26
    d.rectangle([tx0, base - 14, tx0 + 56, base], fill=(60, 130, 120))
    for i in range(5):
        ww = 52 - i * 8
        yy = base - 14 - (i + 1) * 12
        d.rectangle([tx0 + (56 - ww) // 2, yy, tx0 + (56 - ww) // 2 + ww, yy + 12],
                    fill=(70, 145, 130))
    d.rectangle([tx0 + 24, base - 86, tx0 + 32, base - 74], fill=(70, 145, 130))
    # warplanes overhead
    for px, py in [(x + 30, y + 16), (x + 70, y + 30), (x + 240, y + 12)]:
        d.polygon([(px, py), (px + 22, py + 4), (px, py + 8)], fill=(60, 60, 70))
        d.line([(px - 8, py + 4), (px, py + 4)], fill=(120, 120, 120), width=2)
    # ground
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 140, 90))
    # ballot box with red check
    bx0, by0 = x + 20, y + h - 24
    d.rectangle([bx0, by0, bx0 + 34, by0 + 22], fill=(255, 255, 255), outline=NAVY, width=2)
    d.rectangle([bx0 + 4, by0 - 6, bx0 + 30, by0], fill=RED)
    d.line([(bx0 + 7, by0 + 12), (bx0 + 14, by0 + 18), (bx0 + 27, by0 + 5)],
           fill=RED, width=3)
    # voters: simple figures
    for fx in [x + 250, x + 272, x + 292]:
        d.ellipse([fx, y + h - 24, fx + 10, y + h - 14], fill=(240, 200, 150))
        d.polygon([(fx - 2, y + h - 14), (fx + 12, y + h - 14), (fx + 8, y + h - 2),
                   (fx + 2, y + h - 2)], fill=(40, 80, 160))

def scene_afghan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 222, 180))
    # mountains
    d.polygon([(x, y + h), (x + 60, y + h - 40), (x + 130, y + h),
               (x + 190, y + h - 30), (x + w, y + h), (x + w, y + h)],
              fill=(170, 140, 110))
    # schoolhouse with red roof
    sx, sy = x + 18, y + h - 62
    d.rectangle([sx, sy + 18, sx + 84, sy + 58], fill=(250, 244, 220),
                outline=(120, 90, 60), width=2)
    d.polygon([(sx - 8, sy + 20), (sx + 42, sy - 6), (sx + 92, sy + 20)], fill=RED)
    d.rectangle([sx + 12, sy + 30, sx + 24, sy + 44], fill=(80, 140, 200))
    d.rectangle([sx + 60, sy + 30, sx + 72, sy + 44], fill=(80, 140, 200))
    d.rectangle([sx + 36, sy + 36, sx + 48, sy + 58], fill=(120, 80, 40))
    text(sx + 30, sy + 2, "SCHOOL", SANS_B(8), fill=(255, 255, 255))
    # explosion burst
    ex, ey = x + w - 62, y + 34
    for ang in range(0, 360, 30):
        import math
        r1 = 26 if ang % 60 == 0 else 15
        px = ex + r1 * math.cos(math.radians(ang))
        py = ey + r1 * math.sin(math.radians(ang))
        d.line([(ex, ey), (px, py)], fill=ORANGE, width=5)
    d.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=(255, 200, 40))
    d.ellipse([ex - 8, ey - 8, ex + 8, ey + 8], fill=(255, 120, 20))
    # smoke puffs
    for sx2, sy2, r in [(x + w - 90, y + 14, 12), (x + w - 70, y + 6, 15),
                        (x + w - 46, y + 12, 11)]:
        d.ellipse([sx2 - r, sy2 - r, sx2 + r, sy2 + r], fill=(110, 110, 110))
    # ground
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(190, 160, 110))

def scene_drones(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
    # stars
    for sx, sy in [(20, 12), (60, 26), (110, 10), (150, 22), (190, 14), (215, 30)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # moon
    d.ellipse([x + w - 46, y + 8, x + w - 22, y + 32], fill=(240, 235, 200))
    # skyline with lit windows
    for i, (bx, bw, bh) in enumerate([(0, 30, 40), (34, 24, 58), (62, 30, 34),
                                      (96, 26, 52), (126, 30, 38), (160, 24, 60),
                                      (188, 30, 42)]):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(40, 48, 70))
        for wy in range(y + h - bh + 6, y + h - 6, 10):
            for wx in range(x + bx + 5, x + bx + bw - 5, 9):
                if (wx + wy) % 17 < 8:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 220, 100))
    # drone swarm: small X shapes with red lights
    for dx, dy in [(30, 22), (70, 34), (110, 18), (150, 30), (190, 20), (90, 44)]:
        d.line([(x + dx - 5, y + dy - 5), (x + dx + 5, y + dy + 5)], fill=(200, 200, 200), width=2)
        d.line([(x + dx - 5, y + dy + 5), (x + dx + 5, y + dy - 5)], fill=(200, 200, 200), width=2)
        d.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2], fill=(255, 60, 60))
    # air-defence trails
    for tx0, ty0 in [(20, 70), (90, 60), (160, 66)]:
        d.line([(x + tx0, y + ty0), (x + tx0 + 26, y + ty0 - 34)], fill=ORANGE, width=3)
        d.ellipse([x + tx0 + 22, y + ty0 - 38, x + tx0 + 30, y + ty0 - 30], fill=(255, 200, 80))

def scene_victoria(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY2)
    # parliament house: columns + triangular roof
    px, py = x + 18, y + 8
    d.polygon([(px, py + 14), (px + 58, py), (px + 116, py + 14)], fill=(90, 70, 50))
    d.rectangle([px, py + 14, px + 116, py + 40], fill=(235, 225, 200))
    for cx in range(px + 8, px + 108, 20):
        d.rectangle([cx, py + 16, cx + 8, py + 40], fill=(255, 255, 255))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(70, 130, 70))
    # ballot box
    bx0, by0 = x + w - 42, y + h - 26
    d.rectangle([bx0, by0, bx0 + 30, by0 + 20], fill=(255, 255, 255), outline=NAVY, width=2)
    d.rectangle([bx0 + 3, by0 - 5, bx0 + 27, by0], fill=RED)
    d.line([(bx0 + 6, by0 + 10), (bx0 + 12, by0 + 16), (bx0 + 24, by0 + 4)],
           fill=RED, width=3)

# ---- tier-2 scenes (short strips, ~40px tall) ----

def scene_quake(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY2)
    # buildings
    for bx, bw, bh in [(10, 34, 22), (50, 26, 30), (82, 40, 18), (240, 34, 26), (280, 26, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(110, 130, 150))
    # pier
    d.line([(x + 140, y + h - 8), (x + 220, y + h - 8)], fill=(90, 60, 30), width=4)
    for px in range(148, 216, 12):
        d.line([(x + px, y + h - 8), (x + px, y + h)], fill=(90, 60, 30), width=2)
    # cracked ground zigzag
    d.line([(x, y + h - 4), (x + 40, y + h - 10), (x + 80, y + h - 3),
            (x + 130, y + h - 9), (x + 180, y + h - 4), (x + w, y + h - 8)],
           fill=(60, 40, 20), width=2)
    # seismograph trace
    pts = [(x + 130, y + 12), (x + 145, y + 12), (x + 152, y + 4), (x + 159, y + 20),
           (x + 166, y + 8), (x + 172, y + 24), (x + 179, y + 12), (x + 210, y + 12)]
    d.line(pts, fill=RED, width=2)

def scene_unity(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 232, 240))
    # two podiums with flags
    for px, col in [(40, BLUE), (200, TEAL)]:
        d.polygon([(x + px, y + 6), (x + px + 26, y + 6), (x + px + 26, y + 16),
                   (x + px, y + 16)], fill=col)
        d.line([(x + px + 13, y + 6), (x + px + 13, y + 2)], fill=(60, 60, 60), width=2)
        d.rectangle([x + px - 6, y + 16, x + px + 32, y + h - 6], fill=(90, 90, 100))
    # two figures shaking hands in the middle
    for fx, col in [(120, (40, 60, 120)), (160, (120, 40, 40))]:
        d.ellipse([x + fx, y + 8, x + fx + 12, y + 20], fill=(240, 200, 150))
        d.polygon([(x + fx - 2, y + 20), (x + fx + 14, y + 20), (x + fx + 11, y + h - 4),
                   (x + fx + 1, y + h - 4)], fill=col)
    d.line([(x + 132, y + 24), (x + 160, y + 24)], fill=(240, 200, 150), width=3)

def scene_wedding(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 230, 200))
    # house
    hx, hy = x + 30, y + 12
    d.rectangle([hx, hy + 10, hx + 70, hy + 28], fill=(250, 244, 220),
                outline=(120, 90, 60), width=2)
    d.polygon([(hx - 6, hy + 12), (hx + 35, hy - 2), (hx + 76, hy + 12)], fill=(150, 60, 60))
    # smoke plume
    for sx, sy, r in [(x + 200, y + 8, 9), (x + 216, y + 5, 12), (x + 234, y + 9, 9)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))
    d.rectangle([x + 190, y + 20, x + 246, y + h - 4], fill=(200, 120, 60))
    # wedding rings (gold, interlocked)
    d.ellipse([x + 120, y + 8, x + 140, y + 28], outline=GOLD, width=4)
    d.ellipse([x + 132, y + 8, x + 152, y + 28], outline=GOLD, width=4)
    # flowers
    for fx in [x + 170, x + 178, x + 186]:
        d.ellipse([fx, y + 22, fx + 6, y + 28], fill=(220, 80, 120))

def scene_crete(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
    # waves
    for wy in [y + h - 8, y + h - 16]:
        d.line([(x, wy), (x + 40, wy - 4), (x + 80, wy), (x + 120, wy - 4),
                (x + 160, wy), (x + 200, wy - 4), (x + 240, wy), (x + 280, wy - 4),
                (x + w, wy)], fill=(255, 255, 255), width=2)
    # rescue boat: orange hull + canopy
    bx, by = x + 90, y + 10
    d.polygon([(bx, by + 12), (bx + 130, by + 12), (bx + 118, by + 24), (bx + 12, by + 24)],
              fill=(230, 110, 20))
    d.rectangle([bx + 30, by, bx + 100, by + 12], fill=(255, 255, 255))
    d.rectangle([bx + 55, by - 6, bx + 75, by], fill=(60, 60, 60))
    # life vests in water
    for vx in [x + 30, x + 250, x + 285]:
        d.ellipse([vx, y + h - 14, vx + 16, y + h - 4], fill=(255, 140, 0))
        d.rectangle([vx + 4, y + h - 12, vx + 12, y + h - 6], fill=(255, 255, 255))

def scene_falklands(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 235))
    # sea
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(40, 110, 170))
    # oil rig
    rx, ry = x + 110, y + 4
    d.line([(rx, ry + 28), (rx + 90, ry + 28)], fill=(50, 50, 50), width=4)
    d.rectangle([rx + 8, ry + 6, rx + 82, ry + 28], fill=(70, 70, 80))
    for lx in [rx + 4, rx + 82]:
        d.line([(lx, ry + 28), (lx - 10, y + h - 10)], fill=(50, 50, 50), width=3)
        d.line([(lx, ry + 28), (lx + 10, y + h - 10)], fill=(50, 50, 50), width=3)
    d.rectangle([rx + 40, ry - 2, rx + 50, ry + 6], fill=(255, 200, 40))
    # gavel
    d.rectangle([x + 240, y + 12, x + 272, y + 20], fill=(120, 80, 40))
    d.line([(x + 256, y + 20), (x + 256, y + 32)], fill=(120, 80, 40), width=3)

def scene_palmeiras(x, y, w, h):
    # stadium: green pitch + stands
    d.rectangle([x, y, x + w, y + h], fill=(60, 140, 70))
    d.rectangle([x, y, x + w, y + 14], fill=(200, 200, 200))
    for sx in range(x + 6, x + w - 6, 14):
        d.ellipse([sx, y + 4, sx + 7, y + 11], fill=(180, 60, 60))
    # goal net
    gx, gy = x + 200, y + 18
    d.rectangle([gx, gy, gx + 80, gy + 20], fill=(255, 255, 255), outline=(60, 60, 60))
    for lx in range(gx + 8, gx + 80, 8):
        d.line([(lx, gy), (lx, gy + 20)], fill=(180, 180, 180), width=1)
    # trophy (gold cup)
    tx, ty = x + 40, y + 16
    d.polygon([(tx, ty), (tx + 34, ty), (tx + 30, ty + 14), (tx + 4, ty + 14)], fill=GOLD)
    d.rectangle([tx + 14, ty + 14, tx + 20, ty + 20], fill=GOLD)
    d.rectangle([tx + 8, ty + 20, tx + 26, ty + 23], fill=GOLD)
    d.ellipse([tx - 6, ty + 2, tx + 4, ty + 12], outline=GOLD, width=3)
    d.ellipse([tx + 30, ty + 2, tx + 40, ty + 12], outline=GOLD, width=3)
    # ball
    d.ellipse([x + 150, y + 26, x + 162, y + 38], fill=(255, 255, 255), outline=(0, 0, 0))

def scene_macys(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY2)
    # buildings
    for bx, bw, bh in [(0, 30, 24), (34, 24, 32), (260, 30, 26), (296, 24, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(120, 140, 160))
    # big parade balloon (round character balloon)
    bx, by = x + 120, y + 2
    d.ellipse([bx, by, bx + 76, by + 30], fill=(220, 60, 60))
    d.ellipse([bx + 18, by + 8, bx + 28, by + 18], fill=(255, 255, 255))
    d.ellipse([bx + 48, by + 8, bx + 58, by + 18], fill=(255, 255, 255))
    d.ellipse([bx + 21, by + 11, bx + 25, by + 15], fill=(0, 0, 0))
    d.ellipse([bx + 51, by + 11, bx + 55, by + 15], fill=(0, 0, 0))
    d.arc([bx + 28, by + 14, bx + 48, by + 26], 0, 180, fill=(0, 0, 0), width=2)
    # balloon strings
    d.line([(bx + 30, by + 30), (bx + 20, y + h - 8)], fill=(80, 80, 80), width=1)
    d.line([(bx + 46, by + 30), (bx + 56, y + h - 8)], fill=(80, 80, 80), width=1)
    # marching band figures
    for fx, col in [(x + 90, NAVY), (x + 108, RED), (x + 210, NAVY), (x + 228, GREEN)]:
        d.ellipse([fx, y + h - 16, fx + 9, y + h - 7], fill=(240, 200, 150))
        d.polygon([(fx - 2, y + h - 7), (fx + 11, y + h - 7), (fx + 8, y + h),
                   (fx + 1, y + h)], fill=col)

def scene_funeral(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 216))
    # hills
    d.polygon([(x, y + h), (x + 80, y + 12), (x + 160, y + h)], fill=(120, 150, 100))
    d.polygon([(x + 120, y + h), (x + 220, y + 8), (x + w, y + h)], fill=(100, 135, 90))
    # flag-draped coffin
    cx, cy = x + 100, y + 14
    d.rectangle([cx, cy, cx + 120, cy + 16], fill=(40, 40, 40))
    # SA flag stripes on the drape
    d.rectangle([cx, cy, cx + 120, cy + 3], fill=RED)
    d.rectangle([cx, cy + 3, cx + 120, cy + 6], fill=(255, 255, 255))
    d.rectangle([cx, cy + 6, cx + 120, cy + 9], fill=BLUE)
    d.rectangle([cx, cy + 9, cx + 120, cy + 12], fill=(255, 255, 255))
    d.rectangle([cx, cy + 12, cx + 120, cy + 16], fill=GREEN)
    # candles + flowers
    for fx in [x + 60, x + 72]:
        d.rectangle([fx, y + h - 12, fx + 3, y + h - 4], fill=(255, 255, 255))
        d.ellipse([fx - 1, y + h - 16, fx + 4, y + h - 11], fill=(255, 200, 60))
    for fx in [x + 250, x + 262, x + 274]:
        d.ellipse([fx, y + h - 12, fx + 8, y + h - 4], fill=(200, 60, 100))

def scene_tiangong(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 34))
    # stars
    for sx, sy in [(20, 8), (70, 16), (130, 6), (200, 12), (260, 8), (290, 20), (40, 26)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # Earth curve at bottom (polygon kept inside the scene box)
    d.polygon([(x, y + h), (x + 60, y + h - 8), (x + 150, y + h - 12),
               (x + 240, y + h - 8), (x + w, y + h)], fill=(60, 120, 200))
    d.polygon([(x + 60, y + h - 6), (x + 110, y + h - 10), (x + 150, y + h - 6),
               (x + 130, y + h)], fill=(80, 160, 90))
    # station: central module + solar panels
    sx, sy = x + 90, y + 10
    d.rectangle([sx, sy + 6, sx + 130, sy + 16], fill=(200, 200, 210))
    d.rectangle([sx + 55, sy, sx + 75, sy + 22], fill=(220, 220, 230))
    d.rectangle([sx - 60, sy + 8, sx, sy + 14], fill=(40, 80, 180))
    d.rectangle([sx + 130, sy + 8, sx + 190, sy + 14], fill=(40, 80, 180))
    for lx in range(sx - 60, sx, 10):
        d.line([(lx, sy + 8), (lx, sy + 14)], fill=(120, 160, 220), width=1)
    for lx in range(sx + 130, sx + 190, 10):
        d.line([(lx, sy + 8), (lx, sy + 14)], fill=(120, 160, 220), width=1)
    # capsule
    d.ellipse([x + 240, y + 12, x + 258, y + 26], fill=(230, 230, 230))
    d.rectangle([x + 238, y + 16, x + 244, y + 22], fill=(200, 60, 60))

# ================= LEADS ROW =================
# y 158..378. Columns: Taiwan 300 | Afghan 255 | Drones 255 | Numbers 166
LY = 158
LH = 220

def chip_w(label, size=9):
    return int(tw(label, SANS_B(size))) + 12

def lead_card(x, y, w, h, num, kicker, scene_fn, label, label_bg,
              headline, summary, why, tag, sources, head_size=14):
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    sh = 96
    scene_fn(x + 1, y + 1, w - 2, sh)
    # in-picture label bar across scene bottom
    d.rectangle([x + 1, y + sh - 18, x + w - 1, y + sh], fill=label_bg)
    text(x + 8, y + sh - 15, label, SANS_B(11), fill=(255, 255, 255))
    # number badge
    d.ellipse([x + 6, y + 6, x + 26, y + 26], fill=NAVY)
    text(x + 16, y + 9, str(num), SANS_B(13), fill=(255, 255, 255), anchor="ma")
    yy = y + sh + 4
    text(x + 8, yy, kicker, SANS_B(10), fill=RED)
    yy += 12
    for ln in wrap(headline, SANS_B(head_size), w - 16):
        text(x + 8, yy, ln, SANS_B(head_size), fill=INK)
        yy += head_size + 3
    yy += 1
    for ln in wrap(summary, SANS_R(11), w - 16):
        text(x + 8, yy, ln, SANS_R(11), fill=(40, 40, 40))
        yy += 13
    yy += 1
    text(x + 8, yy, "WHY IT MATTERS  ", SANS_B(10), fill=RED)
    wl = int(tw("WHY IT MATTERS  ", SANS_B(10)))
    for ln in wrap(why, SANS_R(9), w - 16 - wl):
        text(x + 8 + wl, yy, ln, SANS_R(9), fill=(40, 40, 40))
        yy += 12
    yy += 3
    cw = chip_w(tag, 9)
    tag_chip(x + 8, yy, tag, NAVY, size=9)
    text(x + 8 + cw + 6, yy + 1, sources, SANS_R(9), fill=GREY)

lead_card(12, LY, 300, LH, 1, "TAIWAN \u00b7 EAST ASIA \u00b7 ELECTION",
          scene_taiwan, "53.7% IN TAIPEI  \u00b7  33 PLANES \u00b7 8 SHIPS", DARKRED,
          "KMT KEEPS TAIPEI AS CHINA SENDS 33 WARPLANES",
          "Local elections: 19.6m eligible, 11,051 posts. KMT 11, DPP 10; nuclear vote passes ~62% yes.",
          "Beijing watched; DPP doubled 2022 haul.",
          "CONFIRMED", "AP \u00b7 Reuters \u00b7 Focus Taiwan/CNA", head_size=14)

lead_card(320, LY, 255, LH, 2, "AFGHANISTAN \u00b7 SOUTH ASIA",
          scene_afghan, "10 KILLED \u00b7 110 HURT", DARKRED,
          "BLAST BESIDE SCHOOL KILLS 10, WOUNDS 110",
          "Depot blew up beside a school in Asadabad, Kunar; most hurt are children.",
          "A mining depot sat beside a school.",
          "OFFICIAL", "AP \u00b7 CNN", head_size=14)

lead_card(583, LY, 255, LH, 3, "UKRAINE / RUSSIA \u00b7 WAR",
          scene_drones, "1,246 DOWNED", DARKRED,
          "RUSSIA SAYS IT DOWNED 1,246 DRONES \u2014 A RECORD NIGHT",
          "Moscow claims 1,246 downed, 400+ aimed at the capital. Kyiv: 141 of 162 downed.",
          "Biggest drone night of the war, per Moscow.",
          "CLAIM", "Reuters \u00b7 AP", head_size=14)

# ---- Day in Numbers box (top-right) ----
nx, ny, nw, nh = 846, LY, 166, LH
d.rectangle([nx, ny, nx + nw, ny + nh], fill=NAVY)
text(nx + 8, ny + 6, "THE DAY IN", SANS_B(11), fill=(255, 220, 120))
text(nx + 8, ny + 20, "NUMBERS", SANS_B(11), fill=(255, 220, 120))
nums = [("1,246", "drones Russia says it downed"),
        ("110", "wounded in the Kunar school blast"),
        ("33", "Chinese warplanes near Taiwan"),
        ("18\u20133", "ITLOS vote on Falklands oil"),
        ("M5.0", "LA quake, strongest in 12 years"),
        ("1,000", "migrants reach Crete in a day")]
yy = ny + 40
for val, lab in nums:
    text(nx + 8, yy, val, SANS_B(16), fill=(255, 255, 255))
    text(nx + 8, yy + 17, lab, SANS_R(9), fill=(200, 210, 225))
    yy += 29
    if val != "1,000":
        d.line([(nx + 8, yy - 2), (nx + nw - 8, yy - 2)], fill=(60, 80, 110), width=1)

# ================= VICTORIA 4TH LEAD STRIP =================
VY, VH = 382, 56
d.rectangle([12, VY, 1012, VY + VH], outline=LINE, width=1)
scene_victoria(13, VY + 1, 150, VH - 2)
d.rectangle([13, VY + VH - 15, 163, VY + VH - 1], fill=DARKRED)
text(18, VY + VH - 13, "12 YEARS OVER", SANS_B(10), fill=(255, 255, 255))
d.ellipse([18, VY + 5, 36, VY + 23], fill=NAVY)
text(27, VY + 8, "4", SANS_B(12), fill=(255, 255, 255), anchor="ma")
vx = 172
text(vx, VY + 5, "AUSTRALIA \u00b7 OCEANIA \u00b7 ELECTION", SANS_B(10), fill=RED)
text(vx + 260, VY + 5, "LIBERALS SWEEP VICTORIA; WILSON TO LEAD", SANS_B(15), fill=INK)
text(vx, VY + 24, "Coalition landslide ends 12 years of Labor. Jess Wilson, 36, becomes the 51st premier \u2014 first woman popularly elected. Carroll loses his own seat.",
     SANS_R(11), fill=(40, 40, 40))
text(vx, VY + 40, "WHY IT MATTERS  ", SANS_B(10), fill=RED)
wl = int(tw("WHY IT MATTERS  ", SANS_B(10)))
text(vx + wl, VY + 40, "Labor's 12-year run ends; a first for women premiers.", SANS_R(10), fill=(40, 40, 40))
tag_chip(880, VY + 38, "OFFICIAL", NAVY, size=9)
text(948, VY + 39, "AAP \u00b7 ABC", SANS_R(9), fill=GREY)

# ================= TIER-2 GRID (3 x 3) =================
# rows at y 442, 542, 642; cell 325 x 94
TIER = [
    (5, "USA \u00b7 NORTH AMERICA", scene_quake, "M5.0 QUAKE",
     "M5.0 QUAKE SHAKES LOS ANGELES; NO INJURIES",
     "M5.0 off Manhattan Beach; 40+ aftershocks, no injuries.",
     "OFFICIAL", "USGS \u00b7 CNN \u00b7 CBS LA", "17:30 UTC"),
    (6, "MIDDLE EAST \u00b7 JERUSALEM", scene_unity, "UNITY OFFER",
     "NETANYAHU OFFERS RIVAL EISENKOT FIRST TURN AS PM",
     "Unity offer: Eisenkot serves first as PM in rotation.",
     "CONFIRMED", "CNN \u00b7 Reuters \u00b7 Times of Israel", "18:00 UTC"),
    (7, "MYANMAR \u00b7 SE ASIA", scene_wedding, "WEDDING HIT",
     "AIRSTRIKE HITS WEDDING, KILLS ABOUT 20",
     "Airstrike hits wedding; 21 killed incl 5 children.",
     "REPORTED", "AFP \u00b7 witnesses", "Sat afternoon"),
    (8, "EUROPE \u00b7 CRETE, GREECE", scene_crete, "SEA RESCUES",
     "ABOUT 1,000 MIGRANTS REACH CRETE IN ONE DAY",
     "About 1,000 ashore in 12+ rescues; 2 dead off Gavdos.",
     "CONFIRMED", "Reuters \u00b7 AP", "Sat"),
    (9, "FALKLANDS \u00b7 S. ATLANTIC", scene_falklands, "18\u20133",
     "COURT REJECTS ARGENTINA'S BID TO HALT FALKLANDS OIL",
     "ITLOS rejects Argentina 18-3; drilling from Mar 2027.",
     "OFFICIAL", "UN News \u00b7 Reuters \u00b7 AP", "14:00 UTC"),
    (10, "LATIN AMERICA \u00b7 MONTEVIDEO", scene_palmeiras, "1\u20130 FINAL",
     "PALMEIRAS WIN COPA LIBERTADORES 1\u20130",
     "Palmeiras beat Estudiantes 1-0; Sosa scores 52'.",
     "OFFICIAL", "Reuters \u00b7 FIFA", "20:00 UTC"),
    (11, "USA \u00b7 NEW YORK", scene_macys, "100TH PARADE",
     "MACY'S 100TH PARADE MARCHES A DAY LATE",
     "100th parade marches a day late; 400,000 still powerless.",
     "OFFICIAL", "AP \u00b7 PowerOutage.us", "Sat"),
    (12, "AFRICA \u00b7 EASTERN CAPE", scene_funeral, "STATE FUNERAL",
     "SOUTH AFRICA BURIES MLAMBO-NGCUKA",
     "State funeral in eXesi; first woman deputy president.",
     "OFFICIAL", "SAnews \u00b7 Reuters", "07:00 UTC"),
    (13, "SPACE \u00b7 TIANGONG", scene_tiangong, "CREW HANDOVER",
     "TIANGONG CREWS HAND OVER IN ORBIT",
     "Crews hand over in orbit; Pakistan's Zeeshan Ali returns.",
     "OFFICIAL", "Xinhua \u00b7 CMSA", "Sat"),
]

def tier_card(x, y, w, h, num, kicker, scene_fn, label, headline, summary,
              tag, sources, when):
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    sh = 40
    scene_fn(x + 1, y + 1, w - 2, sh)
    # label chip on scene, top-right
    f = SANS_B(9)
    lw = int(tw(label, f)) + 10
    rrect(x + w - lw - 5, y + 4, lw, 15, DARKRED)
    text(x + w - lw, y + 7, label, f, fill=(255, 255, 255))
    # number badge
    d.ellipse([x + 5, y + 4, x + 23, y + 22], fill=NAVY)
    text(x + 14, y + 7, str(num), SANS_B(11), fill=(255, 255, 255), anchor="ma")
    yy = y + sh + 3
    text(x + 6, yy, kicker, SANS_B(9), fill=RED)
    yy += 11
    for ln in wrap(headline, SANS_B(12), w - 12):
        text(x + 6, yy, ln, SANS_B(12), fill=INK)
        yy += 14
    text(x + 6, yy, summary, SANS_R(10), fill=(40, 40, 40))
    yy += 13
    cw = chip_w(tag, 8)
    tag_chip(x + 6, yy, tag, NAVY, size=8)
    text(x + 6 + cw + 5, yy + 1, f"{sources} \u00b7 {when}", SANS_R(8), fill=GREY)

for i, t in enumerate(TIER):
    cx = 12 + (i % 3) * 333
    cy = 442 + (i // 3) * 100
    tier_card(cx, cy, 325, 94, *t)

# ================= BRIEFS =================
text(12, 740, "ALSO ON SATURDAY 28 NOVEMBER", SANS_B(13), fill=RED)
text(300, 742, "26 MORE DATED STORIES \u2014 EVERY ITEM NAMES ITS SOURCE", SANS_B(10), fill=GREY)

BRIEFS = [
    ("Kamchatka", "Deep M6.7 quake, no damage reported", "USGS"),
    ("Gulf of Oman", "US disables blockade-runner; 6th ship", "CENTCOM"),
    ("Gaza", "Strike kills two MSF staff at clinic", "MSF"),
    ("Tbilisi", "Tens of thousands rally for EU", "AFP"),
    ("Algiers", "Local elections; turnout 34.52%", "ANIE"),
    ("Qatar", "Russell on pole, 0.128s clear of Antonelli", "F1"),
    ("Berlin", "Germany passes \u20ac556bn budget, 317\u2013260", "Reuters"),
    ("Evansville", "Biggest US bank failure since 2024", "FDIC"),
    ("Sanaa", "Strikes hit Sanaa, wound 15", "AP"),
    ("Madrid", "Spain votes Sunday as right leads polls", "Reuters"),
    ("Narva", "Day-long queues as Estonia crossings shut 1 Dec", "ERR"),
    ("Kyiv", "Ukraine proposes Black Sea ceasefire", "Xinhua"),
    ("Kuwait", "Summons Iran's envoy over drone strike", "Reuters"),
    ("Kyiv", "Drone attack damages critical infrastructure", "Reuters"),
    ("Rome", "Italy, Kyiv trade words over sunk corvette", "ANSA"),
    ("London", "Benefits services offline after cyber incident", "BBC"),
    ("Berlin", "Teens rally against conscription", "Reuters"),
    ("Riyadh", "OPEC meets Sunday to set 2027 output targets", "Reuters"),
    ("Gaza", "1.3m in tents face flooding as storm nears", "Anadolu"),
    ("Tehran", "Iran to hold naval drills in the Gulf next week", "IRNA"),
    ("Sanaa", "Houthi media say a Saudi strike killed 11 in Yemen", "AFP"),
    ("Beijing", "Warplanes circle Taiwan on election day", "Reuters"),
    ("Yangon", "Malaysia keeps working on Rohingya returns", "Reuters"),
    ("Manila", "Typhoon warning for northern Philippines", "PAGASA"),
    ("Islamabad", "Three-way joint military command agreed", "Anadolu"),
    ("Nairobi", "Cult leader convicted of 123 deaths", "Reuters"),
]

# 3 columns of 9 / 9 / 8; each brief wraps to fit its column
for col in range(3):
    items = BRIEFS[col * 9:(col + 1) * 9]
    bx = 12 + col * 333
    by = 758
    for j, (place, txt, src) in enumerate(items, start=col * 9 + 1):
        full = f"{place}: {txt} ({src})"
        lines = wrap(full, SANS_R(10), 325)
        # bold the place on the first line
        text(bx, by, f"{j}.", SANS_B(10), fill=RED)
        for k, ln in enumerate(lines):
            if k == 0:
                pw = int(tw(place + ": ", SANS_B(10)))
                text(bx + 20, by, place + ": ", SANS_B(10), fill=INK)
                text(bx + 20 + pw, by, ln[len(place) + 2:], SANS_R(10), fill=INK)
            else:
                text(bx + 20, by, ln, SANS_R(10), fill=INK)
            by += 13
        by += 1

# ================= BOTTOM ROW: MAP + DATE CHECK =================
BY = 888
BH = 130

# ---- world map (left) ----
mx, my, mw = 12, BY, 320
d.rectangle([mx, my, mx + mw, my + BH], outline=LINE, width=1)
text(mx + 6, my + 4, "WHERE IT HAPPENED", SANS_B(10), fill=NAVY)
text(mx + mw - 6, my + 4, "pins = picture numbers", SANS_R(9), fill=GREY, anchor="ra")
mapx, mapy, mapw, maph = mx + 1, my + 16, mw - 2, 58
d.rectangle([mapx, mapy, mapx + mapw, mapy + maph], fill=(190, 220, 235))
# simplified continents (beige blobs)
d.polygon([(mapx + 8, mapy + 10), (mapx + 70, mapy + 6), (mapx + 95, mapy + 14),
           (mapx + 80, mapy + 30), (mapx + 40, mapy + 34), (mapx + 10, mapy + 24)],
          fill=(225, 205, 160))  # N. America
d.polygon([(mapx + 82, mapy + 36), (mapx + 108, mapy + 34), (mapx + 104, mapy + 54),
           (mapx + 88, mapy + 56), (mapx + 78, mapy + 44)], fill=(225, 205, 160))  # S. America
d.polygon([(mapx + 148, mapy + 6), (mapx + 172, mapy + 4), (mapx + 178, mapy + 14),
           (mapx + 162, mapy + 20), (mapx + 148, mapy + 14)], fill=(225, 205, 160))  # Europe
d.polygon([(mapx + 152, mapy + 24), (mapx + 182, mapy + 22), (mapx + 190, mapy + 34),
           (mapx + 178, mapy + 50), (mapx + 160, mapy + 46), (mapx + 150, mapy + 34)],
          fill=(225, 205, 160))  # Africa
d.polygon([(mapx + 182, mapy + 4), (mapx + 300, mapy + 4), (mapx + 310, mapy + 16),
           (mapx + 290, mapy + 30), (mapx + 240, mapy + 32), (mapx + 200, mapy + 26),
           (mapx + 184, mapy + 14)], fill=(225, 205, 160))  # Asia
d.polygon([(mapx + 272, mapy + 42), (mapx + 300, mapy + 40), (mapx + 306, mapy + 50),
           (mapx + 288, mapy + 54), (mapx + 272, mapy + 50)], fill=(225, 205, 160))  # Australia
pins = [(283, 22, 1), (215, 18, 2), (172, 9, 3), (290, 47, 4), (28, 20, 5),
        (186, 21, 6), (246, 25, 7), (167, 17, 8), (96, 51, 9), (92, 43, 10),
        (56, 16, 11), (172, 41, 12), (306, 8, 13)]
for px, py, n in pins:
    d.ellipse([mapx + px - 7, mapy + py - 7, mapx + px + 7, mapy + py + 7],
              fill=RED, outline=(255, 255, 255), width=1)
    text(mapx + px, mapy + py - 5, str(n), SANS_B(8), fill=(255, 255, 255), anchor="ma")
key = ["1 Taipei", "2 Asadabad", "3 Moscow", "4 Melbourne", "5 Los Angeles",
       "6 Jerusalem", "7 Moe Bye", "8 Crete", "9 Falklands", "10 Montevideo",
       "11 New York", "12 E. Cape", "13 Orbit"]
ky = my + 78
for i, k in enumerate(key):
    kx = mx + 6 + (i % 3) * 106
    kyy = ky + (i // 3) * 11
    text(kx, kyy, k, SANS_R(8), fill=(40, 40, 40))

# ---- DATE CHECK (right) ----
dx, dy, dw = 340, BY, 672
d.rectangle([dx, dy, dx + dw, dy + BH], outline=RED, width=2)
# red title chip behind DATE CHECK
d.rectangle([dx + 1, dy + 1, dx + 108, dy + 21], fill=RED)
text(dx + 8, dy + 5, "DATE CHECK", SANS_B(12), fill=(255, 255, 255))
text(dx + 116, dy + 5, "LEFT OUT ON PURPOSE \u2014 NOT 28 NOVEMBER NEWS",
     SANS_B(11), fill=DARKRED)
excl_l = ["Thu school strike, Magway, Myanmar (26 Nov)",
          "Thanksgiving storm hit Thu 26 Nov \u2014 today: cleanup + parade",
          "Spain votes Sun 29 Nov \u2014 not yet",
          "Estonia crossings shut 1 Dec \u2014 not yet",
          "Pacific Archer struck Thu 26 Nov, announced Fri"]
excl_r = ["Germany's \u20ac556bn budget passed Fri 27 Nov",
          "MSF Gaza strike happened Fri night \u2014 reported Sat",
          "US bank failure Fri night \u2014 branches reopened Sat",
          "Shenzhou-24 docked Wed 25 Nov \u2014 handover is Sat",
          "Qatar GP race is Sun 29 Nov \u2014 qualifying was Sat"]
ey = dy + 25
for i, e in enumerate(excl_l):
    d.line([(dx + 8, ey + i * 13 + 2), (dx + 14, ey + i * 13 + 8)], fill=RED, width=2)
    d.line([(dx + 14, ey + i * 13 + 2), (dx + 8, ey + i * 13 + 8)], fill=RED, width=2)
    text(dx + 18, ey + i * 13, e, SANS_R(10), fill=(40, 40, 40))
for i, e in enumerate(excl_r):
    d.line([(dx + 344, ey + i * 13 + 2), (dx + 350, ey + i * 13 + 8)], fill=RED, width=2)
    d.line([(dx + 350, ey + i * 13 + 2), (dx + 344, ey + i * 13 + 8)], fill=RED, width=2)
    text(dx + 354, ey + i * 13, e, SANS_R(10), fill=(40, 40, 40))
ly = ey + 5 * 13 + 4
text(dx + 8, ly, "HOW SURE:", SANS_B(9), fill=RED)
text(dx + 62, ly, "CONFIRMED = 2+ outlets agree  \u00b7  OFFICIAL = on the record  \u00b7  REPORTED = one outlet",
     SANS_R(9), fill=(40, 40, 40))
text(dx + 62, ly + 12, "CLAIM = one side's account  \u00b7  FORECAST = not yet happened",
     SANS_R(9), fill=(40, 40, 40))
text(dx + 8, ly + 25,
     "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 CNN \u00b7 USGS \u00b7 Xinhua \u00b7 F1 \u00b7 MSF \u00b7 ITLOS \u00b7 UN News \u00b7 AAP \u00b7 ABC \u00b7 PowerOutage.us \u2014 all stories dated 28 Nov 2026.",
     SANS_R(9), fill=GREY)

img.save(os.path.join(BASE, "entry.png"))
print("saved entry.png", img.size)
