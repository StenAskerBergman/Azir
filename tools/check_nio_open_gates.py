"""Source checks for the defensive station ending; native timing remains unverified."""
from check_nox_baseline import read, decision

triggers = read('common/scripted_triggers/NIO_open_gates.txt')
for term in ('NIO_hold_the_existing_posts', 'NIO_joint_petitions_closed', 'NIO_coast_government = yes', 'is_subject_of = NOX', 'has_war = no', 'capital_scope = { is_owned_and_controlled_by = ROOT }', '68 = { is_owned_and_controlled_by = ROOT }', '69 = { is_owned_and_controlled_by = ROOT }', '70 = { is_owned_and_controlled_by = ROOT }', 'ION_coast_passage_concluded', 'ION_coast_prisoners_concluded', 'ION_coast_trade_concluded'):
    assert term in triggers
item = decision(read('common/decisions/NIO_open_gates.txt'), 'NIO_leave_the_gates_open')
for term in ('days_remove = 90', 'NIO_open_gates_valid = yes', 'NIO_open_gates_interrupted', 'NIO_open_gates_ending', 'add_political_power = 25', 'cancel_trigger', 'cancel_effect', 'remove_effect'):
    assert term in item
assert 'fire_only_once = no' in item and 'cost = 0' in item
hooks = read('common/on_actions/NIO_open_gates.txt')
assert 'on_war' in hooks and 'on_state_control_changed' in hooks and 'NIO_open_gates_interrupted' in hooks
assert 'state = 68 state = 69 state = 70' in hooks and 'NOT = { NIO_open_gates_valid = yes }' in hooks
assert 'NIO_leave_the_gates_open_desc:' in read('localisation/english/NIO_open_gates_l_english.yml')
print('NIO open-gates source checks pass; native timing and interruption unverified.')
