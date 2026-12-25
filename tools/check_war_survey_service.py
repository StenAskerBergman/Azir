from pathlib import Path
from check_nox_baseline import decision

text = Path('common/decisions/WAR_survey_service.txt').read_text(encoding='utf-8-sig')
survey = decision(text, 'WAR_complete_imperial_survey')
for term in ('days_remove = 35', 'fire_only_once = no', 'NOX_warmason_contract_valid = yes', 'cancel_trigger', 'WAR_imperial_survey_active', 'WAR_imperial_survey_paid', 'add_political_power = 15'):
    assert term in survey
assert survey.index('set_country_flag = WAR_imperial_survey_paid') < survey.index('add_political_power = 15')
assert 'add_tech_bonus = { name = WAR_survey_construction bonus = 0.25 uses = 1 category = construction_category }' in survey
assert 'NOX = { clr_country_flag = NOX_warmason_survey_escrow_20 add_tech_bonus = { name = NOX_warmason_survey_construction bonus = 0.25 uses = 1 category = construction_category } }' in survey
assert survey.index('set_country_flag = WAR_imperial_survey_paid') < survey.index('add_tech_bonus')
assert 'add_building_construction' not in survey
print('Warmason survey service source checks pass; interruption and delivery timing need native verification.')
