"""Shared research-tab geometry and framed assets; no gameplay content generation."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
GAME = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
CACHE = Path('E:/Local Repo/Runeterra-diagnostics/research-tab-repair-2026-12-03')
FRAME_SIZE = (91, 61)
SHEET_SIZE = (182, 61)
ROW_Y = 0
TAB_HEIGHT = 78
PAGE_Y = 60  # strip y=7 + 54 visible pixels, with one pixel of overlap
PAGE_BOTTOM = 24  # The top offset already reduces the remaining viewport height.
CUSTOM_TABS = [
    'rt_land_doctrine_folder', 'rt_arcane_magic_folder',
    'rt_chemical_research_folder', 'rt_hextech_research_folder',
    'rt_robotics_research_folder', 'rt_beasts_research_folder',
    'rt_air_combat_folder', 'rt_ranged_arms_folder',
    'rt_mythic_relics_folder', 'rt_earned_powers_folder',
]
ORIGINAL_COLUMNS = [
    ('infantry_folder',), ('support_folder',), ('armour_folder', 'nsb_armour_folder'),
    ('artillery_folder',), ('naval_folder', 'mtgnavalfolder'),
    ('mtgnavalsupportfolder',), ('air_techs_folder', 'bba_air_techs_folder'),
    ('electronics_folder',), ('industry_folder',), ('fallout_tech_level_folder',),
]


def tab_position(index: int, custom: bool = True) -> str:
    return f'position = {{ x = {22 + (index + (10 if custom else 0)) * 91} y = 0 }}'


def campaign_slot(index: int) -> int:
    """Reserve one empty column between Naval Modules and Industry."""
    return index + 1 if index >= 9 else index


# The live campaign replaces Vehicles with Riders and retires Horse.
LIVE_END = ('rt_chemical_research_folder', 'rt_hextech_research_folder',
            'rt_beasts_research_folder', 'rt_air_combat_folder',
            'fallout_tech_level_folder', 'fallout_focus_tree_folder')


def live_end_slot(folder: str) -> int:
    index = LIVE_END.index(folder)
    return 17 + index + (index >= 4)  # Leave a gap before the two reference pages.


def normalize_layout(data: str) -> str:
    """Normalize only folder headers/navigation; preserve all nested research widgets."""
    positions = {f'{folder}_tab': tab_position(i, False)
                 for i, group in enumerate(ORIGINAL_COLUMNS) for folder in group}
    positions.update({f'{folder}_tab': tab_position(i) for i, folder in enumerate(CUSTOM_TABS)})
    campaign = 'name = "fallout_infantry_folder_tab"' in data
    if campaign:
        # Keep the secondary tabs aligned with the campaign strip after the naval gap.
        positions.update({f'{folder}_tab': tab_position(campaign_slot(10 + i), False)
                          for i, folder in enumerate(CUSTOM_TABS)})
        if 'name = "rt_riders_folder_tab"' in data:
            positions.update({f'{folder}_tab': tab_position(live_end_slot(folder), False)
                              for folder in LIVE_END})
            # Army Methods and the imported command page share a slot. Only one can be available.
            positions['rt_land_doctrine_folder_tab'] = tab_position(5, False)
            # Disabled legacy buttons must remain distinct from the other legacy tabs.
            for index, folder in enumerate(('rt_robotics_research_folder', 'rt_ranged_arms_folder',
                                            'rt_mythic_relics_folder', 'rt_earned_powers_folder')):
                positions[folder + '_tab'] = tab_position(13 + index, False)
        else:
            positions["fallout_tech_level_folder_tab"] = tab_position(campaign_slot(17), False)
    buttons = re.compile(r'(?ms)^\t\t\tbuttonType = \{\n.*?^\t\t\t\}')
    def button(match):
        text = match[0]
        name = re.search(r'name\s*=\s*"([^"]+)"', text)
        if name and name[1] in positions:
            text, count = re.subn(r'position\s*=\s*\{\s*x\s*=\s*\d+\s+y\s*=\s*\d+\s*\}', positions[name[1]], text)
            assert count == 1, name[1]
        return text
    data = buttons.sub(button, data)
    panel = re.compile(r'(?m)^(\s*name = "(?:\w+folder|mtgnavalsupportfolder)"\n\s*)'
                       r'position = \{ x=0 y=(?:47|60|82|95|144) \}'
                       r'(\n\s*size = \{ width = 100%% height = 100%% \}\n\s*)'
                       r'margin = \{ top = 13 left = (0|13) bottom = (?:24|59|121) right = 25 ?\}')
    data, count = panel.subn(r'\g<1>position = { x=0 y=%d }\g<2>margin = { top = 13 left = \g<3> bottom = 24 right = 25 }' % PAGE_Y, data)
    assert count >= 12, f'Expected research panels, found {count}'
    data, count = re.subn(r'(name = "folder_tabs"\n\s*position = \{ x=0 y=7 \}\n\s*)'
                         r'size = \{ width = 100%% height = (?:30|65|78|127) \}',
                         r'\g<1>size = { width = 100%% height = 78 }', data)
    assert count == 1, 'Expected exactly one tab-strip container'
    strip = re.compile(r'(name = "folder_tabs"\n\s*position = \{ x=0 y=7 \}\n\s*size = \{ width = 100%% height = 78 \})'
                       r'(?:\n\s*horizontalScrollbar = "bottom_horizontal_slider")?')
    data, count = strip.subn(r'\1\n\t\t\thorizontalScrollbar = "bottom_horizontal_slider"', data)
    assert count == 1, 'Expected tab-strip scrollbar'
    if campaign:
        return data  # The campaign builder positions its five tutorial glows.
    for folder, x in [('infantry',22), ('engineering',659), ('industry',750)]:
        pattern = rf'(name = "highlight_{folder}_folder"\n\s*spriteType = "[^"]+"\n\s*)position = \{{[^}}]*\}}'
        data = re.sub(pattern, rf'\g<1>position = {{ x={x} y={-5 if folder=="infantry" else 0} }}', data)
    return data


def tab_sheet(glyph: Image.Image) -> Image.Image:
    """Reuse the game's blank metal frames and the existing icon in both states."""
    with Image.open(GAME/'gfx/interface/techtree/techtree_tabs.dds') as image:
        metal = image.convert('RGBA')
    assert metal.size == (182, 55), metal.size
    glyph = glyph.convert('RGBA').resize((28, 28), Image.Resampling.LANCZOS)
    sheet = Image.new('RGBA', SHEET_SIZE)
    for i, brightness in enumerate((1.0, 0.65)):
        sheet.alpha_composite(metal.crop((i*91,0,(i+1)*91,55)), (i*91,0))
        icon = ImageEnhance.Brightness(glyph).enhance(brightness)
        sheet.alpha_composite(icon, (i*91+31,15))
    return sheet


