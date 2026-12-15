"""Check actual research-tab bounds, state textures and effective sprite ownership."""
from __future__ import annotations

import re
from pathlib import Path
from PIL import Image, ImageChops
from rt_research_tabs import (ROOT, GAME, CUSTOM_TABS, ORIGINAL_COLUMNS, FRAME_SIZE,
                              PAGE_Y, PAGE_BOTTOM, normalize_layout)

LAYERS = [GAME, Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701'),
          Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305'), ROOT]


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
    from build_owb_creature_research import TAB_ORDER, HORSE
    gui = (ROOT/'interface/countrytechtreeview.gui').read_text(encoding='utf-8-sig')
    assert normalize_layout(gui) == gui, 'Research tab layout is not normalized'
    assert re.search(r'name = "folder_tabs"\s+position = \{ x=0 y=7 \}\s+size = \{ width = 100%% height = 78 \}\s+horizontalScrollbar = "bottom_horizontal_slider"',gui)
    panels = re.findall(r'name = "(\w+folder)"\s+position = \{ x=0 y=(\d+) \}\s+size = \{ width = 100%% height = 100%% \}\s+margin = \{ top = 13 left = (?:0|13) bottom = (\d+) right = 25 \}',gui)
    folders = {folder for group in ORIGINAL_COLUMNS for folder in group} | set(CUSTOM_TABS)
    campaign = [f for f in TAB_ORDER if f != HORSE] if 'fallout_infantry_folder_tab' in gui else []
    if campaign:
        tags = (ROOT/'common/technology_tags/00_technology.txt').read_text(encoding='utf-8-sig')
        for folder in folders - set(campaign):
            assert re.search(r'(?ms)^\s*'+folder+r'\s*=\s*\{(?:(?!^\t\}).)*?available\s*=\s*\{\s*always\s*=\s*no', tags), folder
        folders.update(campaign)
    assert len(panels)==len(folders) and {name for name,_,_ in panels}==folders, panels
    assert all(int(y)==PAGE_Y and int(bottom)==PAGE_BOTTOM for _,y,bottom in panels)
    sheets = set()
    sprites = effective_sprites()
    buttons = re.findall(r'(?ms)^\t\t\tbuttonType = \{\n(.*?)^\t\t\t\}',gui)
    expected = {folder+'_tab' for folder in folders}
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
            assert texture.stem.startswith('rt_tab_'), texture
            sheets.add(texture)
            for x0 in (0,91):
                bottom = rgba.crop((x0,0,x0+91,61)).getchannel('A').getbbox()[3]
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
        assert 0<=x and x+91<=1842 and y==0, (name,x,y)
        if folder in campaign:
            assert x == 22 + campaign.index(folder)*91, (folder,x)
        boxes[name]=(x,y,x+91,y+61)
        ownership.append(f'{name}: {path.relative_to(path.parents[1])} -> {relative}')
    assert names_seen==expected, expected-names_seen
    if campaign:
        assert len(sheets) == 15, sheets
    allowed={frozenset(folder+'_tab' for folder in group) for group in ORIGINAL_COLUMNS if len(group)>1}
    pairs=list(boxes.items())
    for i,(left,a) in enumerate(pairs):
        for right,b in pairs[i+1:]:
            overlaps=a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
            if (left.removesuffix('_tab') in campaign) != (right.removesuffix('_tab') in campaign):
                continue  # Disabled legacy strip occupies the same columns.
            if overlaps:
                assert frozenset((left,right)) in allowed, (left,right,'overlapping hitboxes')
    assert boxes['rt_earned_powers_folder_tab'][2]==1842
    assert 'quadTextureSprite = "GFX_land_doctrine_folder_tab"' in next(b for b in buttons if 'name = "rt_land_doctrine_folder_tab"' in b)
    print(f'Research tabs PASS: {len(boxes)} buttons, {len(panels)} panels, two frames per button, no unapproved overlaps or sprite conflicts.')
    for line in ownership:
        print('  '+line)


if __name__ == '__main__':
    main()
