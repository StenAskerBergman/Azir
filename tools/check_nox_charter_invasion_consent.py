from pathlib import Path
from check_nox_baseline import event

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

gate = read('common/scripted_triggers/ION_frontier_settlement.txt')
assert 'NOT = { NOX_charter_chamber_governs = yes } NOX_charter_invasion_consent_ready = yes' in gate
ready = read('common/scripted_triggers/NOX_charter_invasion_consent.txt')
for state in ('171', '202'):
    assert f'NOX_charter_district_{state}_honored = yes' in ready
    assert f'{state} = {{ is_owned_and_controlled_by = ROOT }}' in ready
    assert f'has_country_flag = NOX_charter_invasion_{state}_consent' in ready
assert 'has_country_flag = NOX_charter_payroll_paid' in ready
assert 'NOX_charter_invasion_178_valid = yes' in ready
assert 'has_country_flag = NOX_charter_invasion_178_consent' in ready
decisions = read('common/decisions/NOX_charter_invasion_consent.txt')
assert 'flag = NOX_charter_invasion_178_pending days = 21' in decisions
assert 'NOX_charter_del_expedition_accept' in decisions and 'NOX_charter_del_expedition_refuse' in decisions
assert 'flag = NOX_charter_invasion_178_consent days = 180' in decisions
events = read('events/NOX_charter_invasion_consent.txt')
for state, number in (('171', '1'), ('202', '2')):
    response = event(events, 'nox_charter_expedition.' + number)
    assert f'flag = NOX_charter_invasion_{state}_consent days = 180' in response
    assert 'nox_charter_expedition.no' in response
    assert 'NOX_charter_chamber_governs = yes' in response
print('Domestic expedition consent source checks pass; foreign and independent campaigns remain incomplete.')
