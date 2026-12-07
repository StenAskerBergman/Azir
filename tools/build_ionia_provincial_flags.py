from __future__ import annotations

"""Build original 990-era flags for the four locally registered Ionian provinces.

The flag geometry below is the editable art source. This script also exports
standalone SVG sources, HOI4 TGA size variants, and a labeled review sheet.
"""

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "tools" / "art_sources" / "ionia_provincial_flags"
PREVIEW = ROOT / "documentation" / "art-previews" / "ionia_provincial_flags.png"
FLAG_DIR = ROOT / "gfx" / "flags"
SCALE = 5


@dataclass(frozen=True)
class Province:
    tag: str
    name: str
    role: str
    colors: tuple[str, ...]
    design: str


PROVINCES = (
    Province(
        "BHL", "Bahrl", "Wuju island councils · rebuilding under an occupation shadow",
        ("#17483f", "#397c76", "#f0d99b", "#c96d8b", "#244e49"), "wuju",
    ),
    Province(
        "SXN", "Shon-Xan", "A regional moot of councils, schools, orders, and tribes",
        ("#302a43", "#a96f58", "#ead1a0", "#bd8ab0", "#c96d8b"), "moot",
    ),
    Province(
        "HJO", "Houhjo", "Two island councils guarding the Pallas seals",
        ("#124a57", "#2d8390", "#ecd8a8", "#b67b50", "#c96d8b"), "pallas",
    ),
    Province(
        "ZHY", "Zhyun", "Mountain councils and wardens recovering from the Golden Demon",
        ("#292d52", "#5c6483", "#e8d4a0", "#ad82aa", "#c96d8b"), "pass",
    ),
)


class Canvas:
    def __init__(self) -> None:
        self.image = Image.new("RGB", (82 * SCALE, 52 * SCALE), "#000000")
        self.draw = ImageDraw.Draw(self.image)
        self.svg: list[str] = ['<svg xmlns="http://www.w3.org/2000/svg" width="820" height="520" viewBox="0 0 82 52">']

    def rect(self, x1: int, y1: int, x2: int, y2: int, color: str) -> None:
        self.draw.rectangle((x1 * SCALE, y1 * SCALE, x2 * SCALE - 1, y2 * SCALE - 1), fill=color)
        self.svg.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="{color}"/>')

    def polygon(self, points: tuple[tuple[int, int], ...], color: str) -> None:
        self.draw.polygon([(x * SCALE, y * SCALE) for x, y in points], fill=color)
        pt = " ".join(f"{x},{y}" for x, y in points)
        self.svg.append(f'<polygon points="{pt}" fill="{color}"/>')

    def ellipse(self, box: tuple[int, int, int, int], color: str) -> None:
        x1, y1, x2, y2 = box
        self.draw.ellipse((x1 * SCALE, y1 * SCALE, x2 * SCALE - 1, y2 * SCALE - 1), fill=color)
        self.svg.append(f'<ellipse cx="{(x1+x2)/2}" cy="{(y1+y2)/2}" rx="{(x2-x1)/2}" ry="{(y2-y1)/2}" fill="{color}"/>')

    def line(self, points: tuple[tuple[int, int], ...], color: str, width: int) -> None:
        self.draw.line([(x * SCALE, y * SCALE) for x, y in points], fill=color, width=width * SCALE, joint="curve")
        pt = " ".join(f"{x},{y}" for x, y in points)
        self.svg.append(f'<polyline points="{pt}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="square" stroke-linejoin="miter"/>')

    def finish(self) -> tuple[Image.Image, str]:
        image = self.image.resize((82, 52), Image.Resampling.LANCZOS)
        self.svg.append("</svg>")
        return image, "\n".join(self.svg) + "\n"


