"""Verify pair 31 research, module availability, template and supply links."""
import re

from check_rt_infantry_arms import ROOT, direct_blocks, effective, field, read, records


def block(body, key):
    return dict(direct_blocks(body))[key]


def main():
    technologies = dict(records(effective('common/technologies'), 'technologies'))
    equipment = dict(records(effective('common/units/equipment'), 'equipments'))
    units = dict(records(effective('common/units'), 'sub_units'))
    modules = dict(records(effective('common/units/equipment/modules'), 'equipment_modules'))
    oobs = {f.stem: f for f in effective('history/units')}
    vehicle_id = 'tank_equipment_vehicle_tech_1'
    vehicle = technologies[vehicle_id]
    assert 'enable_equipments' not in dict(direct_blocks(vehicle))
    assert 'enable_subunits' not in dict(direct_blocks(vehicle))
    assert field(block(vehicle, 'dependencies'), 'vehicles_tech_level_advanced') == '1'
    assert 'has_tech = heavy_motorized_equipment_vehicle_tech_1' in block(vehicle, 'allow')
    assert 'has_dlc = "No Step Back"' in block(vehicle, 'allow')
    assert 'rt_issue_light_siege_engine = yes' in block(vehicle, 'on_research_complete')
    for suffix, model in [('_chassis', 'light_tank_chassis_1'), ('', 'light_tank_equipment_1')]:
        name = 'basic_light_tank' + suffix
        route = technologies[name]
        assert f'has_tech = gwtank{suffix}\n' in block(vehicle, 'allow')
        assert f'is_researching_technology = {name} ' in block(vehicle, 'allow')
        assert f'set_technology = {{ {name} = 1 popup = no }}' in block(vehicle, 'on_research_complete')
        assert f'is_researching_technology = {vehicle_id}' in block(route, 'allow')
        assert f'set_technology = {{ {vehicle_id} = 1 popup = no }}' in block(route, 'on_research_complete')
        assert 'on_research_complete_limit' not in dict(direct_blocks(route))
        assert 'rt_issue_light_siege_engine = yes' in block(route, 'on_research_complete')
        assert model in block(route, 'enable_equipments').split()
        assert 'light_armor' in block(route, 'enable_subunits').split()
        assert field(equipment[model], 'archetype') == 'light_tank_chassis'
        assert f'leads_to_tech = improved_light_tank{suffix}' in route
    assert field(block(units['light_armor'], 'need'), 'light_tank_chassis') == '60'
    effect = read(ROOT/'common/scripted_effects/rt_light_siege_engine.txt')
    assert 'NOT = { has_country_flag = rt_light_siege_engine_issued }' in effect
    assert effect.index('set_country_flag = rt_light_siege_engine_issued') < effect.index('create_equipment_variant')
    assert 'type = light_tank_chassis_1' in effect and 'allow_without_tech' not in effect
    assert 'has_dlc = "No Step Back"' in effect
    slots = dict(direct_blocks(block(equipment['light_tank_chassis'], 'module_slots')))
    required = {key for key, body in slots.items() if field(body, 'required') == 'yes'}
    fitted = dict(re.findall(r'(\w+_slot)\s*=\s*(\w+)', effect))
    assert fitted['engine_type_slot'] == 'rt_compact_steam_engine'
    assert fitted.keys() == required, (fitted, required)
    unlocked = set()
    for key in ('basic_light_tank_chassis',):  # The wagon route has no earlier tank chassis.
        unlocked.update(block(technologies[key], 'enable_equipment_modules').split())
    for key, module in fitted.items():
        assert module in unlocked, module
        category = field(modules[module], 'category')
        assert category in block(slots[key], 'allowed_module_categories').split(), (key, category)
    for template in ('unlock_tanks', 'unlock_tanks_mot'):
        assert f'load_oob = "{template}"' in effect and 'light_armor =' in read(oobs[template])
    assert {'basic_light_td', 'basic_light_art', 'basic_light_spaa'} <= set(
        block(technologies['basic_light_tank'], 'sub_technologies').split())
    assert {'light_tank_destroyer_chassis_1', 'light_tank_artillery_chassis_1',
            'light_tank_aa_chassis_1'} <= set(block(technologies['basic_light_tank_chassis'], 'enable_equipments').split())
    # A linked grant cannot bypass Tracks I or intermediate vehicle access.
    gates = block(technologies['tracks_vehicle_tech_2'], 'dependencies')
    assert field(gates, 'tracks_vehicle_tech_1') == field(gates, 'vehicles_tech_level_settler') == '1'
    later = technologies['tank_equipment_vehicle_tech_2']
    assert field(units['tank'], 'active') == 'no'
    assert 'tank' in block(later, 'enable_subunits').split()
    assert 'tank_equipment_2' in block(later, 'enable_equipments').split()
    assert 'load_oob = "unlock_tank"' in later
    assert field(equipment['tank_equipment_1'], 'is_buildable') == 'no'
    assert field(equipment['tank_equipment_2'], 'parent') == 'tank_equipment_1'
    assert field(equipment['tank_equipment_2'], 'archetype') == 'tank_equipment'
    assert field(block(units['tank'], 'need'), 'tank_equipment') == '20'
    assert [name for name, f in oobs.items() if re.search(r'\btank\s*=\s*\{', read(f))] == ['unlock_tank']
    print('PASS light siege engine: both DLC routes, five fitted modules, template guards and later tank supply.')


if __name__ == '__main__':
    main()
