"""Check source guards for observed emergency stability; no native timing claim."""
from check_nox_baseline import read
s = read('common/on_actions/NOX_emergency_stability_evidence.txt')
for term in ('NOX_baseline_commission_was_approved', 'NOX_emergency_managed_payroll_authority = yes', 'has_stability < 0.5', 'NOX_emergency_stability_observing', 'flag = NOX_emergency_stability_window days = 90', 'NOX_emergency_stability_threat_resolved'):
    assert term in s
assert s.count('clr_country_flag = NOX_emergency_stability_observing') == 2
print('Emergency stability evidence source checks pass; native timing is unverified.')
