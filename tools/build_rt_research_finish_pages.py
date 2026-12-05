"""Install Ranged Arms and the two read-only research records, then lay out tabs."""

from __future__ import annotations

import argparse
from random import Random

from PIL import Image, ImageDraw, ImageOps
from rt_research_tabs import CUSTOM_TABS, normalize_layout, save_tab

from build_rt_capability_pages import GUI, OUT, ROOT, read, write

GFX = ROOT / "interface/rt_research_records.gfx"
BACKGROUND_GFX = ROOT / "interface/rt_research_panel_backgrounds.gfx"
PANEL_WIDTH = 1140
PANEL_BACKGROUNDS = {
    "rt_ranged_arms_folder": ("#211911", "#37291c", "#745536"),
    "rt_mythic_relics_folder": ("#161a24", "#232b3e", "#536584"),
    "rt_earned_powers_folder": ("#211916", "#372a23", "#705541"),
}
ICONS = {
    "rt_sling_drills": "rt_irregular_people_of_the_land",
    "rt_bow_workshops": "rt_expedition_guarded_convoys",
    "rt_powder_armories": "rt_hextech_firepower",
}
TAB_ICONS = {
    "rt_ranged_arms_folder": ("rt_expedition_guarded_convoys", "#403828"),
    "rt_mythic_relics_folder": ("rt_expedition_local_sustainment", "#232c41"),
    "rt_earned_powers_folder": ("rt_elite_fortified_lines", "#443021"),
}
RECORDS = {
    "rt_mythic_relics_folder": ["MYTHIC_TRUE_ICE", "MYTHIC_DARKIN", "MYTHIC_VOID",
                              "MYTHIC_ICEBORN", "MYTHIC_ENCHANTED"],
    "rt_earned_powers_folder": ["EARNED_COUNCIL", "EARNED_WARDENS", "EARNED_HEXORE",
                               "EARNED_AXIOMATA", "EARNED_DRAKE_PACT", "EARNED_DRAKE_TRIALS",
                               "EARNED_EMPOWERED_KING", "EARNED_SWIFTWINGS"],
}


def title(key: str, x: int, y: int) -> str:
    name = key.lower().removesuffix("_title") + "_title"
    return (f'\t\t\tinstantTextBoxType = {{ name = "{name}" '
            f'position = {{ x = {x} y = {y} }} font = "hoi_20b" '
            f'text = "{key}" maxWidth = 340 maxHeight = 38 format = left }}')


def page(folder: str, content: list[str], height: int) -> str:
    return "\n".join([
        "\t\tcontainerWindowType = {",
        f'\t\t\tname = "{folder}"',
        "\t\t\tposition = { x=0 y=95 }",
        "\t\t\tsize = { width = 100%% height = 100%% }",
        "\t\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
        '\t\t\tbackground = { name = "Background" quadTextureSprite = "GFX_tiled_window_2b_border" }',
        '\t\t\tverticalScrollbar = "right_vertical_slider"',
        '\t\t\thorizontalScrollbar = "bottom_horizontal_slider"',
        "\t\t\tscroll_wheel_factor = 40",
        '\t\t\tdrag_scroll = { left middle }',
        f'\t\t\tcontainerWindowType = {{ name = "size_filler" size = {{ width = {PANEL_WIDTH} height = {height} }} }}',
        f'\t\t\ticonType = {{ name = "{folder}_wallpaper" spriteType = "GFX_{folder}_background" '
        'position = { x = 0 y = 0 } alwaystransparent = yes }',
        *content, "\t\t}", "",
    ])


def ranged() -> str:
    content = []
    for index, (ident, key) in enumerate(zip(ICONS, ("SLING", "BOW", "POWDER"), strict=True)):
        x = 25 + index * 365
        content.append(title(f"RT_{key}_TITLE", x, 38))
        content.append(
            f'\t\t\tgridboxtype = {{ name = "{ident}_tree" position = {{ x = {x} y = 110 }} '
            'size = { width = 340 height = 280 } slotsize = { width=60 height=60 } format = "UP" }')
    return page("rt_ranged_arms_folder", content, 480)


