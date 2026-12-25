from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

decisions = read('common/decisions/NOX_charter_personal_terms.txt')
swain = decision(decisions, 'NOX_charter_negotiate_swain_withdrawal')
darius = decision(decisions, 'NOX_charter_record_darius_service')
assert swain.count('NOX_charter_vision_live = yes') == 2
for term in ('NOX_charter_personal_terms_context = yes', 'NOX_charter_waiver_valid = yes', 'has_country_flag = NOX_charter_payroll_paid'):
    assert darius.count(term) == 2
triggers = read('common/scripted_triggers/NOX_charter_personal_terms.txt')
for term in ('NOX_charter_reservation_valid = yes', 'is_subject = no', 'has_country_flag = NOX_charter_swain_withdrawal_terms', 'has_country_flag = NOX_charter_darius_service_terms'):
    assert term in triggers
effect = read('common/scripted_effects/NOX_charter_chamber.txt')
for term in ('NOX_charter_personal_terms_ready = yes', 'is_character = swainn is_army_chief = yes', 'NOX_charter_swain_army_chief_receipt', 'deactivate_advisor = swainn', 'promote_character = { character = NOX_chamber_of_stewards ideology = oligarchy_ideology }', 'NOX_trifarix_check_council = yes'):
    assert term in effect
for forbidden in ('retire_character = swainn', 'swainn = { remove_unit_leader_role', 'set_nationality'):
    assert forbidden not in effect
assert effect.index('promote_character =') < effect.index('has_country_leader = { character = NOX_chamber_of_stewards ruling_only = yes }') < effect.index('clr_country_flag = NOX_charter_reserved')
assert 'darius = { remove_unit_leader_role = yes }' in effect
snapshot = effect.split('clr_country_flag = NOX_charter_current_refusal', 1)[1].split('NOX_charter_prepare_darius_adviser = yes', 1)[0]
assert 'NOT = { NOX_charter_personal_terms_ready = yes } NOX_charter_retry_valid = yes has_country_flag = NOX_charter_retry_refusal' in snapshot
assert 'NOX_charter_personal_terms_ready = yes } clr_country_flag = NOX_charter_retry_refusal' in snapshot
assert 'limit = { has_country_flag = NOX_charter_current_refusal } set_country_flag = NOX_charter_darius_refused_oath' in effect
assert effect.index('set_country_flag = NOX_charter_signatory_war') < effect.index('id = nox_charter_signatories.1')
retry = read('common/scripted_triggers/NOX_charter_retry.txt')
for term in ('has_country_flag = NOX_charter_handover_retry', 'has_country_flag = NOX_charter_window', 'NOX_charter_majority = yes', 'NOX_charter_waiver_valid = yes', 'NOX_charter_retry_refusal', 'NOX_charter_payroll_paid'):
    assert term in retry
focus = read('common/national_focus/NOX_noxus_focus.txt')
assert 'set_country_flag = NOX_charter_handover_unfinished' in focus
assert 'clr_country_flag = NOX_charter_handover_unfinished' in effect
assert 'has_country_flag = NOX_charter_handover_unfinished NOT = { has_country_flag = NOX_charter_chamber_installed }' in read('common/scripted_triggers/NOX_charter_hearing.txt')
renewed = decision(read('common/decisions/NOX_charter_retry.txt'), 'NOX_charter_complete_renewed_handover')
assert 'NOX_charter_personal_terms_ready = yes' in renewed and 'NOX_charter_install_chamber = yes' in renewed
assert effect.index('NOX_charter_prepare_darius_adviser = yes') < effect.index('promote_character =')
close = read('common/scripted_effects/NOX_charter_hearing.txt').split('NOX_charter_call = {', 1)[0]
assert 'clr_country_flag = NOX_charter_handover_retry' in close
assert 'clr_country_flag = NOX_charter_retry_refusal' in close
assert 'clr_country_flag = NOX_charter_handover_unfinished' not in close
assert effect.index('NOX_charter_personal_terms_ready = yes NOX_charter_retry_valid = yes') < effect.index('clr_country_flag = NOX_charter_reserved')
for province in ('del', 'war'):
    assert f'has_country_flag = NOX_charter_{province}_waiver_signed has_country_flag = NOX_baseline_{province}_delegate' in effect
cleanup = read('common/scripted_effects/NOX_baseline_votes.txt')
assert 'has_idea = NOX_baseline_charter_of_obligations NOT = { NOX_charter_chamber_governs = yes }' in cleanup
on_daily = read('common/on_actions/NOX_charter_personal_terms.txt')
assert 'NOT = { NOX_charter_personal_terms_context = yes }' in on_daily
assert 'clr_country_flag = NOX_charter_swain_withdrawal_terms' in on_daily
assert 'clr_country_flag = NOX_charter_darius_service_terms' in on_daily
assert 'GFX_portrait_generic_europe_male_04' in read('common/characters/NOX_chamber_of_stewards.txt')
swain_character = read('common/characters/NOX_restored_swain.txt')
assert 'NOT = { has_country_flag = NOX_emergency_chair_active }' in swain_character
assert 'NOX_charter_chamber_governs = yes' in swain_character
assert 'field_marshal = {' in swain_character
print('Charter chamber source checks pass; integration and native behavior need separate verification.')
