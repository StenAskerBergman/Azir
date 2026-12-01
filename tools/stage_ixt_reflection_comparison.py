"""Build a debug-only Ixtal comparison overlay at a new external path.

It adds separately named candidate models and debug spawns. Baseline models,
normal recruitment and the shared checkout are not changed. Native behavior
and mod-layer precedence require verification by the project's play tester.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from check_champion_asset_packages import PACKAGES
from verify_ixt_reflection_probes import CASES, ROOT, STATES, render


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def write(path, content, encoding='utf-8'):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding=encoding, newline='\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    out = args.output_dir
    if out.exists() or out.resolve().is_relative_to(ROOT.resolve()):
        raise SystemExit('Choose a new output directory outside the mod checkout')
    verification = render()
    out.mkdir(parents=True)
    decisions = ['# Debug-only diagnostic units; never a normal recruitment path.', 'azir_unit_debug_category = {']
    localization = ['l_english:']
    manifest = []
    for name, folder, stem, archive, prefix in CASES:
        source = ROOT / 'gfx/models/units' / folder
        registry = PACKAGES[stem]
        asset_path = ROOT / 'gfx/entities' / (registry + '.asset')
        gfx_path = ROOT / 'gfx/entities' / (registry + '.gfx')
        asset = asset_path.read_text(encoding='utf-8-sig')
        gfx = gfx_path.read_text(encoding='utf-8-sig')
        entity, mesh = stem + '_champion_entity', stem + '_champion_mesh'
        probe_entity, probe_mesh = stem + '_reflect_probe_entity', stem + '_reflect_probe_mesh'
        if asset.count(entity) != 1 or asset.count(mesh) != 1 or gfx.count(mesh) != 1:
            raise ValueError(f'Unexpected entity registration: {stem}')
        asset = asset.replace(entity, probe_entity).replace(mesh, probe_mesh)
        gfx = gfx.replace(mesh, probe_mesh)
        old_file = f'gfx/models/units/{folder}/{stem}.mesh'
        new_folder = 'ixt_reflect_probe_' + folder.removeprefix('ixt_')
        new_file = f'gfx/models/units/{new_folder}/{stem}.mesh'
        if gfx.count(old_file) != 1:
            raise ValueError(f'Unexpected mesh file reference: {stem}')
        gfx = gfx.replace(old_file, new_file)
        animations = []
        for state in STATES:
            matches = re.findall(r'animation\s*=\s*\{\s*id\s*=\s*"' + state + r'"\s+type\s*=\s*"([^"]+)"', gfx)
            if len(matches) != 1:
                raise ValueError(f'Unexpected animation registration: {stem} {state}')
            replacement = stem + '_reflect_probe_' + state + '_animation'
            gfx = gfx.replace('"' + matches[0] + '"', '"' + replacement + '"')
            animations.append(f'animation = {{ name = "{replacement}" file = "{stem}_{state}.anim" }}')
        write(out / 'gfx/entities' / (new_folder + '.asset'), asset)
        write(out / 'gfx/entities' / (new_folder + '.gfx'), gfx)
        target = out / 'gfx/models/units' / new_folder
        target.mkdir(parents=True)
        with zipfile.ZipFile(ROOT / 'output' / archive) as z:
            for filename in [stem + '.mesh'] + [f'{stem}_{state}.anim' for state in STATES]:
                (target / filename).write_bytes(z.read(prefix + '/' + filename))
        for texture in source.glob('*.dds'):
            (target / texture.name).write_bytes(texture.read_bytes())
        write(target / (new_folder + '_animations.asset'), '\n'.join(animations) + '\n')
        decision = 'azir_debug_reflected_' + folder.removeprefix('ixt_')
        label = '[Debug] ' + name + ' reflected test'
        decisions += [f'    {decision} = {{', '        icon = generic_prepare_civil_war',
                      '        cost = 0', '        fire_only_once = yes',
                      '        visible = { original_tag = IXT is_debug = yes is_ai = no }',
                      '        available = { is_debug = yes is_ai = no capital_scope = { is_controlled_by = ROOT } }',
                      '        complete_effect = {',
                      f'            if = {{ limit = {{ NOT = {{ has_template = "{label}" }} }}',
                      f'                division_template = {{ name = "{label}" override_model = {probe_entity}',
                      '                    regiments = { infantry = { x = 0 y = 0 } } }', '            }',
                      '            capital_scope = { create_unit = {',
                      f'                division = "name = \\"{label}\\" division_template = \\"{label}\\" start_equipment_factor = 1 start_manpower_factor = 1"',
                      '                owner = ROOT count = 1 } }', '        }', '        ai_will_do = { factor = 0 }', '    }']
        localization += [f' {decision}:0 "[Debug] {name}: reflected model"',
                         f' {decision}_desc:0 "Creates a disposable model comparison division."']
        manifest.append({'name': name, 'original_entity': entity, 'candidate_entity': probe_entity,
                         'decision': decision, 'source_archive': archive, 'source_archive_sha256': digest(ROOT / 'output' / archive),
                         'original_entity_sha256': digest(asset_path)})
    decisions.append('}')
    write(out / 'common/decisions/IXT_reflection_comparison_debug.txt', '\n'.join(decisions) + '\n')
    write(out / 'localisation/english/IXT_reflection_comparison_l_english.yml', '\n'.join(localization) + '\n', 'utf-8-sig')
    write(out / 'descriptor.mod', 'name="Ixtal Model Comparison Diagnostic"\ndependencies={ "Runeterra - Azir" }\n')
    write(out / 'comparison_manifest.json', json.dumps({'scope': 'debug overlay; requires current Azir checkout; native behavior unverified',
                                                       'probes': manifest, 'verification_sha256': hashlib.sha256(verification.encode()).hexdigest()}, indent=2) + '\n')
    print(f'Staged {len(manifest)} separate debug candidate models at {out}; no live files changed.')


if __name__ == '__main__':
    main()
