"""Check that a live joint warning asks each actual district holder separately."""
from check_nox_baseline import read, decision

decisions = read('common/decisions/ION_expedition_warning.txt')
triggers = read('common/scripted_triggers/ION_expedition_warning.txt')
actions = read('common/on_actions/ION_expedition_warning.txt')
approval = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NOX_charter_approve_war')
assert 'set_country_flag = ION_expedition_warning_received' in approval
assert 'clr_country_flag = ION_expedition_hearing_window' in approval
assert 'NIO_campaign_manifest_authority = yes' in triggers
assert 'NOX_ionian_joint_live = yes' in triggers
assert 'NOT = { has_country_flag = NOX_ionian_commission_active } has_wargoal_against = ION' in triggers
hearing = decision(decisions, 'ION_expedition_public_hearing')
assert 'cost = 15' in hearing and 'flag = ION_expedition_hearing_window days = 14' in hearing
assert hearing.count('ION_expedition_warning_has_recipient = yes') == 2
for name, state, var in (('bahrl', 66, 'ION_bahrl_threat_perception'), ('shon', 79, 'ION_shon_xan_threat_perception')):
    accept = decision(decisions, f'ION_expedition_{name}_heed')
    reject = decision(decisions, f'ION_expedition_{name}_decline')
    assert f'ION_warning_{name}_recipient = yes' in accept and f'ION_warning_{name}_recipient = yes' in reject
    assert f'add_to_variable = {{ var = {var} value = 10 }}' in accept
    assert f'clamp_variable = {{ var = {var} min = 0 max = 100 }}' in accept
    assert 'add_to_variable' not in reject
    assert f'FROM.FROM = {{ state = {state} }}' in actions
assert 'is_subject = no' in triggers
for path in ('common/decisions/ION_expedition_warning.txt', 'common/scripted_triggers/ION_expedition_warning.txt', 'common/on_actions/ION_expedition_warning.txt', 'events/ION_expedition_warning.txt'):
    body = read(path)
    assert body.count('{') == body.count('}'), path
print('Joint warning and separate coastal responses pass source checks; timing and multiplayer are unverified.')
