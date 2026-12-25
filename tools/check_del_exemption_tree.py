"""DEL survey source checks, not native execution."""
from check_nox_baseline import read, focus, decision
tree = read('common/national_focus/DEL_accounts_tree.txt')
for root in ('industrial_effort', 'army_effort', 'aviation_effort', 'naval_effort', 'political_effort'):
    assert f'shared_focus = {root}' in tree
assert 'add_political_power = 20' in focus(tree, 'DEL_inspect_mine_accounts')
end = focus(tree, 'DEL_local_settlement')
assert end.count('add_timed_idea = { idea = DEL_exemption_roads days = 180 }') == 2
assert 'DEL_exemption_signed_valid = yes' in end and 'add_political_power = 15' in end
assert 'DEL_exemption_local_fallback' in end and 'DEL_exemption_local_settled' in end
source = read('common/decisions/DEL_exemption_contract.txt')
for name in ('DEL_offer_exemption', 'DEL_accept_exemption_counter', 'DEL_refuse_exemption_counter', 'NOX_accept_del_exemption', 'NOX_counter_del_exemption', 'NOX_refuse_del_exemption'):
    assert 'DEL_exemption_participants_valid = yes' in decision(source, name)
assert 'cost = 0' in decision(source, 'DEL_accept_exemption_counter')
assert 'NOX_del_exemption_honored' not in decision(source, 'DEL_accept_exemption_counter')
assert 'NOX_del_exemption_honored' not in decision(source, 'NOX_accept_del_exemption')
assert 'NOX = { set_country_flag = NOX_del_exemption_honored' in focus(tree, 'DEL_local_settlement')
assert 'DEL_exemption_counter_pending' in decision(source, 'NOX_counter_del_exemption')
offer = decision(source, 'DEL_offer_exemption')
assert 'clr_country_flag = DEL_exemption_expired' in offer and 'NOT = { has_country_flag = DEL_exemption_local_fallback }' in offer
assert offer.count('NOT = { has_completed_focus = DEL_local_settlement }') >= 2
assert offer.count('NOT = { has_country_flag = DEL_exemption_refused }') >= 2
for name in ('DEL_exemption_choose_local_after_silence', 'DEL_exemption_choose_local_without_nox'):
    local = decision(source, name)
    assert 'set_country_flag = DEL_exemption_local_fallback' in local
    assert 'NOT = { has_country_flag = DEL_exemption_pending }' in local
    assert local.count('has_capitulated = no') >= 2 and local.count('capital_scope = { is_owned_and_controlled_by = ROOT }') >= 2
    assert 'set_country_flag = DEL_exemption_refused' not in local and 'NOX_del_exemption_honored' not in local
assert 'production_speed_infrastructure_factor = 0.03' in read('common/ideas/DEL_exemption_contract.txt')
assert 'DEL_exemption_expired' in read('common/on_actions/DEL_exemption_contract.txt')
assert 'on_daily_NOX' in read('common/on_actions/DEL_exemption_contract.txt')
assert 'remove_ideas = DEL_exemption_roads' in read('common/on_actions/DEL_exemption_contract.txt')
print('Delverhold focus and negotiation source checks pass; native timing unverified.')
