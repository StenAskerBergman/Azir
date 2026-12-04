"""Check OWB coring, research and implant presentation references in a built preview."""
import argparse
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import GAME, ROOT, SOURCE, WORKSHOP

FILES = ('owb_coring_presentation_l_english.yml', 'owb_coring_runtime_l_english.yml',
         'owb_coring_tooltip_repairs_l_english.yml',
         'owb_implant_assignments_l_english.yml', 'owb_implant_events_l_english.yml',
         'owb_research_caps_l_english.yml', 'owb_research_buildings_l_english.yml',
         'owb_creature_research_l_english.yml')
ASSETS = {
    'core_icon.dds': 'gfx/interface/icons/core_icon.dds',
    'tlaloc_coring_button.dds': 'gfx/interface/gui/coring_buttons/tlaloc_coring_button.dds',
    'finish_flag.dds': 'gfx/interface/gui/coring_buttons/finish_flag.dds',
    'rad-core.dds': 'gfx/interface/gui/coring_buttons/rad-core.dds',
    'ton_core.dds': 'gfx/interface/ton_core.dds',
    'tooltip_motorized.dds': 'gfx/texticons/unit_motorized_icon.dds',
}


def verify(preview):
    layers = (GAME, WORKSHOP / '3032467701', WORKSHOP / '3297129305', ROOT, preview)
    labels, scripted, sprites = set(), set(), set()
    for layer in layers:
        for path in (layer / 'localisation').rglob('*_l_english.yml'):
            labels.update(re.findall(r'(?m)^\s*([\w.-]+):\d*\s*"', path.read_text('utf-8-sig')))
        for path in (layer / 'common/scripted_localisation').glob('*.txt'):
            for kind, body in direct_blocks(strip_comments(path.read_text('utf-8-sig'))):
                if kind == 'defined_text':
                    match = re.search(r'\bname\s*=\s*(\w+)', body)
                    if match:
                        scripted.add(match[1])
        for path in (layer / 'interface').rglob('*.gfx'):
            sprites.update(re.findall(r'\bname\s*=\s*"(GFX_\w+)"', path.read_text('utf-8-sig')))
    texts = []
    for filename in FILES:
        path = preview / 'localisation/english' / filename
        if not path.is_file():
            raise ValueError(f'Missing expected OWB localization {path}')
        texts.append(path.read_text('utf-8-sig'))
    text = '\n'.join(texts)
    refs = set(re.findall(r'\$([\w.-]+)(?:\|[^$\r\n]*)?\$', text)) - {'FRAME', 'VALUE'}
    if missing := refs - labels:
        raise ValueError(f'Unresolved localized $ references: {sorted(missing)}')
    functions = set(re.findall(r'\[(?:Root|ROOT|This|THIS|event_target:[\w]+)\.([\w]+)\]', text))
    missing = {name for name in functions if ('scripted_loc' in name or name.endswith('_tt')) and name not in scripted}
    if missing:
        raise ValueError(f'Unresolved scripted-localization functions: {sorted(missing)}')
    icons = set(re.findall(r'£([\w]+)', text))
    if missing := {name for name in icons if 'GFX_' + name not in sprites}:
        raise ValueError(f'Unresolved inline text icons: {sorted(missing)}')
    for target, original in ASSETS.items():
        path = preview / 'gfx/interface/owb_baseline/coring' / target
        if not path.is_file() or path.read_bytes() != (SOURCE / original).read_bytes():
            raise ValueError(f'Coring artwork differs from source: {target}')
    gui = (preview / 'interface/owb_coring_button.gui').read_text('utf-8-sig')
    used = set(re.findall(r'\bspriteType\s*=\s*"(GFX_\w+)"', gui))
    if used - sprites:
        raise ValueError(f'Unresolved selected-state coring sprites: {sorted(used - sprites)}')
    print(f'PASS: {len(FILES)} OWB localization files, {len(refs)} $ references, '
          f'{len(functions)} scoped functions, {len(icons)} inline icons, '
          f'{len(used)} coring sprites and {len(ASSETS)} source-identical coring images.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preview', type=Path, required=True)
    verify(parser.parse_args().preview)
