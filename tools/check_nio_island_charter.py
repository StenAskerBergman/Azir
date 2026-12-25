"""Check observed peace, claims snapshot and one-time island charter in source."""
from check_nox_baseline import read, decision, block

triggers = read('common/scripted_triggers/NIO_island_charter.txt')
observation = block(triggers, r'NIO_island_charter_observation_valid\s*=\s*\{')
for term in ('is_subject = no', 'has_war = no', 'has_capitulated = no', 'NIO_reunification_first_transfer', '69 = { is_owned_and_controlled_by = ROOT }'):
    assert term in observation
adoption = block(triggers, r'NIO_island_charter_adoption_valid\s*=\s*\{')
for term in ('NIO_island_charter_observation_valid', 'NIO_household_registry_present', 'NIO_island_charter_peace_complete', 'NIO_island_charter_adopted'):
    assert term in adoption
hooks = read('common/on_actions/NIO_island_charter.txt')
assert 'flag = NIO_island_charter_peace_wait days = 90' in hooks
assert 'NOT = { NIO_island_charter_observation_valid = yes }' in hooks
for hook in ('on_war', 'on_state_control_changed'):
    h = block(hooks, rf'{hook}\s*=\s*\{{')
    for flag in ('NIO_island_charter_observing', 'NIO_island_charter_peace_wait', 'NIO_island_charter_peace_complete'):
        assert f'clr_country_flag = {flag}' in h
item = decision(read('common/decisions/NIO_island_charter.txt'), 'NIO_adopt_island_charter')
assert item.count('NIO_island_charter_adoption_valid = yes') == 2
assert 'cost = 25' in item and 'add_political_power = 25' in item
assert 'fire_only_once = no' in item and 'set_country_flag = NIO_island_charter_adopted' in item and 'add_stability = 0.03' in item
for state in (68, 70):
    assert f'{state} = {{ is_claimed_by = ROOT }}' in item
    assert f'NIO_island_charter_claim_{state}_recorded' in item
assert 'every_state = {' in item and 'is_claimed_by = ROOT' in item and 'is_core_of = ROOT' in item
assert 'set_state_flag = NIO_island_charter_claim_recorded' in item
assert 'set_state_flag = NIO_island_charter_core_recorded' in item
assert 'remove_claim' not in item and 'transfer_state' not in item
review = decision(read('common/decisions/NIO_island_charter.txt'), 'NIO_review_island_charter_rights')
assert 'target_array = global.states' in review and 'state_target = yes' in review
assert 'NIO_island_charter_claim_recorded' in review and 'NIO_island_charter_core_recorded' in review
loc = read('localisation/english/NIO_island_charter_l_english.yml')
assert 'NIO_adopt_island_charter_desc:' in loc and 'NIO_island_charter_claims_tt:' in loc
assert 'NIO_review_island_charter_rights_desc:' in loc
print('Island charter observation and claims record pass source checks; native hooks and flag expiry are unverified.')
