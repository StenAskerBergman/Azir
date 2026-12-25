"""Check champion template compositions and prerequisite source links.

Static source evidence only: no claim about stockpiles, actual training,
load-order precedence, engine rendering, or a playable unit is made.
"""
import re
from pathlib import Path
from check_champion_formation_links import ROOT, direct_blocks
from validate_hoi4_mod import strip_comments

GAME = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')


def read(path):
    return strip_comments(path.read_text(encoding='utf-8-sig'))


def blocks(source):
    return list(direct_blocks(source))


def named_block(source, name):
    return next((body for key, body in blocks(source) if key == name), '')


def template_parts(body):
    fields = dict(blocks(body))
    return (sum(key == 'infantry' for key, _ in blocks(fields.get('regiments', ''))),
            sum(key == 'rt_volley_company' for key, _ in blocks(fields.get('support', ''))))


def main():
    errors = []
    for tag, filename, oob, decision_file, cases, expected in (
        ('SHU', 'SHU - Shurima.txt', 'SHU.txt', 'SHU_champion_units.txt',
         ('SHU_organize_nasus_formation', 'SHU_organize_sivir_formation', 'SHU_organize_taliyah_formation'), (5, 1)),
        ('NAZ', 'NAZ - Nazumah.txt', 'NAZ.txt', 'NAZ_champion_units.txt',
         ('NAZ_organize_ksante_hunters',), (10, 0)),
    ):
        history = read(ROOT / 'history/countries' / filename)
        tech = named_block(history, 'set_technology')
        required = ['infantry_weapons', 'infantry_weapons1']
        if tag == 'SHU':
            required.extend(['support_weaponry', 'fireteam_weaponry_tech'])
        for name in required:
            if not re.search(r'\b' + name + r'\s*=\s*1\b', tech):
                errors.append(f'{tag}: starting technology {name} missing')
        source = read(ROOT / 'history/units' / oob)
        templates = [body for key, body in blocks(source) if key == 'division_template']
        if not templates or template_parts(templates[0]) != expected:
            errors.append(f'{tag}: ordinary starting template composition changed')
        categories = blocks(read(ROOT / 'common/decisions' / decision_file))
        decisions = {name: body for _, category in categories for name, body in blocks(category)}
        for name in cases:
            body = decisions.get(name, '')
            effects = named_block(body, 'complete_effect')
            hidden = named_block(effects, 'hidden_effect')
            template = named_block(hidden, 'division_template')
            if not template or template_parts(template) != expected:
                errors.append(f'{name}: champion template differs from ordinary composition')
    infantry = named_block(named_block(read(GAME / 'common/units/infantry.txt'), 'sub_units'), 'infantry')
    volley = named_block(named_block(read(ROOT / 'common/units/rt_volley_units.txt'), 'sub_units'), 'rt_volley_company')
    for body, expected in ((infantry, ('1000', 'infantry_equipment', '100')),
                           (volley, ('300', 'fireteam_equipment', '12'))):
        mp, equipment, count = expected
        if not re.search(r'\bmanpower\s*=\s*' + mp + r'\b', body) or not re.search(
                r'\b' + equipment + r'\s*=\s*' + count + r'\b', named_block(body, 'need')):
            errors.append(f'Installed base-game subunit requirements differ for {equipment}')
    techs = named_block(read(ROOT / 'common/technologies/infantry.txt'), 'technologies')
    inftech = named_block(techs, 'infantry_weapons')
    if not re.search(r'\binfantry\b', named_block(inftech, 'enable_subunits')):
        errors.append('Local infantry_weapons no longer enables infantry')
    if not re.search(r'\binfantry_equipment_1\b', named_block(named_block(techs, 'infantry_weapons1'), 'enable_equipments')):
        errors.append('Local infantry_weapons1 no longer enables infantry_equipment_1')
    support = named_block(read(ROOT / 'common/technologies/owb_support_research.txt'), 'technologies')
    ranged = named_block(support, 'fireteam_weaponry_tech')
    if 'rt_volley_company' not in named_block(ranged, 'enable_subunits').split():
        errors.append('Ranged Support no longer grants Volley Company')
    if 'fireteam_equipment_1' not in named_block(ranged, 'enable_equipments').split():
        errors.append('Ranged Support no longer grants Ranged Kits')
    for error in errors:
        print('FAIL:', error)
    if errors:
        raise SystemExit(1)
    print('Three Shurima templates: 5 infantry + Volley Company; Nazumah: 10 infantry.')
    print('Modeled base requirements: Shurima 5300 manpower, 500 infantry and 12 Ranged Kits; Nazumah 10000 manpower and 1000 infantry equipment.')
    print('Static source check only; production, availability, modifiers and runtime remain unverified.')


if __name__ == '__main__':
    main()
