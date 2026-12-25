from pathlib import Path
from check_nox_baseline import event,read
s=event(read('events/NOX_baseline_contracts.txt'),'nox_baseline_contracts.1')
assert s.count('set_country_flag = NOX_baseline_survey_managed') == 2
v=read('common/scripted_triggers/NOX_warmason_contract_lifecycle.txt')
from check_nox_baseline import decision
offer=decision(read('common/decisions/NOX_baseline_contracts.txt'),'NOX_baseline_offer_warmason')
assert offer.count('NOX_warmason_offer_start_valid = yes') == 2
assert 'else = { add_political_power = 20 }' in offer
assert 'set_country_flag = NOX_warmason_survey_escrow_20' in offer
assert 'NOX_warmason_refund_survey_escrow = yes' in read('common/on_actions/NOX_baseline_contracts.txt')
for t in ('NOX_baseline_survey_open','NOX_baseline_survey_closed','NOX_baseline_survey_offered','NOX_baseline_survey_pending'):
 assert t in v
for tag in ('NOX','WAR'):
 assert tag+' = { exists = yes has_capitulated = no has_country_flag = NOX_baseline_survey_active' in v
 assert 'capital_scope = { is_controlled_by = '+tag+' }' in v
assert 'NOT = { has_war_with = WAR }' in v
f=read('common/scripted_effects/NOX_warmason_contract_lifecycle.txt')
assert 'NOT = { NOX_warmason_contract_valid = yes }' in f
for tag in ('NOX','WAR'):
 assert tag+' = { exists = yes has_country_flag = NOX_baseline_survey_managed }' in f
assert f.count('remove_ideas = NOX_baseline_survey_contract')==2
assert f.count('clr_country_flag = NOX_baseline_survey_managed')==2
assert 'is_subject_of' not in v
print('Warmason continuing-capacity source checks pass; native timing and migration untested.')
