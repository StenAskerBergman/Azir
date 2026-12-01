"""Check a staged Syndra debug overlay; this does not verify HOI4 behavior."""
import argparse
import re
from pathlib import Path
from PIL import Image

from check_champion_binary_assets import animation_errors, geometry_errors, skeleton_order_errors
from check_champion_formation_links import direct_blocks
from verify_ixt_reflection_probes import read_meshfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('overlay', type=Path)
    root = parser.parse_args().overlay
    decision_text = (root / 'common/decisions/ION_syndra_comparison_debug.txt').read_text(encoding='utf-8')
    category = dict(direct_blocks(decision_text))['azir_unit_debug_category']
    decisions = dict(direct_blocks(category))
    expected = {f'azir_debug_syndra_{x}' for x in ('baseline', 'reflected')}
    if set(decisions) != expected:
        raise ValueError('Unexpected diagnostic decision set')
    loc = (root / 'localisation/english/ION_syndra_comparison_l_english.yml').read_text(encoding='utf-8-sig')
    for variant in ('baseline', 'reflected'):
        key = f'azir_debug_syndra_{variant}'
        folder = f'ion_syndra_probe_{variant}'
        entity = f'ION_syndra_probe_{variant}_entity'
        body = decisions[key]
        sections = dict(direct_blocks(body))
        for section in ('visible', 'available'):
            for gate in ('is_debug = yes', 'is_ai = no'):
                if gate not in sections.get(section, ''):
                    raise ValueError(f'{key}: missing {section} guard {gate}')
        for value in ('original_tag = ION', 'is_controlled_by = ROOT', 'fire_only_once = yes',
                      'owner = ROOT', 'count = 1', f'override_model = {entity}', 'ai_will_do = { factor = 0 }'):
            if value not in body:
                raise ValueError(f'{key}: missing {value}')
        if re.search(r'\b(?:recruit_character|set_nationality|promote_character)\s*=', body):
            raise ValueError(f'{key}: diagnostic changes character ownership')
        for label in (key, key + '_desc'):
            if not re.search(r'(?m)^\s*' + re.escape(label) + r'\s*:', loc):
                raise ValueError(f'{key}: missing localization')
        asset = (root / 'gfx/entities' / (folder + '.asset')).read_text(encoding='utf-8')
        gfx = (root / 'gfx/entities' / (folder + '.gfx')).read_text(encoding='utf-8')
        mesh_name = f'ION_syndra_probe_{variant}_mesh'
        if f'name = "{entity}"' not in asset or f'pdxmesh = "{mesh_name}"' not in asset or f'name = "{mesh_name}"' not in gfx:
            raise ValueError(f'{key}: entity or mesh link missing')
        if f'file = "gfx/models/units/{folder}/ION_syndra.mesh"' not in gfx:
            raise ValueError(f'{key}: mesh file link missing')
        target = root / 'gfx/models/units' / folder
        mesh = read_meshfile(str(target / 'ION_syndra.mesh'))
        skeletons = list(mesh.iter('skeleton'))
        if len(skeletons) != 1:
            raise ValueError(f'{key}: expected one skeleton')
        errors = geometry_errors(mesh) + skeleton_order_errors(skeletons[0])
        animations = (target / (folder + '_animations.asset')).read_text(encoding='utf-8')
        for state in ('idle', 'move', 'attack', 'death'):
            name = f'ION_syndra_probe_{variant}_{state}_animation'
            if f'type = "{name}"' not in gfx or f'name = "{name}"' not in animations:
                raise ValueError(f'{key}: animation link missing {state}')
            if f'file = "ION_syndra_{state}.anim"' not in animations:
                raise ValueError(f'{key}: animation file link missing {state}')
            errors += animation_errors(read_meshfile(str(target / f'ION_syndra_{state}.anim')))
        for material in mesh.iter('material'):
            for field in ('diff', 'n', 'spec'):
                refs = material.attrib.get(field, [])
                if len(refs) != 1 or Path(refs[0]).name != refs[0]:
                    raise ValueError(f'{key}: unsafe or missing {field} texture')
                with Image.open(target / refs[0]) as image:
                    if image.format != 'DDS' or not image.width or not image.height:
                        raise ValueError(f'{key}: invalid texture {refs[0]}')
        if errors:
            raise ValueError(f'{key}: {errors}')
    print('Two Syndra debug decisions, model/texture links and clip structures checked; native behavior unverified.')


if __name__ == '__main__':
    main()
