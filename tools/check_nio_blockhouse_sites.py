from pathlib import Path
from check_nox_baseline import decision, focus

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

d = read('common/decisions/NIO_blockhouse_sites.txt')
t = read('common/scripted_triggers/NIO_blockhouse_sites.txt')
e = read('common/scripted_effects/NIO_blockhouse_sites.txt')
h = read('common/on_actions/NIO_blockhouse_sites.txt')
for state, province in ((68, 1215), (69, 6978), (70, 7103)):
    pick = decision(d, f'NIO_choose_blockhouse_{state}')
    assert pick.count('is_subject_of = NOX') == 2
    assert f'province = {province} size > 1' in pick and f'province = {province} size > 1' in t
    assert pick.count(f'controls_province = {province}') == 2
    assert f'controls_province = {province}' in t
    assert f'has_country_flag = NIO_blockhouse_site_{state}' in e
    assert f'type = coastal_bunker level = 2 province = {province}' in e
    assert f'clr_country_flag = NIO_blockhouse_site_{state}' in h
assert 'NOT = { is_subject_of = NOX }' in read('common/on_actions/NIO_permanent_station.txt')
assert 'dig_in_speed_factor = 0.05' in read('common/ideas/NIO_permanent_station.txt')
assert d.count('include_constructions = yes') == 6
assert t.count('include_constructions = yes') == 3
for modifier in ('industrial_capacity_factory = 0.1', 'political_power_factor = -0.05'):
    assert modifier in read('common/ideas/NIO_commissariat_expansion.txt')
    assert modifier in read('common/ideas/NIO_permanent_station.txt')
tree = read('common/national_focus/NIO_politics.txt')
blockhouses = focus(tree, 'NIO_coastal_blockhouses')
station = focus(tree, 'NIO_permanent_station')
assert 'prerequisite = { focus = NIO_station_pay }' in blockhouses
assert 'NIO_blockhouse_site_valid = yes' in blockhouses and 'NIO_blockhouse_site_complete = yes' in blockhouses
assert 'prerequisite = { focus = NIO_coastal_blockhouses }' in station
assert 'remove_idea = NIO_commissariat_reformed add_idea = NIO_commissariat_station' in station
for node in (blockhouses, station):
    assert 'is_subject_of = NOX' in node and 'cancel_if_invalid = yes' in node
print('NIO blockhouse and focus source checks pass; native capacity and timing unverified.')
