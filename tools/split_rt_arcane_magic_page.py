"""Move save-stable Arcane research to its independent Magic research page.

Run once before the doctrine expansion/specialization GUI builders. Re-running
keeps the existing split. The old technology IDs and effects are retained.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps
from rt_research_tabs import normalize_layout, save_tab

ROOT = Path(__file__).resolve().parents[1]
TECH = ROOT / "common/technologies/rt_land_doctrine.txt"
GUI = ROOT / "interface/countrytechtreeview.gui"
TAGS = ROOT / "common/technology_tags/00_technology.txt"
TRIGGERS = ROOT / "common/scripted_triggers/rt_land_doctrine_triggers.txt"
GFX = ROOT / "interface/rt_arcane_magic_page.gfx"
WALLPAPER = ROOT / "gfx/interface/techtree/rt_arcane_magic_page_bg.dds"
TAB = ROOT / "gfx/interface/techtree/rt_arcane_magic_tab.dds"
SOURCE = Path("E:/Downloads/League Universe/Runeterra World Art/Ixtal/Ixtal_The_Axiomata_02.jpg")
ART_CACHE = Path("E:/Local Repo/Runeterra-diagnostics/research-page-wallpapers")


def read(path: Path) -> tuple[str, str, bool]:
    raw = path.read_bytes()
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), "\r\n" if b"\r\n" in raw else "\n", raw.startswith(b"\xef\xbb\xbf")


def write(path: Path, text: str, eol: str, bom: bool) -> None:
    encoded = text.replace("\n", eol).encode("utf-8")
    path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + encoded)


def techs() -> None:
    text, eol, bom = read(TECH)
    if "name = rt_arcane_magic_folder" in text:
        return
    begin = text.index("\t### ARCANE CADRES ###")
    end = text.index("\t### VOID SWARM ###", begin)
    arcane = text[begin:end]
    arcane = arcane.replace("### ARCANE CADRES ###", "### ARCANE MAGIC ###")
    arcane = arcane.replace("# Arcane Cadres", "# Arcane Magic")
    arcane, removed = re.subn(r"(?m)^\t\tXOR = \{[^\n]*\}\n", "", arcane, count=1)
    assert removed == 1
    arcane = arcane.replace("name = rt_land_doctrine_folder", "name = rt_arcane_magic_folder")
    arcane, removed = re.subn(
        r"\n\t\t\tmodifier = \{\n\t\t\t\tfactor = 0\n\t\t\t\trt_doctrine_ai_void = yes\n\t\t\t\}", "", arcane, count=1)
    assert removed == 1
    arcane, removed = re.subn(
        r"\n\t\t\tmodifier = \{\n\t\t\t\tfactor = 0\n\t\t\t\tOR = \{\n(?:\t\t\t\t\tis_researching_technology = [^\n]+\n)+\t\t\t\t\}\n\t\t\t\}", "", arcane, count=1)
    assert removed == 1
    text = text[:begin] + arcane + text[end:]
    text, removed = re.subn(r"(?m)^(\t\tXOR = \{[^\n]*?) rt_arcane_cadres([^\n]*\})$", r"\1\2", text)
    assert removed == 4, removed
    text, removed = re.subn(r"(?m)^\t{5}is_researching_technology = rt_arcane_cadres\n", "", text)
    assert removed == 4, removed
    write(TECH, text, eol, bom)

    text, eol, bom = read(TRIGGERS)
    text = text.replace("\t\t\thas_tech = rt_arcane_cadres\n", "", 1)
    text = text.replace("\t\t\t\thas_country_flag = rt_doctrine_ai_arcane\n", "", 1)
    write(TRIGGERS, text, eol, bom)


def move_x(block: str, delta: int) -> str:
    return re.sub(r"(position = \{ x\s*=\s*)(\d+)",
                  lambda match: match.group(1) + str(int(match.group(2)) + delta), block)


def gui() -> None:
    text, eol, bom = read(GUI)
    if 'name = "rt_arcane_magic_folder"' in text:
        return
    marker = "\t\t\t# BEGIN generated Runeterra army-method columns"
    prefix, suffix = text.split(marker, 1)
    pattern = re.compile(
        r'(?m)^\t\t\t(?:iconType|instantTextBoxType|gridboxtype) = \{\n'
        r'\t\t\t\tname = "(?P<name>rt_(?:arcane|void)_[^\"]+)"\n.*?^\t\t\t\}', re.S | re.M)
    arcane = []
    for match in reversed(list(pattern.finditer(prefix))):
        name = match.group("name")
        block = match.group(0)
        if name.startswith("rt_arcane_"):
            arcane.insert(0, move_x(block, -1440))
            prefix = prefix[:match.start()] + prefix[match.end():]
        else:
            prefix = prefix[:match.start()] + move_x(block, -480) + prefix[match.end():]
    assert len(arcane) == 8, len(arcane)
    text = prefix + marker + suffix
    folder = """
        # Arcane Magic is independent of the mutually exclusive army methods.
        containerWindowType = {
            name = "rt_arcane_magic_folder"
            position = { x=0 y=95 }
            size = { width = 100%% height = 100%% }
            margin = { top = 13 left = 13 bottom = 24 right = 25 }
            drag_scroll = { left middle }
            verticalScrollbar = "right_vertical_slider"
            horizontalScrollbar = "bottom_horizontal_slider"
            scroll_wheel_factor = 40
            background = { name = "Background" quadTextureSprite = "GFX_tiled_window_2b_border" }
            containerWindowType = {
                name = "size_filler"
                position = { x=0 y=0 }
                size = { width = 1920 height = 1350 }
            }
            iconType = {
                name = "rt_arcane_magic_wallpaper"
                spriteType = "GFX_rt_arcane_magic_page_bg"
                position = { x = 0 y = 0 }
                alwaystransparent = yes
            }
""".replace("        ", "\t\t\t", 1)
    # Normalize this block's indentation without touching the imported widgets.
    folder = "\n".join("\t\t" + line[8:] if line.startswith("        ") else line
                       for line in folder.strip("\n").split("\n")) + "\n"
    folder += "\n".join(arcane) + "\n\t\t}\n\n"
    anchor = '\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"'
    assert text.count(anchor) == 1
    text = text.replace(anchor, folder + anchor, 1)
    tab = """
            buttonType = {
                name = "rt_arcane_magic_folder_tab"
                position = { x = 912 y = 0 }
                quadTextureSprite = "GFX_rt_arcane_magic_folder_tab"
                frame = 1
                clicksound = ui_research_tab_infantry
            }
"""
    tab = "\n".join("\t\t\t" + line[12:] if line.startswith("            ") else line
                    for line in tab.strip("\n").split("\n")) + "\n"
    land_tab = re.search(r'(?ms)^\t\t\tbuttonType = \{\n\t\t\t\tposition = \{ x = 823 y = 0 \}\n\t\t\t\tname = "rt_land_doctrine_folder_tab".*?^\t\t\t\}', text)
    assert land_tab
    text = text[:land_tab.end()] + "\n" + tab + text[land_tab.end():]
    write(GUI, normalize_layout(text), eol, bom)

    text, eol, bom = read(TAGS)
    anchor = "\trt_land_doctrine_folder = {\n\t\tledger = army\n\t}\n"
    assert text.count(anchor) == 1
    text = text.replace(anchor, anchor + "\trt_arcane_magic_folder = {\n\t\tledger = army\n\t}\n", 1)
    write(TAGS, text, eol, bom)


def art() -> None:
    assert SOURCE.is_file(), SOURCE
    ART_CACHE.mkdir(parents=True, exist_ok=True)
    WALLPAPER.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(SOURCE) as image:
        crop = ImageOps.fit(image.convert("RGB"), (1920, 1350), method=Image.Resampling.LANCZOS)
    crop = ImageEnhance.Color(crop).enhance(0.55)
    dark = Image.new("RGB", crop.size, "#100d1c")
    page = Image.blend(crop, dark, 0.58)
    page.save(ART_CACHE / "rt_arcane_magic_page_bg.png")
    subprocess.run(["magick", str(ART_CACHE / "rt_arcane_magic_page_bg.png"),
                    "-define", "dds:compression=dxt5", str(WALLPAPER)], check=True)
    with Image.open(ROOT / "gfx/interface/doctrines/icons/rt_arcane_cadres.dds") as icon:
        save_tab(icon, TAB)
    GFX.write_text('spriteTypes = {\n'
                   '    spriteType = { name = "GFX_rt_arcane_magic_page_bg" texturefile = "gfx/interface/techtree/rt_arcane_magic_page_bg.dds" }\n'
                   '    spriteType = { name = "GFX_rt_arcane_magic_folder_tab" texturefile = "gfx/interface/techtree/rt_arcane_magic_tab.dds" noOfFrames = 2 }\n'
                   '}\n', encoding="utf-8")


if __name__ == "__main__":
    techs()
    gui()
    art()
    print("Moved 14 save-stable magic technologies to an independent Arcane Magic page")