def build_flag(province: Province) -> tuple[Image.Image, str]:
    field, ground, ivory, accent, shadow = province.colors
    c = Canvas()
    c.rect(0, 0, 82, 52, field)

    if province.design == "wuju":
        # Epool water below the Wuju teaching mark; the disk is an open sunrise,
        # while the descending blade marks a tradition being taught anew.
        c.rect(2, 42, 82, 52, ground)
        c.rect(2, 40, 82, 42, ivory)
        c.ellipse((28, 8, 56, 36), accent)
        c.ellipse((32, 12, 52, 32), field)
        c.polygon(((39, 13), (43, 13), (47, 28), (41, 36), (35, 28)), ivory)
        c.polygon(((31, 24), (41, 22), (51, 24), (49, 27), (33, 27)), accent)
        c.rect(39, 10, 43, 15, ivory)
        c.ellipse((37, 7, 45, 12), ivory)
        c.line(((2, 46), (12, 44), (22, 46)), accent, 1)

    elif province.design == "moot":
        # Layered hills recall the southern island landscape; the violet flower
        # is a compact reference to Vlonqo's petal ink and the region's moot.
        c.rect(2, 40, 82, 52, ground)
        c.rect(2, 38, 82, 40, ivory)
        c.polygon(((9, 39), (27, 18), (44, 39)), ivory)
        c.polygon(((30, 39), (51, 14), (74, 39)), accent)
        c.polygon(((48, 39), (59, 27), (71, 39)), ivory)
        c.ellipse((50, 5, 61, 16), ivory)
        c.ellipse((38, 24, 44, 30), accent)
        c.ellipse((41, 20, 47, 26), accent)
        c.ellipse((44, 24, 50, 30), accent)
        c.ellipse((41, 27, 47, 33), accent)
        c.ellipse((42, 25, 46, 29), ivory)

    elif province.design == "pallas":
        # A temple gate and a sealed keyhole stand for the custodians' compact;
        # two waves beneath it identify Galrin and Sudaro without using a bow.
        c.rect(2, 39, 82, 52, ground)
        c.rect(2, 37, 82, 39, ivory)
        c.polygon(((27, 21), (41, 12), (55, 21), (52, 24), (30, 24)), ivory)
        c.rect(31, 24, 35, 39, ivory)
        c.rect(47, 24, 51, 39, ivory)
        c.rect(29, 37, 53, 40, ivory)
        c.polygon(((37, 24), (45, 24), (43, 33), (39, 33)), accent)
        c.ellipse((39, 31, 43, 35), accent)
        c.line(((7, 45), (19, 43), (30, 45), (41, 43), (53, 45), (65, 43), (77, 45)), ivory, 1)

    elif province.design == "pass":
        # The mountain notch is a pass, crossed by a single bright ward-light:
        # a restrained nod to Raishai's storm defense and Zhyun's highlands.
        c.rect(2, 40, 82, 52, ground)
        c.polygon(((8, 41), (25, 24), (36, 34), (45, 20), (67, 41)), shadow)
        c.polygon(((2, 43), (20, 28), (31, 39), (43, 26), (60, 42), (82, 31), (82, 46), (2, 46)), accent)
        c.polygon(((37, 9), (47, 9), (42, 21), (49, 21), (34, 39), (38, 25), (32, 25)), ivory)
        c.ellipse((54, 7, 62, 15), ivory)
        c.rect(2, 46, 82, 48, field)

    # Shared Ionian visual thread: a narrow rose seam at the hoist, repeated
    # on every provincial banner without borrowing Ionia's own crest.
    c.rect(0, 0, 2, 52, accent)
    c.rect(2, 0, 82, 1, ivory)
    c.rect(2, 51, 82, 52, ivory)
    c.rect(81, 1, 82, 51, ivory)
    c.rect(2, 1, 3, 51, shadow)
    return c.finish()


