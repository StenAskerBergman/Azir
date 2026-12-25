"""Build the Runeterra air research tab from the archived Riot Skycruiser card art."""

from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps
from rt_research_tabs import normalize_layout, save_tab

ROOT = Path(__file__).resolve().parents[1]
GUI = ROOT / "interface/countrytechtreeview.gui"
GFX = ROOT / "interface/rt_air_combat.gfx"
OUT = ROOT / "gfx/interface/techtree"
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/air-art-source")
SOURCE = CACHE / "05PZ028-full.png"  # Riot Legends of Runeterra, Ferros Skycruiser


def read(path: Path) -> tuple[str, str, bool]:
    raw = path.read_bytes()
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), "\r\n" if b"\r\n" in raw else "\n", raw.startswith(b"\xef\xbb\xbf")


def write(path: Path, content: str, eol: str, bom: bool) -> None:
    path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + content.replace("\n", eol).encode("utf-8"))


def dds(image: Image.Image, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    png = CACHE / f"{name}.png"
    image.save(png)
    subprocess.run(["magick", str(png), "-define", "dds:compression=dxt5", str(OUT / f"{name}.dds")], check=True)


def art() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"Archived Riot Ferros Skycruiser card art is missing: {SOURCE}")
    with Image.open(SOURCE) as image:
        rgb = image.convert("RGB")
        background = ImageOps.fit(rgb, (1920, 1350), method=Image.Resampling.LANCZOS)
        background = ImageEnhance.Color(background).enhance(0.55)
        background = Image.blend(background, Image.new("RGB", background.size, "#17313c"), 0.60)
        dds(background, "rt_air_combat_page_bg")
        subprocess.run(["pwsh", "-File", ROOT / "tools/fade_research_art.ps1",
                        OUT / "rt_air_combat_page_bg.dds"], check=True)
        # A Piltovan airship at card scale, retained as the technology's icon.
        icon = ImageOps.fit(rgb, (64, 64), method=Image.Resampling.LANCZOS, centering=(0.61, 0.45))
        dds(icon, "rt_airship_design")
        save_tab(icon, OUT / "rt_air_combat_tab.dds")


