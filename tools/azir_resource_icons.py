"""Build Azir's resource icon strips: the base mod's seven frames plus Azir's regional resources.

Frames 1-7 are copied from the current strip (the Runeterra base-mod set). Frames 8+ are drawn here,
so no OWB art ships. Writes gfx/interface/azir_resources_strip.dds and azir_missing_resources_strip.dds.

Usage: python -B tools/azir_resource_icons.py [--preview out.png]
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from owb_economy_currency_art import dds, load_dds  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "gfx/interface/owb_baseline"
OUT = ROOT / "gfx/interface"
FRAME, SCALE, BASE_FRAMES = 27, 4, 7
S = FRAME * SCALE

# key, icon_frame: must match common/resources/00_resources.txt
NEW = ["advanced_components", "petricite", "azirite", "whipwillow", "shimmer"]


def canvas():
    return Image.new("RGBA", (S, S), (0, 0, 0, 0))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def shaded_polygon(img, pts, top, bottom, outline=(30, 20, 15, 255), width=4):
    """Fill a polygon with a vertical gradient, then outline it."""
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    ys = [p[1] for p in pts]
    y0, y1 = min(ys), max(ys)
    grad = Image.new("RGBA", img.size)
    gd = ImageDraw.Draw(grad)
    for y in range(img.size[1]):
        t = 0 if y1 == y0 else min(1, max(0, (y - y0) / (y1 - y0)))
        gd.line([(0, y), (img.size[0], y)], fill=lerp(top, bottom, t) + (255,))
    img.paste(grad, (0, 0), mask)
    ImageDraw.Draw(img).line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def cog(img, cx, cy, r, teeth, light, dark):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        rr = r if (i % 4) in (0, 1) else r * 0.78
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    shaded_polygon(img, pts, light, dark)
    d = ImageDraw.Draw(img)
    h = r * 0.32
    d.ellipse([cx - h, cy - h, cx + h, cy + h], fill=(35, 25, 15, 255), outline=(20, 15, 10, 255), width=3)
    d.arc([cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6], 200, 290, fill=(255, 240, 190, 255), width=4)


def advanced_components():
    img = canvas()
    cog(img, 62, 62, 40, 9, (240, 200, 110), (130, 85, 30))
    cog(img, 30, 30, 22, 7, (200, 205, 215), (90, 95, 110))
    return img


def petricite():
    img = canvas()
    bark = (67, 59, 52, 255)
    for x, y in ((5, 58), (19, 38)):
        def face(points, light, dark):
            shaded_polygon(img, [(x + dx, y + dy) for dx, dy in points],
                           light, dark, outline=bark, width=3)

        # Long projecting fibres break up the far end of each split.
        face([(0, 10), (51, -23), (46, -15), (65, -26), (58, -16),
              (72, -21), (23, 18)], (255, 253, 238), (225, 219, 199))
        face([(23, 18), (72, -21), (65, -11), (73, -13), (66, -1),
              (23, 36)], (231, 228, 213), (165, 161, 145))
        face([(0, 10), (23, 18), (23, 36), (4, 29)], (251, 235, 203), (207, 189, 161))
        pen = ImageDraw.Draw(img)
        for points, color, width in (
            ([(8, 10), (22, 3), (30, 0), (49, -14)], (136, 122, 102), 4),
            ([(28, 19), (40, 8), (49, 4), (63, -8)], (104, 98, 86), 4),
            ([(29, 24), (44, 13), (53, 8)], (251, 247, 225), 4),
            ([(5, 15), (13, 19), (10, 23), (16, 29)], bark, 3),
        ):
            pen.line([(x + dx, y + dy) for dx, dy in points], fill=color, width=width)
    return img


def azirite():
    img = canvas()
    shards = [
        ([(46, 98), (30, 40), (52, 8), (64, 52)], (255, 120, 110), (150, 10, 25)),
        ([(56, 98), (70, 30), (94, 22), (84, 70)], (240, 80, 80), (120, 5, 20)),
        ([(22, 98), (12, 62), (32, 50), (44, 90)], (230, 70, 70), (110, 5, 15)),
    ]
    for pts, top, bottom in shards:
        shaded_polygon(img, pts, top, bottom, outline=(60, 5, 10, 255))
    d = ImageDraw.Draw(img)
    for x, y in ((50, 22), (80, 34), (24, 66), (58, 60)):
        d.line([(x - 5, y), (x + 5, y)], fill=(255, 235, 230, 255), width=2)
        d.line([(x, y - 5), (x, y + 5)], fill=(255, 235, 230, 255), width=2)
    return img


def leaf(d, cx, cy, ang, length, width, fill):
    a = math.radians(ang)
    tip = (cx + length * math.cos(a), cy + length * math.sin(a))
    mid = (cx + length * 0.5 * math.cos(a), cy + length * 0.5 * math.sin(a))
    n = (-math.sin(a) * width, math.cos(a) * width)
    pts = [(cx, cy), (mid[0] + n[0], mid[1] + n[1]), tip, (mid[0] - n[0], mid[1] - n[1])]
    d.polygon(pts, fill=fill, outline=(20, 50, 20, 255))
    d.line([(cx, cy), tip], fill=(200, 240, 150, 255), width=2)


def whipwillow():
    img = canvas()
    d = ImageDraw.Draw(img)
    branch = [(16, 98), (34, 78), (40, 60), (58, 44), (66, 26), (88, 12)]
    d.line(branch, fill=(40, 25, 15, 255), width=13, joint="curve")
    d.line(branch, fill=(130, 90, 55, 255), width=8, joint="curve")
    d.line([(p[0] - 2, p[1] - 2) for p in branch], fill=(180, 140, 95, 255), width=2)
    for cx, cy, ang, ln in ((40, 62, 200, 30), (44, 58, -20, 32), (62, 36, 170, 28), (66, 30, -40, 30), (34, 78, 150, 24), (84, 14, 10, 22)):
        leaf(d, cx, cy, ang, ln, 9, (110, 190, 70, 255))
    for cx, cy, r in ((22, 30, 3), (92, 52, 3), (76, 86, 2)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 255, 170, 255))
    return img


def shimmer():
    img = canvas()
    glow = canvas()
    ImageDraw.Draw(glow).ellipse([18, 34, 90, 106], fill=(230, 60, 230, 150))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.rectangle([46, 8, 62, 20], fill=(120, 80, 50, 255), outline=(40, 25, 15, 255), width=3)
    d.rectangle([44, 18, 64, 44], fill=(190, 210, 230, 200), outline=(40, 40, 60, 255), width=3)
    d.ellipse([22, 36, 86, 100], fill=(190, 210, 230, 200), outline=(40, 40, 60, 255), width=3)
    d.chord([27, 41, 81, 95], 15, 165, fill=(220, 50, 210, 255))
    d.ellipse([30, 54, 78, 72], fill=(250, 120, 240, 255))
    d.arc([30, 44, 70, 84], 200, 250, fill=(255, 255, 255, 255), width=4)
    for x, y in ((44, 80), (60, 76), (52, 88)):
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 210, 255, 255))
    return img


DRAW = {"advanced_components": advanced_components, "petricite": petricite, "azirite": azirite,
        "whipwillow": whipwillow, "shimmer": shimmer}


def finish(big):
    """Add a soft drop shadow and scale to one frame."""
    shadow = Image.new("RGBA", big.size, (0, 0, 0, 0))
    shadow.putalpha(big.getchannel("A").point(lambda a: a * 0.55))
    shadow = shadow.filter(ImageFilter.GaussianBlur(4))
    out = Image.new("RGBA", big.size, (0, 0, 0, 0))
    out.alpha_composite(shadow, (4, 5))
    out.alpha_composite(big)
    return out.resize((FRAME, FRAME), Image.LANCZOS)


def missing(icon):
    """The missing-resource variant: the icon over a red-orange glow, as the base frames do."""
    solid = icon.getchannel("A").point(lambda v: 255 if v > 160 else 0)
    ring = ImageChops.subtract(solid.filter(ImageFilter.MaxFilter(3)), solid)
    a = ImageChops.lighter(ring, solid.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: int(v * 0.55)))
    glow = Image.new("RGBA", icon.size, (230, 75, 25, 0))
    glow.putalpha(a.filter(ImageFilter.GaussianBlur(0.8)).point(lambda v: min(200, int(v * 1.1))))
    out = Image.new("RGBA", icon.size, (0, 0, 0, 0))
    out.alpha_composite(glow)
    out.alpha_composite(icon)
    return out


def build():
    normal = load_dds(SOURCE / "resources_strip.dds").convert("RGBA")
    miss = load_dds(SOURCE / "missing_resources_strip.dds").convert("RGBA")
    frames = BASE_FRAMES + len(NEW)
    strips = [Image.new("RGBA", (FRAME * frames, FRAME), (0, 0, 0, 0)) for _ in range(2)]
    for i in range(BASE_FRAMES):
        box = (i * FRAME, 0, (i + 1) * FRAME, FRAME)
        strips[0].paste(normal.crop(box), (i * FRAME, 0))
        strips[1].paste(miss.crop(box), (i * FRAME, 0))
    for j, key in enumerate(NEW):
        icon = finish(DRAW[key]())
        strips[0].paste(icon, ((BASE_FRAMES + j) * FRAME, 0))
        strips[1].paste(missing(icon), ((BASE_FRAMES + j) * FRAME, 0))
    return strips


def main(argv):
    normal, miss = build()
    if "--preview" in argv:
        out = argv[argv.index("--preview") + 1]
        sheet = Image.new("RGBA", (normal.width * 4, FRAME * 8 + 8), (45, 45, 45, 255))
        sheet.alpha_composite(normal.resize((normal.width * 4, FRAME * 4), Image.NEAREST), (0, 0))
        sheet.alpha_composite(miss.resize((miss.width * 4, FRAME * 4), Image.NEAREST), (0, FRAME * 4 + 8))
        sheet.save(out)
        print("preview", out)
        return
    (OUT / "azir_resources_strip.dds").write_bytes(dds(normal))
    (OUT / "azir_missing_resources_strip.dds").write_bytes(dds(miss))
    print("wrote", normal.width // FRAME, "frames")


if __name__ == "__main__":
    main(sys.argv[1:])
