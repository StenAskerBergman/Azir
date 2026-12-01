"""Check a staged Qiyana split-ring overlay; does not establish engine behavior."""
import argparse
import re
from pathlib import Path
from PIL import Image

from check_champion_binary_assets import animation_errors, geometry_errors, skeleton_order_errors
from check_champion_formation_links import direct_blocks
from verify_ixt_reflection_probes import read_meshfile

ROOT = Path(__file__).resolve().parents[1]
STATES = ('idle', 'move', 'attack', 'death')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('overlay', type=Path)
    root = parser.parse_args().overlay
    baseline = (ROOT / 'common/decisions/IXT_champion_debug.txt').read_text(encoding='utf-8-sig')
    base_category = dict(direct_blocks(baseline)).get('azir_unit_debug_category', '')
    base_decision = dict(direct_blocks(base_category)).get('azir_debug_ixt_qiyana', '')
    base_sections = dict(direct_blocks(base_decision))
    if not base_decision:
        raise ValueError('Existing baseline diagnostic missing')
    for section in ('visible', 'available'):
        if any(gate not in base_sections.get(section, '') for gate in ('is_debug = yes', 'is_ai = no')):
            raise ValueError(f'Baseline diagnostic missing {section} guards')
    if ('original_tag = IXT' not in base_sections['visible'] or
            'is_controlled_by = ROOT' not in base_sections['available'] or
            'override_model = IXT_qiyana_champion_entity' not in base_decision):
        raise ValueError('Baseline diagnostic country, capital or model link missing')
    text = (root / 'common/decisions/IXT_qiyana_split_comparison_debug.txt').read_text(encoding='utf-8')
    decision = dict(direct_blocks(dict(direct_blocks(text))['azir_unit_debug_category']))
    if set(decision) != {'azir_debug_qiyana_split_compare'}:
        raise ValueError('Unexpected comparison decision')
    body = decision['azir_debug_qiyana_split_compare']
    sections = dict(direct_blocks(body))
    for section in ('visible', 'available'):
        for gate in ('is_debug = yes', 'is_ai = no'):
            if gate not in sections.get(section, ''):
                raise ValueError(f'Missing {section} guard {gate}')
    for gate in ('original_tag = IXT', 'is_controlled_by = ROOT', 'fire_only_once = yes',
                 'owner = ROOT', 'count = 1', 'ai_will_do = { factor = 0 }',
                 'override_model = IXT_qiyana_split_compare_entity'):
        if gate not in body:
            raise ValueError(f'Missing gate or link: {gate}')
    if re.search(r'\b(?:recruit_character|set_nationality|promote_character)\s*=', body):
        raise ValueError('Diagnostic must not change character ownership')
    loc = (root / 'localisation/english/IXT_qiyana_split_comparison_l_english.yml').read_text(encoding='utf-8-sig')
    for key in ('azir_debug_qiyana_split_compare', 'azir_debug_qiyana_split_compare_desc'):
        if not re.search(r'(?m)^\s*' + re.escape(key) + r'\s*:', loc):
            raise ValueError(f'Missing localization {key}')
    parent = (root / 'gfx/entities/ixt_qiyana_split_compare.asset').read_text(encoding='utf-8')
    ring = (root / 'gfx/entities/ixt_qiyana_ring_compare.asset').read_text(encoding='utf-8')
    for value in ('name = "IXT_qiyana_split_compare_entity"', 'pdxmesh = "IXT_qiyana_split_compare_mesh"',
                  'qiyana_ring_anchor = "IXT_qiyana_ring_compare_entity"'):
        if value not in parent:
            raise ValueError(f'Missing parent link: {value}')
    for value in ('name = "IXT_qiyana_ring_compare_entity"', 'pdxmesh = "IXT_qiyana_ring_compare_mesh"'):
        if value not in ring:
            raise ValueError(f'Missing ring link: {value}')
    state_map = {'idle': 'idle', 'training': 'idle', 'move': 'move', 'retreat': 'move',
                 'attack': 'attack', 'support_attack': 'attack', 'defend': 'attack', 'death': 'death'}
    for state, ring_state in state_map.items():
        if not re.search(r'\bname\s*=\s*"' + state + r'"[^}]*propagate_state\s*=\s*\{\s*ring\s*=\s*"' + ring_state + '"', parent):
            raise ValueError(f'Missing propagated state: {state}')
    headers = {}
    for folder, stem, meshname, animprefix in (
        ('ixt_qiyana_split_compare', 'IXT_qiyana', 'IXT_qiyana_split_compare_mesh', 'IXT_qiyana_split_compare'),
        ('ixt_qiyana_ring_compare', 'IXT_qiyana_ring', 'IXT_qiyana_ring_compare_mesh', 'IXT_qiyana_ring_compare'),
    ):
        target = root / 'gfx/models/units' / folder
        gfx = (root / 'gfx/entities' / (folder + '.gfx')).read_text(encoding='utf-8')
        animations = (target / (folder + '_animations.asset')).read_text(encoding='utf-8')
        if f'name = "{meshname}"' not in gfx or f'file = "gfx/models/units/{folder}/{stem}.mesh"' not in gfx:
            raise ValueError(f'Mesh registration missing: {folder}')
        mesh = read_meshfile(str(target / (stem + '.mesh')))
        skeletons = list(mesh.iter('skeleton'))
        if len(skeletons) != 1:
            raise ValueError(f'Expected one skeleton: {folder}')
        if folder == 'ixt_qiyana_split_compare' and 'qiyana_ring_anchor' not in {b.tag for b in skeletons[0]}:
            raise ValueError('Parent anchor bone missing')
        errors = geometry_errors(mesh) + skeleton_order_errors(skeletons[0])
        for material in mesh.iter('material'):
            for field in ('diff', 'n', 'spec'):
                refs = material.attrib.get(field, [])
                if len(refs) != 1 or Path(refs[0]).name != refs[0]:
                    raise ValueError(f'Unsafe or missing {field} texture: {folder}')
                with Image.open(target / refs[0]) as image:
                    if image.format != 'DDS' or not image.width or not image.height:
                        raise ValueError(f'Invalid DDS: {refs[0]}')
        headers[folder] = {}
        for state in STATES:
            name = f'{animprefix}_{state}' + ('_animation' if stem == 'IXT_qiyana' else '')
            if f'type = "{name}"' not in gfx or f'name = "{name}"' not in animations or f'file = "{stem}_{state}.anim"' not in animations:
                raise ValueError(f'Animation link missing: {folder} {state}')
            clip = read_meshfile(str(target / f'{stem}_{state}.anim'))
            errors += animation_errors(clip)
            info = clip.find('info')
            headers[folder][state] = (info.attrib.get('fps'), info.attrib.get('sa'))
            if folder == 'ixt_qiyana_split_compare':
                anchors = [b for b in info if b.tag == 'qiyana_ring_anchor']
                if len(anchors) != 1 or anchors[0].attrib != {'sa': [''], 't': [0.0, 0.0, 0.0],
                                                             'q': [0.0, 0.0, 0.0, 1.0], 's': [1.0]}:
                    raise ValueError(f'Anchor is missing or not fixed at identity in {state}')
        if errors:
            raise ValueError(f'{folder}: {errors}')
    if headers['ixt_qiyana_split_compare'] != headers['ixt_qiyana_ring_compare']:
        raise ValueError('Body and ring clip frame counts or rates differ')
    print('Qiyana baseline and split-ring links, debug guards, textures and synchronized clip headers checked; native behavior unverified.')


if __name__ == '__main__':
    main()