def text_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        Path("C:/Windows/Fonts/arialbd.ttf") if bold else Path("C:/Windows/Fonts/arial.ttf"),
        Path("C:/Windows/Fonts/segoeui.ttf"),
    )
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def small_flag(province: Province) -> Image.Image:
    """Draw a pixel-optimized 10×7 variant for map counters."""
    field, ground, ivory, accent, shadow = province.colors
    image = Image.new("RGB", (10, 7), field)
    d = ImageDraw.Draw(image)
    # Shared hoist stitch and pale top/bottom binding.
    d.rectangle((0, 0, 0, 6), fill=accent)
    d.rectangle((1, 0, 9, 0), fill=ivory)
    d.rectangle((1, 6, 9, 6), fill=ivory)
    if province.design == "wuju":
        d.rectangle((1, 5, 9, 5), fill=ground)
        # A straight blade and short crossguard, kept clear of the river stripe.
        d.point((5, 1), fill=ivory)
        d.line((5, 2, 5, 4), fill=ivory)
        d.line((4, 3, 6, 3), fill=accent)
        d.point((4, 4), fill=ivory)
        d.point((6, 4), fill=ivory)
    elif province.design == "moot":
        d.rectangle((1, 5, 9, 5), fill=ground)
        d.polygon(((1, 5), (3, 2), (5, 5)), fill=ivory)
        d.polygon(((4, 5), (7, 1), (9, 5)), fill=accent)
        d.point((7, 1), fill=ivory)
        d.point((5, 2), fill=accent)
    elif province.design == "pallas":
        d.rectangle((1, 5, 9, 5), fill=ground)
        d.line((3, 2, 5, 1, 7, 2), fill=ivory)
        d.line((3, 2, 7, 2), fill=ivory)
        d.line((4, 3, 4, 4), fill=ivory)
        d.line((6, 3, 6, 4), fill=ivory)
        d.point((5, 3), fill=accent)
    elif province.design == "pass":
        d.polygon(((1, 5), (3, 3), (4, 4), (6, 2), (8, 5), (9, 4), (9, 5)), fill=accent)
        d.line((5, 1, 6, 1, 5, 3, 6, 3, 4, 5), fill=ivory)
    return image


def write_preview(flags: dict[str, dict[str, Image.Image]]) -> None:
    width, height = 1520, 1190
    sheet = Image.new("RGB", (width, height), "#eee9df")
    draw = ImageDraw.Draw(sheet)
    title_font = text_font(34, True)
    row_font = text_font(25, True)
    detail_font = text_font(18)
    draw.text((50, 28), "IONIA · PROVINCIAL BANNERS", font=title_font, fill="#292b31")
    draw.text((52, 76), "990 start · original designs · large / medium / map sizes", font=detail_font, fill="#55535a")
    labels = (("LARGE 82×52", 82, 52, 4), ("MEDIUM 41×26", 41, 26, 3), ("SMALL 10×7", 10, 7, 12))
    column_x = (625, 1020, 1320)
    for (label, _, _, _), x in zip(labels, column_x):
        draw.text((x, 123), label, font=detail_font, fill="#57545b")
    start_y, row_h = 165, 250
    for index, province in enumerate(PROVINCES):
        y = start_y + index * row_h
        if index % 2 == 0:
            draw.rounded_rectangle((36, y - 10, 1484, y + row_h - 5), radius=13, fill="#faf8f3")
        draw.text((58, y + 3), f"{province.tag}  ·  {province.name}", font=row_font, fill="#262b33")
        draw.text((58, y + 42), province.role, font=detail_font, fill="#55535a")
        draw.text((58, y + 75), ", ".join(province.colors[:3]), font=text_font(15), fill="#77717a")
        for column, (size_name, w, h, factor) in enumerate(labels):
            image = flags[province.tag][size_name].resize((w * factor, h * factor), Image.Resampling.NEAREST)
            px = column_x[column]
            py = y + 14 + (210 - image.height) // 2
            sheet.paste(image, (px, py))
            draw.rectangle((px - 1, py - 1, px + image.width, py + image.height), outline="#8d8580", width=1)
    sheet.save(PREVIEW, format="PNG", optimize=True)


def main() -> None:
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    rendered: dict[str, dict[str, Image.Image]] = {}
    for province in PROVINCES:
        large, svg = build_flag(province)
        (SOURCE_DIR / f"{province.tag}.svg").write_text(svg, encoding="utf-8")
        medium = large.resize((41, 26), Image.Resampling.LANCZOS)
        small = small_flag(province)
        variants = {"LARGE 82×52": large, "MEDIUM 41×26": medium, "SMALL 10×7": small}
        rendered[province.tag] = variants
        large.save(FLAG_DIR / f"{province.tag}.tga", format="TGA")
        medium.save(FLAG_DIR / "medium" / f"{province.tag}.tga", format="TGA")
        small.save(FLAG_DIR / "small" / f"{province.tag}.tga", format="TGA")
    write_preview(rendered)
    print(f"Built {len(PROVINCES)} provincial flags, {len(PROVINCES)*3} TGA variants, SVG sources, and {PREVIEW}")


if __name__ == "__main__":
    main()
