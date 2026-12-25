from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

decisions = read('common/decisions/NIO_faelor_posts.txt')
triggers = read('common/scripted_triggers/NIO_faelor_posts.txt')
loc = read('localisation/english/NIO_faelor_posts_l_english.yml')
eligibility = read('common/scripted_triggers/ION_frontier_settlement.txt')
hooks = read('common/on_actions/NIO_faelor_posts.txt')
records = read('common/scripted_effects/NIO_faelor_posts.txt')
for state in (68, 70):
    key = f'NIO_faelor_post_{state}'
    request = decision(decisions, key + '_request')
    accept = decision(decisions, key + '_accept')
    assert f'save_global_event_target_as = {key}_owner' in request
    assert f'save_global_event_target_as = {key}_controller' in request
    assert f'has_country_flag = {key}_pending' in accept
    assert f'set_country_flag = {key}_tracking' in request
    assert f'has_country_flag = {key}_tracking' in hooks
    assert f'NOT = {{ has_country_flag = {key}_pending }} NOT = {{ has_country_flag = {key}_accepted }}' in hooks
    assert f'clear_global_event_target = {key}_owner' in hooks
    assert f'set_country_flag = {key}_accepted' in accept
    assert f'is_owned_by = event_target:{key}_owner' in triggers
    assert f'is_controlled_by = event_target:{key}_controller' in triggers
    assert f'[?event_target:{key}_owner.GetNameDef]' in loc
    assert f'[?event_target:{key}_controller.GetNameDef]' in loc
    assert f'has_country_flag = {key}_accepted {key}_record_valid = yes' in eligibility
    assert f'NOT = {{ {key}_record_valid = yes }}' in hooks
    assert f'save_global_event_target_as = ION_faelor_post_{state}_recorded_owner' in records
    assert f'save_global_event_target_as = ION_faelor_post_{state}_recorded_controller' in records
    assert f'ION_faelor_post_{state}_retained' in records and f'ION_faelor_post_{state}_disputed' in records
    assert f'transfer_state_to' not in request + accept
faelor = decision(read('common/decisions/ION_frontier_settlement.txt'), 'ION_coast_accept_faelor')
proposal = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NIO_coast_propose_faelor')
assert 'has_country_flag = NIO_registry_talks_accepted' in proposal and 'has_country_flag = NIO_sought_reunification' in proposal
assert 'NIO_faelor_classify_settlement = yes' in faelor
assert faelor.index('NIO_faelor_preserve_records = yes') < faelor.index('transfer_state_to = ION')
assert 'has_country_flag = ION_coast_territory_faelor_pending ION_coast_faelor_transfer_eligible = yes' in faelor
assert 'NIO_legacy_faelor_confirmation' in faelor
final = decision(read('common/decisions/NIO_registry_transfer.txt'), 'NIO_legacy_confirm_faelor')
assert 'NIO_faelor_classify_settlement = yes' in final and 'transfer_troops = no' in final
classification = read('common/scripted_effects/NIO_faelor_classification.txt')
assert 'NIO_reunification_first_transfer' in classification
assert 'ION_coast_observed_military_recovery' in classification
assert 'ION_coast_mixed_reunification' in classification and 'ION_coast_partial_faelor_settlement' in classification
assert 'ION_coast_reunification_history_unresolved' in classification
assert 'ION_coast_military_record_complete' in classification
assert 'NOT = { has_country_flag = ION_faelor_full_settlement_receipt } NOT = { has_country_flag = ION_coast_peaceful_reunification }' in classification
assert classification.index('set_country_flag = ION_faelor_full_settlement_receipt') < classification.index('add_stability = 0.045')
proposal = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NIO_coast_propose_faelor')
assert 'NOT = { ION = { has_country_flag = ION_faelor_full_settlement_receipt } }' in proposal
assert 'set_country_flag = ION_coast_military_record_complete' in read('history/countries/ION - Ionia.txt')
record = read('common/on_actions/NIO_faelor_military_record.txt')
assert 'on_state_control_changed' in record and 'has_war_with = FROM' in record
assert 'state = 68 state = 69 state = 70' in record
assert final.index('NIO_faelor_preserve_records = yes') < final.index('annex_country =')
receipts = read('common/scripted_effects/NIO_faelor_posts.txt')
for state in (68, 70):
    assert f'has_country_flag = NIO_faelor_post_{state}_accepted NIO_faelor_post_{state}_record_valid = yes' in receipts
    assert f'set_country_flag = ION_faelor_post_{state}_recorded' in receipts
print('Partial Fae\'lor source checks pass; dynamic targets and timing need native verification.')
