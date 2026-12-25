"""Check actual government gates for Unity; native focus timing is unverified."""
from check_nox_baseline import read, focus

item = focus(read('common/national_focus/NOX_noxus_focus.txt'), 'NOX_focus_on_unity')
assert 'prerequisite = { focus = NOX_convene_the_trifarix }' in item
for legacy in ('NOX_the_trifarian_legion', 'NOX_stewards_of_the_provinces', 'NOX_the_black_rose_question'):
    assert legacy not in item
assert item.count('NOX_unity_mandate_valid = yes') == 2
assert 'cancel_if_invalid = yes' in item
for term in ('noxianStrength', 'NOX_trifarix_gain_might_5', 'NOX_trifarix_gain_vision_5', 'NOX_trifarix_gain_guile_5'):
    assert term in item
trigger = read('common/scripted_triggers/NOX_unity_authority.txt')
for term in ('NOX_charter_chamber_governs = yes', 'NOX_a_council_that_endures', 'NOX_emergency_civilian_restored', 'NOX_unity_emergency_restoration_recorded', 'NOX_acting_secretariat', 'NOX_trifarix_council_governs = yes'):
    assert term in trigger
assert 'NOX_baseline_sealed_cabinet' not in trigger
caretaker = read('common/scripted_effects/NOX_emergency_caretaker.txt')
assert 'has_country_flag = NOX_baseline_commission_was_approved } set_country_flag = NOX_unity_emergency_restoration_recorded' in caretaker
transitions = read('common/scripted_effects/NOX_trifarix_effects.txt')
assert transitions.count('clr_country_flag = NOX_unity_emergency_restoration_recorded') == 2
reaffirm = read('common/decisions/NOX_emergency_hearing.txt')
assert 'NOX_unity_reaffirm_civilian_mandate = {' in reaffirm
assert reaffirm.count('NOX_unity_reaffirmation_available = yes') == 2
assert 'NOT = { NOX_unity_reaffirmation_available = yes } } clr_country_flag = NOX_unity_emergency_restoration_recorded' in read('common/on_actions/NOX_emergency_hearing.txt')
for term in ('has_country_flag = NOX_baseline_commission_was_approved', 'has_country_flag = NOX_emergency_civilian_restored', 'NOT = { has_country_flag = NOX_emergency_chair_active }', 'is_subject = no'):
    assert term in trigger
print('Unity mandate source gates pass; native focus and transition timing are unverified.')
