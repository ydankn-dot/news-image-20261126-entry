#!/usr/bin/env python3
"""Draw the front page for Thursday 26 November 2026.

Fresh build for make.fun news-image-20261126. Pillow only, no network,
no clock: the output is fully determined by this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GOLD = (176, 124, 30)
GREY = (90, 88, 80)
LIGHT = (233, 227, 210)
SKY_TOP = (38, 52, 84)
SKY_MID = (120, 84, 96)
SKY_LOW = (214, 138, 74)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, text, fnt, x, y, max_w, leading, color=INK):
    lines = wrap(d, text, fnt, max_w)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(d, x0, x1, y, color=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_refinery_scene(img, x0, y0, x1, y1):
    """Dusk refinery under attack: towers, tanks, flames, smoke, drones.

    Drawn on its own layer so nothing escapes the frame.
    """
    w, h = x1 - x0, y1 - y0
    sc = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(sc)
    # sky bands
    bands = 24
    for i in range(bands):
        t = i / (bands - 1)
        r = int(SKY_TOP[0] + (SKY_LOW[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_LOW[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_LOW[2] - SKY_TOP[2]) * t)
        yy0 = h * i // bands
        yy1 = h * (i + 1) // bands
        d.rectangle([0, yy0, w, yy1], fill=(r, g, b))
    # low sun
    cx, cy = int(w * 0.72), int(h * 0.42)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(232, 176, 92))
    # ground
    gy = int(h * 0.82)
    d.rectangle([0, gy, w, h], fill=(28, 26, 30))
    # storage tanks (left)
    for tx, tw, th in ((14, 74, 52), (96, 62, 44)):
        d.rectangle([tx, gy - th, tx + tw, gy], fill=(52, 48, 52))
        d.ellipse([tx, gy - th - 10, tx + tw, gy - th + 10], fill=(70, 64, 70))
    # distillation towers (centre-right)
    for tx, tw, th in ((190, 34, 150), (232, 26, 128), (266, 20, 104)):
        d.rectangle([tx, gy - th, tx + tw, gy], fill=(40, 38, 44))
        d.rectangle([tx - 4, gy - th - 8, tx + tw + 4, gy - th], fill=(40, 38, 44))
        for py in range(gy - th + 14, gy - 8, 18):
            d.line([(tx - 3, py), (tx + tw + 3, py)], fill=(96, 90, 96), width=2)
    # flare stack with flame (kept inside the frame)
    fx = 330
    d.rectangle([fx - 5, gy - 130, fx + 5, gy], fill=(44, 40, 46))
    d.polygon([(fx - 16, gy - 130), (fx, gy - 164), (fx + 16, gy - 130)],
              fill=(240, 140, 40))
    d.polygon([(fx - 8, gy - 130), (fx, gy - 148), (fx + 8, gy - 130)],
              fill=(250, 210, 90))
    # fire at tower base
    for bx, bw, bh in ((186, 46, 34), (236, 34, 26)):
        d.polygon([(bx, gy), (bx + bw // 2, gy - bh), (bx + bw, gy)],
                  fill=(238, 120, 30))
        d.polygon([(bx + 8, gy), (bx + bw // 2, gy - bh + 12), (bx + bw - 8, gy)],
                  fill=(250, 200, 80))
    # smoke plumes, kept inside the frame
    for sx, sy, sr in ((210, 44, 20), (238, 26, 24), (268, 12, 22),
                       (200, 66, 16)):
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                  fill=(120, 112, 108))
    # drones: small dark shapes with rotors
    for dx, dy in ((60, 34), (380, 58)):
        d.ellipse([dx - 12, dy - 3, dx + 12, dy + 3], fill=(18, 18, 20))
        d.line([(dx - 18, dy - 6), (dx + 18, dy - 6)], fill=(18, 18, 20), width=2)
        d.line([(dx, dy + 3), (dx, dy + 12)], fill=(18, 18, 20), width=2)
    img.paste(sc, (x0, y0))
    d2 = ImageDraw.Draw(img)
    d2.rectangle([x0, y0, x1, y1], outline=INK, width=3)


def pictogram(d, kind, x0, y0, x1, y1):
    """Small drawn icon strip at the top of a story card."""
    d.rectangle([x0, y0, x1, y1], fill=LIGHT, outline=INK, width=1)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "tariff":
        # rising bar chart with a percent sign
        base = y1 - 10
        for i, h in enumerate((14, 22, 30, 42)):
            bx = x0 + 18 + i * 26
            d.rectangle([bx, base - h, bx + 16, base], fill=BLUE)
        d.text((x0 + 132, y0 + 8), "%", font=font(SANS_B, 34), fill=RED)
    elif kind == "fire":
        d.polygon([(cx - 26, y1 - 12), (cx, y0 + 8), (cx + 26, y1 - 12)],
                  fill=(238, 120, 30))
        d.polygon([(cx - 13, y1 - 12), (cx, y0 + 26), (cx + 13, y1 - 12)],
                  fill=(250, 200, 80))
        d.rectangle([x0 + 14, y1 - 8, x1 - 14, y1 - 4], fill=INK)
    elif kind == "drone":
        d.ellipse([cx - 34, cy - 6, cx + 34, cy + 6], fill=INK)
        d.line([(cx - 44, cy - 12), (cx + 44, cy - 12)], fill=INK, width=3)
        d.polygon([(cx + 34, cy - 4), (cx + 58, cy + 10), (cx + 30, cy + 8)],
                  fill=(238, 120, 30))
        d.ellipse([cx + 52, cy + 2, cx + 66, cy + 16], fill=(250, 200, 80))
    elif kind == "rocket":
        d.polygon([(cx, y0 + 6), (cx + 12, cy + 6), (cx + 8, y1 - 18),
                   (cx - 8, y1 - 18), (cx - 12, cy + 6)], fill=RED)
        d.ellipse([cx - 6, cy - 4, cx + 6, cy + 8], fill=PAPER)
        d.polygon([(cx - 4, y1 - 18), (cx, y1 - 4), (cx + 4, y1 - 18)],
                  fill=(250, 200, 80))
        d.ellipse([x1 - 26, y0 + 8, x1 - 12, y0 + 22], fill=GOLD)
    elif kind == "shield":
        d.polygon([(cx, y0 + 8), (cx + 26, y0 + 16), (cx + 26, cy + 10),
                   (cx, y1 - 10), (cx - 26, cy + 10), (cx - 26, y0 + 16)],
                  fill=BLUE)
        d.line([(cx - 12, cy), (cx - 3, cy + 10), (cx + 14, cy - 12)],
               fill=(255, 255, 255), width=4)
    elif kind == "market":
        pts = [(x0 + 16, y0 + 16), (x0 + 60, y0 + 30), (x0 + 100, y0 + 24),
               (x0 + 140, y0 + 44), (x0 + 180, y0 + 40), (x0 + 216, y0 + 56)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(x0 + 216, y0 + 56), (x0 + 196, y0 + 52), (x0 + 212, y0 + 34)],
                  fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    X1 = W - M

    # ---- masthead ----
    d.text((M, 26), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 56), fill=INK)
    d.text((M, 96), "THURSDAY 26 NOVEMBER 2026",
           font=font(SANS_B, 21), fill=RED)
    d.text((X1 - 300, 96), "ONE DAY  ·  ONE PAGE",
           font=font(SANS_B, 21), fill=GREY)
    rule(d, M, X1, 132, width=4)
    rule(d, M, X1, 138, width=1)

    # ---- lead headline ----
    head_f = font(SERIF_B, 38)
    d.text((M, 150), "OIL SPIKES AS HOUTHIS CLAIM", font=head_f, fill=INK)
    d.text((M, 196), "STRIKE ON SAUDI REFINERY", font=head_f, fill=INK)
    rule(d, M, X1, 246, width=1)

    # ---- lead text (left) + scene (right) ----
    lx, lw = M, 470
    sx0, sx1 = 516, X1
    sy0, sy1 = 258, 470
    deck_f = font(SERIF, 21)
    y = para(d, "Yemen's Houthis say they hit Ras Tanura, the kingdom's "
             "largest refinery, and Riyadh's financial district. Saudi "
             "air defences say they shot down four drones.",
             deck_f, lx, 258, lw, 27)
    body_f = font(SERIF, 16)
    y = para(d, "Brent crude settled at $94.61 a barrel, up 3.5%, as traders "
             "weighed the risk to Middle East supplies. The claim has not "
             "been independently confirmed.", body_f, lx, y + 10, lw, 22)
    y = para(d, "A day earlier, a strike on a Riyadh tower housing the "
             "Public Investment Fund injured 11 people.",
             body_f, lx, y + 8, lw, 22)
    draw_refinery_scene(img, sx0, sy0, sx1, sy1)
    cap_f = font(SANS, 13)
    para(d, "Ras Tanura refinery, Saudi Arabia. Smoke rises after the "
         "claimed drone attack. (Drawn illustration)", cap_f,
         sx0, 478, sx1 - sx0, 17, color=GREY)

    rule(d, M, X1, 528, width=2)

    # ---- story grid: 2 rows x 3 cols ----
    cards = [
        ("tariff", "TRADE", "TRUMP UNVEILS NEW TARIFFS",
         "US proposes duties on 14 partners: China 20%, the EU 15%."),
        ("fire", "EGYPT", "HIGHWAY FIRE KILLS AT LEAST 30",
         "A fuel tanker overturns and burns on a Cairo ring road; "
         "25 more are injured."),
        ("drone", "UKRAINE WAR", "DRONES KILL 7; KYIV HITS REFINERIES",
         "Russian drones strike six regions. Kyiv says it hit three "
         "refineries and five jets."),
        ("rocket", "SPACE", "PAKISTAN'S FIRST ASTRONAUT IN ORBIT",
         "Zeeshan Ali joins China's Tiangong station, the first "
         "foreign astronaut there."),
        ("shield", "COLOMBIA", "20 HOSTAGES FREED AFTER 17 HOURS",
         "Police storm a supermarket and free 20 people held "
         "hostage overnight."),
        ("market", "MARKETS", "TAIWAN SHARES PLUNGE 1,927 POINTS",
         "Stocks slide on tariff fears; the NT dollar weakens past "
         "33 to the US dollar."),
    ]
    cw, ch = 312, 184
    gx = [M, M + cw + 20, M + 2 * (cw + 20)]
    gy = [540, 540 + ch + 12]
    for i, (kind, kicker, head, body) in enumerate(cards):
        x0 = gx[i % 3]
        y0 = gy[i // 3]
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
        pictogram(d, kind, x0 + 1, y0 + 1, x1 - 1, y0 + 62)
        d.text((x0 + 10, y0 + 70), kicker, font=font(SANS_B, 14), fill=RED)
        head_f = font(SERIF_B, 18)
        head_lines = wrap(d, head, head_f, cw - 20)
        hy = y0 + 92
        for ln in head_lines:
            d.text((x0 + 10, hy), ln, font=head_f, fill=INK)
            hy += 22
        para(d, body, font(SERIF, 14), x0 + 10, hy + 4, cw - 20, 18)

    # ---- bottom strip ----
    rule(d, M, X1, 936, width=2)
    strip_f = font(SANS, 14)
    para(d, "ALSO TODAY:  Poland plans a no-fly zone on its Ukraine border  ·  "
         "Eurostar strike cancels London-Paris trains  ·  BBC appeals Trump's "
         "$10bn lawsuit  ·  India marks Constitution Day",
         strip_f, M, 948, X1 - M, 19)
    src_f = font(SANS, 13)
    d.text((M, 994), "Sources: Reuters, AP, AFP, Al Jazeera — 26 November 2026 editions.",
           font=src_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
