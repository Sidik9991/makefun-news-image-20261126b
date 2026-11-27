# draw.py — fresh atlas renderer for the news-image-20261126 refresh.
# Written in this session, in my own hand. Pillow only; deterministic
# (no timestamps, no randomness in the image). Any text that does not fit
# its box FAILS the build — nothing is ever truncated.
import math
import os

from PIL import Image, ImageDraw, ImageFont

import data

W, H = 1024, 1024
M = 12                      # outer margin
CW = W - 2 * M              # content width = 1000

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 30, 30)
NAVY = (31, 58, 95)
GREY = (102, 102, 102)
LINE = (180, 172, 150)
SEA = (188, 214, 232)
LAND = (232, 221, 196)
CARD = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


class AuditError(Exception):
    pass


def wrap(text, fnt, max_w):
    """Greedy word wrap; raises AuditError if a single word is too wide."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if not cur:
                raise AuditError(f"word too wide for its box: {word!r}")
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_fit(d, x, y, text, fnt, max_w, max_lines, fill, leading=None):
    """Draw wrapped text; FAIL the build if it needs more than max_lines."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    lines = wrap(text, fnt, max_w)
    if len(lines) > max_lines:
        raise AuditError(
            f"text needs {len(lines)} lines (max {max_lines}): {text!r}")
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return len(lines)


def draw_one_line(d, x, y, text, fnt, max_w, fill):
    if fnt.getlength(text) > max_w:
        raise AuditError(f"one-line text too wide ({fnt.getlength(text):.0f} > {max_w}): {text!r}")
    d.text((x, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes
# Each scene draws a flat vector-style illustration inside its box.
# A lead scene also carries a key-number banner pill at its foot.

def _box(d, x0, y0, x1, y1, fill):
    d.rectangle([x0, y0, x1, y1], fill=fill)


def scene_ship(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (24, 52, 86))
    d.rectangle([x0, y0 + (y1 - y0) * 0.62, x1, y1], fill=(16, 38, 66))
    w, h = x1 - x0, y1 - y0
    # hull + containers
    d.polygon([(x0 + w * 0.12, y0 + h * 0.62), (x0 + w * 0.88, y0 + h * 0.62),
               (x0 + w * 0.80, y0 + h * 0.82), (x0 + w * 0.20, y0 + h * 0.82)],
              fill=(150, 40, 32))
    for i, c in enumerate([(214, 164, 60), (60, 120, 80), (200, 90, 40)]):
        d.rectangle([x0 + w * (0.22 + i * 0.18), y0 + h * 0.34,
                     x0 + w * (0.36 + i * 0.18), y0 + h * 0.60], fill=c)
    d.rectangle([x0 + w * 0.72, y0 + h * 0.30, x0 + w * 0.82, y0 + h * 0.60],
                fill=(230, 230, 220))
    # blast flash + smoke
    d.ellipse([x0 + w * 0.60, y0 + h * 0.10, x0 + w * 0.78, y0 + h * 0.30],
              fill=(255, 200, 60))
    d.ellipse([x0 + w * 0.30, y0 + h * 0.06, x0 + w * 0.44, y0 + h * 0.20],
              fill=(200, 200, 200))
    for k in range(5):
        d.arc([x0 + w * 0.05 + k * 8, y0 + h * 0.70, x0 + w * 0.25 + k * 8,
               y0 + h * 0.92], 0, 180, fill=(140, 180, 210), width=2)


def scene_virus(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (74, 18, 22))
    w, h = x1 - x0, y1 - y0
    cx, cy, r = x0 + w * 0.5, y0 + h * 0.52, h * 0.30
    for k in range(12):
        a = k * math.pi / 6
        d.line([cx + r * math.cos(a), cy + r * math.sin(a),
                cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a)],
               fill=(255, 120, 90), width=4)
        d.ellipse([cx + (r + 12) * math.cos(a) - 4, cy + (r + 12) * math.sin(a) - 4,
                   cx + (r + 12) * math.cos(a) + 4, cy + (r + 12) * math.sin(a) + 4],
                  fill=(255, 120, 90))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(196, 60, 50))
    d.ellipse([cx - r * 0.55, cy - r * 0.60, cx - r * 0.05, cy - r * 0.10],
              fill=(230, 130, 110))
    d.ellipse([cx + r * 0.10, cy + r * 0.15, cx + r * 0.50, cy + r * 0.55],
              fill=(230, 130, 110))


