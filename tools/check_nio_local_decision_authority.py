"""Validate the three local payments against the current NIO government."""
from check_nox_baseline import read, block

text = read('common/decisions/NIO_politics.txt')
for name, price, flag in (
    ('NIO_displaced_harbor_households', 25, 'NIO_displaced_households_aided'),
    ('NIO_open_reserve_register', 30, 'NIO_reserve_register_used'),
    ('NIO_compensate_garrison_requisitions', 35, 'NIO_requisitions_compensated'),
):
    item = block(text, rf'\b{name}\s*=\s*\{{')
    assert item.count('NIO_coast_government = yes') == 2
    assert item.count('capital_scope = { is_owned_and_controlled_by = ROOT }') == 2
    assert f'NOT = {{ has_country_flag = {flag} }}' in item
    assert f'else = {{ add_political_power = {price} }}' in item
    assert 'fire_only_once = no' in item
print('NIO local decision authority and stale-payment source checks pass; native timing is unverified.')
hearing = block(text, r'\bNIO_faelor_harbor_hearing\s*=\s*\{')
assert hearing.count('NIO_coast_government = yes') == 2
assert 'else = { add_political_power = 25 }' in hearing
event = block(read('events/NIO_politics.txt'), r'country_event\s*=\s*\{\s*id\s*=\s*niopolitics\.3')
assert event.count('NIO_coast_government = yes') == 3
