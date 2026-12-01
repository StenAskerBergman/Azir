"""Package two isolated model diagnostics; never install or recruit characters.

The overlay uses an Avarosa debug session as a neutral test harness. It does not
assign Braum or Olaf to Avarosa, or establish an intended 990 recruitment path.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODELS = {'Braum': 'FRT_braum_champion_entity', 'Olaf': 'FRT_olaf_champion_entity'}


def content():
    files = {
        'overlay/descriptor.mod': 'name="Freljord Model Diagnostics"\ndependencies={ "Runeterra - Azir" }\n',
        'overlay/common/decisions/categories/azir_freljord_model_debug.txt': '''azir_freljord_model_debug_category = {
    icon = generic_research
    allowed = { original_tag = AVA }
    visible = { is_debug = yes is_ai = no }
}
''',
    }
    decisions = ['# Model tests only: no character or country allegiance changes.',
                 'azir_freljord_model_debug_category = {']
    loc = ['l_english:', ' azir_freljord_model_debug_category:0 "[Debug] Freljord Model Tests"']
    for name, entity in MODELS.items():
        lower = name.lower()
        label = f'[Debug] {name} model test'
        decisions += [f'    azir_debug_freljord_{lower} = {{',
                      '        icon = generic_prepare_civil_war',
                      '        cost = 0', '        fire_only_once = yes',
                      '        visible = { original_tag = AVA is_debug = yes is_ai = no }',
                      '        available = { is_debug = yes is_ai = no capital_scope = { is_controlled_by = ROOT } }',
                      '        complete_effect = {',
                      f'            if = {{ limit = {{ NOT = {{ has_template = "{label}" }} }}',
                      f'                division_template = {{ name = "{label}" override_model = {entity}',
                      '                    regiments = { infantry = { x = 0 y = 0 } } }',
                      '            }',
                      '            capital_scope = { create_unit = {',
                      f'                division = "name = \\"{label}\\" division_template = \\"{label}\\" start_equipment_factor = 1 start_manpower_factor = 1"',
                      '                owner = ROOT count = 1',
                      '            } }', '        }', '        ai_will_do = { factor = 0 }', '    }']
        loc += [f' azir_debug_freljord_{lower}:0 "{label}"',
                f' azir_debug_freljord_{lower}_desc:0 "Creates a disposable model test division without recruiting {name}."']
    decisions.append('}')
    files['overlay/common/decisions/azir_freljord_model_debug.txt'] = '\n'.join(decisions)+'\n'
    files['overlay/localisation/english/azir_freljord_model_debug_l_english.yml'] = '\n'.join(loc)+'\n'
    return {name: (b'\xef\xbb\xbf' if '/localisation/' in name else b'') + text.encode('utf-8')
            for name, text in files.items()}


def validate(files):
    if any((ROOT / name.removeprefix('overlay/')).exists() for name in files if name != 'overlay/descriptor.mod'):
        raise ValueError('Diagnostic overlay path collides with a local mod file')
    categories = files['overlay/common/decisions/categories/azir_freljord_model_debug.txt'].decode()
    decisions = files['overlay/common/decisions/azir_freljord_model_debug.txt'].decode()
    if 'original_tag = AVA' not in categories or 'is_debug = yes' not in categories or 'is_ai = no' not in categories:
        raise ValueError('Diagnostic category guard missing')
    if re.search(r'\b(?:recruit_character|set_nationality|promote_character)\s*=', decisions):
        raise ValueError('Diagnostic must not alter character ownership')
    for name, entity in MODELS.items():
        asset = ROOT / 'gfx/entities' / (entity.removesuffix('_entity').lower()+'.asset')
        if not asset.is_file() or f'name = "{entity}"' not in asset.read_text(encoding='utf-8-sig'):
            raise ValueError(f'{name}: installed entity registration missing')
        if decisions.count('override_model = '+entity) != 1:
            raise ValueError(f'{name}: model binding missing or duplicated')
    for guard in ('visible = { original_tag = AVA is_debug = yes is_ai = no }',
                  'available = { is_debug = yes is_ai = no capital_scope = { is_controlled_by = ROOT } }',
                  'owner = ROOT count = 1', 'ai_will_do = { factor = 0 }', 'fire_only_once = yes'):
        if decisions.count(guard) != len(MODELS):
            raise ValueError(f'Diagnostic guard missing or duplicated: {guard}')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--verify-existing', action='store_true')
    args = parser.parse_args(argv)
    files = content()
    validate(files)
    manifest = {name: hashlib.sha256(data).hexdigest() for name, data in sorted(files.items())}
    files['checksums.json'] = (json.dumps(manifest, indent=2)+'\n').encode()
    if not args.verify_existing:
        if args.archive.exists():
            raise SystemExit('Archive exists; do not overwrite it')
        args.archive.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.archive, 'x', zipfile.ZIP_DEFLATED) as archive:
            for name, data in sorted(files.items()):
                archive.writestr(name, data)
    with zipfile.ZipFile(args.archive) as archive:
        if archive.testzip() or set(archive.namelist()) != set(files) or len(archive.namelist()) != len(files):
            raise ValueError('Diagnostic archive members or CRC differ')
        if any(archive.read(name) != data for name, data in files.items()):
            raise ValueError('Diagnostic archive contents differ')
    print('Verified Braum and Olaf debug overlay; model rendering and playset loading remain unverified.')


if __name__ == '__main__':
    main()