def gui() -> None:
    data, eol, bom = read(GUI)
    begin = "\t\t# BEGIN Runeterra air combat page"
    end = "\t\t# END Runeterra air combat page"
    drake_lines = []
    drakes = ["cloud", "infernal", "mountain", "ocean", "chemtech", "hextech"]
    for index, name in enumerate(drakes):
        column = (index + 1) % 4 if index < 3 else index - 3
        row = 0 if index < 3 else 1
        x = column * 480 + 3
        y = 153 + row * 535
        drake_lines += [
            f'\t\t\tinstantTextBoxType = {{ name = "rt_air_{name}_title" position = {{ x = {x + 25} y = {y - 115} }} font = "hoi_36header" text = "RT_AIR_{name.upper()}_TITLE" maxWidth = 420 maxHeight = 40 format = center }}',
            f'\t\t\tgridboxtype = {{ name = "rt_drake_{name}_flight_tree" position = {{ x = {x} y = {y} }} size = {{ width = 478 height = 430 }} slotsize = {{ width=60 height=60 }} format = "UP" }}',
        ]
    drake_lines += [
        '\t\t\tinstantTextBoxType = { name = "rt_swiftwing_title" position = { x = 1468 y = 573 } font = "hoi_36header" text = "RT_AIR_SWIFTWING_TITLE" maxWidth = 420 maxHeight = 40 format = center }',
        '\t\t\tgridboxtype = { name = "rt_swiftwing_flight_tree" position = { x = 1443 y = 688 } size = { width = 478 height = 430 } slotsize = { width=60 height=60 } format = "UP" }',
        '\t\t\tinstantTextBoxType = { name = "rt_air_ground_defence_title" position = { x = 28 y = 980 } font = "hoi_36header" text = "RT_AIR_GROUND_DEFENCE_TITLE" maxWidth = 420 maxHeight = 40 format = center }',
        '\t\t\tgridboxtype = { name = "rt_ground_air_watch_tree" position = { x = 3 y = 1050 } size = { width = 478 height = 300 } slotsize = { width=60 height=60 } format = "UP" }',
    ]
    page = "\n".join([
        begin,
        "\t\tcontainerWindowType = {",
        '\t\t\tname = "rt_air_combat_folder"',
        "\t\t\tposition = { x=0 y=95 }",
        "\t\t\tsize = { width = 100%% height = 100%% }",
        "\t\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
        "\t\t\tdrag_scroll = { left middle }",
        '\t\t\tverticalScrollbar = "right_vertical_slider"',
        '\t\t\thorizontalScrollbar = "bottom_horizontal_slider"',
        "\t\t\tscroll_wheel_factor = 40",
        '\t\t\tbackground = { name = "Background" quadTextureSprite = "GFX_tiled_window_2b_border" }',
        '\t\t\tcontainerWindowType = { name = "size_filler" position = { x=0 y=0 } size = { width = 1920 height = 1350 } }',
        '\t\t\ticonType = { name = "rt_air_combat_wallpaper" spriteType = "GFX_rt_air_combat_page_bg" position = { x = 0 y = 0 } alwaystransparent = yes }',
        '\t\t\tinstantTextBoxType = { name = "rt_airship_title" position = { x = 28 y = 38 } font = "hoi_36header" text = "RT_AIR_AIRSHIP_TITLE" maxWidth = 420 maxHeight = 40 format = center }',
        '\t\t\tgridboxtype = { name = "rt_airship_design_tree" position = { x = 3 y = 153 } size = { width = 478 height = 430 } slotsize = { width=60 height=60 } format = "UP" }',
        *drake_lines,
        "\t\t}",
        end, "", "",
    ])
    anchor = '\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"'
    assert data.count(anchor) == 1
    if begin in data:
        left, right = data.split(begin, 1)
        assert end in right
        data = left + page + right.split(end, 1)[1].lstrip("\n")
    else:
        data = data.replace(anchor, page + anchor, 1)
    tab = "\n".join([
        "\t\t\t# BEGIN Runeterra air combat tab",
        "\t\t\tbuttonType = {",
        '\t\t\t\tname = "rt_air_combat_folder_tab"',
        "\t\t\t\tposition = { x = 1357 y = 0 }",
        '\t\t\t\tquadTextureSprite = "GFX_rt_air_combat_folder_tab"',
        "\t\t\t\tframe = 1",
        "\t\t\t\tclicksound = ui_research_tab_infantry",
        "\t\t\t}",
        "\t\t\t# END Runeterra air combat tab",
    ])
    tab_anchor = "\t\t\t# END Runeterra capability tabs"
    assert data.count(tab_anchor) == 1
    if "# BEGIN Runeterra air combat tab" in data:
        left, right = data.split("\t\t\t# BEGIN Runeterra air combat tab", 1)
        assert "\t\t\t# END Runeterra air combat tab" in right
        data = left + tab + right.split("\t\t\t# END Runeterra air combat tab", 1)[1]
    else:
        data = data.replace(tab_anchor, tab_anchor + "\n" + tab, 1)
    write(GUI, normalize_layout(data), eol, bom)


def main() -> None:
    art()
    gui()
    GFX.write_text("\n".join([
        "spriteTypes = {",
        '    spriteType = { name = "GFX_rt_air_combat_page_bg" texturefile = "gfx/interface/techtree/rt_air_combat_page_bg.dds" }',
        '    spriteType = { name = "GFX_rt_air_combat_folder_tab" texturefile = "gfx/interface/techtree/rt_air_combat_tab.dds" noOfFrames = 2 }',
        '    spriteType = { name = "GFX_rt_airship_design_medium" texturefile = "gfx/interface/techtree/rt_airship_design.dds" }',
        '    spriteType = { name = "GFX_rt_airship_long_range_medium" texturefile = "gfx/interface/techtree/rt_airship_design.dds" }',
        '    spriteType = { name = "GFX_rt_swiftwing_flight_medium" texturefile = "gfx/interface/doctrines/icons/rt_mobile_rolling_advance.dds" }',
        '    spriteType = { name = "GFX_rt_swiftwing_combat_drills_medium" texturefile = "gfx/interface/doctrines/icons/rt_mobile_shock_pursuit.dds" }',
        '    spriteType = { name = "GFX_rt_ground_air_watch_medium" texturefile = "gfx/interface/doctrines/icons/rt_arcane_scrying_networks.dds" }',
        '    spriteType = { name = "GFX_rt_ground_air_screens_medium" texturefile = "gfx/interface/doctrines/icons/rt_mobile_wide_envelopment.dds" }',
        "}", "",
    ]), encoding="utf-8")
    print("Built the air combat research page and Ferros Skycruiser artwork")


if __name__ == "__main__":
    main()