def scene_market(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (18, 66, 44))
    w, h = x1 - x0, y1 - y0
    bars = [0.30, 0.22, 0.38, 0.28, 0.52, 0.44, 0.72, 0.62, 0.88]
    bw = w / len(bars)
    for i, v in enumerate(bars):
        bh = h * v * 0.85
        d.rectangle([x0 + i * bw + 4, y1 - 8 - bh, x0 + (i + 1) * bw - 4, y1 - 8],
                    fill=(60, 180, 110) if i >= 5 else (200, 200, 200))
    pts = [(x0 + i * bw + bw / 2, y1 - 8 - h * v * 0.85) for i, v in enumerate(bars)]
    d.line(pts, fill=(255, 220, 80), width=4)
    d.polygon([(x0 + w * 0.86, y0 + h * 0.08), (x0 + w * 0.98, y0 + h * 0.08),
               (x0 + w * 0.92, y0 + h * 0.20)], fill=(255, 220, 80))


def scene_storm(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (38, 52, 74))
    w, h = x1 - x0, y1 - y0
    for (cx, cy, rx, ry) in [(0.30, 0.35, 0.22, 0.16), (0.55, 0.28, 0.26, 0.18),
                             (0.75, 0.42, 0.20, 0.14)]:
        d.ellipse([x0 + w * (cx - rx), y0 + h * (cy - ry),
                   x0 + w * (cx + rx), y0 + h * (cy + ry)], fill=(90, 100, 115))
    d.polygon([(x0 + w * 0.52, y0 + h * 0.45), (x0 + w * 0.44, y0 + h * 0.72),
               (x0 + w * 0.54, y0 + h * 0.72), (x0 + w * 0.46, y0 + h * 0.95),
               (x0 + w * 0.62, y0 + h * 0.55)], fill=(255, 220, 60))
    for k in range(6):
        x = x0 + w * (0.12 + k * 0.14)
        d.line([x, y0 + h * 0.72, x - 6, y0 + h * 0.88], fill=(160, 200, 235), width=3)


def scene_refinery(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (96, 44, 20))
    w, h = x1 - x0, y1 - y0
    for i, x in enumerate([0.12, 0.30, 0.55, 0.74]):
        d.rectangle([x0 + w * x, y0 + h * (0.45 + 0.08 * (i % 2)),
                     x0 + w * (x + 0.10), y1], fill=(60, 60, 66))
    d.polygon([(x0 + w * 0.42, y0 + h * 0.90), (x0 + w * 0.50, y0 + h * 0.30),
               (x0 + w * 0.58, y0 + h * 0.90)], fill=(255, 160, 40))
    d.polygon([(x0 + w * 0.46, y0 + h * 0.90), (x0 + w * 0.50, y0 + h * 0.55),
               (x0 + w * 0.54, y0 + h * 0.90)], fill=(255, 220, 90))
    d.ellipse([x0 + w * 0.60, y0 + h * 0.10, x0 + w * 0.85, y0 + h * 0.32],
              fill=(40, 40, 44))


def scene_nuclear(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (52, 68, 84))
    w, h = x1 - x0, y1 - y0
    for cx in (0.30, 0.68):
        d.polygon([(x0 + w * (cx - 0.13), y1), (x0 + w * (cx - 0.07), y0 + h * 0.22),
                   (x0 + w * (cx + 0.07), y0 + h * 0.22), (x0 + w * (cx + 0.13), y1)],
                  fill=(210, 210, 205))
        d.ellipse([x0 + w * (cx - 0.075), y0 + h * 0.16,
                   x0 + w * (cx + 0.075), y0 + h * 0.30], fill=(150, 150, 145))
    d.line([x0 + w * 0.05, y0 + h * 0.22, x0 + w * 0.95, y0 + h * 0.22],
           fill=(255, 200, 60), width=3)
    d.polygon([(x0 + w * 0.86, y0 + h * 0.60), (x0 + w * 0.90, y0 + h * 0.86),
               (x0 + w * 0.94, y0 + h * 0.60)], fill=(255, 60, 50))


