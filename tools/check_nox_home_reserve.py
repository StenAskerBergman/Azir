"""Source checks for the emergency home-reserve candidate workflow."""
from check_nox_baseline import read, focus

triggers = read('common/scripted_triggers/NOX_home_reserve.txt')
effects = read('common/scripted_effects/NOX_home_reserve.txt')
decisions = read('common/decisions/NOX_home_reserve.txt')
daily = read('common/on_actions/NOX_home_reserve.txt')
loc = read('localisation/english/NOX_home_reserve_l_english.yml')
assert triggers.count('num_divisions > 5') == 3
assert 'NOX_home_reserve_ionian_valid' in triggers
assert 'NOX_ionian_preparation_selected_port_valid = yes' in triggers
assert 'NOX_home_reserve_ionian_war_observed' in daily
assert 'NOX_home_reserve_cancel_ionian' in decisions
assert 'has_character_flag = NOX_home_reserve_commander' in triggers
assert 'is_subject = no' in triggers and 'capital_scope = { is_controlled_by = ROOT }' in triggers
assert 'NOT = { has_completed_focus = NOX_baseline_soldiers_leave }' in triggers
assert 'has_country_flag = NOX_ionian_reserve_enabled NOX_ionian_preparation_common = yes' in triggers
access = read('common/on_actions/NOX_ionian_reserve_access.txt')
assert 'has_country_flag = NIO_charter_war_pending NIO_charter_war_eligible = yes' in access
assert 'clr_country_flag = NOX_ionian_reserve_enabled' in access
assert 'ROOT.NOX_home_reserve_candidate_person = THIS' in effects
assert 'ROOT.NOX_home_reserve_assigned_person = THIS' in decisions
assert 'NOX_home_reserve_seen' in effects and 'NOT = { any_army_leader' in effects
assert 'add_command_power = -10' in decisions
assert 'NOT = { NOX_home_reserve_emergency_valid = yes }' in daily
standards = focus(read('common/national_focus/NOX_noxus_focus.txt'), 'NOX_baseline_soldiers_leave')
assert standards.count('NOX_home_reserve_emergency_valid = yes') == 2
assert 'cancel_if_invalid = yes' in standards
assert 'NOX_home_reserve_release = yes set_country_flag = NOX_emergency_home_reserve_released add_stability = 0.05' in standards
assert standards.count('NOT = { has_country_flag = NOX_baseline_commission_was_approved }') == 2
assert 'add_stability = 0.02' in standards  # Preserve an unmarked legacy spirit's original reward.
for name in ('NOX_home_reserve_review_commanders', 'NOX_home_reserve_next_commander', 'NOX_home_reserve_assign_commander'):
    assert name in decisions and name in loc
for text in (triggers, effects, decisions, daily):
    assert text.count('{') == text.count('}')
print('Home-reserve and focus integration source checks pass; native behavior remains unverified.')
