from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

s = read('common/decisions/NIO_registry_talks.txt')
opening = decision(s, 'NIO_open_registry_talks')
accept = decision(s, 'ION_accept_registry_talks')
assert 'cost = 20' in opening and 'flag = NIO_registry_talks_pending days = 30' in opening
assert opening.count('NIO_registry_talks_context = yes') == 2
assert 'NIO_registry_talks_context = yes' in accept and 'set_country_flag = NIO_registry_talks_accepted' in accept
assert 'transfer_state' not in s and 'annex_country' not in s
context = read('common/scripted_triggers/NIO_registry_talks.txt')
for term in ('NIO_civilian_registry_admissible = yes', 'NIO_ratify_separate_charter', 'NIO_sought_ionian_compact', 'ION_coast_passage_concluded', 'ION_coast_prisoners_concluded', 'ION_coast_trade_concluded'):
    assert term in context
assert 'NOT = { NIO_registry_talks_context = yes }' in read('common/on_actions/NIO_registry_talks.txt')
transfer = read('common/decisions/NIO_registry_transfer.txt')
effect = read('common/scripted_effects/NIO_registry_transfer.txt')
for state in ('68', '70'):
    assert f'NIO_registry_offer_{state}' in transfer
    assert f'ION_registry_accept_{state}' in transfer
    assert f'{state} = {{ transfer_state_to = ION }}' in effect
assert 'flag = NIO_registry_confirmation_window days = 14' in effect
assert 'NIO_registry_offer_both' in transfer and 'ION_registry_accept_both' in transfer
assert 'NIO_registry_offer_68_valid = yes NIO_registry_offer_70_valid = yes' in context
assert 'NIO_registry_talks_context = yes NIO = { has_country_flag = NIO_registry_talks_accepted }' in context
assert 'has_country_flag = NIO_sought_reunification has_country_flag = NIO_settlement_council OR = { has_completed_focus = NIO_guarantee_households has_country_flag = NIO_registry_legacy_council_invitation }' in context
assert 'flag = NIO_registry_transfer_cooldown days = 14' in read('common/on_actions/NIO_registry_talks.txt')
legacy = read('common/decisions/ION_frontier_settlement.txt')
for name in ('NIO_coast_submit_compact', 'ION_coast_adopt_compact'):
    compact = decision(legacy, name)
    for flag in ('NIO_registry_transfer_pending', 'NIO_registry_final_confirmation', 'NIO_legacy_faelor_confirmation'):
        assert compact.count('NOT = { has_country_flag = ' + flag + ' }') == 2
    assert 'add_political_power = ' + ('30' if name.startswith('NIO_') else '25') in compact
assert 'always = no' in decision(legacy, 'NIO_coast_propose_border')
assert 'NIO_legacy_faelor_confirmation' in decision(legacy, 'ION_coast_accept_faelor')
assert 'NOT = { has_country_flag = NIO_registry_transfer_pending }' in decision(legacy, 'NIO_coast_propose_faelor')
invite = decision(legacy, 'NIO_coast_take_up_the_territorial_invitation')
for term in ('has_completed_focus = NIO_guarantee_households', 'NOT = { has_country_flag = NIO_sought_ionian_compact }', 'set_country_flag = NIO_registry_legacy_council_migrated'):
    assert term in invite
daily = read('common/on_actions/NIO_registry_talks.txt')
assert 'set_country_flag = NIO_registry_legacy_council_invitation' in daily and 'NOT = { has_completed_focus = NIO_guarantee_households }' in daily
for state in ('68', '70'):
    final = decision(transfer, 'NIO_registry_confirm_last_' + state)
    assert 'annex_country = { target = NIO transfer_troops = no }' in final
    assert 'NIO_registry_offer_valid = yes' in final and f'NOT = {{ state = {state} }}' in final
print('Registry talks and individual transfer source checks pass; native timing and legacy paths need review.')
