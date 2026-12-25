"""Verify the live vehicle icons, first model names and separate transport roles."""
import re

from check_rt_infantry_arms import ROOT, effective, records, direct_blocks, field
from validate_rt_research_tabs import effective_sprites, texture_path, Image

PATTERNS = {
    'Mechanical Cycle I': {
        (131, 52): 'motorbike_equipment_1',
        (130, 60): 'light_motorized_equipment_vehicle_tech_1 light_motorized_equipment_1',
    },
    'Mounted Constabulary': {(64, 64): 'sp_armored_motorized_military_police_tech'},
    'Armoured Steam Carrier I': {
        (115, 49): 'mechanised_infantry mechanized_equipment_1',
        (133, 55): 'heavy_motorized_equipment_vehicle_tech_3 heavy_motorized_equipment_3',
    },
    'Armoured Scout Car I': {(103, 56): 'armored_car1 gw_armored_car_equipment'},
    'Mechanical Carriage I': {(130, 60): 'light_motorized_equipment_vehicle_tech_2 light_motorized_equipment_2'},
    'Light Siege Engine I': {
        (74, 48): 'basic_light_tank light_tank_equipment_1',
        (173, 77): 'basic_light_tank_chassis light_tank_chassis_1',
        (133, 55): 'tank_equipment_vehicle_tech_1 tank_equipment_1',
    },
}


def main():
    sprites = effective_sprites()
    loc = {}
    for path in (ROOT / 'localisation/english').rglob('*_l_english.yml'):
        for k, v in re.findall(r'(?m)^\s*(\w+):\d*\s*"([^"]*)"', path.read_text(encoding='utf-8-sig')):
            loc.setdefault(k, set()).add(v)
    seen = set()
    for title, sizes in PATTERNS.items():
        for size, names in sizes.items():
            textures = set()
            for name in names.split():
                assert loc[name] == {title}, (name, loc[name])
                (_, file, frames), = sprites['GFX_' + name + '_medium']
                path = texture_path(file)
                assert path.is_relative_to(ROOT) and frames == 1, path
                with Image.open(path) as icon:
                    assert icon.size == size, path
                    rgba = icon.convert('RGBA')
                    assert rgba.getchannel('A').getextrema() == (0, 255), path
                    # The gold tier marker always occupies the top-left 13 x 18 pixels.
                    marker = rgba.crop((0, 0, 13, 18))
                    assert sum(r > 180 and g > 120 and b < 130 and a > 160
                               for x in range(13) for y in range(18)
                               for r, g, b, a in [marker.getpixel((x, y))]) > 30, path
                textures.add(path)
            assert len(textures) == 1 and not textures & seen, textures
            seen.update(textures)
    assert loc['motorized_military_police'] == {'Mounted Constabulary'}
    assert loc['rt_compact_steam_engine'] == {'Compact Steam Engine'}
    (_, engine_icon, _), = sprites['GFX_EMI_rt_compact_steam_engine']
    assert texture_path(engine_icon).is_file()
    tech = dict(records(effective('common/technologies'), 'technologies'))
    models = dict(records(effective('common/units/equipment'), 'equipments'))
    for study, model, family in [('armored_car1', 'gw_armored_car_equipment', 'armored_car_equipment'),
                                 ('light_motorized_equipment_vehicle_tech_2', 'light_motorized_equipment_2', 'owb_motorized_equipment')]:
        assert model in dict(direct_blocks(tech[study]))['enable_equipments'].split()
        assert field(models[model], 'archetype') == family
    assert field(models['light_motorized_equipment_2'], 'picture') == 'light_motorized_equipment_vehicle_tech_2'
    print('PASS six vehicle illustrations, ten sizes/bindings, English labels, steam module icon and separate car families.')


if __name__ == '__main__':
    main()