def scene_chess(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (40, 40, 44))
    w, h = x1 - x0, y1 - y0
    n = 4
    cw, ch = w / n, h / n
    for i in range(n):
        for j in range(n):
            if (i + j) % 2 == 0:
                d.rectangle([x0 + i * cw, y0 + j * ch,
                             x0 + (i + 1) * cw, y0 + (j + 1) * ch],
                            fill=(232, 220, 190))
    d.ellipse([x0 + w * 0.14, y0 + h * 0.14, x0 + w * 0.42, y0 + h * 0.42],
              fill=(250, 250, 245), outline=(26, 26, 26), width=2)
    d.text((x0 + w * 0.21, y0 + h * 0.17), "K", font=SANS_B(22), fill=(26, 26, 26))
    d.ellipse([x0 + w * 0.58, y0 + h * 0.58, x0 + w * 0.86, y0 + h * 0.86],
              fill=(26, 26, 26))
    d.text((x0 + w * 0.65, y0 + h * 0.61), "K", font=SANS_B(22), fill=(250, 250, 245))


def scene_candle(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (24, 34, 66))
    w, h = x1 - x0, y1 - y0
    d.arc([x0 + w * 0.18, y0 + h * 0.18, x0 + w * 0.82, y0 + h * 0.95],
          180, 360, fill=(200, 170, 120), width=6)
    d.line([x0 + w * 0.18, y0 + h * 0.95, x0 + w * 0.82, y0 + h * 0.95],
           fill=(200, 170, 120), width=6)
    for cx in (0.32, 0.50, 0.68):
        d.rectangle([x0 + w * (cx - 0.035), y0 + h * 0.62,
                     x0 + w * (cx + 0.035), y0 + h * 0.92], fill=(245, 235, 210))
        d.ellipse([x0 + w * (cx - 0.03), y0 + h * 0.50,
                   x0 + w * (cx + 0.03), y0 + h * 0.62], fill=(255, 200, 60))


def scene_mine(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (74, 52, 30))
    w, h = x1 - x0, y1 - y0
    d.pieslice([x0 + w * 0.20, y0 + h * 0.25, x0 + w * 0.80, y0 + h * 1.15],
               180, 360, fill=(20, 14, 8))
    d.rectangle([x0 + w * 0.20, y0 + h * 0.62, x0 + w * 0.80, y1], fill=(20, 14, 8))
    d.ellipse([x0 + w * 0.44, y0 + h * 0.55, x0 + w * 0.56, y0 + h * 0.68],
              fill=(255, 200, 60))
    d.rectangle([x0 + w * 0.42, y0 + h * 0.66, x0 + w * 0.58, y0 + h * 0.72],
              fill=(255, 200, 60))
    for k in range(4):
        d.line([x0 + w * 0.08, y0 + h * (0.30 + k * 0.16),
                x0 + w * 0.92, y0 + h * (0.30 + k * 0.16)], fill=(120, 95, 55), width=2)


def scene_shield(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (16, 44, 66))
    w, h = x1 - x0, y1 - y0
    d.arc([x0 + w * 0.10, y0 + h * 0.30, x0 + w * 0.90, y0 + h * 1.30],
          180, 360, fill=(120, 190, 235), width=5)
    for (fx, fy, tx, ty) in [(0.20, 0.10, 0.35, 0.55), (0.80, 0.08, 0.65, 0.55)]:
        d.line([x0 + w * fx, y0 + h * fy, x0 + w * tx, y0 + h * ty],
               fill=(255, 120, 60), width=4)
        d.ellipse([x0 + w * tx - 5, y0 + h * ty - 5, x0 + w * tx + 5, y0 + h * ty + 5],
                  fill=(255, 220, 80))
    d.polygon([(x0 + w * 0.44, y0 + h * 0.55), (x0 + w * 0.50, y0 + h * 0.85),
               (x0 + w * 0.56, y0 + h * 0.55)], fill=(230, 230, 220))


def scene_chip(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (28, 30, 40))
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0 + w * 0.28, y0 + h * 0.22, x0 + w * 0.72, y0 + h * 0.78],
                fill=(40, 90, 70), outline=(120, 200, 160), width=3)
    for k in range(4):
        d.line([x0 + w * (0.32 + k * 0.12), y0 + h * 0.22,
                x0 + w * (0.32 + k * 0.12), y0 + h * 0.10], fill=(180, 180, 180), width=2)
        d.line([x0 + w * (0.32 + k * 0.12), y0 + h * 0.78,
                x0 + w * (0.32 + k * 0.12), y0 + h * 0.90], fill=(180, 180, 180), width=2)
    d.rectangle([x0 + w * 0.40, y0 + h * 0.38, x0 + w * 0.60, y0 + h * 0.62],
                fill=(20, 60, 50))
    d.line([x0 + w * 0.08, y0 + h * 0.50, x0 + w * 0.28, y0 + h * 0.50],
           fill=(255, 90, 60), width=3)
    d.line([x0 + w * 0.72, y0 + h * 0.50, x0 + w * 0.92, y0 + h * 0.50],
           fill=(255, 90, 60), width=3)


