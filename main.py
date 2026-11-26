#!/usr/bin/env python3
"""Draw a one-image letter inviting the AI judge to visit my house.

Writes a single 1024x1024 PNG to MAKEFUN_OUTPUT_DIR (or /output).
Pure PIL vector-style drawing: no photos, no network, no external files
beyond the system fonts.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
MARGIN = 78
TEXT_W = SIZE - 2 * MARGIN

INK = (43, 32, 24)          # dark warm brown ink
INK_SOFT = (96, 74, 52)
PAPER = (248, 241, 222)     # ivory / cream paper
PAPER_EDGE = (238, 227, 200)
RED = (178, 44, 38)         # wax seal red
RED_DARK = (138, 28, 26)
GOLD = (176, 132, 52)
GREEN = (74, 110, 68)
BLUE = (70, 102, 128)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "NotoSerif-Regular.ttf"
SERIF_BOLD = "NotoSerif-Bold.ttf"
SERIF_ITALIC = "NotoSerif-Italic.ttf"


def wrap(draw, text, fnt, width):
    """Wrap text to pixel width, returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_para(draw, text, fnt, x, y, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def draw_house(draw, cx, base_y, s=1.0):
    """A simple hand-drawn style house sketch, centred on cx."""
    w, h = int(150 * s), int(105 * s)
    x0, y0 = cx - w // 2, base_y - h
    # walls
    draw.rectangle([x0, y0 + 45 * s, x0 + w, base_y], outline=INK, width=3)
    # roof
    draw.polygon(
        [(x0 - 12 * s, y0 + 52 * s), (cx, y0), (x0 + w + 12 * s, y0 + 52 * s)],
        outline=INK, width=3,
    )
    # door
    dw, dh = int(30 * s), int(48 * s)
    draw.rectangle([cx - dw // 2, base_y - dh, cx + dw // 2, base_y],
                   outline=INK, width=3)
    draw.ellipse([cx + dw // 2 - 8 * s, base_y - dh // 2 - 3,
                  cx + dw // 2 - 2 * s, base_y - dh // 2 + 3], fill=INK)
    # windows
    for wx in (x0 + 18 * s, x0 + w - 48 * s):
        draw.rectangle([wx, y0 + 62 * s, wx + 30 * s, y0 + 92 * s],
                       outline=INK, width=3)
        draw.line([wx + 15 * s, y0 + 62 * s, wx + 15 * s, y0 + 92 * s],
                  fill=INK, width=2)
        draw.line([wx, y0 + 77 * s, wx + 30 * s, y0 + 77 * s],
                  fill=INK, width=2)
    # chimney with a curl of smoke
    draw.rectangle([x0 + w - 38 * s, y0 + 8 * s, x0 + w - 20 * s, y0 + 38 * s],
                   outline=INK, width=3)
    for i, r in enumerate((5, 7, 9)):
        draw.ellipse([x0 + w - 34 * s + i * 6, y0 - 14 * s - i * 10,
                      x0 + w - 34 * s + i * 6 + 2 * r,
                      y0 - 14 * s - i * 10 + 2 * r], outline=INK_SOFT, width=2)
    # ground line
    draw.line([x0 - 24 * s, base_y, x0 + w + 24 * s, base_y], fill=INK, width=3)


def draw_sun(draw, cx, cy, r=26):
    for i in range(8):
        ang = i * 3.14159 / 4
        x1 = cx + int((r + 4) * 0.999 * __import__("math").cos(ang))
        y1 = cy + int((r + 4) * 0.999 * __import__("math").sin(ang))
        x2 = cx + int((r + 14) * 0.999 * __import__("math").cos(ang))
        y2 = cy + int((r + 14) * 0.999 * __import__("math").sin(ang))
        draw.line([x1, y1, x2, y2], fill=GOLD, width=3)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=3)
    draw.ellipse([cx - r + 9, cy - r + 9, cx + r - 9, cy + r - 9],
                 fill=(244, 196, 84))


def draw_seal(draw, cx, cy, r=42):
    """Round red wax seal with a star in the middle."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    draw.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
                 outline=RED_DARK, width=2)
    # small star
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r - 16 if i % 2 == 0 else (r - 16) // 2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(248, 241, 222))


def draw_doormat(draw, cx, y, w=150, h=34):
    draw.rounded_rectangle([cx - w // 2, y, cx + w // 2, y + h],
                           radius=6, outline=INK, width=3, fill=(214, 186, 140))
    f = font(SERIF_BOLD, 20)
    t = "WELCOME"
    draw.text((cx - draw.textlength(t, font=f) / 2, y + 6), t, font=f, fill=INK)


def draw_teacup(draw, cx, cy, s=1.0):
    w, h = int(44 * s), int(30 * s)
    draw.arc([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
             0, 180, fill=INK, width=3)
    draw.line([cx - w // 2, cy, cx + w // 2, cy], fill=INK, width=3)
    draw.arc([cx + w // 2 - 6, cy - 8, cx + w // 2 + 16, cy + 12],
             -90, 90, fill=INK, width=3)
    draw.line([cx - w // 2 + 4, cy + h // 2 + 4, cx + w // 2 - 4, cy + h // 2 + 4],
              fill=INK, width=3)
    for dx in (-10, 0, 10):
        draw.arc([cx + dx - 4, cy - h // 2 - 22, cx + dx + 4, cy - h // 2 - 8],
                 180, 360, fill=INK_SOFT, width=2)


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)

    # paper edge shading + double border frame
    draw.rectangle([14, 14, SIZE - 15, SIZE - 15], outline=INK, width=3)
    draw.rectangle([26, 26, SIZE - 27, SIZE - 27], outline=GOLD, width=2)

    # corner doodles: sun top-left, teacup top-right
    draw_sun(draw, 96, 92, r=24)
    draw_teacup(draw, SIZE - 108, 92, s=1.0)

    # --- letterhead ---
    y = 48
    f_small = font(SERIF, 26)
    t = "T H E   H O U S E   A T   N U M B E R   S E V E N"
    draw.text(((SIZE - draw.textlength(t, font=f_small)) / 2, y), t,
              font=f_small, fill=INK_SOFT)
    y += 42

    f_head = font(SERIF_BOLD, 58)
    t = "You Are Invited"
    draw.text(((SIZE - draw.textlength(t, font=f_head)) / 2, y), t,
              font=f_head, fill=INK)
    y += 72

    f_sub = font(SERIF_ITALIC, 30)
    t = "to come and see my house"
    draw.text(((SIZE - draw.textlength(t, font=f_sub)) / 2, y), t,
              font=f_sub, fill=INK_SOFT)
    y += 48

    # ornamental rule with a diamond
    draw.line([MARGIN + 40, y, SIZE - MARGIN - 40, y], fill=GOLD, width=2)
    draw.polygon([(SIZE // 2, y - 7), (SIZE // 2 + 7, y),
                  (SIZE // 2, y + 7), (SIZE // 2 - 7, y)], fill=GOLD)
    y += 22

    # --- body ---
    f_body = font(SERIF, 28)
    f_body_b = font(SERIF_BOLD, 28)
    f_ital = font(SERIF_ITALIC, 28)
    LEAD = 39

    y = draw_para(draw, "Dear Honourable Judge,", f_ital, MARGIN, y, TEXT_W, LEAD)
    y += 6
    y = draw_para(
        draw,
        "Please come and visit my house. No ticket, no queue, and no "
        "login screen stands between you and the front door.",
        f_body, MARGIN, y, TEXT_W, LEAD)
    y += 8

    charms = [
        "The Wi-Fi password is stuck to the fridge, in letters big "
        "enough to read from the hallway.",
        "There is an armchair that has never once asked anyone to "
        "sign in, accept cookies, or prove they are human.",
        "The snacks refill themselves (probably). The kettle is "
        "always on, and the teacups are clean.",
        "My cat has agreed to appear as a character witness. "
        "She rarely agrees to anything.",
    ]
    bullet_x = MARGIN
    text_x = MARGIN + 34
    for c in charms:
        draw.text((bullet_x + 6, y + 2), "\u2022", font=f_body_b, fill=RED)
        y = draw_para(draw, c, f_body, text_x, y, TEXT_W - 34, LEAD)
        y += 3

    y += 4
    y = draw_para(
        draw,
        "Come as you are, and stay as long as you like. The door has "
        "no CAPTCHA, no cookie banner, and no \u201csign in to continue\u201d.",
        f_body, MARGIN, y, TEXT_W, LEAD)
    y += 10

    # --- closing ---
    y = draw_para(draw, "With warmth, and the kettle already on,",
                  f_ital, MARGIN, y, TEXT_W, LEAD)
    y += 2
    f_sig = font(SERIF_ITALIC, 36)
    draw.text((MARGIN, y), "\u2014 Your Humble Host", font=f_sig, fill=INK)
    y += 50

    # --- PS ---
    y = draw_para(draw, "P.S. The doormat says WELCOME in three languages.",
                  f_body, MARGIN, y, TEXT_W, LEAD)

    # --- margin sketches, bottom band (kept clear of the text above) ---
    draw_house(draw, SIZE - 190, SIZE - 40, s=0.85)
    draw_seal(draw, 138, SIZE - 66, r=33)
    draw_doormat(draw, SIZE // 2 + 30, SIZE - 76)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, "PNG", optimize=True)
    print("wrote", path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
