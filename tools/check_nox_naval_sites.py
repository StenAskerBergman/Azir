"""Check selected naval-site branches and province guards, not native capacity."""
from check_nox_baseline import read, focus

tree = read('common/national_focus/NOX_noxus_focus.txt')
dalu = focus(tree, 'NOX_after_dalu_bay')
assert 'navy_experience = 25' in dalu
harbor = focus(tree, 'NOX_the_immortal_harbor')
assert '191 = { is_owned_and_controlled_by = ROOT }' in harbor
assert 'building = dockyard size > 1 include_locked = yes include_constructions = yes' in harbor
assert 'add_extra_state_shared_building_slots = 2' in harbor
assert 'type = dockyard level = 2 instant_build = yes' in harbor
assert '197 = { is_owned_and_controlled_by = ROOT' in harbor
assert 'add_political_power = 20' in harbor and 'add_political_power = 10' in harbor
basilich = focus(tree, 'NOX_basilich_shipwrights')
assert '202 = { is_owned_and_controlled_by = ROOT free_building_slots = { building = dockyard' in basilich
assert basilich.count('controls_province = 5631') == 2
assert 'type = naval_base province = 5631 level = 2 instant_build = yes' in basilich
assert 'type = naval_base province = 5631 level = 1 instant_build = yes' in basilich
assert 'add_political_power = 20' in basilich and 'add_political_power = 10' in basilich
print('Noxus naval rewards and held-port guards pass source checks; native capacity remains unverified.')
