"""Trace staged joint authorization; engine behavior needs native verification."""
from check_nox_baseline import read, decision, focus
approval = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NOX_charter_approve_war')
dispatch = decision(read('common/decisions/NOX_ionian_commission.txt'), 'NOX_ionian_dispatch_joint')
trigger = read('common/scripted_triggers/NOX_ionian_commission.txt')
close = read('common/scripted_effects/NOX_ionian_commission.txt')
manifest = read('common/scripted_triggers/NIO_campaign_manifest.txt')
assert 'NOX_ionian_joint_ready = yes' in approval and 'create_wargoal' not in approval
assert 'flag = NOX_ionian_commission_preparing days = 35' in approval
assert 'flag = NOX_ionian_commission_window days = 70' in approval
assert 'NOX_home_reserve_ionian_valid = yes' in trigger and 'NOX_ionian_vote_majority_valid = yes' in trigger
assert 'NOT = { has_country_flag = NOX_ionian_commission_preparing }' in dispatch
assert 'NIO_assemble_expeditionary_command' in dispatch and 'NOX_ionian_expedition_wargoal' in dispatch
assert 'NIO_expeditionary_command_trained' not in dispatch
assert 'NOX_ionian_joint_dispatch_recorded' in dispatch
avenge = focus(read('common/national_focus/NOX_noxus_focus.txt'), 'NOX_avenge_the_placidium')
assert 'has_war_with = ION' in avenge
assert 'has_completed_focus = NOX_return_to_ionia has_country_flag = NOX_ionian_joint_dispatch_recorded' in avenge
assert 'flag = NOX_ionian_dispatch_window days = 30' in dispatch
assert 'remove_wargoal = { type = NOX_ionian_expedition_wargoal target = ION }' in close
assert 'clr_country_flag = NIO_manifest_managed_approval' in close
assert 'NOT = { has_country_flag = NOX_ionian_commission_active } has_wargoal_against = ION' in manifest
assert 'NOT = { NOX_ionian_joint_live = yes }' in read('common/on_actions/NOX_ionian_commission.txt')
for name in ('charter', 'military', 'rose', 'council'):
    assert f'NOX_ionian_nio_{name}' in approval and f'NOX_ionian_nio_{name}' in trigger and f'NOX_ionian_nio_{name}' in close
assert 'NOX_ionian_nio_authority_interrupted' in trigger
assert 'on_government_change' in read('common/on_actions/NOX_ionian_commission.txt')
print('Joint commission source sequence passes; native timing, stock and cancellation remain unverified.')
