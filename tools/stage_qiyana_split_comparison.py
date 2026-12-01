"""Stage a uniquely named Qiyana split-ring diagnostic outside the live mod.

The existing Qiyana debug unit supplies the baseline. This overlay adds one
human/debug-only comparison; it does not alter recruitment or the live model.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile
from verify_ixt_reflection_probes import read_meshfile, same_tree
from io_pdx_mesh.pdx_data import write_meshfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'output/qiyana-root-split-overlay-probe-2026-11-29.zip'
PREFIX = 'staging/qiyana_root_split_overlay/'
STATES = ('idle', 'move', 'attack', 'death')


def write(path, content, encoding='utf-8'):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding=encoding, newline='\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    out = parser.parse_args().output_dir.resolve()
    if out.exists() or out.is_relative_to(ROOT.resolve()):
        raise SystemExit('Choose a new output directory outside the live mod')
    out.mkdir(parents=True)
    with zipfile.ZipFile(SOURCE) as z:
        if z.testzip() is not None:
            raise ValueError('Source archive CRC failure')
        members = z.namelist()
        if len(members) != len(set(members)):
            raise ValueError('Duplicate source archive member')
        for name in members:
            if not name.startswith(PREFIX + 'gfx/models/units/'):
                continue
            rel = PurePosixPath(name.removeprefix(PREFIX))
            if rel.is_absolute() or '..' in rel.parts:
                raise ValueError(f'Unsafe archive member: {name}')
            parts = list(rel.parts)
            if parts[3] == 'ixt_qiyana':
                parts[3] = 'ixt_qiyana_split_compare'
            elif parts[3] == 'ixt_qiyana_ring_probe':
                parts[3] = 'ixt_qiyana_ring_compare'
            else:
                raise ValueError(f'Unexpected asset folder: {name}')
            if parts[-1].endswith('_animations.asset'):
                continue
            target = out.joinpath(*parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(name))
        parent = z.read(PREFIX + 'gfx/entities/ixt_qiyana.asset').decode('utf-8').replace('\r', '')
        ring = z.read(PREFIX + 'gfx/entities/ixt_qiyana_ring_probe.asset').decode('utf-8').replace('\r', '')
        ring_gfx = z.read(PREFIX + 'gfx/entities/ixt_qiyana_ring_probe.gfx').decode('utf-8').replace('\r', '')
    for folder, stem in (('ixt_qiyana_split_compare', 'IXT_qiyana'),
                         ('ixt_qiyana_ring_compare', 'IXT_qiyana_ring')):
        mesh_path = out / 'gfx/models/units' / folder / (stem + '.mesh')
        source = read_meshfile(str(mesh_path))
        changed = copy.deepcopy(source)
        for material in changed.iter('material'):
            if material.attrib.get('n') or material.attrib.get('spec'):
                raise ValueError(f'{folder}: unexpected material maps')
            material.set('n', ['champion_neutral_normal.dds'])
            material.set('spec', ['champion_neutral_spec.dds'])
        write_meshfile(str(mesh_path), changed)
        readback = read_meshfile(str(mesh_path))
        for material in readback.iter('material'):
            material.attrib.pop('n', None)
            material.attrib.pop('spec', None)
        if not same_tree(source, readback):
            raise ValueError(f'{folder}: unexpected non-material change')
    parent = (parent.replace('IXT_qiyana_champion_entity', 'IXT_qiyana_split_compare_entity')
              .replace('IXT_qiyana_champion_mesh', 'IXT_qiyana_split_compare_mesh')
              .replace('IXT_qiyana_ring_probe_entity', 'IXT_qiyana_ring_compare_entity'))
    ring = (ring.replace('IXT_qiyana_ring_probe_entity', 'IXT_qiyana_ring_compare_entity')
            .replace('IXT_qiyana_ring_probe_mesh', 'IXT_qiyana_ring_compare_mesh'))
    ring_gfx = (ring_gfx.replace('IXT_qiyana_ring_probe_mesh', 'IXT_qiyana_ring_compare_mesh')
                .replace('gfx/models/units/ixt_qiyana_ring_probe/', 'gfx/models/units/ixt_qiyana_ring_compare/')
                .replace('IXT_qiyana_ring_probe_', 'IXT_qiyana_ring_compare_'))
    baseline_gfx = (ROOT / 'gfx/entities/ixt_qiyana.gfx').read_text(encoding='utf-8-sig')
    body_gfx = (baseline_gfx.replace('IXT_qiyana_champion_mesh', 'IXT_qiyana_split_compare_mesh')
                .replace('gfx/models/units/ixt_qiyana/', 'gfx/models/units/ixt_qiyana_split_compare/'))
    for state in STATES:
        body_gfx = body_gfx.replace(f'IXT_qiyana_{state}_animation', f'IXT_qiyana_split_compare_{state}_animation')
    write(out / 'gfx/entities/ixt_qiyana_split_compare.asset', parent)
    write(out / 'gfx/entities/ixt_qiyana_split_compare.gfx', body_gfx)
    write(out / 'gfx/entities/ixt_qiyana_ring_compare.asset', ring)
    write(out / 'gfx/entities/ixt_qiyana_ring_compare.gfx', ring_gfx)
    for folder, stem, register in (
        ('ixt_qiyana_split_compare', 'IXT_qiyana', 'IXT_qiyana_split_compare'),
        ('ixt_qiyana_ring_compare', 'IXT_qiyana_ring', 'IXT_qiyana_ring_compare'),
    ):
        write(out / 'gfx/models/units' / folder / (folder + '_animations.asset'), ''.join(
            f'animation = {{ name = "{register}_{state}_animation" file = "{stem}_{state}.anim" }}\n'
            if folder == 'ixt_qiyana_split_compare' else
            f'animation = {{ name = "{register}_{state}" file = "{stem}_{state}.anim" }}\n'
            for state in STATES))
    key = 'azir_debug_qiyana_split_compare'
    label = '[Debug] Qiyana split-ring comparison'
    decisions = f'''# Diagnostic only; no character recruitment.
azir_unit_debug_category = {{
    {key} = {{
        icon = generic_prepare_civil_war
        cost = 0
        fire_only_once = yes
        visible = {{ original_tag = IXT is_debug = yes is_ai = no }}
        available = {{ is_debug = yes is_ai = no capital_scope = {{ is_controlled_by = ROOT }} }}
        complete_effect = {{
            if = {{ limit = {{ NOT = {{ has_template = "{label}" }} }}
                division_template = {{ name = "{label}" override_model = IXT_qiyana_split_compare_entity
                    regiments = {{ infantry = {{ x = 0 y = 0 }} }} }}
            }}
            capital_scope = {{ create_unit = {{
                division = "name = \\"{label}\\" division_template = \\"{label}\\" start_equipment_factor = 1 start_manpower_factor = 1"
                owner = ROOT count = 1 }} }}
        }}
        ai_will_do = {{ factor = 0 }}
    }}
}}
'''
    write(out / 'common/decisions/IXT_qiyana_split_comparison_debug.txt', decisions)
    write(out / 'localisation/english/IXT_qiyana_split_comparison_l_english.yml',
          f'l_english:\n {key}:0 "[Debug] Qiyana split-ring comparison"\n {key}_desc:0 "Creates a disposable model comparison division."\n', 'utf-8-sig')
    write(out / 'descriptor.mod', 'name="Qiyana Split Ring Diagnostic"\ndependencies={ "Runeterra - Azir" }\n')
    manifest = {'source_archive': SOURCE.name, 'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                'baseline_decision': 'azir_debug_ixt_qiyana', 'comparison_decision': key,
                'scope': 'debug-only comparison; native behavior unverified'}
    write(out / 'comparison_manifest.json', json.dumps(manifest, indent=2) + '\n')
    print(f'Staged Qiyana split-ring comparison at {out}; live model unchanged.')


if __name__ == '__main__':
    main()
