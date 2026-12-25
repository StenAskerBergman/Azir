"""Check local carrier and patron-fund eligibility, not native timing."""
from check_nox_baseline import read, decision, block

src = read('common/decisions/NIO_politics.txt')
lease = decision(src, 'NIO_lease_civilian_carriers')
assert 'fire_only_once = no' in lease and 'flag = NIO_carrier_lease_cooldown days = 120' in lease
for part in (block(lease, r'available\s*=\s*\{'), block(lease, r'complete_effect\s*=\s*\{')):
    assert 'NIO_coast_government = yes' in part
    assert 'capital_scope = { is_owned_and_controlled_by = ROOT }' in part
    for state in (68, 69, 70):
        assert f'{state} = {{ is_owned_and_controlled_by = ROOT }}' in part
assert 'add_political_power = 35' in lease and 'amount = 10' in lease
patron = decision(src, 'NIO_use_patron_funds')
assert patron.count('NOT = { has_completed_focus = NIO_limit_the_countersignature }') >= 3
assert 'add_political_power = 55' in patron and 'add_stability = -0.035' in patron
assert 'NOT = { has_country_flag = NIO_patron_funds_drawn }' in patron
print('NIO carrier and patron funding guards pass source checks; native timing remains unverified.')
