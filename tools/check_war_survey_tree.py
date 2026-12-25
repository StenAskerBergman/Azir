"""Verify WAR tree, bilateral contract and refusal in source, not native execution."""
from check_nox_baseline import read, focus, decision, block

tree = read('common/national_focus/WAR_survey_tree.txt')
assert 'original_tag = WAR' in tree
for root in ('industrial_effort', 'army_effort', 'aviation_effort', 'naval_effort', 'political_effort'):
    assert f'shared_focus = {root}' in tree
for name in ('WAR_record_the_surveys', 'WAR_surveyors_terms', 'WAR_road_for_both_sides'):
    assert 'cost = 5' in focus(tree, name)
assert 'add_political_power = 20' in focus(tree, 'WAR_record_the_surveys')
ending = focus(tree, 'WAR_road_for_both_sides')
assert 'NOX_warmason_contract_valid = yes' in ending and 'WAR_survey_offer_refused' in ending and 'add_political_power = 15' in ending
assert 'WAR_survey_accepted_valid = yes' in ending
assert 'has_country_flag = WAR_survey_local_fallback' in ending
assert ending.count('add_timed_idea = { idea = NOX_baseline_survey_contract days = 180 }') == 2
source = read('common/decisions/WAR_survey_offer.txt')
offer = decision(source, 'WAR_offer_survey_to_nox')
assert 'cost = 25' in offer and 'days = 30' in offer and 'add_political_power = 25' in offer
assert 'NOT = { has_completed_focus = WAR_road_for_both_sides }' in offer
assert 'clr_country_flag = WAR_survey_offer_expired' in offer
local = decision(source, 'WAR_survey_local_works')
for term in ('has_country_flag = WAR_survey_offer_expired', 'NOT = { WAR_survey_offer_participants_valid = yes }', 'NOT = { has_country_flag = WAR_survey_offer_pending }', 'NOT = { has_country_flag = WAR_survey_offer_accepted }', 'set_country_flag = WAR_survey_local_fallback'):
    assert term in local
assert 'set_country_flag = WAR_survey_offer_refused' not in local
accept = decision(source, 'NOX_accept_war_survey')
refuse = decision(source, 'NOX_refuse_war_survey')
assert 'WAR_survey_offer_live = yes' in accept and 'WAR_survey_offer_live = yes' in refuse
assert 'set_country_flag = WAR_survey_offer_accepted' in accept and 'add_timed_idea' not in accept
assert 'WAR_survey_offer_refused' in refuse and 'add_timed_idea' not in refuse
assert 'WAR_survey_offer_pending' in read('common/scripted_triggers/NOX_warmason_contract_lifecycle.txt')
assert 'WAR_survey_offer_accepted' in read('common/scripted_triggers/NOX_warmason_contract_lifecycle.txt')
actions = read('common/on_actions/WAR_survey_offer.txt')
assert 'WAR_survey_offer_expired' in actions and 'add_political_power = 25' in actions
assert 'NOT = { WAR_survey_accepted_valid = yes }' in actions
loc = read('localisation/english/WAR_survey_tree_l_english.yml')
for name in ('WAR_record_the_surveys', 'WAR_surveyors_terms', 'WAR_road_for_both_sides', 'WAR_offer_survey_to_nox', 'WAR_survey_local_works', 'NOX_accept_war_survey', 'NOX_refuse_war_survey'):
    assert f'{name}:' in loc and f'{name}_desc:' in loc
print('WAR shared roots and bilateral survey source checks pass; native timing and focus layout unverified.')
