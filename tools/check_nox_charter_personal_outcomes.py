from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

triggers = read('common/scripted_triggers/NOX_charter_personal_terms.txt')
assert 'has_country_flag = NOX_charter_darius_service_terms has_country_flag = NOX_charter_payroll_paid' in triggers
assert 'has_country_flag = NOX_charter_darius_refusal_terms has_country_flag = NOX_charter_payroll_deferred NOT = { has_country_flag = NOX_charter_payroll_window } NOT = { has_country_flag = NOX_charter_payroll_paid }' in triggers
decisions = read('common/decisions/NOX_charter_personal_terms.txt')
refusal = decision(decisions, 'NOX_charter_record_darius_refusal')
assert refusal.count('NOX_charter_personal_terms_context = yes') == 2
assert refusal.count('NOT = { has_country_flag = NOX_charter_payroll_window }') == 2
assert refusal.count('NOT = { has_country_flag = NOX_charter_payroll_paid }') == 2
assert 'clr_country_flag = NOX_charter_darius_service_terms set_country_flag = NOX_charter_darius_refusal_terms' in refusal
service = decision(decisions, 'NOX_charter_record_darius_service')
assert 'clr_country_flag = NOX_charter_darius_refusal_terms set_country_flag = NOX_charter_darius_service_terms' in service
daily = read('common/on_actions/NOX_charter_personal_terms.txt')
assert daily.count('clr_country_flag = NOX_charter_darius_refusal_terms') == 2
assert 'has_country_flag = NOX_charter_payroll_paid NOT = { has_country_flag = NOX_charter_payroll_deferred }' in daily
print('Charter personal outcomes source checks passed; handover and native behavior need separate verification.')
