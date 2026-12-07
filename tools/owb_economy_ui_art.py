"""Replace the OWB economy's interface art with original drawings and existing icons.

Every drawer returns an image the size of the OWB file it replaces, with the same
frame strip layout, so GUI positions, frame numbers and button states keep working.
Market equipment pictures are centred composites of Azir's own Runeterra tech icons
where they exist, otherwise of the closest vanilla HOI4 icon.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from owb_economy_currency_art import SS, coin, dds, load_dds

INK = (22, 20, 26)
PANEL = (38, 34, 40)
BRONZE = (132, 96, 46)
GOLD = (222, 184, 92)
PALE = (250, 230, 170)
TEAL = (70, 200, 186)
RED = (190, 56, 48)
GREEN = (110, 196, 92)


def _big(w, h, fill=(0, 0, 0, 0)):
    return Image.new("RGBA", (w * SS, h * SS), fill)


def _small(image, w, h):
    return image.resize((w, h), Image.LANCZOS)


def _strip(frames):
    width = sum(f.width for f in frames)
    out = Image.new("RGBA", (width, frames[0].height), (0, 0, 0, 0))
    x = 0
    for frame in frames:
        out.alpha_composite(frame, (x, 0))
        x += frame.width
    return out


def _frames(w, h, n, draw):
    fw = w // n
    return _strip([draw(fw, h, i) for i in range(n)])


def _vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = [int(v) for v in box]
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        draw.line((x0, y, x1 - 1, y), fill=tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3)) + (255,))


def _frame_box(draw, box, width, colour=GOLD, inner=BRONZE):
    x0, y0, x1, y1 = box
    draw.rectangle(box, outline=colour, width=width)
    d = width * 2
    draw.rectangle((x0 + d, y0 + d, x1 - d, y1 - d), outline=inner, width=max(1, width // 2))


def panel(w, h, insets=(), alpha=255):
    image = _big(w, h)
    draw = ImageDraw.Draw(image)
    _vgrad(draw, (0, 0, w * SS, h * SS), (48, 42, 46), (26, 23, 28))
    for (x0, y0, x1, y1) in insets:
        box = (x0 * SS, y0 * SS, x1 * SS, y1 * SS)
        draw.rounded_rectangle(box, radius=3 * SS, fill=(14, 13, 17, 255), outline=BRONZE, width=SS)
    _frame_box(draw, (SS, SS, w * SS - SS, h * SS - SS), 2 * SS)
    out = _small(image, w, h)
    if alpha < 255:
        out.putalpha(alpha)
    return out


def button(w, h, state=0):
    image = _big(w, h)
    draw = ImageDraw.Draw(image)
    top, bottom = [((150, 110, 54), (92, 64, 30)), ((176, 134, 66), (112, 80, 38)), ((84, 60, 28), (120, 88, 44))][min(state, 2)]
    draw.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), radius=3 * SS, fill=bottom + (255,))
    inner = Image.new("RGBA", image.size, (0, 0, 0, 0))
    _vgrad(ImageDraw.Draw(inner), (0, 0, w * SS, h * SS), top, bottom)
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((SS, SS, w * SS - SS, h * SS - SS), radius=3 * SS, fill=255)
    image.paste(inner, (0, 0), mask)
    draw.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), radius=3 * SS, outline=GOLD, width=SS)
    return _small(image, w, h)


def slot(w, h):
    image = _big(w, h)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), radius=2 * SS, fill=(16, 14, 18, 255), outline=GOLD, width=SS)
    draw.line((3 * SS, 2 * SS, w * SS - 3 * SS, 2 * SS), fill=BRONZE, width=SS)
    return _small(image, w, h)


def ring(fw, h, i):
    image = _big(fw, h)
    draw = ImageDraw.Draw(image)
    r = min(fw, h) * SS * (0.22 + 0.06 * i)
    c = (fw * SS / 2, h * SS / 2)
    for k, alpha in ((3, 60), (2, 120), (1, 255)):
        width = int(SS * 1.5 * k)
        draw.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), outline=GOLD + (alpha,), width=width)
    return _small(image, fw, h).filter(ImageFilter.GaussianBlur(0.4))


def glow(fw, h, i):
    image = Image.new("RGBA", (fw, h), (0, 0, 0, 0))
    r = min(fw, h) * (0.12 + 0.05 * (i % 3))
    draw = ImageDraw.Draw(image)
    draw.ellipse((fw / 2 - r, h / 2 - r, fw / 2 + r, h / 2 + r), fill=TEAL + (220,))
    return image.filter(ImageFilter.GaussianBlur(r * 0.45))


def side_tab(fw, h, i):
    image = Image.new("RGBA", (fw, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    _vgrad(draw, (fw * 0.2, 0, fw * 0.8, h), (60, 54, 56), (28, 25, 30))
    draw.rectangle((fw * 0.2, 0, fw * 0.8 - 1, h - 1), outline=BRONZE)
    for y in (h * 0.32, h * 0.65):
        if i == 0:
            pts = [(fw * 0.32, y - 6), (fw * 0.72, y), (fw * 0.32, y + 6)]
        else:
            pts = [(fw * 0.68, y - 6), (fw * 0.28, y), (fw * 0.68, y + 6)]
        draw.polygon(pts, fill=GOLD)
    return image


def chevron(fw, h, i):
    image = _big(fw, h)
    draw = ImageDraw.Draw(image)
    W, H = fw * SS, h * SS
    t = 0.28 * W
    pts = [(0.1 * W, 0.12 * H), (0.1 * W + t, 0.12 * H), (0.9 * W, 0.5 * H), (0.1 * W + t, 0.88 * H),
           (0.1 * W, 0.88 * H), (0.9 * W - t, 0.5 * H)]
    draw.polygon(pts, fill=GOLD, outline=(120, 84, 30))
    return _small(image, fw, h)


def bar_fill(w, h):
    image = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    _vgrad(draw, (0, 0, w, h), (240, 206, 110), (168, 120, 40))
    draw.rectangle((0, 0, w - 1, h - 1), outline=(110, 76, 24))
    return image


def thin_line(w, h):
    image = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, h // 2 - 1, w - 1, h // 2 + 1), fill=GOLD + (255,))
    return image


def goal_bg(w, h):
    image = panel(w, h, insets=[(4, 4, int(w * 0.73), h - 4)])
    return image


def tile(w, h):
    rng = random.Random(11)
    image = Image.new("RGBA", (w, h), PANEL + (255,))
    for _ in range(w * h // 3):
        x, y = rng.randrange(w), rng.randrange(h)
        v = rng.randint(-8, 8)
        image.putpixel((x, y), tuple(max(0, c + v) for c in PANEL) + (255,))
    return image


def teal_panel(w, h):
    image = _big(w, h)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, w * SS - 1, h * SS - 1), fill=(20, 40, 44, 200))
    draw.rectangle((2 * SS, 2 * SS, w * SS - 2 * SS, h * SS - 2 * SS), outline=TEAL, width=2 * SS)
    return _small(image, w, h)


def disabled_overlay(w, h):
    image = Image.new("RGBA", (w, h), (20, 18, 22, 150))
    draw = ImageDraw.Draw(image)
    for x in range(-h, w, 28):
        draw.line((x, h, x + h, 0), fill=(0, 0, 0, 60), width=8)
    for name in ("arialbd.ttf", "arial.ttf"):
        path = Path("C:/Windows/Fonts") / name
        if path.is_file():
            font = ImageFont.truetype(str(path), int(h * 0.2))
            text = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            tdraw = ImageDraw.Draw(text)
            box = tdraw.textbbox((0, 0), "DISABLED", font=font)
            tdraw.text(((w - box[2]) / 2, (h - box[3]) / 2), "DISABLED", font=font, fill=RED + (150,))
            image.alpha_composite(text.rotate(-28, resample=Image.BICUBIC))
            break
    return image


def _glyph(draw, kind, W, H):
    cx, cy, r = W / 2, H / 2, min(W, H) / 2
    w = max(1, int(r * 0.14))
    if kind == "bars":
        for k, hgt in enumerate((0.35, 0.6, 0.9)):
            x = cx - r * 0.5 + k * r * 0.36
            draw.rectangle((x, cy + r * 0.5 - r * hgt, x + r * 0.26, cy + r * 0.5), fill=GOLD)
    elif kind == "levelup":
        draw.polygon([(cx, cy - r * 0.6), (cx + r * 0.5, cy), (cx + r * 0.2, cy), (cx + r * 0.2, cy + r * 0.55),
                      (cx - r * 0.2, cy + r * 0.55), (cx - r * 0.2, cy), (cx - r * 0.5, cy)], fill=GREEN)
    elif kind in ("in", "out"):
        draw.rectangle((cx - r * 0.55, cy - r * 0.2, cx + r * 0.05, cy + r * 0.55), outline=GOLD, width=w)
        y = cy - r * 0.2
        if kind == "in":
            draw.line((cx + r * 0.6, y - r * 0.35, cx - r * 0.15, y + r * 0.3), fill=GREEN, width=w * 2)
            draw.polygon([(cx - r * 0.3, y + r * 0.45), (cx - r * 0.1, y + r * 0.05), (cx + r * 0.1, y + r * 0.35)], fill=GREEN)
        else:
            draw.line((cx - r * 0.2, y + r * 0.3, cx + r * 0.5, y - r * 0.35), fill=GOLD, width=w * 2)
            draw.polygon([(cx + r * 0.65, y - r * 0.5), (cx + r * 0.25, y - r * 0.4), (cx + r * 0.55, y - r * 0.1)], fill=GOLD)
    elif kind == "scales":
        draw.line((cx, cy - r * 0.6, cx, cy + r * 0.55), fill=GOLD, width=w)
        draw.line((cx - r * 0.6, cy - r * 0.4, cx + r * 0.6, cy - r * 0.4), fill=GOLD, width=w)
        for sx in (-0.6, 0.6):
            draw.chord((cx + r * sx - r * 0.3, cy - r * 0.2, cx + r * sx + r * 0.3, cy + r * 0.3), 0, 180, fill=GOLD)
        draw.rectangle((cx - r * 0.3, cy + r * 0.5, cx + r * 0.3, cy + r * 0.62), fill=GOLD)
    elif kind == "stack":
        for k in range(4):
            y = cy + r * 0.45 - k * r * 0.26
            draw.ellipse((cx - r * 0.5, y - r * 0.16, cx + r * 0.5, y + r * 0.16), fill=GOLD, outline=(120, 84, 30), width=w)
    elif kind == "trade":
        draw.line((cx - r * 0.55, cy - r * 0.25, cx + r * 0.45, cy - r * 0.25), fill=GOLD, width=w * 2)
        draw.polygon([(cx + r * 0.65, cy - r * 0.25), (cx + r * 0.35, cy - r * 0.5), (cx + r * 0.35, cy)], fill=GOLD)
        draw.line((cx + r * 0.55, cy + r * 0.3, cx - r * 0.45, cy + r * 0.3), fill=TEAL, width=w * 2)
        draw.polygon([(cx - r * 0.65, cy + r * 0.3), (cx - r * 0.35, cy + r * 0.05), (cx - r * 0.35, cy + r * 0.55)], fill=TEAL)
    elif kind in ("node", "node_off"):
        pts = [(cx - r * 0.45, cy + r * 0.35), (cx, cy - r * 0.45), (cx + r * 0.45, cy + r * 0.35)]
        draw.line(pts + [pts[0]], fill=BRONZE, width=w)
        for x, y in pts:
            draw.ellipse((x - r * 0.17, y - r * 0.17, x + r * 0.17, y + r * 0.17), fill=GOLD)
        if kind == "node_off":
            draw.line((cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6), fill=RED, width=w * 2)


def icon(kind, framed=True):
    def draw_icon(w, h):
        image = _big(w, h)
        draw = ImageDraw.Draw(image)
        W, H = w * SS, h * SS
        if framed:
            draw.rounded_rectangle((SS, SS, W - SS, H - SS), radius=4 * SS, fill=(30, 27, 32, 255), outline=GOLD, width=SS * 2)
        _glyph(draw, kind, W, H)
        return _small(image, w, h)
    return draw_icon


def node_badge(w, h):
    image = _big(w, h)
    draw = ImageDraw.Draw(image)
    W, H = w * SS, h * SS
    draw.ellipse((SS, SS, W - SS, H - SS), fill=(40, 34, 30, 255), outline=GOLD, width=SS * 3)
    _glyph(draw, "node", W, H)
    return _small(image, w, h)


def compass(fw, h, i):
    image = button(fw, h, state=i)
    big = image.resize((fw * SS, h * SS), Image.LANCZOS)
    draw = ImageDraw.Draw(big)
    _glyph(draw, "node", fw * SS, h * SS)
    return _small(big, fw, h)


def unity(fw, h, i):
    image = _big(fw, h)
    draw = ImageDraw.Draw(image)
    W, H = fw * SS, h * SS
    start = i * 15
    for k, alpha in ((4, 50), (2, 140), (1, 255)):
        draw.arc((W * 0.12, H * 0.12, W * 0.88, H * 0.88), start, start + 120, fill=GOLD + (alpha,), width=SS * 2 * k)
        draw.arc((W * 0.12, H * 0.12, W * 0.88, H * 0.88), start + 180, start + 300, fill=TEAL + (alpha,), width=SS * 2 * k)
    return _small(image, fw, h)


SCENES = ("desert", "towers", "smog", "harbour", "ice", "walls", "spikes", "peaks", "summit", "jungle")


def scene(fw, h, i):
    rng = random.Random(100 + i)
    kind = SCENES[i % len(SCENES)]
    skies = {"desert": ((250, 196, 110), (120, 70, 50)), "towers": ((150, 190, 230), (220, 200, 160)),
             "smog": ((70, 96, 70), (30, 40, 34)), "harbour": ((240, 150, 90), (60, 60, 90)),
             "ice": ((200, 228, 245), (120, 160, 200)), "walls": ((190, 210, 235), (235, 225, 200)),
             "spikes": ((150, 40, 40), (40, 20, 24)), "peaks": ((245, 200, 210), (120, 110, 160)),
             "summit": ((30, 30, 70), (120, 90, 160)), "jungle": ((150, 210, 170), (40, 90, 60))}
    image = Image.new("RGBA", (fw, h), (0, 0, 0, 255))
    draw = ImageDraw.Draw(image)
    _vgrad(draw, (0, 0, fw, h), *skies[kind])
    ground = int(h * 0.72)
    dark = (24, 20, 26, 255)
    if kind == "desert":
        draw.ellipse((fw * 0.55, h * 0.12, fw * 0.85, h * 0.32), fill=(255, 236, 170))
        draw.polygon([(fw * 0.05, ground), (fw * 0.3, h * 0.38), (fw * 0.55, ground)], fill=(110, 70, 40))
        draw.rectangle((fw * 0.6, h * 0.5, fw * 0.66, ground), fill=(110, 70, 40))
        draw.rectangle((fw * 0.72, h * 0.46, fw * 0.78, ground), fill=(110, 70, 40))
        draw.rectangle((0, ground, fw, h), fill=(200, 150, 90))
    elif kind in ("towers", "walls"):
        for k in range(7):
            x = fw * (0.04 + k * 0.14)
            top = h * rng.uniform(0.2, 0.55) if kind == "towers" else h * 0.48
            draw.rectangle((x, top, x + fw * 0.1, ground), fill=dark)
            if kind == "towers":
                draw.polygon([(x, top), (x + fw * 0.05, top - h * 0.08), (x + fw * 0.1, top)], fill=dark)
                draw.ellipse((x + fw * 0.03, top + h * 0.05, x + fw * 0.07, top + h * 0.08), fill=(120, 220, 255))
            else:
                for b in range(3):
                    draw.rectangle((x + b * fw * 0.035, top - h * 0.03, x + b * fw * 0.035 + fw * 0.02, top), fill=dark)
        draw.rectangle((0, ground, fw, h), fill=dark)
    elif kind == "smog":
        for k in range(9):
            x = fw * rng.uniform(0, 0.9)
            draw.rectangle((x, h * rng.uniform(0.3, 0.6), x + fw * 0.08, ground), fill=dark)
            draw.rectangle((x + fw * 0.02, h * 0.15, x + fw * 0.03, h * 0.35), fill=dark)
        for k in range(5):
            x0 = fw * rng.uniform(-0.2, 0.6)
            draw.ellipse((x0, h * rng.uniform(0.05, 0.3), x0 + fw * rng.uniform(0.3, 0.6), h * 0.45),
                         fill=(90, 140, 70, 90))
        draw.rectangle((0, ground, fw, h), fill=dark)
    elif kind == "harbour":
        draw.rectangle((0, ground, fw, h), fill=(40, 50, 80))
        for k in range(4):
            x = fw * (0.1 + k * 0.22)
            draw.polygon([(x, ground - h * 0.02), (x + fw * 0.16, ground - h * 0.02), (x + fw * 0.13, ground + h * 0.05),
                          (x + fw * 0.03, ground + h * 0.05)], fill=dark)
            draw.line((x + fw * 0.08, ground - h * 0.02, x + fw * 0.08, ground - h * 0.3), fill=dark, width=2)
            draw.polygon([(x + fw * 0.08, ground - h * 0.28), (x + fw * 0.15, ground - h * 0.12), (x + fw * 0.08, ground - h * 0.1)],
                         fill=(220, 210, 180))
    elif kind == "ice":
        draw.polygon([(0, ground), (fw * 0.25, h * 0.3), (fw * 0.5, ground)], fill=(235, 245, 255))
        draw.polygon([(fw * 0.35, ground), (fw * 0.7, h * 0.22), (fw, ground)], fill=(210, 230, 250))
        draw.rectangle((0, ground, fw, h), fill=(240, 248, 255))
        draw.polygon([(fw * 0.12, ground), (fw * 0.2, ground - h * 0.12), (fw * 0.28, ground)], fill=dark)
    elif kind == "spikes":
        draw.rectangle((fw * 0.2, h * 0.4, fw * 0.8, ground), fill=dark)
        for k in range(6):
            x = fw * (0.22 + k * 0.1)
            draw.polygon([(x, h * 0.4), (x + fw * 0.04, h * rng.uniform(0.12, 0.25)), (x + fw * 0.08, h * 0.4)], fill=dark)
        draw.rectangle((0, ground, fw, h), fill=dark)
    elif kind == "peaks":
        for k, colour in enumerate(((150, 140, 180), (110, 100, 150), (70, 64, 100))):
            base = h * (0.55 + k * 0.08)
            pts = [(0, base)] + [(fw * x / 6, base - h * rng.uniform(0.1, 0.3)) for x in range(7)] + [(fw, h), (0, h)]
            draw.polygon(pts, fill=colour)
        draw.rectangle((fw * 0.62, h * 0.5, fw * 0.7, h * 0.62), fill=(200, 60, 50))
    elif kind == "summit":
        for k in range(40):
            x, y = rng.uniform(0, fw), rng.uniform(0, h * 0.5)
            draw.point((x, y), fill=(255, 255, 230))
        draw.polygon([(fw * 0.1, h), (fw * 0.5, h * 0.18), (fw * 0.9, h)], fill=(60, 50, 80))
        draw.polygon([(fw * 0.42, h * 0.3), (fw * 0.5, h * 0.18), (fw * 0.58, h * 0.3)], fill=(240, 240, 255))
    elif kind == "jungle":
        for k in range(3):
            y = ground - h * 0.1 * k
            half = fw * (0.3 - k * 0.08)
            draw.rectangle((fw / 2 - half, y - h * 0.1, fw / 2 + half, y), fill=(60, 80, 64))
        for k in range(12):
            x = fw * rng.uniform(0, 1)
            draw.ellipse((x - fw * 0.1, h * rng.uniform(0.45, 0.65), x + fw * 0.1, ground + h * 0.05), fill=(20, 70, 40))
        draw.rectangle((0, ground, fw, h), fill=(16, 50, 28))
    image = image.filter(ImageFilter.GaussianBlur(0.6))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, fw - 1, h - 1), outline=BRONZE, width=2)
    return image


def bicycle(w, h):
    image = _big(w, h)
    draw = ImageDraw.Draw(image)
    W, H = w * SS, h * SS
    r = H * 0.26
    wheels = [(W * 0.3, H * 0.62), (W * 0.7, H * 0.62)]
    width = int(SS * 2.2)
    for x, y in wheels:
        draw.ellipse((x - r, y - r, x + r, y + r), outline=(60, 56, 58), width=width * 2)
        draw.ellipse((x - r, y - r, x + r, y + r), outline=(30, 28, 30), width=width)
    seat, bars, crank = (W * 0.45, H * 0.3), (W * 0.64, H * 0.24), (W * 0.48, H * 0.62)
    for a, b in ((wheels[0], crank), (crank, seat), (seat, wheels[0]), (seat, (W * 0.62, H * 0.36)),
                 ((W * 0.62, H * 0.36), crank), ((W * 0.62, H * 0.36), wheels[1]), (bars, (W * 0.62, H * 0.36))):
        draw.line((a, b), fill=BRONZE, width=width * 2)
    draw.line(((W * 0.41, H * 0.28), (W * 0.5, H * 0.28)), fill=(30, 28, 30), width=width * 2)
    draw.line(((W * 0.6, H * 0.22), (W * 0.7, H * 0.22)), fill=(30, 28, 30), width=width * 2)
    return _small(image, w, h)


def market_background(w, h):
    insets = [(12, 14, w - 12, 68), (12, 98, w - 12, 148), (12, 160, w - 12, 252), (12, 254, w - 12, 288),
              (12, 292, w - 12, 322)]
    return panel(w, h, insets)


def text_coin(w, h):
    return coin("plain_gold", w, h)


def text_trade(w, h):
    return icon("trade", framed=False)(w, h)


# OWB interface texture (under gfx/interface/owb_economy/) -> drawer(width, height, frames).
def _single(fn):
    return lambda w, h, n: fn(w, h)


def _multi(fn):
    return lambda w, h, n: _frames(w, h, n, fn)


DRAWN = {
    "interface/gui/market_background.dds": _single(market_background),
    "interface/gui/market_purchase_button.dds": _single(lambda w, h: button(w, h)),
    "interface/gui/node_shin_file.dds": _multi(ring),
    "interface/gui/node_selection_file.dds": _multi(glow),
    "interface/gui/caps_state_node_view_open.dds": _multi(side_tab),
    "interface/gui/node_city_pictures.dds": _multi(scene),
    "interface/gui/node_map_gui_bg.dds": _single(lambda w, h: panel(w, h)),
    "interface/gui/state_decision_window_disabled.dds": _single(disabled_overlay),
    "interface/gui/caps_base_icon.dds": _single(icon("bars")),
    "interface/gui/caps_econo_development.dds": _single(icon("levelup")),
    "interface/gui/caps_node_gui/trade_incoming.dds": _single(icon("in")),
    "interface/gui/caps_node_gui/trade_outgoing.dds": _single(icon("out")),
    "interface/gui/caps_organization_icon.dds": _single(icon("scales")),
    "interface/gui/caps_total_icon.dds": _single(icon("stack")),
    "interface/gui/caps_trade_icon.dds": _single(icon("trade")),
    "interface/gui/caps_base_modifier_text_icon.dds": _single(text_coin),
    "interface/gui/caps_trade_modifier_text_icon.dds": _single(text_trade),
    "interface/topbar/toolbar/node_disabled_popup_alert.dds": _single(icon("node_off")),
    "interface/topbar/toolbar/compass_button.dds": _multi(compass),
    "interface/topbar/toolbar/topbar_cap_box.dds": _single(slot),
    "interface/pipboy_plus/pipboy_plus_screen_button_small.dds": _multi(lambda w, h, i: button(w, h, i)),
    "interface/trade_node_main_icon.dds": _single(node_badge),
    "interface/trade_node_progress_bar.dds": _single(bar_fill),
    "interface/trade_node_progress_bar_upgrade.dds": _multi(chevron),
    "interface/pol_goal_bg.dds": _single(goal_bg),
    "interface/pol_goal_progress.dds": _single(thin_line),
    "interface/tiles/tiled_generic_bg_11.dds": _single(tile),
    "interface/blue_tiled_research_bg.dds": _single(teal_panel),
    "interface/ideas/animated/animated_unity_symbol_long_effects.dds": _multi(unity),
    "interface/equipment/generic/motorized_bicycle_icon.dds": _single(bicycle),
}

RT = "gfx/interface/techtree/rt_infantry_icon_"
VT = "gfx/interface/technologies/"
# Market equipment picture -> icon to centre on its 130x60 canvas (Azir Runeterra art first, else vanilla).
EQUIPMENT = {
    "basic_ballistic_weaponry_icon": RT + "standard_weaponry_tech.dds",
    "ballistic_weaponry_tech_icon_1": RT + "ballistic_weaponry_tech_1.dds",
    "ballistic_weaponry_tech_icon_2": RT + "ballistic_weaponry_tech_2.dds",
    "ballistic_weaponry_tech_icon_3": RT + "ballistic_weaponry_tech_3.dds",
    "ballistic_weaponry_tech_icon_4": RT + "ballistic_weaponry_tech_4.dds",
    "energy_weaponry_tech_icon_1": RT + "energy_weaponry_tech_1.dds",
    "energy_weaponry_tech_icon_2": RT + "energy_weaponry_tech_2.dds",
    "energy_weaponry_tech_icon_3": RT + "energy_weaponry_tech_3.dds",
    "energy_weaponry_tech_icon_4": RT + "energy_weaponry_tech_4.dds",
    "melee_weaponry_tech_icon_1": RT + "melee_weaponry_tech_1.dds",
    "melee_weaponry_tech_icon_2": RT + "melee_weaponry_tech_2.dds",
    "melee_weaponry_tech_icon_3": RT + "melee_weaponry_tech_3.dds",
    "melee_weaponry_tech_icon_4": RT + "melee_weaponry_tech_4.dds",
    "energy_fireteam_weaponry_tech_icon_2": RT + "energy_weapon_emitter_tech.dds",
    "energy_fireteam_weaponry_tech_icon_3": RT + "custom_built_capacitors.dds",
    "energy_fireteam_weaponry_tech_icon_4": RT + "overcharged_ammunition.dds",
    "fireteam_weaponry_tech_icon": VT + "support_weapons.dds",
    "ballistic_fireteam_weaponry_tech_icon_2": VT + "support_weapons2.dds",
    "ballistic_fireteam_weaponry_tech_icon_4": VT + "support_weapons4.dds",
    "demolitions_weaponry_tech_icon": VT + "engineers.dds",
    "explosive_demolitions_weaponry_tech_icon_2": VT + "engineers2.dds",
    "explosive_demolitions_weaponry_tech_icon_3": VT + "engineers3.dds",
    "explosive_demolitions_weaponry_tech_icon_4": VT + "engineers4.dds",
    "flamer_demolitions_weaponry_tech_icon_2": VT + "generic_light_flame_tank.dds",
    "flamer_demolitions_weaponry_tech_icon_3": VT + "generic_medium_flame_tank.dds",
    "flamer_demolitions_weaponry_tech_icon_4": VT + "sp_armored_advanced_flamethrower.dds",
    "anti_tank_equipment_tech_icon_1": VT + "infantry_at.dds",
    "light_motorized_equipment_vehicle_icon_1": VT + "motorized_equipment_1.dds",
    "light_motorized_equipment_vehicle_icon_2": VT + "ENG_motorized_equipment_0.dds",
    "heavy_motorized_equipment_vehicle_icon_1": VT + "mechanized_equipment_1.dds",
    "heavy_motorized_equipment_vehicle_icon_2": VT + "gwtank.dds",
}


def centred(icon_image, w, h):
    icon_image = icon_image.convert("RGBA")
    scale = min(w / icon_image.width, h / icon_image.height, 1.0)
    if scale < 1.0:
        icon_image = icon_image.resize((max(1, round(icon_image.width * scale)), max(1, round(icon_image.height * scale))),
                                       Image.LANCZOS)
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    canvas.alpha_composite(icon_image, ((w - icon_image.width) // 2, (h - icon_image.height) // 2))
    return canvas


def equipment_picture(source_path, w, h):
    return centred(load_dds(source_path), w, h)
