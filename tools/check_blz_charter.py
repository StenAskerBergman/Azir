"""Check the Bel'zhun focus and charter source paths, not native execution."""
from check_nox_baseline import read, focus, decision

tree = read('common/national_focus/BLZ_port_tree.txt')
for root in ('industrial_effort', 'army_effort', 'aviation_effort', 'naval_effort', 'political_effort'):
    assert f'shared_focus = {root}' in tree
for name in ('BLZ_open_port_books', 'BLZ_barrels_wells', 'BLZ_hearing_in_the_bells'):
    assert 'cost = 5' in focus(tree, name)
src = read('common/decisions/BLZ_charter_offer.txt')
offer = decision(src, 'BLZ_propose_charter')
for term in ('BLZ_charter_authority_recorded', 'BLZ_charter_was_independent', 'BLZ_charter_was_subject', 'save_global_event_target_as = BLZ_charter_overlord'):
    assert term in offer
assert 'cost = 25' in offer and 'days = 30' in offer and 'add_political_power = 25' in offer
assert offer.count('NOT = { has_country_flag = BLZ_charter_agreed }') >= 3
assert offer.count('NOT = { has_country_flag = BLZ_charter_local }') >= 3
assert 'set_country_flag = BLZ_port_accounts_open' in focus(tree, 'BLZ_open_port_books')
for name, flag in (('NOX_accept_blz_charter','BLZ_charter_agreed'),('NOX_refuse_blz_charter','BLZ_charter_refused')):
    item = decision(src, name)
    assert item.count('BLZ_charter_recorded_authority_valid = yes') == 2
    assert 'BLZ_charter_window' in item and 'BLZ_charter_participants_valid' in item
    assert f'set_country_flag = {flag}' in item
local = decision(src, 'BLZ_fund_local_charter')
assert 'BLZ_charter_expired' in local and 'BLZ_charter_refused' in local and 'add_political_power = 15' in local
assert 'set_autonomy' not in src and 'puppet =' not in src
counter = decision(src, 'NOX_counter_blz_charter')
assert 'BLZ_charter_counter_pending' in counter and 'days = 30' in counter
accept = decision(src, 'BLZ_accept_charter_counter')
assert 'BLZ_administration_accounts_published' in accept and 'cost = 0' in accept
assert 'set_country_flag = BLZ_charter_agreed' in accept
assert 'set_country_flag = BLZ_charter_refused' in decision(src, 'BLZ_refuse_charter_counter')
assert 'BLZ_charter_counter_pending' in read('common/on_actions/BLZ_charter_offer.txt')
assert 'NOT = { BLZ_charter_recorded_authority_valid = yes }' in read('common/on_actions/BLZ_charter_offer.txt')
assert 'is_subject_of = event_target:BLZ_charter_overlord' in read('common/scripted_triggers/BLZ_charter_offer.txt')
for name in ('BLZ_local_hearings', 'BLZ_appointed_council'):
    item = decision(read('common/decisions/NOX_local_baseline_decisions.txt'), name)
    assert item.count('NOT = { has_country_flag = BLZ_representation_settled }') >= 3
    assert 'add_political_power = 30' in item
assert 'add_ideas = BLZ_two_sides_of_port' in read("history/countries/BLZ - Bel'zhun.txt")
idea = read('common/ideas/BLZ_port_baseline.txt')
assert 'stability_factor = -0.05' in idea and 'production_speed_infrastructure_factor = 0.05' in idea
for name in ('NOX_accept_blz_charter', 'BLZ_accept_charter_counter', 'BLZ_fund_local_charter'):
    assert 'remove_ideas = BLZ_two_sides_of_port' in decision(src, name)
assert 'remove_ideas = SHU_noxian_colony' not in src and 'remove_ideas = SHU_suns_of_belzhun' not in src
print('Belzhun focus and charter source checks pass; native timing remains unverified.')
