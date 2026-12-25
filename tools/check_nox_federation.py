from pathlib import Path
from check_nox_baseline import decision, event, focus

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

s = read('common/decisions/NOX_baseline_diplomacy.txt')
events = read('events/NOX_baseline_diplomacy.txt')
triggers = read('common/scripted_triggers/NOX_federation_eligibility.txt')
daily = read('common/on_actions/NOX_federation_lifecycle.txt')
for low, tag, number in [('del', 'DEL', 1), ('war', 'WAR', 2), ('nio', 'NIO', 3)]:
    d = decision(s, f'NOX_baseline_faction_{low}_offer')
    e = event(events, f'nox_baseline_diplomacy.{number}')
    assert 'cost = 10' in d and 'fire_only_once = no' in d
    assert f'flag = NOX_baseline_faction_{low}_pending days = 30' in d
    assert f'flag = NOX_federation_{low}_cooldown days = 180' in d
    assert d.count(f'NOX_federation_{low}_eligible = yes') == 2
    assert f'NOT = {{ has_war_with = {tag} }}' in e
    assert f'NOX_federation_{low}_eligible = yes' not in e
    assert f'has_country_flag = NOX_baseline_faction_{low}_sent' in daily
    assert f'NOT = {{ has_country_flag = NOX_baseline_faction_{low}_pending }}' in daily
    assert f'has_country_flag = NOX_baseline_faction_{low}_pending has_country_flag = NOX_federation_{low}_managed_pending NOT = {{ NOX_federation_{low}_eligible = yes }}' in daily
    assert f'NOX_federation_{low}_eligible = {{' in triggers
    assert f'capital_scope = {{ is_controlled_by = {tag} }}' in triggers
    assert f'NOT = {{ has_country_flag = NOX_federation_{low}_managed_pending }}' in e
    response = read('common/decisions/NOX_federation_responses.txt')
    for action in ('accept', 'refuse'):
        reply = decision(response, f'NOX_federation_{low}_{action}')
        assert f'has_country_flag = NOX_federation_{low}_managed_pending' in reply
        assert f'has_country_flag = NOX_baseline_faction_{low}_pending' in reply
        assert f'NOX_federation_{low}_eligible = yes' in reply
assert 'NOX_del_terms_participants_valid = yes' in triggers
assert 'NOX_warmason_contract_valid = yes' in triggers
assert 'NIO = { is_subject_of = NOX }' in triggers
f = focus(read('common/national_focus/NOX_noxus_focus.txt'), 'NOX_the_noxian_federation')
assert 'has_rule = can_create_factions' in f
assert 'is_in_faction = yes is_faction_leader = no' in f and 'add_political_power = 25' in f
print('Federation invitation source checks pass; engine and multiplayer remain unverified.')
