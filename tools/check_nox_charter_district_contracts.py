from pathlib import Path
from check_nox_baseline import decision, event

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

proposal = decision(read('common/decisions/NOX_charter_district_contracts.txt'), 'NOX_charter_basilich_port_proposal')
response = event(read('events/NOX_charter_district_contracts.txt'), 'nox_charter_district.1')
for term in ('cost = 35', 'NOX_charter_district_pending', 'NOX_charter_district_cooldown days = 120', 'NOX_basilich_levy_coercive', '202 = { is_owned_and_controlled_by = ROOT }'):
    assert term in proposal
for term in ('NOX_charter_service_202', 'type = convoy_1 amount = 5', 'add_political_power = 30', 'add_political_power = 35', 'NOX_charter_district_pending'):
    assert term in response
assert 'NOX_charter_service_202' not in proposal
assert 'NOX_basilich_levy_coercive' in response
assert 'flag = NOX_charter_district_reply_window days = 21' in proposal
assert 'has_country_flag = NOX_charter_district_reply_window' in response
daily = read('common/on_actions/NOX_charter_district_contracts.txt')
assert 'NOT = { has_country_flag = NOX_charter_district_reply_window }' in daily
assert 'has_country_flag = NOX_charter_basilich_port_pending' in daily
assert 'clr_country_flag = NOX_charter_district_pending' in daily and 'add_political_power = 35' in daily
print('Basilich port proposal source checks passed; consent and runtime effects require native verification.')
