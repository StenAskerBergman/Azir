"""Check selected industry rewards and held-site guards; not a native capacity test."""
import re
import subprocess
import sys
from check_nox_baseline import read, focus, block

tree = read('common/national_focus/NOX_noxus_focus.txt')
cases = {
    'NOX_ignite_the_war_machine': ((190, 'arms_factory'),),
    'NOX_warmason_surveys': ((202, 'infrastructure'), (204, 'infrastructure')),
    'NOX_the_bastion_foundries': ((190, 'arms_factory'), (188, 'arms_factory')),
    'NOX_roads_of_conquest': ((191, 'infrastructure'), (197, 'infrastructure'), (199, 'infrastructure')),
    'NOX_tithes_of_the_provinces': ((162, 'industrial_complex'), (167, 'industrial_complex'), (190, 'industrial_complex')),
    'NOX_routes_around_piltover': ((197, 'industrial_complex'),),
    'NOX_the_engine_of_empire': ((190, 'industrial_complex'), (191, 'industrial_complex'), (198, 'arms_factory')),
    'NOX_the_great_forges': ((188, 'arms_factory'), (198, 'arms_factory'), (199, 'arms_factory')),
}
for name, sites in cases.items():
    item = focus(tree, name)
    for state, building in sites:
        guard = f'{state} = {{ is_owned_and_controlled_by = ROOT is_core_of = ROOT free_building_slots = {{ building = {building} size > 0'
        assert guard in item, (name, state, 'guard')
        assert f'{state} = {{' in item and f'type = {building} level = 1 instant_build = yes' in item
    assert item.count('include_constructions = yes') >= len(sites)
    assert 'NOX_industry_clear_site_reservations = yes' in item
    assert 'set_state_flag = NOX_industry_focus_reserved_site' in item
assert 'uses = 2 category = industry' in focus(tree, 'NOX_ignite_the_war_machine')
legions = focus(tree, 'NOX_arm_the_legions')
assert 'uses = 2 category = infantry_weapons_tech_category' in legions
assert 'type = infantry_equipment_1 amount = 1000' in legions
assert 'uses = 1 category = construction_category' in focus(tree, 'NOX_the_warmason_corps')
assert 'uses = 2 category = spec_force_equipment_tech_category' in focus(tree, 'NOX_xamari_redblades')
assert 'uses = 2 category = fighter_tech_category' in focus(tree, 'NOX_draconic_trainers')
assert 'air_experience = 15' in focus(tree, 'NOX_draconic_trainers')
assert 'uses = 2 category = cas_bomber_tech_category' in focus(tree, 'NOX_wings_over_valoran')
for path, category in (
    ('common/technologies/owb_tech_industry.txt', 'construction_category'),
    ('common/technologies/owb_tech_infantry.txt', 'infantry_weapons_tech_category'),
    ('common/technologies/owb_tech_infantry.txt', 'spec_force_equipment_tech_category'),
    ('common/technologies/owb_tech_air.txt', 'fighter_tech_category'),
    ('common/technologies/owb_tech_air.txt', 'cas_bomber_tech_category'),
):
    assert re.search(r'\b' + category + r'\b', read(path)), (path, category)
assert 'NOX_baseline_survey_open' in focus(tree, 'NOX_warmason_surveys')
assert 'NOX_routes_around_piltover_idea' in focus(tree, 'NOX_routes_around_piltover')
medarda = focus(tree, 'NOX_court_house_medarda')
assert 'cost = 7' in medarda and 'NOX_provincial_register_settled = yes' in medarda
assert '171 = { is_owned_and_controlled_by = ROOT' in medarda
assert 'building = industrial_complex size > 0 include_locked = yes include_constructions = yes' in medarda
assert 'add_tech_bonus = { name = NOX_court_house_medarda bonus = 0.5 uses = 1 category = industry }' in medarda
tithes = focus(tree, 'NOX_tithes_of_the_provinces')
assert 'NOX_provincial_register_settled = yes' in tithes and 'NOX_baseline_assessments_open' in tithes
assert tithes.count('NOX_industry_fallback_civilian = yes') == 3
register = read('common/scripted_triggers/NOX_provincial_register.txt')
for term in ('NOX_rokrund_local_resolved', 'NOX_rokrund_local_coercive', 'NOX_rokrund_province_heard', 'NOX_rokrund_restitution_completed'):
    assert term in register
forges = focus(tree, 'NOX_the_great_forges')
assert 'has_country_flag = NOX_del_ore_pact NOX_del_terms_participants_valid = yes' in forges
assert forges.index('has_country_flag = NOX_del_ore_pact') < forges.index('199 = { is_owned_and_controlled_by')
generated = read('common/scripted_effects/NOX_industry_fallback_generated.txt')
for key, building in (('arms', 'arms_factory'), ('civilian', 'industrial_complex'), ('road', 'infrastructure')):
    effect = block(generated, rf'NOX_industry_fallback_{key}\s*=\s*\{{')
    ids = [int(x) for x in re.findall(r'limit = \{ (\d+) = \{', effect)]
    assert ids == list(range(1, 314)) * 2, key
    assert effect.count('NOT = { has_state_flag = NOX_industry_focus_reserved_site }') == 313
    assert effect.count(f'building = {building}') == 626
    assert effect.count('include_constructions = yes') == 626
    assert 'else = { add_political_power = 10 }' in effect
subprocess.run([sys.executable, '-B', 'tools/generate_nox_industry_fallback.py', '--check'], check=True)
print('Noxus named sites, ordered fallbacks and ore-pact gate pass source checks; native capacity remains unverified.')
