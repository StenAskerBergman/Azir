"""Install the original OWB selected-state coring presentation in the preview."""
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import SOURCE, ROOT, GAME, WORKSHOP, named_block

LAYERS = (GAME, WORKSHOP / '3032467701', WORKSHOP / '3297129305', ROOT)
SPRITES = ('GFX_icons_core', 'GFX_tlaloc_coring_button', 'GFX_two_coring_button',
           'GFX_res_coring_button', 'GFX_ton_coring_button')


def build_coring_presentation(outputs):
    gui_source = (SOURCE / 'interface/coring_button.gui').read_text('utf-8-sig')
    gui = named_block(gui_source, 'containerWindowType', 'add_core_container')
    for key in SPRITES:
        gui = gui.replace('"' + key + '"', '"GFX_owb_coring_' + key[4:] + '"')
    outputs['interface/owb_coring_button.gui'] = ('guiTypes = {\n' + gui + '\n}\n').encode()
    registry = '\n'.join((SOURCE / path).read_text('utf-8-sig') for path in
                         ('interface/z_fallout_scripted_gui.gfx', 'interface/ton_farming_gui.gfx'))
    sprites = []
    for key in SPRITES:
        item = named_block(registry, 'spriteType', key)
        texture = re.search(r'\btexturefile\s*=\s*"([^"]+)"', item, re.I)[1]
        asset = SOURCE / texture
        if not asset.is_file():
            raise ValueError(f'Missing source coring image {asset}')
        target = 'gfx/interface/owb_baseline/coring/' + Path(texture).name
        data = asset.read_bytes()
        if target in outputs and outputs[target] != data:
            raise ValueError(f'Conflicting coring image {target}')
        outputs[target] = data
        sprites.append(item.replace('"' + key + '"', '"GFX_owb_coring_' + key[4:] + '"')
                       .replace('"' + texture + '"', '"' + target + '"'))
    # The cult variant uses its own inline motorized icon in tooltips.
    texticons = (SOURCE / 'interface/z_fallout_texticons.gfx').read_text('utf-8-sig')
    icon = named_block(texticons, 'spriteType', 'GFX_unit_motorized_icon_small')
    texture = re.search(r'\btexturefile\s*=\s*"([^"]+)"', icon, re.I)[1]
    asset = SOURCE / texture
    if not asset.is_file():
        raise ValueError(f'Missing source inline coring icon {asset}')
    target = 'gfx/interface/owb_baseline/coring/tooltip_motorized.dds'
    outputs[target] = asset.read_bytes()
    sprites.append(icon.replace('GFX_unit_motorized_icon_small', 'GFX_owb_coring_motorized_icon_small')
                   .replace('"' + texture + '"', '"' + target + '"'))
    outputs['interface/owb_coring_button.gfx'] = ('spriteTypes = {\n' + '\n'.join(sprites) + '\n}\n').encode()

    source = strip_comments((SOURCE / 'common/scripted_guis/coring_button_scripted_gui.txt').read_text('utf-8-sig'))
    outer = dict(direct_blocks(source))['scripted_gui']
    selected = dict(direct_blocks(outer))['add_core']
    outputs['common/scripted_guis/owb_coring_button.txt'] = ('scripted_gui = {\nadd_core = {' + selected + '}\n}\n').encode()
    assert all(f'{key}_click' in selected for key in ('add_core', 'add_core_tlaloc', 'add_core_two', 'add_core_res', 'add_core_ton'))
    labels, scripted = _localization_graph(gui)
    # The source strip is replaced by the combined host strip: energy is frame 9.
    def adapt_label(line):
        line = re.sub(r'£resources_strip\|([1-6])', lambda m: '£resources_strip|' + str(int(m[1]) + 7), line)
        line = line.replace('£unit_motorized_icon_small', '£owb_coring_motorized_icon_small')
        return line.replace('[TTM.', '[event_target:owb_coring_source_country_TTM.')
    loc = 'l_english:\n' + '\n'.join(' ' + adapt_label(labels[key]) for key in sorted(labels)) + '\n'
    outputs['localisation/english/owb_coring_presentation_l_english.yml'] = loc.encode('utf-8-sig')
    from owb_coring_identity import rewrite_game_identities
    existing = {}
    for path, data in outputs.items():
        if not path.startswith('common/scripted_localisation/') or not path.endswith('.txt'):
            continue
        for kind, body in direct_blocks(strip_comments(data.decode('utf-8-sig'))):
            name = re.search(r'\bname\s*=\s*(\w+)', body)
            if kind == 'defined_text' and name:
                existing[name[1]] = body
    declarations = []
    for key in sorted(scripted):
        body = rewrite_game_identities(scripted[key], context='trigger', source_geography=False)
        if key in existing:
            if body.split() != existing[key].split():
                raise ValueError(f'Conflicting coring scripted localization {key}')
            continue
        declarations.append('defined_text = {' + body + '}\n')
    loc_script = '\n'.join(declarations)
    outputs['common/scripted_localisation/owb_coring_presentation.txt'] = loc_script.encode('utf-8')
    print(f'OWB coring presentation: {len(labels)} labels, {len(scripted)} scripted-localization entries.')


def _localization_graph(gui):
    """Follow tooltip, scripted-localization and $key$ references from OWB."""
    labels = {}
    for path in sorted((SOURCE / 'localisation/english').rglob('*_l_english.yml')):
        for line in path.read_text('utf-8-sig').splitlines():
            match = re.match(r'^\s*([\w.-]+):\d*\s*"(.*)"\s*$', line)
            if match:
                labels[match[1]] = line.strip()
    scripted = {}
    for path in sorted((SOURCE / 'common/scripted_localisation').glob('*.txt')):
        for kind, body in direct_blocks(strip_comments(path.read_text('utf-8-sig'))):
            if kind != 'defined_text':
                continue
            name = re.search(r'(?m)^\s*name\s*=\s*(\w+)', body)
            if name:
                if name[1] in scripted and scripted[name[1]] != body:
                    raise ValueError(f'Conflicting source scripted localization {name[1]}')
                scripted[name[1]] = body
    wanted = set(re.findall(r'\bpdx_tooltip(?:_delayed)?\s*=\s*"(\w+)"', gui))
    selected, selected_scripted = {}, {}
    while wanted:
        key = wanted.pop()
        if key in selected or key in selected_scripted:
            continue
        if key in labels:
            selected[key] = labels[key]
            text = labels[key]
            wanted.update(re.findall(r'\$([\w.-]+)(?:\|[^$]*)?\$', text))
            wanted.update(name for name in re.findall(r'\[(?:ROOT|Root|THIS|This|TTM)\.(\w+)\]', text)
                          if name in scripted)
        elif key in scripted:
            selected_scripted[key] = scripted[key]
            wanted.update(name for name in re.findall(r'\blocalization_key\s*=\s*(\w+)', scripted[key])
                          if name and name not in {'yes', 'no'})
        else:
            raise ValueError(f'Missing source coring tooltip localization {key}')
    return selected, selected_scripted
