"""Install Ranged Arms and the two read-only research records, then lay out tabs."""

from __future__ import annotations

import re
from PIL import Image
from rt_research_tabs import CUSTOM_TABS, normalize_layout, save_tab

from build_rt_capability_pages import GUI, OUT, ROOT, read, write

GFX = ROOT / "interface/rt_research_records.gfx"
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
        f'\t\t\tcontainerWindowType = {{ name = "size_filler" size = {{ width = 1140 height = {height} }} }}',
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


if __name__ == "__main__":
    install_gui()
    install_art()
