from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

source = read('common/decisions/NOX_charter_foreign_port.txt')
offer = decision(source, 'NOX_charter_offer_foreign_port')
accept = decision(source, 'NOX_charter_foreign_port_accept')
refuse = decision(source, 'NOX_charter_foreign_port_refuse')
context = read('common/scripted_triggers/NOX_charter_foreign_port.txt')
watch = read('common/on_actions/NOX_charter_foreign_port.txt')
assert '202 = { is_owned_and_controlled_by = event_target:NOX_charter_port_recipient }' in context
for term in ('cost = 35', 'flag = NOX_charter_foreign_port_window days = 21', 'flag = NOX_charter_district_cooldown days = 120', 'NOX_charter_district_pending', 'save_global_event_target_as = NOX_charter_port_recipient'):
    assert term in offer
for response in (accept, refuse):
    assert response.count('NOX_charter_port_offer_live = yes') == 2
    assert response.count('202 = { is_owned_and_controlled_by = ROOT }') == 2
    assert 'clr_country_flag = NOX_charter_foreign_port_pending' in response
assert 'add_political_power = 15' in accept and 'amount = 5' in accept and 'NOX_charter_service_202' in accept
assert 'add_political_power = 30' in refuse
assert 'has_country_flag = NOX_charter_foreign_port_pending' in watch and 'add_political_power = 35' in watch
assert 'clr_country_flag = NOX_charter_port_recipient_pending' in watch
print('Foreign-owned Basilich port source checks pass; event target persistence, timing and multiplayer remain unverified.')
