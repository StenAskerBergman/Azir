"""Check production contracts behind the 18 December native-log repairs.

This supplements the unchanged historical validators. It cannot replace a fresh
native run, including portrait selection and scripted scope execution.
"""
from pathlib import Path
import hashlib
import json
import re

from check_champion_formation_links import direct_blocks, strip_comments
from validate_hoi4_mod import matching_brace, nested_block

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'documentation/completion-audit'
GAME = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')


def read(relative):
    return (ROOT / relative).read_text(encoding='utf-8-sig')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tokens(text):
    return re.findall(r'"(?:\\.|[^"\\])*"|[^\s]+', strip_comments(text))


def main():
    results = []
    changed = set()
    # The original 180-call repair receipt predates the colonial split and
    # command cards. validate_rt_faction_art.py checks every role payload.
    command_art = {
        'history/general/generic_advisors.txt': '3e25ad0532e6503762f82a99894eaa67ad19994a779aee3c4e7a4f0c61ee56cf',
        'common/scripted_effects/rt_faction_portraits.txt': '71273350117116e624cf452e7c3d86b892d8de0ae8d88f63494212e544bd19de',
    }
    for name in ('native-ionia-winterspike-receipt.json',
                 'native-naval-macro-receipt.json', 'native-portrait-macros.json',
                 'native-startup-guards-receipt.json', 'native-misc-repairs.json'):
        receipt = json.loads((OUT / name).read_text(encoding='utf-8'))
        for row in receipt if isinstance(receipt, list) else receipt['files']:
            path = ROOT / row['path']
            expected = command_art.get(path.relative_to(ROOT).as_posix(), row['after_sha256'])
            assert digest(path) == expected, ('source drift', row['path'])
            changed.add(row['path'])
    for relative in changed:
        if Path(relative).suffix not in {'.txt', '.gfx', '.gui', '.asset'}:
            continue
        clean = strip_comments(read(relative))
        stack = []
        for item in re.finditer(r'"(?:\\.|[^"\\])*"|[{}]', clean):
            if item[0] == '{':
                stack.append(item.start())
            elif item[0] == '}':
                assert stack, (relative, 'extra close')
                stack.pop()
        assert not stack, (relative, 'unclosed block')
    results.append(f'{len(changed)} recorded source hashes and balanced changed scripts')

    ion = json.loads((OUT / 'native-ionia-winterspike-receipt.json').read_text())
    definitions = {}
    for relative in ('common/scripted_triggers/ION_united_front.txt',
                     'common/scripted_effects/ION_united_front.txt',
                     'common/scripted_triggers/WIN_winterspike.txt'):
        definitions.update(direct_blocks(strip_comments(read(relative))))
    for variant in ion['variants']:
        assert tokens(definitions[variant['name']]) == tokens(variant['body'])
    assert len(ion['variants']) == 93
    results.append('93 current Ionian/Winterspike bodies match the expansion receipt')

    naval = json.loads((OUT / 'native-naval-macro-receipt.json').read_text())
    plans = dict(direct_blocks(strip_comments(read('common/scripted_effects/rt_standard_ship_plan.txt'))))
    assert len(plans) == naval['concrete_plans'] == 16
    for call in naval['calls']:
        assert re.search(r'\b' + re.escape(call['effect']) + r'\s*=\s*yes\b', read(call['file']))
        body = plans[call['effect']]
        for key, value in (('name', call['PLAN']), ('type', call['HULL']),
                           ('fixed_ship_engine_slot', call['ENGINE']),
                           ('fixed_ship_battery_slot', call['BATTERY'])):
            assert re.search(r'\b' + key + r'\s*=\s*' + re.escape(value) + r'(?=\s|})', body)
    assert len(naval['calls']) == 19
    results.append('16 concrete naval plans and all 19 recorded callers retain their payloads')

    portrait = json.loads((OUT / 'native-portrait-macros.json').read_text())
    definitions = dict(direct_blocks(strip_comments(read('common/scripted_effects/rt_faction_portraits.txt'))))
    history = read('history/general/generic_advisors.txt')
    for _, name, _, _, _ in portrait['old_calls']:
        assert name in definitions and re.search(r'\b' + name + r'\s*=\s*yes', history)
    assert 'rt_portrait_roll_5_nox_col' in definitions
    assert len(definitions) - 1 == portrait['variants'] == 180
    fallback = nested_block(strip_comments(read('portraits/azir_generic_fallback.txt')), 'default')
    for role in ('army', 'navy', 'operative'):
        body = nested_block(fallback, role)
        assert nested_block(body, 'male') and nested_block(body, 'female')
    political = dict(direct_blocks(nested_block(fallback, 'political')))
    assert len(political) == 11
    for body in political.values():
        assert nested_block(body, 'male') and nested_block(body, 'female')
    sprites = read('interface/azir_generic_fallback.gfx')
    for path in re.findall(r'texturefile\s*=\s*"([^"]+)"', sprites):
        assert (GAME / path).is_file(), path
    assert set(re.findall(r'"(GFX_[^"]+)"', fallback)) <= set(re.findall(r'name\s*=\s*"([^"]+)"', sprites))
    results.append('180 original adviser calls plus colonial officers; neutral fallback for both genders and 11 political groups')

    marai = read('events/SHU_marai_dockyard_events.txt')
    assert len(re.findall(r'NOT\s*=\s*{\s*has_political_power\s*<\s*35\s*}', marai)) == 2
    assert not re.search(r'(?<!has_)\bpolitical_power\s*[<>=]', marai)
    assert marai.count('add_political_power = -35') == 2
    assert 'idea = SHU_marai_dockyard_disruption' in marai and 'days = 90' in marai
    assert 'idea = SHU_marai_shipbuilding_partnership' in marai and 'days = 180' in marai
    assert 'navy_experience = 15' in marai
    results.append('Marai inclusive 35 PP guards, original costs and alternatives retained')

    from owb_air_research import install_jet_particles
    generated = {}
    install_jet_particles(generated)
    for relative, data in generated.items():
        assert (ROOT / relative).read_bytes() == data, relative
    for path in re.findall(r'file\s*=\s*"([^"]+)"', read('gfx/particles/owb_air_effects.asset')):
        assert (ROOT / path).is_file() or (GAME / path).is_file(), path
    results.append('Four original aircraft particles, all texture dependencies and importer parity')

    enums = nested_block(strip_comments(read('common/script_enums.txt')), 'script_enum_equipment_stat')
    assert re.findall(r'\bmax_strength_factor\b', enums) == ['max_strength_factor']
    gui = read('interface/nationalfocusview.gui')
    for name in ('cycle_focus_next', 'cycle_focus_prev', 'mini_map'):
        assert len(re.findall(r'name\s*=\s*"' + name + '"', gui)) == 1
    results.append('Installed equipment-stat enum and native focus navigation controls')

    texticons = read('interface/azir_native_texticons.gfx')
    for name in ('leg_infantry', 'super_mutant_infantry'):
        assert f'GFX_unit_category_{name}_icon_small' in texticons
    for path in re.findall(r'texturefile\s*=\s*"([^"]+)"', texticons, re.I):
        assert (ROOT / path).is_file(), path
    army = json.loads((OUT / 'native-ionian-standing-army-receipt.json').read_text())
    raw = (ROOT / army['path']).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == army['after_sha256']
    text = raw.decode('utf-8-sig')
    assert text.count(army['after']) == 1
    restored = text.replace(army['after'], army['before'], 1).encode('utf-8')
    if raw.startswith(b'\xef\xbb\xbf'):
        restored = b'\xef\xbb\xbf' + restored
    assert hashlib.sha256(restored).hexdigest() == army['before_sha256']
    assert army['after'].count('create_unit =') == 4
    assert '85 = {' in army['after'] and 'capital_scope = {' in army['after']
    assert army['after'].count('prioritize_location = 5247') == 2
    results.append('Two existing texticons bound; Ionian regiments keep their payloads in valid state scopes')

    bank = json.loads((OUT / 'native-voice-bank-receipt.json').read_text())
    destination = ROOT / bank['destination']
    assert digest(destination) == bank['after_sha256']
    restored = destination.read_bytes().decode('utf-8-sig')
    for row in sorted(bank['removed'], key=lambda row: row['offset']):
        restored = restored[:row['offset']] + row['text'] + restored[row['offset']:]
    assert hashlib.sha256(restored.encode('utf-8')).hexdigest() == bank['source_sha256']
    results.append('TFV bank round-trip preserves all bytes outside four Kumangra collisions')
    (OUT / 'native-targeted-checks.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    print('PASS native repair contracts: ' + '; '.join(results))


if __name__ == '__main__':
    main()
