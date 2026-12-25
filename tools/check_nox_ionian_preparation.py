"""Source-level checks for the provisional port choice, not a commission."""
from check_nox_baseline import read

triggers = read('common/scripted_triggers/NOX_ionian_preparation.txt')
decisions = read('common/decisions/NOX_ionian_preparation.txt')
loc = read('localisation/english/NOX_ionian_preparation_l_english.yml')
for term in ('has_tech = naval_invasion_tech_1', 'non_damaged_building_level = { building = dockyard level = 1 }', 'NOT = { has_wargoal_against = ION }', 'has_civil_war = no', 'NIO_charter_release_pending'):
    assert term in triggers
for state in ('191', '197'):
    assert f'NOX_ionian_preparation_port_{state}' in triggers
    assert f'NOX_ionian_preparation_choose_{state}' in decisions
    assert f'NOX_ionian_preparation_choose_{state}' in loc
assert 'create_wargoal' not in decisions and 'add_equipment_to_stockpile' not in decisions
for text in (triggers, decisions):
    assert text.count('{') == text.count('}')
print('Provisional port selection source checks pass; native availability and dispatch integration unverified.')