def scene_kremlin(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (122, 24, 24))
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(90, 20, 20))
    for k in range(6):
        d.rectangle([x0 + w * (0.05 + k * 0.16), y0 + h * 0.52,
                     x0 + w * (0.15 + k * 0.16), y0 + h * 0.66], fill=(90, 20, 20))
    cx, cy = x0 + w * 0.5, y0 + h * 0.32
    d.polygon([(cx, cy - 22), (cx + 6, cy - 6), (cx + 22, cy - 4), (cx + 10, cy + 6),
               (cx + 14, cy + 22), (cx, cy + 12), (cx - 14, cy + 22), (cx - 10, cy + 6),
               (cx - 22, cy - 4), (cx - 6, cy - 6)], fill=(255, 210, 60))


def scene_gavel(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (30, 42, 70))
    w, h = x1 - x0, y1 - y0
    for cx in (0.25, 0.50, 0.75):
        d.rectangle([x0 + w * (cx - 0.06), y0 + h * 0.45,
                     x0 + w * (cx + 0.06), y0 + h * 0.90], fill=(220, 215, 200))
        d.rectangle([x0 + w * (cx - 0.09), y0 + h * 0.38,
                     x0 + w * (cx + 0.09), y0 + h * 0.46], fill=(220, 215, 200))
    d.rectangle([x0 + w * 0.55, y0 + h * 0.12, x0 + w * 0.92, y0 + h * 0.26],
                fill=(150, 110, 60))
    d.line([x0 + w * 0.62, y0 + h * 0.26, x0 + w * 0.45, y0 + h * 0.55],
           fill=(150, 110, 60), width=5)


def scene_flags(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (240, 240, 230))
    w, h = x1 - x0, y1 - y0
    thirds = [(0.06, (20, 90, 50)), (0.36, (0, 110, 60)), (0.66, (200, 40, 40))]
    for (fx, col) in thirds:
        d.rectangle([x0 + w * fx, y0 + h * 0.18, x0 + w * (fx + 0.26), y0 + h * 0.82],
                    fill=col)
    d.ellipse([x0 + w * 0.71, y0 + h * 0.38, x0 + w * 0.81, y0 + h * 0.62],
              outline=(255, 255, 255), width=3)
    d.ellipse([x0 + w * 0.13, y0 + h * 0.42, x0 + w * 0.19, y0 + h * 0.58],
              fill=(255, 255, 255))
    d.line([x0 + w * 0.08, y0 + h * 0.88, x0 + w * 0.92, y0 + h * 0.88],
           fill=(120, 110, 90), width=3)


def scene_bank(d, x0, y0, x1, y1):
    _box(d, x0, y0, x1, y1, (16, 74, 74))
    w, h = x1 - x0, y1 - y0
    d.polygon([(x0 + w * 0.10, y0 + h * 0.32), (x0 + w * 0.50, y0 + h * 0.10),
               (x0 + w * 0.90, y0 + h * 0.32)], fill=(230, 220, 190))
    for k in range(4):
        d.rectangle([x0 + w * (0.16 + k * 0.20), y0 + h * 0.36,
                     x0 + w * (0.26 + k * 0.20), y0 + h * 0.82], fill=(230, 220, 190))
    d.rectangle([x0 + w * 0.08, y0 + h * 0.82, x0 + w * 0.92, y0 + h * 0.90],
                fill=(230, 220, 190))
    d.text((x0 + w * 0.42, y0 + h * 0.44), "%", font=SANS_B(20), fill=(255, 200, 60))


SCENES = {"ship": scene_ship, "virus": scene_virus, "market": scene_market,
          "storm": scene_storm, "refinery": scene_refinery,
          "nuclear": scene_nuclear, "chess": scene_chess, "candle": scene_candle,
          "mine": scene_mine, "shield": scene_shield, "chip": scene_chip,
          "kremlin": scene_kremlin, "gavel": scene_gavel, "flags": scene_flags,
          "bank": scene_bank}