def record_page(folder: str, entries: list[str]) -> str:
    content = []
    for index, entry in enumerate(entries):
        x = 25 + index % 3 * 365
        y = 32 + index // 3 * 220
        key = f"RT_{entry}"
        content.append(title(key, x, y))
        content.append(f'\t\t\tinstantTextBoxType = {{ name = "{entry.lower()}_body" '
                       f'position = {{ x = {x} y = {y + 50} }} font = "hoi_16mbs" '
                       f'text = "{key}_BODY" maxWidth = 330 maxHeight = 155 format = left }}')
    return page(folder, content, 40 + ((len(entries) + 2) // 3) * 220)


def replace_section(data: str, begin: str, end: str, content: str, anchor: str) -> str:
    section = begin + "\n" + content.rstrip("\n") + "\n" + end + "\n\n"
    if begin in data:
        left, right = data.split(begin, 1)
        return left + section + right.split(end, 1)[1].lstrip("\n")
    assert data.count(anchor) == 1, anchor
    return data.replace(anchor, section + anchor, 1)


def move_tabs(data: str) -> str:
    return normalize_layout(data)


def install_gui() -> None:
    data, eol, bom = read(GUI)
    pages = ranged() + "".join(record_page(folder, entries) for folder, entries in RECORDS.items())
    data = replace_section(data, "\t\t# BEGIN Runeterra armory and records",
                           "\t\t# END Runeterra armory and records", pages,
                           '\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"')
    buttons = "\n".join(
        '\t\t\tbuttonType = {\n'
        f'\t\t\t\tname = "{folder}_tab"\n'
        '\t\t\t\tposition = { x = 0 y = 0 }\n'
        f'\t\t\t\tquadTextureSprite = "GFX_{folder}_tab"\n'
        '\t\t\t\tframe = 1\n'
        '\t\t\t\tclicksound = ui_research_tab_infantry\n'
        '\t\t\t}'
        for folder in TAB_ICONS
    )
    anchor = '\t\t}\n\n\t\tbuttonType = {\n\t\t\tname = "close_button"'
    data = replace_section(data, "\t\t\t# BEGIN Runeterra armory and record tabs",
                           "\t\t\t# END Runeterra armory and record tabs", buttons, anchor)
    write(GUI, move_tabs(data), eol, bom)


def install_art() -> None:
    glyph_dir = ROOT / "gfx/interface/doctrines/icons"
    bindings = [
        f'    spriteType = {{ name = "GFX_{ident}_medium" texturefile = '
        f'"gfx/interface/doctrines/icons/{source}.dds" }}'
        for ident, source in ICONS.items()
    ]
    bindings.append('    spriteType = { name = "GFX_rt_true_ice_retainers_medium" texturefile = '
                    '"gfx/interface/doctrines/icons/rt_expedition_local_sustainment.dds" }')
    for folder, (icon, tint) in TAB_ICONS.items():
        target = OUT / f"{folder}_tab.dds"
        with Image.open(glyph_dir / f"{icon}.dds") as glyph:
            save_tab(glyph, target)
        bindings.append(f'    spriteType = {{ name = "GFX_{folder}_tab" texturefile = '
                        f'"gfx/interface/techtree/{target.name}" noOfFrames = 2 }}')
    GFX.write_text("spriteTypes = {\n" + "\n".join(bindings) + "\n}\n", encoding="utf-8")


def background_art(folder: str, height: int) -> Image.Image:
    shadow, ground, trim = PANEL_BACKGROUNDS[folder]
    size = (PANEL_WIDTH, height)
    grain = Image.frombytes("L", size, Random(990).randbytes(size[0] * size[1]))
    grain = grain.point(lambda value: 112 + value // 8)
    surface = ImageOps.colorize(grain, shadow, ground)
    draw = ImageDraw.Draw(surface)
    right, bottom = PANEL_WIDTH - 9, height - 9
    draw.rectangle((8, 8, right, bottom), outline=trim)
    draw.rectangle((12, 12, right - 4, bottom - 4), outline=shadow)

    if folder == "rt_ranged_arms_folder":
        # Instrument scales along the foot of a workshop drafting board.
        for x in (370, 735):
            draw.line((x, 27, x, height - 56), fill=trim)
        # Faint sketches below the research nodes identify the parallel lanes.
        draw.line(((169, 238), (106, 329), (120, 352), (146, 340), (212, 250)),
                  fill=trim, width=3, joint="curve")
        draw.ellipse((111, 323, 146, 350), outline=trim, width=2)
        draw.arc((455, 232, 607, 374), 275, 85, fill=trim, width=4)
        draw.line((538, 232, 538, 373), fill=trim, width=2)
        draw.line(((491, 305), (623, 305), (608, 297), (623, 305), (608, 313)),
                  fill=trim, width=2)
        draw.line(((813, 340), (868, 306), (901, 306), (916, 300), (1032, 300),
                   (1032, 309), (922, 312), (891, 322), (858, 326), (826, 355), (813, 340)),
                  fill=trim, width=3, joint="curve")
        draw.line((24, height - 40, PANEL_WIDTH - 25, height - 40), fill=trim)
        for x in range(25, PANEL_WIDTH - 24, 10):
            tick = 12 if (x - 25) % 50 == 0 else 5
            draw.line((x, height - 40, x, height - 40 + tick), fill=trim)
    elif folder == "rt_mythic_relics_folder":
        # Individual vault compartments for the five existing relic records.
        for index in range(len(RECORDS[folder])):
            left = 18 + index % 3 * 365
            top = 23 + index // 3 * 220
            draw.rounded_rectangle((left, top, left + 350, top + 209), radius=9, outline=trim, width=2)
            x, y = left + 329, top + 19
            draw.polygon(((x, y - 6), (x + 5, y), (x, y + 6), (x - 5, y)), fill=trim)
    else:
        # Ruled folio and spine. Entry text stays above the paper decoration.
        for y in range(64, height - 24, 24):
            draw.line((20, y, PANEL_WIDTH - 21, y), fill=ground)
        for y in (232, 452):
            draw.line((20, y, PANEL_WIDTH - 21, y), fill=trim)
        for x in (373, 737):
            draw.line((x, 23, x, height - 23), fill=trim)
        draw.line((14, 17, 14, height - 18), fill=trim, width=2)

    return surface.convert("RGBA")


def install_backgrounds() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    bindings = ["spriteTypes = {"]
    for folder in PANEL_BACKGROUNDS:
        height = 40 + ((len(RECORDS[folder]) + 2) // 3 * 220) if folder in RECORDS else 480
        texture = f"{folder}_background.dds"
        background_art(folder, height).save(OUT / texture, pixel_format="DXT5")
        bindings.append(f'    spriteType = {{ name = "GFX_{folder}_background" '
                        f'texturefile = "gfx/interface/techtree/{texture}" }}')
    BACKGROUND_GFX.write_text("\n".join([*bindings, "}", ""]), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backgrounds-only", action="store_true", help="Build just the three panel textures and bindings.")
    if not parser.parse_args().backgrounds_only:
        install_gui()
        install_art()
    install_backgrounds()