def save_tab(glyph: Image.Image, target: Path) -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    png = CACHE / (target.stem+'.png')
    tab_sheet(glyph).save(png)
    subprocess.run(['magick',str(png),'-define','dds:compression=dxt5',str(target)],check=True)


def rebuild_tabs() -> None:
    # Import metadata lazily; page builders also use this module's framing functions.
    from build_rt_capability_pages import PAGES
    from build_rt_research_finish_pages import TAB_ICONS
    items = [('rt_arcane_magic_tab', 'rt_arcane_cadres')]
    items += [(folder.removesuffix('_research_folder')+'_tab', icon)
              for folder, _, _, _, _, icon, _ in PAGES]
    items += [(folder+'_tab', icon) for folder, (icon, _) in TAB_ICONS.items()]
    for target, icon in items:
        with Image.open(ROOT/f'gfx/interface/doctrines/icons/{icon}.dds') as image:
            save_tab(image, ROOT/f'gfx/interface/techtree/{target}.dds')
    with Image.open(ROOT/'gfx/interface/techtree/rt_airship_design.dds') as image:
        save_tab(image, ROOT/'gfx/interface/techtree/rt_air_combat_tab.dds')


def install() -> None:
    """Repair the existing tab strip only; do not regenerate any research content."""
    gui = ROOT/'interface/countrytechtreeview.gui'
    raw = gui.read_bytes()
    text = normalize_layout(raw.decode('utf-8-sig').replace('\r\n', '\n'))
    eol = '\r\n' if b'\r\n' in raw else '\n'
    gui.write_bytes((b'\xef\xbb\xbf' if raw.startswith(b'\xef\xbb\xbf') else b'') + text.replace('\n',eol).encode())
    for filename in ['rt_arcane_magic_page.gfx', 'rt_research_pages.gfx',
                     'rt_air_combat.gfx', 'rt_research_records.gfx']:
        path = ROOT/'interface'/filename
        raw = path.read_bytes()
        lines = raw.decode('utf-8-sig').replace('\r\n','\n').splitlines(keepends=True)
        for i, line in enumerate(lines):
            if 'spriteType = ' in line and '_tab"' in line and 'noOfFrames' not in line:
                lines[i], count = re.subn(r'("\s*)(\})', r'\1noOfFrames = 2 \2', line)
                assert count == 1, line
        eol = '\r\n' if b'\r\n' in raw else '\n'
        path.write_bytes(''.join(lines).replace('\n',eol).encode())
    rebuild_tabs()


if __name__ == '__main__':
    install()
    print('Rebuilt nine framed tab sheets and normalized research navigation.')
