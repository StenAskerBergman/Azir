from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

effects = read('common/scripted_effects/NOX_basilich_levy.txt')
decisions = read('common/decisions/NOX_basilich_levy.txt')
daily = read('common/on_actions/NOX_basilich_levy.txt')
for name in ('NOX_basilich_open_home_levy', 'NOX_basilich_open_nio_levy', 'NOX_basilich_authorize_delivery'):
    assert name + ' = {' in effects
assert 'flag = NOX_basilich_petition_window days = 70' in effects
assert 'flag = NOX_basilich_transport_window days = 21' in effects
assert effects.index('set_country_flag = NOX_basilich_levy_issued') < effects.index('add_manpower = 1200')
waiver = decision(decisions, 'NOX_basilich_waive_levy')
assert 'flag = NOX_basilich_waiver_window days = 180' in waiver and 'NOX_basilich_waiver_honored' in waiver
assert 'add_manpower' not in waiver and 'NOX_basilich_authorize_delivery' not in waiver
audit = decision(decisions, 'NOX_basilich_audit_levy')
assert 'cost = 35' in audit and 'flag = NOX_basilich_audit_window days = 35' in audit
assert 'set_country_flag = NOX_basilich_audit_pausing' in audit and 'set_country_flag = NOX_basilich_audit_pause_used' in audit
assert daily.count('clr_country_flag = NOX_basilich_audit_pausing') == 2
countdown = read('common/on_actions/NOX_ionian_countdown.txt')
assert 'NOT = { has_country_flag = NOX_basilich_audit_pausing }' in countdown
assert 'subtract_from_variable = { var = NOX_ionian_days_left value = 1 }' in countdown
assert 'NOX_basilich_close_commission_transactions = yes' in read('common/scripted_effects/NOX_ionian_commission.txt')
assert 'NOX_basilich_close_commission_transactions = yes' in read('common/scripted_effects/NOX_ionian_independent.txt')
assert 'has_country_flag = NOX_basilich_audit_pending } clr_country_flag = NOX_basilich_audit_pending add_political_power = 35' in effects
assert 'NOX_basilich_open_home_levy = yes' in decision(decisions, 'NOX_basilich_request_home_levy')
assert 'NOX_basilich_open_nio_levy = yes' in decision(decisions, 'NIO_basilich_accept_transport')
assert 'set_country_flag = NIO_basilich_transport_consented' in decision(decisions, 'NIO_basilich_accept_transport')
assert 'set_country_flag = NIO_basilich_transport_consented' not in decision(decisions, 'NIO_basilich_refuse_transport')
enforce = decision(decisions, 'NOX_basilich_enforce_levy')
assert 'NOX_basilich_levy_coercive' in enforce and 'add_stability = -0.04' in enforce
assert 'NOX_basilich_audit_pending' in daily and 'add_political_power = 35' in daily
assert 'NIO = { add_manpower = 1200 }' in daily and 'NOX_basilich_transport_pending' in daily
assert 'on_state_control_changed' in daily and 'set_country_flag = NOX_basilich_levy_site_interrupted' in daily
assert 'has_country_flag = NOX_basilich_consent_window } } NOX = { clr_country_flag = NOX_basilich_consent_window' in daily
request = decision(decisions, 'NOX_basilich_request_nio_consent')
assert request.index('set_country_flag = { flag = NOX_basilich_consent_window days = 14 }') < request.index('country_event = { id = nox_basilich_consent.1 }')
assert request.count('NOT = { has_country_flag = NOX_basilich_waiver_window }') == 2
assert 'NOT = { has_country_flag = NOX_basilich_levy_site_interrupted }' in read('common/scripted_triggers/NOX_basilich_levy.txt')
assert 'has_country_flag = NOX_basilich_commission_active\n NOX_basilich_predispatch = yes' in read('common/scripted_triggers/NOX_basilich_levy.txt')
assert 'has_country_flag = NOX_basilich_transport_pending OR = { has_country_flag = NOX_basilich_levy_site_interrupted' in daily
assert 'NOX_basilich_waiver_honored' in read('common/scripted_triggers/NOX_charter_contributors.txt')
print('Basilich commission, consent and levy source checks pass; native timing remains unverified.')
