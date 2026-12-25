"""Verify source-level stock transfer and legacy once-only guard, not engine accounting."""
from check_nox_baseline import read, decision, block

item = decision(read('common/decisions/ION_frontier_settlement.txt'), 'NOX_charter_approve_war')
available = block(item, r'available\s*=\s*\{')
for term in ('NIO_imperial_campaign_authorized', 'has_equipment = { infantry_equipment_1 > 599 }'):
    assert term in available
assert item.count('has_equipment = { infantry_equipment_1 > 599 }') >= 2
assert 'send_equipment = { target = NIO type = infantry_equipment_1 amount = 600 old_prioritised = yes }' in item
assert 'NOT = { has_country_flag = NIO_imperial_campaign_authorized }' in item
assert 'NIO_campaign_stock_transfer_recorded' in item and 'army_experience = 15' in item
assert 'add_equipment_to_stockpile = { type = infantry_equipment amount = 600 producer = NOX }' not in item
assert 'add_political_power = 40' in item
loc = read('localisation/english/ION_frontier_settlement_l_english.yml')
assert 'Noxus must have 600 legacy infantry equipment in stock' in loc
assert item.index('set_country_flag = ION_expedition_warning_received') < item.index('country_event = { id = ionia_frontier_settlement.22 }')
print('Campaign stock gate, transfer effect and legacy guard pass source checks; native stock accounting is unverified.')
