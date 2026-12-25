"""Verify approved 990 naval opening and concrete standard-plan effects."""
import csv
import re
from pathlib import Path
from check_champion_formation_links import direct_blocks, strip_comments
from validate_hoi4_mod import matching_brace
ROOT = Path(__file__).resolve().parents[1]
PREFIX = 'rt_create_standard_ship_plan_'


def read(path):
    return strip_comments((ROOT / path).read_text(encoding='utf-8-sig'))


def fields(source):
    """Parse immediate assignments, including scalar calls, without skipped content."""
    result = []
    pos = 0
    while source[pos:].strip():
        match = re.match(r'\s*([@\w.]+)\s*=\s*', source[pos:])
        assert match, ('invalid assignment', source[pos:pos + 80])
        key = match[1]
        pos += match.end()
        if source[pos] == '{':
            end = matching_brace(source, pos)
            assert end is not None, ('unclosed', key)
            value = source[pos:end + 1]
            pos = end + 1
        else:
            match = re.match(r'"(?:\\.|[^"\\])*"|[^\s{}]+', source[pos:])
            assert match, key
            value = match[0]
            pos += match.end()
        result.append((key, value))
    return result


def block(source, key):
    matches = [v for k, v in fields(source) if k == key]
    assert len(matches) == 1 and matches[0].startswith('{'), (key, len(matches))
    return matches[0][1:-1]


def compact(s):
    # Token comparison preserves whitespace inside quoted plan names.
    return re.findall(r'"(?:\\.|[^"\\])*"|[^\s{}=<>]+|[{}=<>]', s)


def plan_name(model):
    family = ('Grand flagship' if 'super_heavy' in model else 'Coastal escort' if 'light' in model else 'Fleet escort' if 'medium' in model else 'Capital ship')
    return family + ' ' + ('I', 'II', 'III', 'IV', 'V')[int(model.rsplit('_', 1)[1]) - 1]


def verify_plan(effect, row):
    model = row['Model']
    expected = f'''if = {{
        limit = {{ NOT = {{ has_country_flag = rt_standard_plan_{model} }} }}
        create_equipment_variant = {{
            name = "{plan_name(model)}"
            type = {model}
            parent_version = 0
            modules = {{
                fixed_ship_command_slot = {row['fixed_ship_command_slot']}
                fixed_ship_engine_slot = {row['fixed_ship_engine_slot']}
                fixed_ship_battery_slot = {row['fixed_ship_battery_slot']}
            }}
        }}
        set_country_flag = rt_standard_plan_{model}
    }}'''
    assert compact(effect) == compact(expected), ('plan payload/guard', row['ID'])


def verify(opening, naval, effect, rows):
    """Validate supplied sources; mutation tests do not write production files."""
    for source in (opening, naval, effect):
        assert not re.search(r'has_dlc\s*=\s*"Man the Guns"', source)
        assert '$' not in source, 'unsupported parameter template'
    start = block(block(block(opening, 'on_actions'), 'on_startup'), 'effect')
    gate = block(start, 'if')
    assert [k for k, _ in fields(start)] == ['if']
    assert [k for k, _ in fields(gate)] == ['limit', 'set_global_flag', 'every_country']
    assert compact(block(gate, 'limit')) == compact('date > 989.12.31 date < 990.1.2 NOT = { has_global_flag = rt_990_naval_and_electronics_initialized }')
    assert fields(gate)[1][1] == 'rt_990_naval_and_electronics_initialized'
    grants = {}
    opening_plans = {}
    branches = fields(block(gate, 'every_country'))
    assert len(branches) == 6
    for key, raw in branches:
        assert key == 'if' and raw.startswith('{')
        branch = raw[1:-1]
        entries = fields(branch)
        assert [x[0] for x in entries[:2]] == ['limit', 'set_technology']
        limit = block(branch, 'limit')
        if fields(limit)[0][0] == 'OR':
            assert len(fields(limit)) == 1
            limit = block(limit, 'OR')
        tag_entries = fields(limit)
        assert all(k == 'original_tag' for k, _ in tag_entries)
        tags = {v for _, v in tag_entries}
        assert len(tags) == len(tag_entries)
        tech_entries = fields(block(branch, 'set_technology'))
        assert tech_entries[-1] == ('popup', 'no')
        for tech, value in tech_entries[:-1]:
            assert value == '1', (tech, value)
            assert not grants.get(tech, set()) & tags, ('duplicate grant', tech)
            grants.setdefault(tech, set()).update(tags)
        for action, value in entries[2:]:
            assert action.startswith(PREFIX) and value == 'yes', action
            model = action.removeprefix(PREFIX)
            assert model not in opening_plans, ('duplicate opening plan', model)
            opening_plans[model] = tags
    basic = set('AUR AVA BHL BLG BLZ CQI DEM FRO HAR HJO HLD ION IXT KUM NAZ NIO NOX PLT PLY SHI SHK STO SXN TAR URS VOI WIN ZAU ZHY'.split())
    expected_grants = {
        'naval_tech_level_tribal': basic,
        'naval_tech_level_settler': {'BLG', 'NOX'},
        'electronics_tech_level_tribal': {'PLT', 'ZAU'},
        **{k: {'ION', 'NIO', 'NOX'} for k in ('nautics_tech_1', 'naval_module_tech', 'naval_support_module_tech', 'light_navy_hull_tech_1')},
        **{k: {'NOX'} for k in ('medium_navy_hull_tech_1', 'heavy_navy_hull_tech_1', 'naval_invasion_tech_1')},
        'naval_detection_module_tech_2': {'ION'},
    }
    assert grants == expected_grants, ('opening grants', grants)
    technologies = block(naval, 'technologies')
    assert re.search(r'\bnaval_tech_level_tribal\s*=\s*1\b', block(block(technologies, 'nautics_tech_1'), 'dependencies'))
    assert len(rows) == len({r['ID'] for r in rows}) == len({r['Model'] for r in rows}) == 16
    assert opening_plans == {'owb_ship_hull_light_1': {'ION', 'NIO', 'NOX'}, 'ship_hull_medium_1': {'NOX'}, 'owb_ship_hull_heavy_1': {'NOX'}}, ('opening plans', opening_plans)
    effect_entries = fields(effect)
    effects = dict(effect_entries)
    assert len(effects) == len(effect_entries) == 16
    assert set(effects) == {PREFIX + r['Model'] for r in rows}
    for row in rows:
        tech = block(technologies, row['ID'])
        assert row['Model'] in block(tech, 'enable_equipments').split()
        call = PREFIX + row['Model']
        assert fields(block(tech, 'on_research_complete')) == [(call, 'yes')], row['ID']
        assert effects[call].startswith('{')
        verify_plan(effects[call][1:-1], row)
    return 'PASS: 29 basic Naval grants, two second tiers, two Electronics grants, three ship packages and 16 resolved concrete research plans; exact opening sets, payloads and once guards verified'


def main():
    with (ROOT / 'documentation/technology-990/990 ship designs.csv').open(encoding='utf-8-sig', newline='') as handle:
        rows = list(csv.DictReader(handle))
    print(verify(read('common/on_actions/rt_990_naval_and_electronics.txt'), read('common/technologies/owb_tech_naval.txt'), read('common/scripted_effects/rt_standard_ship_plan.txt'), rows))


if __name__ == '__main__':
    main()


