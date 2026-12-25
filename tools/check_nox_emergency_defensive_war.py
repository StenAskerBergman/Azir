"""Check the managed defensive-war receipt without claiming native war timing."""
from check_nox_baseline import read

text = read('common/on_actions/NOX_emergency_defensive_war.txt')
assert text.count('set_country_flag = NOX_emergency_defensive_threat_resolved') == 1
assert 'has_country_flag = NOX_baseline_commission_was_approved' in text
assert 'has_defensive_war = yes' in text
assert 'has_country_flag = NOX_emergency_defensive_war_observed has_war = no' in text
assert 'is_subject = yes NOT = { NOX_emergency_managed_payroll_authority = yes }' in text
assert 'clr_country_flag = NOX_emergency_defensive_war_observed' in text
print('Emergency defensive-war source receipt passes; engine timing and save/reload are unverified.')
