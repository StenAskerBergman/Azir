from pathlib import Path
from check_nox_baseline import read,block,decision
s=read('common/scripted_effects/NOX_trifarix_effects.txt')
refresh=block(s,r'^NOX_trifarix_refresh\s*=\s*\{')
assert 'NOX_trifarix_mechanic_active = yes' in refresh and 'NOX_trifarix_remove_tiers = yes' in refresh and 'NOX_trifarix_refresh_balance = yes' in refresh
clear=block(s,r'^NOX_trifarix_remove_tiers\s*=\s*\{')
for idea in ('NOX_principle_of_might','NOX_unyielding_might','NOX_overwhelming_might','NOX_the_invincible_hand','NOX_principle_of_vision','NOX_unclouded_vision','NOX_unrivalled_vision','NOX_the_all_seeing_eye','NOX_principle_of_guile','NOX_unseen_guile','NOX_unfathomable_guile','NOX_the_unseen_blade'):
 assert 'remove_ideas = '+idea in clear
bal=block(s,r'^NOX_trifarix_refresh_balance\s*=\s*\{')
for idea in ('NOX_three_pillars_of_strength','NOX_empire_of_iron','NOX_empire_of_ambition','NOX_empire_of_shadows','NOX_fractured_trifarix','NOX_noxus_ascendant'):
 assert 'remove_ideas = '+idea in bal
institution=block(s,r'^NOX_trifarix_record_institution\s*=\s*\{')
for term in ('NOX_institution_recorded','NOX_trifarix_council_governs = yes','NOX_institution_council','NOX_institution_outside'): assert term in institution
check=block(s,r'^NOX_trifarix_check_council\s*=\s*\{')
for term in ('NOX_trifarix_record_institution = yes','NOX_institution_migrating','set_country_flag = NOX_institution_outside','has_country_flag = NOX_institution_restore_authorized','clr_country_flag = NOX_institution_restore_authorized','NOX_trifarix_refresh = yes','NOX_trifarix_might_invested days = 180','NOX_trifarix_vision_invested days = 180','NOX_trifarix_guile_invested days = 180'): assert term in check
assert check.index('NOX_trifarix_spend_inactive_milestones = yes') < check.index('clr_country_flag = NOX_trifarix_abolished')
d=decision(read('common/decisions/NOX_institution_declaration.txt'),'NOX_declare_council_authority')
for term in ('NOX_institution_outside','NOX_trifarix_abolished','NOX_trifarix_council_governs = yes','has_capitulated = no','is_subject = no','capital_scope = { is_controlled_by = ROOT }','NOX_institution_restore_authorized','NOX_trifarix_check_council = yes'): assert term in d
h=read('common/on_actions/NOX_trifarix_on_actions.txt')
assert 'NOT = { has_country_flag = NOX_institution_recorded }' in h and 'NOX_trifarix_remove_tiers = yes NOX_trifarix_refresh_balance = yes' in h
puppet=block(h,r'\bon_puppet\s*=\s*\{')
for term in ('tag = NOX has_country_flag = NOX_institution_subject_state_recorded has_country_flag = NOX_institution_observed_independent','NOX_trifarix_suspend_for_subjection = yes','clr_country_flag = NOX_institution_observed_independent','FROM = {'):
 assert term in puppet,term
assert puppet.index('NOX_trifarix_suspend_for_subjection = yes') < puppet.index('FROM = {')
observe=block(s,r'^NOX_trifarix_observe_subjection\s*=\s*\{')
for term in ('NOT = { has_country_flag = NOX_institution_subject_state_recorded }','set_country_flag = NOX_institution_subject_state_recorded','is_subject = no','set_country_flag = NOX_institution_observed_independent','is_subject = yes','NOX_trifarix_suspend_for_subjection = yes','clr_country_flag = NOX_institution_observed_independent'): assert term in observe
suspend=block(s,r'^NOX_trifarix_suspend_for_subjection\s*=\s*\{')
for term in ('NOX_trifarix_award_active_milestones = yes','set_country_flag = NOX_trifarix_abolished','clr_country_flag = NOX_institution_council','clr_country_flag = NOX_institution_restore_authorized','set_country_flag = NOX_institution_outside','NOX_trifarix_refresh = yes'): assert term in suspend
assert h.count('NOX_trifarix_observe_subjection = yes') >= 2
# Model the two observation cases separately: initial legacy state is not a
# transition, while a later observed loss of independence is.
def observe_model(recorded, was_independent, subject, suspended):
 if not recorded:
  return True, not subject, suspended
 if was_independent and subject:
  return True, False, True
 if not subject and not was_independent:
  return True, True, suspended
 return recorded, was_independent, suspended
assert observe_model(False, False, True, False) == (True, False, False)
assert observe_model(False, False, False, False) == (True, True, False)
assert observe_model(True, True, True, False) == (True, False, True)
assert observe_model(True, False, False, True) == (True, True, True)
print('Nox institution transition source checks pass; native migration and timing untested.')
