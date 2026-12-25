from pathlib import Path
from check_nox_baseline import focus, decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

tree = read('common/national_focus/NIO_politics.txt')
compact = focus(tree, 'NIO_propose_ionian_compact')
assert 'NOT = { has_country_flag = NIO_registry_transfer_pending }' in compact
assert 'NOT = { has_country_flag = NIO_registry_final_confirmation }' in compact
assert 'cancel_if_invalid = yes' in compact
terms = focus(tree, 'NIO_terms_of_return')
assert 'focus = NIO_propose_reunification' in terms and 'focus = NIO_requisition_receipts' in terms
assert 'add_political_power = 20' in terms and 'transfer_state' not in terms
rescue = focus(tree, 'NIO_shared_rescue')
assert 'focus = NIO_propose_ionian_compact' in rescue and 'focus = NIO_household_census' in rescue
assert 'type = convoy_1 amount = 8' in rescue
watch = focus(tree, 'NIO_joint_coast_watch')
assert watch.count('NIO_joint_coast_watch_valid = yes') == 2 and 'flag = NIO_joint_coast_watch_window days = 180' in watch
assert 'set_country_flag = NIO_joint_coast_watch_managed' in watch
trigger = read('common/scripted_triggers/NIO_shared_rescue.txt')
assert 'has_guaranteed = ION' in trigger and 'has_guaranteed = NIO' in trigger
assert 'NIO_joint_coast_watch_valid = { NIO_shared_rescue_compact_valid = yes has_war = no ION = { has_war = no } }' in trigger
d = read('common/decisions/NIO_shared_rescue.txt')
assert 'set_country_flag = NIO_shared_rescue_agreed' not in decision(d, 'NIO_propose_shared_rescue')
assert 'set_country_flag = NIO_shared_rescue_agreed' in decision(d, 'ION_accept_shared_rescue')
assert 'dig_in_speed_factor = 0.05' in read('common/ideas/NIO_joint_coast_watch.txt')
assert 'remove_ideas = NIO_joint_coast_watch_idea' in read('common/on_actions/NIO_joint_coast_watch.txt')
assert 'add_ideas = NIO_joint_coast_watch_idea' in read('common/on_actions/NIO_joint_coast_watch.txt')
assert 'has_country_flag = NIO_joint_coast_watch_managed' in read('common/on_actions/NIO_joint_coast_watch.txt')
print('NIO delegate focus and compact source checks pass; engine timing and compact withdrawal require native verification.')
