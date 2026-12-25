"""Trace the restored-commission ending's evidence and mutually exclusive reward."""
from check_nox_baseline import read

trigger = read('common/scripted_triggers/NOX_emergency_ending.txt')
decision = read('common/decisions/NOX_emergency_ending.txt')
idea = read('common/ideas/NOX_emergency_ending.txt')
for term in ('NOX_baseline_commission_was_approved', 'NOX_unity_emergency_restoration_recorded', 'NOX_emergency_home_payroll_paid', 'NOX_emergency_home_reserve_released', 'NOX_emergency_stability_threat_resolved', 'NOX_emergency_defensive_threat_resolved', 'NOX_basilich_claim_settled', 'NOX_noxus_will_rise'):
    assert term in trigger
assert 'NOT = { has_country_flag = NOX_home_reserve_assigned }' in trigger
assert 'NOX_emergency_restored_ending_ready = yes' in decision
assert 'swap_ideas = { remove_idea = noxianStrength add_idea = NOX_army_accepts_limits }' in decision
assert 'stability_factor = 0.05' in idea and 'experience_gain_army_factor = 0.05' in idea
for text in (trigger, decision, idea):
    assert text.count('{') == text.count('}')
print('Restored emergency ending source checks pass; normal progression and native timing remain unverified.')
