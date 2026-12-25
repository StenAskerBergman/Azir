from pathlib import Path
from check_nox_baseline import decision, event

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

decisions = read('common/decisions/NOX_charter_advisers.txt')
events = read('events/NOX_charter_advisers.txt')
context = read('common/scripted_triggers/NOX_charter_advisers.txt')
for term in ('NOX_charter_chamber_governs = yes', 'NOX_charter_payroll_paid', 'has_political_power > 49', 'NOT = { any_character = { is_army_chief = yes } }'):
    assert term in context
for actor, number in (('swain', '1'), ('darius', '2')):
    assert 'NOX_charter_adviser_context = yes' in decision(decisions, 'NOX_charter_invite_' + actor)
    choice = event(events, 'nox_charter_advisers.' + number)
    for term in ('NOX_charter_adviser_context = yes', 'add_political_power = -50', 'add_political_power = 50', 'nox_charter_advisers.refuse', 'NOX_charter_adviser_activation'):
        assert term in choice
    assert 'promote_character' not in choice and 'remove_unit_leader_role' not in choice
assert 'field_marshal = {' in read('common/characters/NOX_restored_swain.txt')
prepare = read('common/scripted_effects/NOX_charter_advisers.txt')
assert 'NOT = { has_advisor_role = army_chief }' in prepare
assert 'has_country_flag = NOX_charter_adviser_activation' in prepare
assert 'activate = yes' not in prepare
print('Charter adviser source checks pass; activation, refusal and refund need native tests.')
