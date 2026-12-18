"""Build the first four themed Runeterra research pages and real-art wallpapers.

Run after split_rt_arcane_magic_page.py and before the specialization builder.
This keeps existing technology IDs and effects; it changes their presentation.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps
from rt_research_tabs import normalize_layout, save_tab, tab_position
import build_rt_creature_research as creature_page

ROOT = Path(__file__).resolve().parents[1]
GUI = ROOT / "interface/countrytechtreeview.gui"
TAGS = ROOT / "common/technology_tags/00_technology.txt"
LOC = ROOT / "localisation/english/rt_research_pages_l_english.yml"
GFX = ROOT / "interface/rt_research_pages.gfx"
OUT = ROOT / "gfx/interface/techtree"
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/research-page-wallpapers")
ART = Path("E:/Downloads/League Universe/Runeterra World Art")

# Folder, title, lead, artwork, accent, source icon, (tree root, column title).
PAGES = [
    ("rt_chemical_research_folder", "Chemical Arts",
     "Chemtech devices and Shimmer dosing are distinct Zaunite practices.",
     Path("E:/Downloads/League Universe/Champions/Singed/LeagueofLegends_ArcaneSeason2Skins_ShimmerLabSinged_SplashArt-1024x576.jpg"), "#18372e", "rt_chemical_warfare",
     [("rt_chemical_warfare", "Chemtech"), ("rt_shimmer_assault", "Shimmer")]),
    ("rt_hextech_research_folder", "Hextech",
     "Crystal-powered devices require workshops, supply and a field purpose.",
     ART / "Zaun x Piltover/Piltover_Workshops.webp", "#1c5162", "rt_hextech_deployment",
     [("rt_hextech_deployment", "Field and Workshop Devices")]),
    ("rt_robotics_research_folder", "Robotics",
     "Machines need design, maintenance and a controlled battlefield role.",
     ART / "Zaun x Piltover/Piltover_Workshop_Of_The_Horological_Institute.webp",
     "#394b5a", "rt_robotic_support",
     [("rt_robotic_support", "Mechanical Support")]),
    ("rt_beasts_research_folder", "Beasts & Creatures",
     "Riders, handlers and unusual creatures demand different training and care.",
     ART / "Noxus/Noxus_Basilisks.webp", "#4a3723", "rt_mounted_scouts",
     # Five lanes and their titles come from tools/build_rt_creature_research.py.
     []),
]


def read(path: Path) -> tuple[str, str, bool]:
    raw = path.read_bytes()
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), "\r\n" if b"\r\n" in raw else "\n", raw.startswith(b"\xef\xbb\xbf")


def write(path: Path, text: str, eol: str, bom: bool) -> None:
    raw = text.replace("\n", eol).encode("utf-8")
    path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + raw)


def page_gui(folder: str, key: str, roots: list[tuple[str, str]]) -> str:
    lines = [
        "\t\tcontainerWindowType = {",
        f'\t\t\tname = "{folder}"',
        "\t\t\tposition = { x=0 y=95 }",
        "\t\t\tsize = { width = 100%% height = 100%% }",
        "\t\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
        "\t\t\tdrag_scroll = { left middle }",
        '\t\t\tverticalScrollbar = "right_vertical_slider"',
        '\t\t\thorizontalScrollbar = "bottom_horizontal_slider"',
        "\t\t\tscroll_wheel_factor = 40",
        '\t\t\tbackground = { name = "Background" quadTextureSprite = "GFX_tiled_window_2b_border" }',
        '\t\t\tcontainerWindowType = { name = "size_filler" position = { x=0 y=0 } size = { width = 1920 height = 1350 } }',
        f'\t\t\ticonType = {{ name = "{key}_wallpaper" spriteType = "GFX_{key}_page_bg" position = {{ x = 0 y = 0 }} alwaystransparent = yes }}',
    ]
    for index, (root, _) in enumerate(roots):
        x = index * 480
        lines += [
            "\t\t\tinstantTextBoxType = {",
            f'\t\t\t\tname = "{key}_{index}_title"',
            f"\t\t\t\tposition = {{ x = {x + 40} y = 20 }}",
            '\t\t\t\tfont = "hoi_36header"',
            '\t\t\t\tborderSize = { x = 0 y = 4 }',
            f'\t\t\t\ttext = "RT_{key.upper()}_{index}_TITLE"',
            "\t\t\t\tmaxWidth = 400 maxHeight = 40 format = center",
            "\t\t\t}",
            "\t\t\tgridboxtype = {",
            f'\t\t\t\tname = "{root}_tree"',
            f"\t\t\t\tposition = {{ x = {x + 3} y = 153 }}",
            "\t\t\t\tsize = { width = 478 height = 1180 }",
            "\t\t\t\tslotsize = { width=60 height=60 }",
            '\t\t\t\tformat = "UP"',
            "\t\t\t}",
        ]
    lines += ["\t\t}", ""]
    return "\n".join(lines)


def gui_and_tags() -> None:
    text, eol, bom = read(GUI)
    marker = '\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"'
    assert text.count(marker) == 1
    begin = "\t\t# BEGIN Runeterra capability pages"
    end = "\t\t# END Runeterra capability pages"
    content = [begin]
    for folder, _, _, _, _, _, roots in PAGES:
        if folder == creature_page.FOLDER:
            content.append(creature_page.page_gui())
            continue
        content.append(page_gui(folder, folder.removesuffix("_research_folder"), roots))
    content.append(end)
    section = "\n".join(content) + "\n\n"
    if begin in text:
        left, rest = text.split(begin, 1)
        _, right = rest.split(end, 1)
        text = left + section + right.lstrip("\n")
    else:
        text = text.replace(marker, section + marker, 1)
    tab_begin = "\t\t\t# BEGIN Runeterra capability tabs"
    tab_end = "\t\t\t# END Runeterra capability tabs"
    tabs = [tab_begin]
    for index, (folder, _, _, _, _, _, _) in enumerate(PAGES):
        tabs += [
            "\t\t\tbuttonType = {",
            f'\t\t\t\tname = "{folder}_tab"',
            f"\t\t\t\t{tab_position(index + 2)}",
            f'\t\t\t\tquadTextureSprite = "GFX_{folder}_tab"',
            "\t\t\t\tframe = 1",
            "\t\t\t\tclicksound = ui_research_tab_infantry",
            "\t\t\t}",
        ]
    tabs.append(tab_end)
    tab_section = "\n".join(tabs)
    if tab_begin in text:
        left, rest = text.split(tab_begin, 1)
        _, right = rest.split(tab_end, 1)
        text = left + tab_section + right
    else:
        arcane = re.search(r'(?ms)^\t\t\tbuttonType = \{\n[ \t]+name = "rt_arcane_magic_folder_tab".*?^\t\t\t\}', text)
        assert arcane
        text = text[:arcane.end()] + "\n" + tab_section + text[arcane.end():]
    write(GUI, normalize_layout(text), eol, bom)

    text, eol, bom = read(TAGS)
    for folder, *_ in PAGES:
        if f"{folder} = {{" not in text:
            anchor = "\trt_arcane_magic_folder = {\n\t\tledger = army\n\t}\n"
            assert anchor in text
            text = text.replace(anchor, anchor + f"\t{folder} = {{\n\t\tledger = army\n\t}}\n", 1)
    write(TAGS, text, eol, bom)


def art_and_localization() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    gfx = ["spriteTypes = {"]
    loc = ["l_english:"]
    for folder, title, lead, source, accent, icon_id, roots in PAGES:
        assert source.is_file(), source
        key = folder.removesuffix("_research_folder")
        with Image.open(source) as image:
            crop = ImageOps.fit(image.convert("RGB"), (1920, 1350), method=Image.Resampling.LANCZOS)
        crop = ImageEnhance.Color(crop).enhance(0.55)
        page = Image.blend(crop, Image.new("RGB", crop.size, accent), 0.62)
        png = CACHE / f"{key}_page_bg.png"
        page.save(png)
        wallpaper = OUT / f"{key}_page_bg.dds"
        subprocess.run(["magick", str(png), "-define", "dds:compression=dxt5", str(wallpaper)], check=True)
        if key != "rt_robotics":  # The stand-alone robotics folder is disabled.
            subprocess.run(["pwsh", "-File", ROOT / "tools/fade_research_art.ps1", wallpaper], check=True)
        with Image.open(ROOT / f"gfx/interface/doctrines/icons/{icon_id}.dds") as icon:
            save_tab(icon, OUT / f"{key}_tab.dds")
        gfx += [
            f'    spriteType = {{ name = "GFX_{key}_page_bg" texturefile = "gfx/interface/techtree/{key}_page_bg.dds" }}',
            f'    spriteType = {{ name = "GFX_{folder}_tab" texturefile = "gfx/interface/techtree/{key}_tab.dds" noOfFrames = 2 }}',
        ]
        loc += [f' {folder}:0 "{title}"', f' {folder}_desc:0 "{lead}"']
        for index, (_, label) in enumerate(roots):
            loc.append(f' RT_{key.upper()}_{index}_TITLE:0 "{label}"')
    gfx.append("}")
    GFX.write_text("\n".join(gfx) + "\n", encoding="utf-8")
    LOC.write_text("\n".join(loc) + "\n", encoding="utf-8-sig")


if __name__ == "__main__":
    gui_and_tags()
    art_and_localization()
    print("Built 4 capability research pages and League/Runeterra art wallpapers")
