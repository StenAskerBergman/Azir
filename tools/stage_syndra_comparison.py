"""Stage isolated, debug-only Syndra handedness comparisons outside the mod.

The overlay does not recruit a character or establish a gameplay route.
Neither model's effect fidelity, handedness or native behavior is verified.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile

from PIL import Image
from verify_ixt_reflection_probes import read_meshfile, same_tree
from verify_syndra_attachment_reflection import main as verify_reflection
from check_champion_binary_assets import animation_errors, geometry_errors, skeleton_order_errors
from io_pdx_mesh.pdx_data import write_meshfile

ROOT = Path(__file__).resolve().parents[1]
CASES = (
    ('baseline', 'syndra-orb-attachment-probe-2026-11-29.zip', 'syndra_orb_attachment_probe_v2_2026_11_29'),
    ('reflected', 'syndra-orb-attachment-reflected-2026-11-29.zip', 'syndra_orb_attachment_reflected_2026_11_29'),
)
STATES = ('idle', 'move', 'attack', 'death')


def write(path, text, encoding='utf-8'):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding=encoding, newline='\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    out = args.output_dir.resolve()
    if out.exists() or out.is_relative_to(ROOT.resolve()):
        raise SystemExit('Choose a new directory outside the mod checkout')
    verify_reflection()
    normal = ROOT / 'gfx/models/units/ion_jhin/champion_neutral_normal.dds'
    spec = ROOT / 'gfx/models/units/ion_jhin/champion_neutral_spec.dds'
    if not normal.is_file() or not spec.is_file():
        raise SystemExit('Known neutral material maps are unavailable')
    out.mkdir(parents=True)
    decisions = ['# Disposable model tests; no recruitment or story changes.', 'azir_unit_debug_category = {']
    loc = ['l_english:']
    manifest = []
    with TemporaryDirectory(prefix='azir_syndra_stage_') as tmp:
        tmp = Path(tmp)
        for variant, archive, prefix in CASES:
            folder = f'ion_syndra_probe_{variant}'
            stem = 'ION_syndra'
            target = out / 'gfx/models/units' / folder
            target.mkdir(parents=True)
            source_archive = ROOT / 'output' / archive
            with zipfile.ZipFile(source_archive) as z:
                for name in [stem + '.mesh'] + [f'{stem}_{state}.anim' for state in STATES]:
                    (target / name).write_bytes(z.read(f'{prefix}/{name}'))
                for index in (0, 1):
                    png = tmp / f'{variant}_{index}.png'
                    png.write_bytes(z.read(f'{prefix}/syndra_material_{index}.png'))
                    with Image.open(png) as image:
                        image.convert('RGBA').save(target / f'syndra_material_{index}.dds', format='DDS')
            (target / normal.name).write_bytes(normal.read_bytes())
            (target / spec.name).write_bytes(spec.read_bytes())
            mesh_path = target / (stem + '.mesh')
            source = read_meshfile(str(mesh_path))
            changed = copy.deepcopy(source)
            materials = list(changed.iter('material'))
            if len(materials) != 2 or any(m.attrib.get('shader') != ['PdxMeshStandard'] for m in materials):
                raise ValueError(f'{variant}: unexpected materials')
            for material in materials:
                material.set('n', [normal.name])
                material.set('spec', [spec.name])
            write_meshfile(str(mesh_path), changed)
            readback = read_meshfile(str(mesh_path))
            no_maps = copy.deepcopy(readback)
            for material in no_maps.iter('material'):
                material.attrib.pop('n', None)
                material.attrib.pop('spec', None)
            if not same_tree(source, no_maps):
                raise ValueError(f'{variant}: unexpected non-material change')
            skeletons = list(readback.iter('skeleton'))
            if len(skeletons) != 1:
                raise ValueError('Expected one skeleton')
            errors = geometry_errors(readback) + skeleton_order_errors(skeletons[0])
            for state in STATES:
                errors += animation_errors(read_meshfile(str(target / f'{stem}_{state}.anim')))
            if errors:
                raise ValueError(f'{variant}: {errors}')
            mesh = f'ION_syndra_probe_{variant}_mesh'
            entity = f'ION_syndra_probe_{variant}_entity'
            anim = {state: f'ION_syndra_probe_{variant}_{state}_animation' for state in STATES}
            write(target / (folder + '_animations.asset'), ''.join(
                f'animation = {{ name = "{anim[state]}" file = "{stem}_{state}.anim" }}\n' for state in STATES))
            gfx = f'objectTypes = {{\n    pdxmesh = {{\n        name = "{mesh}"\n        file = "gfx/models/units/{folder}/{stem}.mesh"\n'
            gfx += ''.join(f'        animation = {{ id = "{state}" type = "{anim[state]}" }}\n' for state in STATES)
            write(out / 'gfx/entities' / (folder + '.gfx'), gfx + '    }\n}\n')
            states = {'idle':'idle','training':'idle','move':'move','retreat':'move',
                      'attack':'attack','support_attack':'attack','defend':'attack','death':'death'}
            asset = f'entity = {{\n    name = "{entity}"\n    pdxmesh = "{mesh}"\n    default_state = "idle"\n    scale = 0.025\n'
            for state, animation in states.items():
                asset += f'    state = {{ name = "{state}" animation = "{animation}" animation_blend_time = 0.3' + (' looping = no' if state == 'death' else '') + ' }\n'
            write(out / 'gfx/entities' / (folder + '.asset'), asset + '}\n')
            key = f'azir_debug_syndra_{variant}'
            label = f'[Debug] Syndra {variant} model'
            decisions.extend([f'    {key} = {{', '        icon = generic_prepare_civil_war', '        cost = 0',
                '        fire_only_once = yes', '        visible = { original_tag = ION is_debug = yes is_ai = no }',
                '        available = { is_debug = yes is_ai = no capital_scope = { is_controlled_by = ROOT } }',
                '        complete_effect = {', f'            if = {{ limit = {{ NOT = {{ has_template = "{label}" }} }}',
                f'                division_template = {{ name = "{label}" override_model = {entity}',
                '                    regiments = { infantry = { x = 0 y = 0 } } }', '            }',
                '            capital_scope = { create_unit = {',
                f'                division = "name = \\"{label}\\" division_template = \\"{label}\\" start_equipment_factor = 1 start_manpower_factor = 1"',
                '                owner = ROOT count = 1 } }', '        }', '        ai_will_do = { factor = 0 }', '    }'])
            loc.extend([f' {key}:0 "[Debug] Syndra {variant} model"',
                        f' {key}_desc:0 "Creates a disposable model comparison division."'])
            manifest.append({'variant': variant, 'source_archive': archive,
                             'source_sha256': hashlib.sha256(source_archive.read_bytes()).hexdigest(),
                             'entity': entity, 'decision': key})
    decisions.append('}')
    write(out / 'common/decisions/ION_syndra_comparison_debug.txt', '\n'.join(decisions) + '\n')
    write(out / 'localisation/english/ION_syndra_comparison_l_english.yml', '\n'.join(loc) + '\n', 'utf-8-sig')
    write(out / 'descriptor.mod', 'name="Syndra Model Comparison Diagnostic"\ndependencies={ "Runeterra - Azir" }\n')
    write(out / 'comparison_manifest.json', json.dumps({'scope': 'debug overlay; native behavior unverified', 'probes': manifest}, indent=2) + '\n')
    print(f'Staged two isolated diagnostic models at {out}; no live files changed.')


if __name__ == '__main__':
    main()
