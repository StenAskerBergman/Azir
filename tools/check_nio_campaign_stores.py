"""Check request expiry, managed stores and return-to-towns source paths."""
from check_nox_baseline import read, focus, decision, block

tree = read('common/national_focus/NIO_politics.txt')
petition = focus(tree, 'NIO_petition_for_renewed_campaign')
assert 'set_country_flag = NIO_campaign_stores_managed' in petition
assert 'add_ideas = NIO_expeditionary_stores' not in petition
command = focus(tree, 'NIO_assemble_expeditionary_command')
assert 'set_country_flag = NIO_expeditionary_command_trained' in command
assert 'add_ideas = NIO_expeditionary_command' not in command
shared = read('common/decisions/ION_frontier_settlement.txt')
submit = decision(shared, 'NIO_charter_submit_war')
approve = decision(shared, 'NOX_charter_approve_war')
refuse = decision(shared, 'NOX_charter_refuse_war')
assert 'set_country_flag = NIO_charter_request_tracking' in submit
assert 'clr_country_flag = NIO_charter_war_expired' in submit
assert 'clr_country_flag = NIO_charter_request_tracking' in approve
assert 'clr_country_flag = NIO_charter_request_tracking' in refuse
eligibility = block(read('common/scripted_triggers/ION_frontier_settlement.txt'), r'NIO_charter_war_eligible\s*=\s*\{')
assert 'NIO_return_stores_active' in eligibility and 'NIO_joint_petitions_closed' in eligibility
hooks = read('common/on_actions/NIO_campaign_stores.txt')
for term in ('NIO_charter_war_expired', 'NIO_charter_war_canceled', 'NIO_campaign_stores_managed', 'NIO_campaign_manifest_authority', 'add_ideas = NIO_expeditionary_stores', 'remove_ideas = NIO_expeditionary_stores'):
    assert term in hooks
item = decision(read('common/decisions/NIO_return_stores.txt'), 'NIO_return_stores_to_towns')
for term in ('cost = 15', 'days_remove = 21', 'cancel_trigger', 'cancel_effect', 'add_political_power = 15', 'NIO_joint_petitions_closed', 'NIO_returned_stores_defence', 'add_stability = 0.03'):
    assert term in item
assert 'NIO_return_stores_interrupted' in item and 'NIO_return_stores_site' in item
assert 'on_state_control_changed' in hooks and 'has_state_flag = NIO_return_stores_site' in hooks
assert 'clear_global_event_target = NIO_return_stores_capital' in read('common/scripted_effects/NIO_return_stores.txt')
assert 'dig_in_speed_factor = 0.15' in read('common/ideas/NIO_returned_stores.txt')
assert 'NIO_joint_petitions_closed' in read('common/scripted_triggers/NIO_open_gates.txt')
loc = read('localisation/english/NIO_return_stores_l_english.yml')
assert 'NIO_return_stores_to_towns_desc:' in loc and 'NIO_returned_stores_defence:' in loc
print('NIO request, managed stores and defensive return pass source checks; native timing is unverified.')