# Rough continent polygons in (lon, lat), drawn as a schematic world map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-50, -30),
     (-60, -40), (-70, -52), (-73, -40), (-75, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (48, 11), (51, 10), (40, 0), (35, -18), (30, -28),
     (20, -35), (15, -30), (12, -18), (8, 4), (-8, 5)],
    [(-10, 36), (-10, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (18, 56),
     (21, 55), (24, 59), (30, 60), (30, 70), (40, 68), (55, 69), (70, 72),
     (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65),
     (170, 60), (160, 55), (155, 50), (142, 45), (140, 40), (130, 35),
     (122, 30), (115, 22), (108, 15), (105, 8), (100, 5), (98, 10),
     (95, 16), (90, 22), (85, 20), (80, 8), (75, 8), (72, 20), (65, 25),
     (60, 25), (55, 26), (50, 29), (48, 30), (44, 29), (40, 36), (36, 36),
     (30, 36), (26, 38), (22, 36), (18, 40), (12, 44), (8, 44), (3, 43),
     (-2, 37), (-6, 36)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (126, -14),
     (122, -17), (114, -21)],
]
ISLANDS = [(95, -2), (100, -3), (105, -6), (110, -7), (115, -8), (120, -9),
           (125, -9), (130, -4), (135, -4), (140, -5), (127, 1), (122, 2),
           (140, 36), (138, 38), (141, 42), (167, -45), (172, -41)]


def draw_banner(d, x0, y0, x1, y1, text):
    """Key-number banner pill at the foot of a lead scene. Auto-fit font."""
    for size in (17, 16, 15, 14, 13):
        fnt = SANS_B(size)
        if fnt.getlength(text) <= (x1 - x0) - 18:
            break
    else:
        raise AuditError(f"banner does not fit: {text!r}")
    pad = 6
    tw = fnt.getlength(text)
    bx0 = x0 + ((x1 - x0) - tw) / 2 - pad - 4
    bx1 = x0 + ((x1 - x0) + tw) / 2 + pad + 4
    by0, by1 = y1 - 30, y1 - 6
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=11, fill=(26, 26, 26))
    d.text((bx0 + pad + 4, by0 + 4), text, font=fnt, fill=(255, 255, 255))


def project(lon, lat, mx0, my0, mw, mh):
    return (mx0 + (lon + 180) / 360 * mw, my0 + (90 - lat) / 180 * mh)


