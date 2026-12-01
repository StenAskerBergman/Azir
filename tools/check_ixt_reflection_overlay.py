"""Statically check the isolated Ixtal reflection-comparison overlay.

This does not verify launcher precedence, model rendering or animation.
"""
import argparse
import re
from pathlib import Path
import zipfile

from check_champion_formation_links import direct_blocks
from verify_ixt_reflection_probes import CASES, ROOT, STATES, read_meshfile


def animation_graph_errors(stem, asset, gfx, registrations):
    """Join entity states to mesh IDs, animation names and exact clip files."""
    def pairs(pattern, text):
        found = re.findall(pattern, text)
        if len({key for key, _ in found}) != len(found):
            raise ValueError('duplicate animation graph key')
        return dict(found)

    entity_states = pairs(r'state\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s+animation\s*=\s*"([^"]+)"', asset)
    mesh_ids = pairs(r'animation\s*=\s*\{\s*id\s*=\s*"([^"]+)"\s+type\s*=\s*"([^"]+)"', gfx)
    clips = pairs(r'animation\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s+file\s*=\s*"([^"]+)"', registrations)
    errors = []
    expected_states = {'idle': 'idle', 'training': 'idle', 'move': 'move', 'retreat': 'move',
                       'attack': 'attack', 'support_attack': 'attack', 'defend': 'attack', 'death': 'death'}
    for state, clip in expected_states.items():
        animation = f'{stem}_reflect_probe_{clip}_animation'
        if entity_states.get(state) != clip or mesh_ids.get(clip) != animation or clips.get(animation) != f'{stem}_{clip}.anim':
            errors.append(f'{state} does not resolve to {stem}_{clip}.anim')
    return errors


def check(out):
    decision_file = out / 'common/decisions/IXT_reflection_comparison_debug.txt'
    categories = dict(direct_blocks(decision_file.read_text(encoding='utf-8-sig')))
    decisions = dict(direct_blocks(categories['azir_unit_debug_category']))
    loc = (out / 'localisation/english/IXT_reflection_comparison_l_english.yml').read_text(encoding='utf-8-sig')
    baseline = (ROOT / 'common/decisions/IXT_champion_debug.txt').read_text(encoding='utf-8-sig')
    category = (ROOT / 'common/decisions/categories/azir_unit_debug.txt').read_text(encoding='utf-8-sig')
    if 'original_tag = IXT' not in category or 'is_debug = yes' not in category:
        raise ValueError('Baseline debug category does not permit IXT in debug mode')
    expected = {'azir_debug_reflected_' + folder.removeprefix('ixt_') for _, folder, _, _, _ in CASES}
    if set(decisions) != expected:
        raise ValueError('Unexpected candidate decision IDs')
    for name, folder, stem, archive, prefix in CASES:
        suffix = folder.removeprefix('ixt_')
        key = 'azir_debug_reflected_' + suffix
        body = decisions[key]
        blocks = dict(direct_blocks(body))
        for section in ('visible', 'available'):
            for token in ('is_debug = yes', 'is_ai = no'):
                if token not in blocks.get(section, ''):
                    raise ValueError(f'{key}: missing {section} {token}')
        if 'original_tag = IXT' not in blocks['visible'] or 'is_controlled_by = ROOT' not in blocks['available']:
            raise ValueError(f'{key}: country or capital condition missing')
        if any(token not in body for token in ('owner = ROOT', 'ai_will_do = { factor = 0 }',
                                                'fire_only_once = yes', 'count = 1', 'create_unit = {')):
            raise ValueError(f'{key}: spawn owner or AI guard missing')
        if re.search(r'\b(?:recruit_character|set_nationality|promote_character)\s*=', body):
            raise ValueError(f'{key}: character effects are not allowed')
        entity, mesh = stem + '_reflect_probe_entity', stem + '_reflect_probe_mesh'
        if not re.search(r'\boverride_model\s*=\s*' + re.escape(entity) + r'\b', body):
            raise ValueError(f'{key}: candidate model reference missing')
        for label in (key, key + '_desc'):
            if re.search(r'(?m)^\s*' + re.escape(label) + r'\s*:', loc) is None:
                raise ValueError(f'{key}: localization missing')
        if 'azir_debug_ixt_' + suffix not in baseline:
            raise ValueError(f'{key}: baseline debug decision missing')
        model_dir = 'ixt_reflect_probe_' + suffix
        asset = (out / 'gfx/entities' / (model_dir + '.asset')).read_text(encoding='utf-8-sig')
        gfx = (out / 'gfx/entities' / (model_dir + '.gfx')).read_text(encoding='utf-8-sig')
        if f'name = "{entity}"' not in asset or f'pdxmesh = "{mesh}"' not in asset or f'name = "{mesh}"' not in gfx:
            raise ValueError(f'{key}: model registration missing')
        target = out / 'gfx/models/units' / model_dir
        if f'gfx/models/units/{model_dir}/{stem}.mesh' not in gfx:
            raise ValueError(f'{key}: mesh path missing')
        registrations = (target / (model_dir + '_animations.asset')).read_text(encoding='utf-8-sig')
        graph_errors = animation_graph_errors(stem, asset, gfx, registrations)
        if graph_errors:
            raise ValueError(f'{key}: animation graph mismatch: {graph_errors}')
        with zipfile.ZipFile(ROOT / 'output' / archive) as z:
            for filename in [stem + '.mesh'] + [f'{stem}_{state}.anim' for state in STATES]:
                if (target / filename).read_bytes() != z.read(prefix + '/' + filename):
                    raise ValueError(f'{key}: candidate file differs from verified archive: {filename}')
        parsed = read_meshfile(str(target / (stem + '.mesh')))
        for material in parsed.iter('material'):
            for field in ('diff', 'n', 'spec'):
                for texture in material.attrib.get(field, []):
                    if not (target / texture).is_file():
                        raise ValueError(f'{key}: missing texture {texture}')
                    reference = ROOT / 'gfx/models/units' / folder / texture
                    if not reference.is_file() or (target / texture).read_bytes() != reference.read_bytes():
                        raise ValueError(f'{key}: texture differs from baseline: {texture}')
        for state in STATES:
            animation = stem + '_reflect_probe_' + state + '_animation'
            if f'type = "{animation}"' not in gfx or f'name = "{animation}"' not in registrations:
                raise ValueError(f'{key}: animation registration missing: {state}')
            if f'file = "{stem}_{state}.anim"' not in registrations:
                raise ValueError(f'{key}: animation file reference missing: {state}')
    return len(decisions)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('overlay', type=Path)
    args = parser.parse_args()
    print(f'{check(args.overlay)} candidate and baseline debug paths, files, textures and gates checked; native behavior unverified.')
