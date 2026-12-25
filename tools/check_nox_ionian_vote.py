"""Check vote evidence, revalidation and the joint commission entry contract."""
from check_nox_baseline import read, decision

triggers = read('common/scripted_triggers/NOX_ionian_vote.txt')
decisions = read('common/decisions/NOX_ionian_vote.txt')
effects = read('common/scripted_effects/NOX_ionian_vote.txt')
daily = read('common/on_actions/NOX_ionian_vote.txt')
joint = read('common/scripted_triggers/NOX_ionian_commission.txt')
approval = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NOX_charter_approve_war')
assert 'NOX_ionian_vote_majority_valid = yes' in joint
assert 'NOX_ionian_joint_ready = yes' in approval
assert 'create_wargoal' not in approval
assert 'has_country_flag = NIO_charter_war_pending' in triggers
assert 'NOX_home_reserve_ionian_valid = yes' in triggers
assert 'any_army_leader = { is_character = darius }' in triggers
assert 'NIO_civilian_registry_admissible = yes has_country_flag = NIO_requisitions_compensated' in triggers
for office in ('might', 'vision', 'guile'):
    assert f'NOX_ionian_vote_{office}_valid = yes' in triggers
    assert f'set_country_flag = NOX_ionian_vote_{office}_signed' in decisions
    assert f'clr_country_flag = NOX_ionian_vote_{office}_signed' in effects
    assert f'NOX_ionian_vote_{office}_last_yes' in read('events/NOX_ionian_vote.txt')
assert 'NOT = { NOX_ionian_vote_majority_valid = yes }' in daily
assert 'NOX_home_reserve_release = yes' in effects
assert 'NOX_ionian_independent_vote_valid = {' in triggers
assert 'has_equipment = { convoy > 59 }' in triggers
assert 'days_remove = 21' in decision(decisions, 'NOX_ionian_independent_hearing')
assert 'NOX_ionian_independent_vote_clear = yes' in read('common/decisions/NOX_ionian_independent.txt')
assert 'NOX_ionian_independent_active' in read('common/scripted_triggers/NOX_home_reserve.txt')
for text in (triggers, decisions, effects, daily):
    assert text.count('{') == text.count('}')
print('Joint expedition vote and entry pass source checks; native timing and UI remain unverified.')