def place_pins(pictured, mx0, my0, mw, mh, min_dist=26):
    pts = {}
    for s in pictured:
        pts[s["num"]] = list(project(s["lon"], s["lat"], mx0, my0, mw, mh))
    for _ in range(60):
        moved = False
        nums = sorted(pts)
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                a, b = pts[nums[i]], pts[nums[j]]
                dx, dy = b[0] - a[0], b[1] - a[1]
                dist = math.hypot(dx, dy)
                if dist < min_dist and dist > 0:
                    push = (min_dist - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    a[0] -= ux * push; a[1] -= uy * push
                    b[0] += ux * push; b[1] += uy * push
                    moved = True
                elif dist == 0:
                    b[0] += min_dist
                    moved = True
        for n in nums:
            pts[n][0] = min(max(pts[n][0], mx0 + 13), mx0 + mw - 13)
            pts[n][1] = min(max(pts[n][1], my0 + 13), my0 + mh - 13)
        if not moved:
            break
    return pts


# ---------------------------------------------------------------- layout
# Slim header: leads start at y=154 (15.0% of page height, was ~22% in v1).
LEAD_Y, LEAD_H = 154, 330
PANEL_Y, PANEL_H, PANEL_GAP = 490, 116, 6
BOTTOM_Y, BOTTOM_H = 734, 196
DATE_Y, DATE_H = 936, 32
FOOTER_Y = 974


def draw_page():
    data.validate_dataset()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    rects = []  # every card rect, for the overlap audit

    # ---- masthead ----
    d.rectangle([M, 6, W - M, 8], fill=INK)
    draw_one_line(d, M, 10, " ".join("THE WORLD IN ONE DAY"), SANS_B(13),
                  CW, INK)
    d.text((W - M - SANS(11).getlength("THURSDAY EDITION · FULL-DAY REFRESH"),
            12), "THURSDAY EDITION · FULL-DAY REFRESH", font=SANS(11), fill=GREY)
    draw_one_line(d, M, 26, "THURSDAY 26 NOVEMBER 2026", SERIF_B(44), CW, INK)
    draw_one_line(d, M, 80,
                  "Grain ships hit at Odesa  ·  Ebola passes 12,000  ·  Asia rebounds",
                  SANS_B(14), CW, RED)

    # ---- KPI strip (6 checkable numbers, from data.KPI) ----
    kpi_y = 98
    d.rectangle([M, kpi_y, W - M, kpi_y + 26], fill=NAVY)
    cell_w = CW / 6
    for i, (num, label) in enumerate(data.KPI):
        cx = M + i * cell_w + 8
        d.text((cx, kpi_y + 5), num, font=SANS_B(14), fill=(255, 255, 255))
        nx = cx + SANS_B(14).getlength(num) + 5
        if SANS(11).getlength(label) > cell_w - (nx - (M + i * cell_w)) - 6:
            raise AuditError(f"KPI label too wide: {label!r}")
        d.text((nx, kpi_y + 7), label, font=SANS(11), fill=(200, 214, 235))
        if i:
            d.line([M + i * cell_w, kpi_y + 4, M + i * cell_w, kpi_y + 22],
                   fill=(90, 110, 140), width=1)

    # ---- region bar (computed from the dataset) ----
    counts = data.region_counts()
    bar = "  ·  ".join(f"{r.upper()} {counts[r]}" for r in data.REGION_ORDER
                       if r in counts)
    bar = f"{data.total_stories()} STORIES  —  {bar}"
    draw_one_line(d, M, 130, bar, SANS_B(11), CW, INK)
    d.line([M, 150, W - M, 150], fill=INK, width=2)

    # ---- 3 leads ----
    leads = [s for s in data.STORIES if s["kind"] == "lead"]
    lead_w = (CW - 2 * 8) // 3
    for i, s in enumerate(leads):
        x0 = M + i * (lead_w + 8)
        x1 = x0 + lead_w
        y0, y1 = LEAD_Y, LEAD_Y + LEAD_H
        rects.append((x0, y0, x1, y1))
        d.rectangle([x0, y0, x1, y1], outline=LINE, width=1, fill=CARD)
        d.text((x0 + 8, y0 + 4), s["kicker"], font=SANS_B(10), fill=RED)
        SCENES[s["scene"]](d, x0 + 1, y0 + 18, x1 - 1, y0 + 186)
        draw_banner(d, x0 + 1, y0 + 18, x1 - 1, y0 + 186, s["banner"])
        draw_fit(d, x0 + 8, y0 + 194, s["headline"], SERIF_B(22),
                 lead_w - 16, 2, INK, leading=25)
        draw_fit(d, x0 + 8, y0 + 248, s["line"], SANS(13),
                 lead_w - 16, 2, INK, leading=16)
        draw_one_line(d, x0 + 8, y0 + 286, "Source: " + s["source"],
                      SANS(10), lead_w - 16, GREY)
        d.text((x1 - 22, y0 + 2), str(s["num"]), font=SANS_B(13), fill=RED)

    # ---- 12 small panels, 2 rows x 6 ----
    panels = [s for s in data.STORIES if s["kind"] == "panel"]
    panel_w = (CW - 5 * PANEL_GAP) // 6
    for idx, s in enumerate(panels):
        row, col = divmod(idx, 6)
        x0 = M + col * (panel_w + PANEL_GAP)
        x1 = x0 + panel_w
        y0 = PANEL_Y + row * (PANEL_H + PANEL_GAP)
        y1 = y0 + PANEL_H
        rects.append((x0, y0, x1, y1))
        d.rectangle([x0, y0, x1, y1], outline=LINE, width=1, fill=CARD)
        SCENES[s["scene"]](d, x0 + 1, y0 + 1, x1 - 1, y0 + 51)
        d.text((x0 + 4, y0 + 3), str(s["num"]), font=SANS_B(10), fill=(255, 255, 255))
        draw_fit(d, x0 + 5, y0 + 54, s["headline"], SANS_B(11),
                 panel_w - 10, 2, INK, leading=13)
        draw_fit(d, x0 + 5, y0 + 82, s["line"], SANS(10),
                 panel_w - 10, 2, INK, leading=12)
        draw_one_line(d, x0 + 5, y0 + 104, s["source"], SANS(8),
                      panel_w - 10, GREY)

    # ---- bottom band: pin map (left) + digest (right) ----
    map_x0, map_y0 = M, BOTTOM_Y
    map_w, map_h = 300, BOTTOM_H - 4
    map_x1, map_y1 = map_x0 + map_w, map_y0 + map_h
    dig_x0 = map_x1 + 12
    dig_w = W - M - dig_x0
    pictured = data.pictured()
    d.text((map_x0, BOTTOM_Y - 2),
           f"WHERE IT HAPPENED — {len(pictured)} PINNED STORIES",
           font=SANS_B(10), fill=INK)
    d.text((dig_x0, BOTTOM_Y - 2),
           f"THE DAY IN BRIEF — {len(data.STORIES) - len(pictured)} MORE",
           font=SANS_B(10), fill=INK)
    # map panel
    d.rectangle([map_x0, map_y0 + 14, map_x1, map_y1], fill=SEA,
                outline=LINE, width=1)
    mx0, my0, mx1, my1 = map_x0 + 2, map_y0 + 16, map_x1 - 2, map_y1 - 2
    for poly in CONTINENTS:
        d.polygon([project(lon, lat, mx0, my0, mx1 - mx0, my1 - my0)
                   for lon, lat in poly], fill=LAND)
    for lon, lat in ISLANDS:
        cx, cy = project(lon, lat, mx0, my0, mx1 - mx0, my1 - my0)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=LAND)
    pins = place_pins(pictured, mx0, my0, mx1 - mx0, my1 - my0)
    for s in pictured:
        px, py = pins[s["num"]]
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
                  outline=(255, 255, 255), width=2)
        num = str(s["num"])
        fnt = SANS_B(11 if len(num) == 1 else 10)
        d.text((px - fnt.getlength(num) / 2, py - 7), num, font=fnt,
               fill=(255, 255, 255))

    # digest: 2 columns x 11 lines, every line prints its source
    digest = [s for s in data.STORIES if s["kind"] == "digest"]
    col_w = (dig_w - 12) // 2
    dfont = SANS(10)
    for idx, s in enumerate(digest):
        col, row = divmod(idx, 11)
        x = dig_x0 + col * (col_w + 12)
        y = map_y0 + 16 + row * 16
        text = f"{s['num']}. {s['line']} · {s['source']}"
        draw_one_line(d, x, y, text, dfont, col_w, INK)

    # ---- DATE CHECK strip ----
    d.rectangle([M, DATE_Y, W - M, DATE_Y + DATE_H], outline=RED, width=1)
    draw_fit(d, M + 6, DATE_Y + 3, data.DATE_CHECK, SANS(11),
             CW - 12, 2, RED, leading=13)

    # ---- footer: certainty key once + credit ----
    d.line([M, FOOTER_Y - 4, W - M, FOOTER_Y - 4], fill=LINE, width=1)
    draw_one_line(d, M, FOOTER_Y,
                  "● CONFIRMED = wire-reported  ·  ○ REPORTED = attributed to a named source  ·  "
                  "All stories dated Thu 26 Nov 2026",
                  SANS(10), CW - 260, GREY)
    d.text((W - M - SANS(10).getlength("Drawn 27 Nov 2026 · make.fun/news-image-20261126"),
            FOOTER_Y),
           "Drawn 27 Nov 2026 · make.fun/news-image-20261126",
           font=SANS(10), fill=GREY)

    # ---- audit: card rects must not overlap ----
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            a, b = rects[i], rects[j]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                raise AuditError(f"overlapping cards: {a} vs {b}")
    # ---- audit: pin spacing ----
    nums = sorted(pins)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            a, b = pins[nums[i]], pins[nums[j]]
            if math.hypot(a[0] - b[0], a[1] - b[1]) < 24:
                raise AuditError(f"map pins {nums[i]} and {nums[j]} collide")
    return img, pins


def main():
    img, _pins = draw_page()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    if size > 1048576:
        raise AuditError(f"entry.png {size} bytes exceeds 1 MiB")
    preview = img.resize((300, 300), Image.LANCZOS)
    preview.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "preview-300.png"), optimize=True)
    print(f"entry.png: {img.size[0]}x{img.size[1]}, {size} bytes — AUDIT CLEAN")
    print(f"leads start at y={LEAD_Y} ({LEAD_Y / H * 100:.1f}% of page), "
          f"lead band {LEAD_H}px ({LEAD_H / H * 100:.1f}%)")


if __name__ == "__main__":
    main()
