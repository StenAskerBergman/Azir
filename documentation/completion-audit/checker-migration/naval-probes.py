"""Independent in-memory corruption probes for the naval opening validator."""
import csv
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools'))
import check_990_naval_start as checker

sources = [checker.read(p) for p in ['common/on_actions/rt_990_naval_and_electronics.txt', 'common/technologies/owb_tech_naval.txt', 'common/scripted_effects/rt_standard_ship_plan.txt']]
with (ROOT / 'documentation/technology-990/990 ship designs.csv').open(encoding='utf-8-sig', newline='') as handle:
    rows = list(csv.DictReader(handle))
checker.verify(*sources, rows)
probes = [
 ('wrong hull', 2, 'type = owb_ship_hull_light_1', 'type = owb_ship_hull_light_2'),
 ('wrong engine', 2, 'fixed_ship_engine_slot = light_ship_oars_module', 'fixed_ship_engine_slot = light_ship_sail_module'),
 ('wrong battery', 2, 'fixed_ship_battery_slot = ship_light_mounted_gun_module', 'fixed_ship_battery_slot = ship_heavy_mounted_gun_module'),
 ('wrong command', 2, 'fixed_ship_command_slot = ship_command_module_1', 'fixed_ship_command_slot = missing_module'),
 ('wrong plan name', 2, '"Coastal escort I"', '"Coastal  escort I"'),
 ('wrong parent', 2, 'parent_version = 0', 'parent_version = 1'),
 ('missing grant', 0, 'naval_module_tech = 1', ''),
 ('extra grant', 0, 'naval_module_tech = 1', 'naval_module_tech = 1 extra_tech = 1'),
 ('wrong grant tier', 0, 'naval_module_tech = 1', 'naval_module_tech = 2'),
 ('wrong grant recipient', 0, 'original_tag = AUR', 'original_tag = MAR'),
 ('missing opening plan', 0, 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = yes', ''),
 ('extra opening plan', 0, 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = yes', 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = yes rt_create_standard_ship_plan_ship_hull_medium_2 = yes'),
 ('missing research call', 1, 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = yes', ''),
 ('broken research call', 1, 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = yes', 'rt_create_standard_ship_plan_missing = yes'),
 ('disabled research call', 1, 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = yes', 'rt_create_standard_ship_plan_owb_ship_hull_light_1 = no'),
 ('wrong once flag setter', 2, 'set_country_flag = rt_standard_plan_owb_ship_hull_light_1', 'set_country_flag = wrong_flag'),
 ('missing once guard', 2, 'NOT = { has_country_flag = rt_standard_plan_owb_ship_hull_light_1 }', 'always = yes'),
 ('wrong global flag', 0, 'set_global_flag = rt_990_naval_and_electronics_initialized', 'set_global_flag = wrong_flag'),
 ('lower date boundary', 0, 'date > 989.12.31', 'date > 990.1.1'),
 ('upper date boundary', 0, 'date < 990.1.2', 'date < 990.1.3'),
 ('reintroduced DLC gate', 2, 'parent_version = 0', 'parent_version = 0 has_dlc = "Man the Guns"'),
 ('missing hull unlock', 1, 'owb_ship_hull_light_1\n', 'missing_hull\n'),
]
results=[]
for name,index,old,new in probes:
    mutant=sources.copy()
    assert old in mutant[index], ('invalid probe',name)
    mutant[index]=mutant[index].replace(old,new,1)
    try:
        checker.verify(*mutant, rows)
    except (AssertionError, KeyError) as error:
        results.append({'probe':name,'result':'PASS rejected corruption','diagnostic':str(error)[:350]})
    else:
        raise AssertionError(('validator accepted corruption',name))
Path(__file__).with_name('naval-probes.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print('PASS',len(results),'independent in-memory corruption probes; production sources unchanged')
