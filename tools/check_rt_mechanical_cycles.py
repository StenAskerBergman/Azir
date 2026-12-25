"""Verify the shared cycle model and separate vehicle and constabulary unlocks."""
import re

from check_rt_infantry_arms import ROOT, direct_blocks, effective, field, read, records


def grants(body, kind):
    return [block.split() for key, block in direct_blocks(body) if key == kind]


def main():
    tech = dict(records(effective('common/technologies'), 'technologies'))
    equipment = dict(records(effective('common/units/equipment'), 'equipments'))
    units = dict(records(effective('common/units'), 'sub_units'))
    cycle = 'motorbike_equipment_1'
    family = 'motorbike_equipment'
    vehicle = 'light_motorized_equipment_vehicle_tech_1'
    police = 'sp_armored_motorized_military_police_tech'
    specialist = 'motorized_military_police'
    assert field(equipment[family], 'is_archetype') == 'yes'
    assert field(equipment[family], 'supply_truck') != 'yes'
    assert {k for k, b in equipment.items() if field(b, 'archetype') == family
            and field(b, 'is_buildable') != 'no'} == {cycle}
    assert field(equipment[cycle], 'picture') == vehicle
    retired = equipment['light_motorized_equipment_1']
    assert field(retired, 'is_buildable') == field(retired, 'active') == 'no'
    assert field(retired, 'archetype') == 'owb_motorized_equipment'
    for model, expected in [(cycle, {vehicle, police}), ('light_motorized_equipment_1', set()),
                            ('bike_equipment_1', {'bike_tech_1'})]:
        routes = {k for k, body in tech.items()
                  for items in grants(body, 'enable_equipments') if model in items}
        assert routes == expected, (model, routes)
    bicycle = equipment['bike_equipment_1']
    assert field(bicycle, 'archetype') == 'owb_motorized_equipment'
    assert field(bicycle, 'is_buildable') != 'no'
    carriage = equipment['light_motorized_equipment_2']
    assert field(carriage, 'archetype') == field(bicycle, 'archetype')
    assert field(carriage, 'parent') == 'bike_equipment_1'
    assert not any(field(body, 'parent') == 'light_motorized_equipment_1' for body in equipment.values())
    for unit in ('owb_motorized', 'owb_hq_motorized'):
        assert field(dict(direct_blocks(units[unit]))['need'], 'owb_motorized_equipment') == '12'
    assert field(dict(direct_blocks(tech[vehicle]))['dependencies'], 'vehicles_tech_level_advanced') == '1'
    assert field(tech[vehicle], 'start_year') == '992'
    assert 'leads_to_tech = ' + vehicle in tech['motorisation_vehicle_tech']
    assert 'leads_to_tech = mobile_weapons_vehicle_tech' in tech[vehicle]
    assert 'leads_to_tech = light_motorized_equipment_vehicle_tech_2' in tech['mobile_weapons_vehicle_tech']
    assert ['light_motorized_equipment_2'] in grants(tech['light_motorized_equipment_vehicle_tech_2'], 'enable_equipments')
    # Cycles and freight wagons serve different formations, so a country may study both.
    assert 'XOR' not in dict(direct_blocks(tech[vehicle]))
    assert 'leads_to_tech = ' + police in tech[vehicle]
    assert field(tech[police], 'start_year') == '992'
    assert field(tech[police], 'is_special_project_tech') == 'yes'
    assert field(tech[police], 'show_equipment_icon') == 'no'
    blocks = dict(direct_blocks(tech[police]))
    assert 'has_dlc = "Gotterdammerung"' in blocks['allow_branch']
    assert 'is_special_project_completed = sp:sp_land_military_engineering_vehicles' in blocks['allow']
    assert 'leads_to_tech = ' + police in tech['tech_military_police']
    assert 'TECH = ' + police in read(ROOT/'common/special_projects/projects/land_projects.txt')
    owners = {k for k, body in tech.items()
              for items in grants(body, 'enable_subunits') if specialist in items}
    assert owners == {police}, owners
    assert field(units[specialist], 'same_support_type') == 'military_police'
    assert family not in units['military_police']
    need = dict(direct_blocks(units[specialist]))['need']
    assert dict(re.findall(r'(\w+)\s*=\s*(\d+)', need)) == {
        family: '20', 'support_equipment': '5', 'infantry_equipment': '20'}
    print('Cycle PASS: one dedicated model, two production routes, one gated constabulary, 20 cycles per company.')


if __name__ == '__main__':
    main()
