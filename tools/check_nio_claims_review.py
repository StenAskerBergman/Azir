"""Check shared claims settlement receipts and interruption guards in source."""
from check_nox_baseline import read, focus, decision, block

item = decision(read('common/decisions/NIO_claims_review.txt'), 'NIO_conclude_registered_claims')
visible = block(item, r'visible\s*=\s*\{')
available = block(item, r'available\s*=\s*\{')
cancel = block(item, r'cancel_trigger\s*=\s*\{')
refund = block(item, r'cancel_effect\s*=\s*\{')
finish = block(item, r'remove_effect\s*=\s*\{')
for term in ('NIO_reunification_first_transfer', 'NIO_military_directorate', 'NIO_rose_directorate', 'NIO_claims_settled', 'NIO_settle_disputed_claims'):
    assert term in visible
assert 'cost = 20' in item and 'days_remove = 35' in item
assert 'NIO_civilian_registry_admissible = yes' in available
assert 'NIO_claims_review_active' in available and 'focus_progress' in available
assert 'NIO_civilian_registry_admissible = yes' in cancel and 'has_war_with = ION' in cancel
assert 'add_political_power = 20' in refund
assert 'set_country_flag = NIO_claims_settled' in finish and 'add_stability = 0.04' in finish
assert 'add_political_power = 20' in finish
route = focus(read('common/national_focus/NIO_politics.txt'), 'NIO_settle_disputed_claims')
assert 'NOT = { has_country_flag = NIO_claims_review_active }' in route
assert 'NOT = { has_country_flag = NIO_claims_settled }' in route
assert 'set_country_flag = NIO_claims_settled' in route
loc = read('localisation/english/NIO_claims_review_l_english.yml')
assert 'NIO_conclude_registered_claims:' in loc and 'NIO_conclude_registered_claims_desc:' in loc
legacy = decision(read('common/decisions/ION_frontier_settlement.txt'), 'ION_coast_accept_border')
assert 'ION_coast_border_transfer_eligible = yes' in block(legacy, r'available\s*=\s*\{')
handover = block(legacy, r'complete_effect\s*=\s*\{')
assert handover.index('NIO_preserve_requisitions_record = yes') < handover.index('68 = { transfer_state_to = ION }')
receipt = read('common/scripted_effects/NIO_registry_transfer.txt')
receipt = block(receipt, r'NIO_preserve_requisitions_record\s*=\s*\{')
assert 'has_country_flag = NIO_requisitions_compensated' in receipt
assert 'set_country_flag = ION_nio_requisitions_compensation_recorded' in receipt
assert 'add_political_power' not in receipt and 'add_stability' not in receipt
print('NIO claims review and shared settlement guards pass source checks; native timing is unverified.')
