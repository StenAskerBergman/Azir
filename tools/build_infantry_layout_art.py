"""Prepare Infantry folder tier backgrounds and bright accent overlays.

Run with: python -B tools/build_infantry_layout_art.py
The wide original armory artwork is cropped to the Basic panel. The Unique
armour background remains sourced from the existing approved portrait.
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "documentation/research-design-reference"
INFANTRY = DOC / "infantry-training/backgrounds"
ARMOUR = DOC / "elite-armour/sources"
OUT = ROOT / "gfx/interface/techtree"
PANEL = (835, 1240)
BASIC_BACKGROUND = (1295, PANEL[1])
ACCENTS = {
    "basic": ((178, 133, 54), (255, 158, 47)),
    "intermediate": ((65, 138, 82), (102, 255, 83)),
    "advanced": ((57, 116, 179), (60, 222, 255)),
    "sophisticated": ((165, 88, 65), (255, 106, 73)),
    "unique": ((130, 77, 171), (184, 110, 255)),
}
HEADER_COLOR = (255, 191, 96)  # Matches owb_levels_32.


def fit_panel(source: Path, target: Path, crop_left: bool = False, brightness: float = 1.0,
              size: tuple[int, int] = PANEL) -> None:
    image = Image.open(source).convert("RGB")
    ratio = size[0] / size[1]
    crop_width = round(image.height * ratio)
    if image.width > crop_width:
        left = 0 if crop_left else (image.width - crop_width) // 2
        image = image.crop((left, 0, left + crop_width, image.height))
    else:
        crop_height = round(image.width / ratio)
        top = (image.height - crop_height) // 2
        image = image.crop((0, top, image.width, top + crop_height))
    image = image.resize(size, Image.Resampling.LANCZOS)
    if brightness != 1.0:
        image = ImageEnhance.Brightness(image).enhance(brightness)
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, quality=95)


def accent(slug: str, tint: tuple[int, int, int], edge: tuple[int, int, int],
           size: tuple[int, int]) -> Path:
    width, height = size
    body_alpha = 18
    image = Image.new("RGBA", size, (*tint, body_alpha))
    draw = ImageDraw.Draw(image)
    for y in range(0, 82):
        alpha = body_alpha + round(24 * (1 - y / 82))
        draw.line((0, y, width - 1, y), fill=(*tint, alpha))
    # Back the opaque highlight with a dark edge so it also reads over bright skies.
    shadow = (10, 12, 16, 220)
    frame = (shadow, shadow, (*edge, 255), (*edge, 255), shadow, (*edge, 68), (*edge, 28))
    for inset, color in enumerate(frame):
        draw.rounded_rectangle((inset, inset, width - 1 - inset, height - 1 - inset),
                               radius=max(1, 8 - inset), outline=color)
    target = INFANTRY / f"tier-accent-{slug}.png"
    image.save(target)
    return target


def dds(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    # Match the uncompressed UI texture format and publish only complete files.
    with TemporaryDirectory(dir=target.parent) as temp:
        export = Path(temp) / "panel.tmp"
        subprocess.run(
            ["magick", str(source), "-alpha", "on", "-define", "dds:compression=none",
             "-define", "dds:mipmaps=0", f"dds:{export}"],
            check=True,
            capture_output=True,
        )
        export.replace(target)


def build_accents() -> None:
    fonts = ["spriteTypes = {"]
    red, green, blue = HEADER_COLOR
    for slug, (tint, edge) in ACCENTS.items():
        target = accent(slug, tint, edge, (850, 1240) if slug == "unique" else PANEL)
        dds(target, OUT / f"rt_infantry_tier_{slug}_accent.dds")
        fonts.extend([
            "    bitmapfont = {",
            f'        name = "rt_infantry_{slug}_header"',
            '        path = "gfx/interface/owb_baseline/fonts/pipboy_32"',
            f"        color = 0xff{red:02x}{green:02x}{blue:02x}",
            "    }",
        ])
    fonts.append("}")
    (ROOT / "interface/rt_infantry_tier_fonts.gfx").write_text(
        "\n".join(fonts) + "\n", encoding="utf-8", newline="\n"
    )


def build() -> None:
    panels = {
        "rt_infantry_basic_full_background": (
            ARMOUR / "infantry-background.png",
            INFANTRY / "infantry-basic-panel.png",
            True,
            1.0,
            BASIC_BACKGROUND,
        ),
        "rt_infantry_intermediate_background": (
            INFANTRY / "infantry-intermediate-source.png",
            INFANTRY / "infantry-intermediate-panel.png",
            False,
            0.64,
            PANEL,
        ),
        "rt_infantry_advanced_background": (
            INFANTRY / "infantry-advanced-source.png",
            INFANTRY / "infantry-advanced-panel.png",
            False,
            0.64,
            PANEL,
        ),
        "rt_infantry_sophisticated_background": (
            INFANTRY / "infantry-sophisticated-source.png",
            INFANTRY / "infantry-sophisticated-panel.png",
            False,
            0.64,
            PANEL,
        ),
    }
    for name, (source, panel, crop_left, brightness, size) in panels.items():
        fit_panel(source, panel, crop_left, brightness, size)
        dds(panel, OUT / f"{name}.dds")

    subprocess.run(["pwsh", "-File", ROOT / "tools/fade_research_art.ps1",
                    *(OUT / f"{name}.dds" for name in panels)], check=True)
    build_accents()

    print(f"Prepared {len(panels)} Infantry backgrounds and {len(ACCENTS)} tier accents")


if __name__ == "__main__":
    build()
