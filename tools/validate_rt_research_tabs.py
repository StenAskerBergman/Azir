"""Check actual research-tab bounds, state textures and effective sprite ownership."""
from __future__ import annotations

import re
from pathlib import Path
from PIL import Image, ImageChops
from check_champion_formation_links import direct_blocks, strip_comments
from rt_research_tabs import (ROOT, GAME, CUSTOM_TABS, ORIGINAL_COLUMNS, FRAME_SIZE,
                              PAGE_Y, PAGE_BOTTOM, campaign_slot, normalize_layout, LIVE_END, live_end_slot)

LAYERS = [GAME, Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701'), ROOT]


def effective_sprites() -> dict:
    # First resolve same-relative-filename overrides, then look for sprite-name collisions.
    files = {}
    for layer in LAYERS:
        for path in sorted((layer/'interface').rglob('*.gfx')):
            files[str(path.relative_to(layer))] = (layer, path)
    sprites = {}
    for layer, path in files.values():
        text = path.read_text(encoding='utf-8-sig')
        text = re.sub(r'#[^\n]*', '', text)
        for match in re.finditer(r'(?is)\bspriteType\s*=\s*\{([^{}]*)\}', text):
            body = match[1]
            name = re.search(r'\bname\s*=\s*"([^"]+)"', body)
            texture = re.search(r'\btexturefile\s*=\s*"([^"]+)"', body, re.I)
            if not name or not texture:
                continue
            frames = re.search(r'noOfFrames\s*=\s*(\d+)', body)
            sprites.setdefault(name[1], []).append((path, texture[1], int(frames[1]) if frames else 1))
    return sprites


def texture_path(relative: str, layers=LAYERS) -> Path:
    relative = relative.replace('\\','/').replace('//','/')
    for layer in reversed(layers):
        path = layer/relative
        if path.is_file():
            return path
    raise AssertionError(f'Missing texture: {relative}')


def main() -> None:
    from build_owb_creature_research import TAB_ORDER, HORSE, VEHICLES
    gui = (ROOT/'interface/countrytechtreeview.gui').read_text(encoding='utf-8-sig')
    assert normalize_layout(gui) == gui, 'Research tab layout is not normalized'
    assert re.search(r'name = "folder_tabs"\s+position = \{ x=0 y=7 \}\s+size = \{ width = 100%% height = 78 \}\s+horizontalScrollbar = "bottom_horizontal_slider"',gui)
    panels = re.findall(r'name = "(\w+folder)"\s+position = \{ x=0 y=(\d+) \}\s+size = \{ width = 100%% height = 100%% \}\s+margin = \{ top = 13 left = (?:0|13) bottom = (\d+) right = 25 \}',gui)
    folders = {folder for group in ORIGINAL_COLUMNS for folder in group} | set(CUSTOM_TABS)
    campaign = [('rt_riders_folder' if folder == VEHICLES else folder)
                for folder in TAB_ORDER if folder != HORSE] if 'fallout_infantry_folder_tab' in gui else []
    if campaign:
        tags = (ROOT/'common/technology_tags/00_technology.txt').read_text(encoding='utf-8-sig')
        folder_rules = dict(direct_blocks(dict(direct_blocks(strip_comments(tags)))['technology_folders']))
        # HOI4 looks up both widgets even for folders with available = { always = no }.
        folders.add(VEHICLES)
        registered = {name for name, body in folder_rules.items()
                      if not re.search(r'(?m)^\s*doctrine\s*=\s*yes\b', body)}
        assert registered == folders | set(campaign), registered ^ (folders | set(campaign))
        visible = {'rt_air_combat_folder', 'rt_beasts_research_folder', 'rt_ranged_arms_folder'}
        imported = ('OR = { has_tech = automated_warfare has_tech = elite_army has_tech = grand_army '
                    'has_tech = terror_tactics has_tech = outsider_warfare_doctrine }')
        conditional = {
            'rt_chemical_research_folder': 'OR = { has_country_flag = rt_doctrine_show_chemtech has_country_flag = rt_doctrine_show_shimmer }',
            'rt_hextech_research_folder': 'has_country_flag = rt_doctrine_show_hextech',
            'fallout_air_folder': 'has_tech = air_tech_level_tribal',
            # Complementary rules let these two share one tab position.
            'fallout_land_doctrine_folder': imported,
            'rt_land_doctrine_folder': f'NOT = {{ {imported} }}',
            'rt_arcane_magic_folder': 'OR = { has_country_flag = rt_magic_practice_access has_tech = rt_arcane_cadres tag = MRE }',
            'rt_robotics_research_folder': 'has_country_flag = rt_doctrine_show_robotics',
            # These imported pages stay closed. Later Runeterra tabs occupy their positions.
            'fallout_tech_implant_folder': 'always = no',
            'fallout_perks_doctrine_folder': 'always = no',
            'fallout_naval_doctrine_folder': 'always = no',
            'fallout_air_doctrine_folder': 'always = no',
            'fallout_focus_tree_folder': 'always = no',
        }
        for folder in visible:
            assert 'available' not in dict(direct_blocks(folder_rules[folder])), folder
        for folder, requirement in conditional.items():
            available = dict(direct_blocks(folder_rules[folder]))['available']
            assert ' '.join(available.split()) == requirement, folder
        for folder in folders - set(campaign):
            if folder in visible or folder in conditional:
                continue
            assert re.search(r'(?ms)^\s*'+folder+r'\s*=\s*\{(?:(?!^\t\}).)*?available\s*=\s*\{\s*always\s*=\s*no', tags), folder
        folders.update(campaign)
    panel_names = {name for name, _, _ in panels}
    assert panel_names == folders, panel_names ^ folders
    assert len(panels) == len(folders), 'Duplicate research panel'
    assert all(int(y)==PAGE_Y and int(bottom)==PAGE_BOTTOM for _,y,bottom in panels)
    sheets = set()
    sprites = effective_sprites()
    buttons = re.findall(r'(?ms)^\t\t\tbuttonType = \{\n(.*?)^\t\t\t\}',gui)
    expected = {folder+'_tab' for folder in folders}
    strip_end = 22 + (live_end_slot(LIVE_END[-1]) + 1 if campaign else 20) * FRAME_SIZE[0]
    boxes = {}; names_seen = set(); ownership = []
    for body in buttons:
        name = re.search(r'name = "([^"]+)"',body)[1]
        if name not in expected:
            continue
        assert name not in names_seen, name
        names_seen.add(name)
        sprite = re.search(r'quadTextureSprite = "([^"]+)"',body)[1]
        assert len(sprites.get(sprite,[]))==1, (sprite,sprites.get(sprite))
        path, relative, frames = sprites[sprite][0]
        assert frames==2, (sprite,frames)
        texture = texture_path(relative)
        with Image.open(texture) as image:
            assert image.size==(182,61), (sprite,image.size)
            rgba = image.convert('RGBA')
        folder = name.removesuffix('_tab')
        if folder in campaign:
            if folder == 'rt_riders_folder':
                assert texture.stem == 'rt_beasts_tab', texture
            else:
                assert texture.stem.startswith('rt_tab_'), texture
            sheets.add(texture)
            for x0 in (0,91):
                bottom = rgba.crop((x0,0,x0+91,61)).getchannel('A').getbbox()[3]
                if folder == 'rt_riders_folder':
                    assert bottom == 55, (name, bottom)
                else:
                    assert 7+bottom-1 == PAGE_Y, (name,bottom)
        if folder in campaign or (folder in CUSTOM_TABS and not name.startswith('rt_land_doctrine')):
            assert path.parent==ROOT/'interface', path
            header = texture.read_bytes()[:128]
            assert header[:4]==b'DDS ' and header[84:88]==b'DXT5', texture
            assert rgba.getchannel('A').getextrema()==(0,255), (name,'opaque rectangle')
            # Compression tolerance: visible icon signal in each frame, compared to its metal face.
            for frame in (0,1):
                icon = rgba.crop((frame*91+31,15,frame*91+59,43)).convert('RGB')
                assert max(hi-lo for lo,hi in icon.getextrema())>30, (name,frame,'blank glyph')
            assert ImageChops.difference(rgba.crop((0,0,91,61)).convert('RGB'),rgba.crop((91,0,182,61)).convert('RGB')).getbbox(), name
        x,y = map(int,re.search(r'position = \{ x = (\d+) y = (\d+) \}',body).groups())
        assert 0<=x and x+91<=strip_end and y==0, (name,x,y)
        if folder in LIVE_END:
            assert x == 22 + live_end_slot(folder)*91, (folder,x)
        elif folder in campaign:
            assert x == 22 + campaign_slot(campaign.index(folder))*91, (folder,x)
        boxes[name]=(x,y,x+91,y+61)
        ownership.append(f'{name}: {path.relative_to(path.parents[1])} -> {relative}')
    assert names_seen==expected, expected-names_seen
    if campaign:
        assert len(sheets) == 15, sheets
        assert boxes['fallout_naval_folder_tab'][2] == boxes['fallout_naval_modules_folder_tab'][0]
        assert boxes['fallout_industry_folder_tab'][0] - boxes['fallout_naval_modules_folder_tab'][2] == FRAME_SIZE[0]
    allowed={frozenset(folder+'_tab' for folder in group) for group in ORIGINAL_COLUMNS if len(group)>1}
    if campaign:
        closed = {f + '_tab' for f, body in folder_rules.items() if re.search(r'\bavailable\s*=\s*\{\s*always\s*=\s*no\b', body)}
        exclusive = {'rt_land_doctrine_folder_tab', 'fallout_land_doctrine_folder_tab'}
    pairs=list(boxes.items())
    for i,(left,a) in enumerate(pairs):
        for right,b in pairs[i+1:]:
            overlaps=a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
            if campaign and (closed & {left, right} or {left, right} == exclusive):
                continue  # The two tabs can never be shown together.
            if overlaps:
                assert frozenset((left,right)) in allowed, (left,right,'overlapping hitboxes')
    if campaign:
        ordered = [f for f in folder_rules if f + '_tab' in boxes and f + '_tab' not in closed]
        assert ordered[-1] == 'fallout_tech_level_folder', ordered
        bounds = [boxes[f + '_tab'] for f in ordered]
        assert all(a[2] <= b[0] or {f + '_tab', g + '_tab'} == exclusive
                   for f, g, a, b in zip(ordered, ordered[1:], bounds, bounds[1:])), 'Active tabs overlap or cycle out of order'
        assert bounds[-1][0] - bounds[-2][2] == FRAME_SIZE[0]
    else:
        assert boxes['rt_earned_powers_folder_tab'][2] == strip_end
    assert 'quadTextureSprite = "GFX_land_doctrine_folder_tab"' in next(b for b in buttons if 'name = "rt_land_doctrine_folder_tab"' in b)
    print(f'Research tabs PASS: {len(boxes)} buttons, {len(panels)} panels, two frames per button, no unapproved overlaps or sprite conflicts.')
    for line in ownership:
        print('  '+line)


if __name__ == '__main__':
    main()
