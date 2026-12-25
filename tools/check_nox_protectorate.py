"""Check temporary protectorate gates and restoration; native behavior is untested."""
from check_nox_baseline import read, decision
triggers = read('common/scripted_triggers/NOX_protectorate.txt')
decisions = read('common/decisions/NOX_protectorate.txt')
effects = read('common/scripted_effects/NOX_protectorate.txt')
actions = read('common/on_actions/NOX_protectorate.txt')
for term in ('NOX_baseline_emergency_crisis', 'NOX_trifarix_might >= 40', 'NOX_emergency_home_payroll_paid', 'NOX_emergency_losses_heard', 'NOX_emergency_independent_review_active', 'NOT = { has_ideology = oligarchy_ideology }'):
    assert term in triggers
assert 'NOX_protectorate_offer_valid = yes' in decision(decisions, 'NOX_protectorate_accept')
assert 'add_country_leader_role = { character = darius' in effects
assert 'NOX_emergency_swain_available = yes' in effects
assert 'NOX_emergency_swain_chief_receipt' in effects
assert 'remove_country_leader_role = { character = darius ideology = noxianTrifarix }' in effects
assert 'else = { clr_country_flag = NOX_institution_restore_authorized }' in effects
assert 'clr_country_flag = NOX_emergency_chair_deadline' in effects
assert 'NOX_protectorate_restore = yes' in decision(decisions, 'NOX_protectorate_return_authority')
assert 'NOX_protectorate_governs = yes' in read('common/scripted_triggers/NOX_unity_authority.txt')
assert 'NOX_emergency_ending_receipt' in triggers
for body in (triggers, decisions, effects, actions):
    assert body.count('{') == body.count('}')
print('Protectorate source gates and restoration checks pass; role transitions and timing need native verification.')
