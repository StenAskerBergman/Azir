"""Check wartime command is tied to actual joint participants and current staging."""
from check_nox_baseline import read, decision

approval = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NOX_charter_approve_war')
trigger = read('common/scripted_triggers/NIO_joint_wartime_command.txt')
actions = read('common/on_actions/NIO_joint_wartime_command.txt')
assert 'set_country_flag = NIO_expeditionary_command_managed' in approval
assert trigger.count('has_war_with = ION') == 2
for term in ('is_subject_of = NOX', 'is_owned_and_controlled_by = ROOT', 'NOX_ionian_commission_dispatched', 'NOX_home_reserve_ionian', 'NOX_ionian_nio_authority_interrupted'):
    assert term in trigger
assert 'NIO_joint_wartime_command_valid = yes' in actions
assert 'add_ideas = NIO_expeditionary_command' in actions and 'remove_ideas = NIO_expeditionary_command' in actions
assert 'has_country_flag = NIO_expeditionary_command_managed' in actions
print('Joint wartime command source gates pass; native war and event timing remain unverified.')
