"""Convert existing Runeterra art into subdued OWB-style doctrine panels.

Run with: python -B tools/build_rt_doctrine_backgrounds.py
The source archive is local. Requires Pillow and ImageMagick's ``magick``.
Only final 460x1406 DDS panels belong in the mod.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path("E:/Downloads/League Universe")
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/doctrine-backgrounds")
OUT = ROOT / "gfx/interface/techtree"
SIZE = (460, 1406)

# Real archived Runeterra art, selected for a legible tall crop behind the nodes.
# No panel grants the pictured region, champion, or weapon to every user of a tree.
PANELS = {
    "elite": (
        "Runeterra World Art/Demacia/Xin_Zhao_What_Once_Sailed_Free.webp",
        (104, 139, 165),
    ),
    "grand": (
        "Runeterra World Art/Noxus/Noxus_The_Armies_Of_Noxus.webp",
        (157, 88, 75),
    ),
    "engineered": (
        "Runeterra World Art/Zaun x Piltover/Piltover_Workshops.webp",
        (93, 150, 143),
    ),
    "arcane": (
        "Runeterra World Art/Ixtal/Ixtal_The_Axiomata_02.jpg",
        (128, 99, 164),
    ),
    "void": (
        "Champions/Rek'Sai/LoL - RekSai - Base Splash.jpg",
        (141, 77, 156),
    ),
    "irregular": (
        "Champions/Sivir/LoL - Sivir - Base Splash.jpg",
        (171, 126, 67),
    ),
    "warband": (
        "Runeterra World Art/Noxus/Noxus_LoR_Concept_07.webp",
        (156, 80, 68),
    ),
    "mobile": (
        "Runeterra World Art/Noxus/Noxus_Basilisks.webp",
        (145, 110, 67),
    ),
    "stronghold": (
        "Champions/Braum/LoL - Braum - Base Splash.jpg",
        (91, 139, 158),
    ),
    "siege": (
        "Champions/Ziggs/LoL - Ziggs - Base Splash.jpg",
        (170, 104, 51),
    ),
    "expedition": (
        "Champions/Taliyah/LoL - Taliyah - Base Splash.jpg",
        (155, 124, 81),
    ),
    "integrated": (
        "Champions/Swain/LoL - Swain - Base Splash.jpg",
        (111, 90, 124),
    ),
    "field": (
        "Runeterra World Art/Targonia/1280px-Targon_The_Warriors.jpg",
        (110, 125, 150),
    ),
    "signature": (
        "Runeterra World Art/Zaun x Piltover/Piltover_Zaun_Connected_Cities.webp",
        (100, 146, 136),
    ),
    "operations": (
        "Runeterra World Art/Noxus/Noxus_Their_Darkest_Hour.jpg",
        (148, 105, 78),
    ),
}


def build() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    preview = Image.new("RGB", (len(PANELS) * 230, 703), "#101418")
    for index, (name, (relative, accent)) in enumerate(PANELS.items()):
        source = ARCHIVE / relative
        if not source.is_file():
            raise SystemExit(f"Missing archived Runeterra art: {source}")
        with Image.open(source) as raw:
            crop = ImageOps.fit(raw.convert("RGB"), SIZE, method=Image.Resampling.LANCZOS)
        gray = ImageEnhance.Contrast(crop.convert("L")).enhance(1.15)
        panel = ImageOps.colorize(gray, black="#0a0e12", white=accent).convert("RGBA")
        panel = Image.alpha_composite(panel, Image.new("RGBA", SIZE, (0, 0, 0, 98)))
        draw = ImageDraw.Draw(panel)
        draw.rectangle((0, 0, 459, 1405), outline=accent, width=3)
        draw.rectangle((3, 3, 456, 8), fill=accent)
        draw.rectangle((3, 9, 456, 146), fill=(8, 11, 16, 105))
        png = CACHE / f"rt_doctrine_{name}_bg.png"
        panel.save(png)
        dds = OUT / f"rt_doctrine_{name}_bg.dds"
        subprocess.run(
            ["magick", str(png), "-define", "dds:compression=dxt5", str(dds)],
            check=True,
            capture_output=True,
        )
        header = dds.read_bytes()[:128]
        if header[:4] != b"DDS " or int.from_bytes(header[12:16], "little") != 1406 or int.from_bytes(header[16:20], "little") != 460 or header[84:88] != b"DXT5":
            raise SystemExit(f"Invalid panel DDS: {dds}")
        preview.paste(panel.convert("RGB").resize((230, 703)), (index * 230, 0))
    preview.save(CACHE / "doctrine-panels-preview.png")
    print(f"Built {len(PANELS)} doctrine panels; preview: {CACHE / 'doctrine-panels-preview.png'}")


if __name__ == "__main__":
    build()
