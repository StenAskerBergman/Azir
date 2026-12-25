"""Check the 990 Support page against live sprites, units and production models."""
import csv
import re
from PIL import Image
from check_rt_infantry_arms import effective, records, field, ROOT, direct_blocks
from validate_rt_research_tabs import effective_sprites, texture_path


COMPANY_LINKS = {
    prefix + str(tier): 'tech_' + unit + (str(tier) if tier > 1 else '')
    for prefix, unit in [('med_company_tech_', 'field_hospital'),
                         ('logistics_company_tech_', 'logistics_company')]
    for tier in range(1, 5)
}


def check_company_links(tech, units):
    """Only matching studies may lock each other, with one owner for each unlock."""
    legacy = dict(records([ROOT/'common/technologies/support.txt'], 'technologies'))
    for new, old in COMPANY_LINKS.items():
        assert field(tech[new], 'start_year') == field(legacy[old], 'start_year')
        for key, body, peer in [(new, tech[new], old), (old, legacy[old], new)]:
            blocks = list(direct_blocks(body))
            guards = [' '.join(b.split()) for a, b in blocks if a == 'allow']
            assert guards == ['NOT = { is_researching_technology = ' + peer + ' }'], key
            effect, = [b for a, b in blocks if a == 'on_research_complete']
            expected = ('if = { limit = { NOT = { has_tech = ' + peer + ' } '
                        'NOT = { is_researching_technology = ' + peer + ' } } '
                        'set_technology = { ' + peer + ' = 1 popup = no } }')
            assert expected in ' '.join(effect.split()), key
        assert not {'enable_subunits', 'field_hospital', 'logistics_company',
                    'category_medical_support', 'category_logistics_support'} & dict(direct_blocks(legacy[old])).keys(), old

    for base, wagon, prefix, tier, kits, transports in [
        ('medical_chem_company', 'field_hospital', 'med_company_tech_', 4, 30, 20),
        ('owb_logistics_company', 'logistics_company', 'logistics_company_tech_', 3, 20, 10),
    ]:
        for unit in (base, wagon, 'motorized_' + base.removeprefix('owb_')):
            assert field(units[unit], 'same_support_type') == wagon, unit
        for unit, rank, supply, carts in [(base, 1, 15, 0), (wagon, tier, kits, transports)]:
            owners = [k for k, body in tech.items() for a, b in direct_blocks(body)
                      if a == 'enable_subunits' and unit in b.split()]
            assert owners == [prefix + str(rank)], (unit, owners)
            need = dict(direct_blocks(units[unit]))['need']
            assert int(field(need, 'support_equipment')) == supply, unit
            assert int(field(need, 'motorized_equipment') or 0) == carts, unit
    print('Linked support PASS: eight reciprocal pairs, four unique unlocks, two exclusive support groups.')


def check_company_access(tech, models, rows):
    """Start with no access tiers, region, air tech, magic or optional DLC."""
    companies = {
        'fireteam_weaponry_tech': 'fireteam_support',
        'aa_fireteam_equipment_tech': 'anti_air_support',
        'demolitions_weaponry_tech': 'demolitions_support',
        'dog_equipment_tech_1': 'dog_company',
        'anti_tank_equipment_tech_1': 'anti_tank_company',
        'med_company_tech_1': 'medical_chem_company',
        'recon_company_tech_1': 'recon_company',
        'logistics_company_tech_1': 'owb_logistics_company',
        'maintenance_company_tech_1': 'owb_maintenance_company',
    }
    units = dict(records(effective('common/units'), 'sub_units'))
    check_company_links(tech, units)
    root = 'support_weaponry'
    routes = {root: [root]}
    pending = [root]
    while pending:
        key = pending.pop()
        blocks = list(direct_blocks(tech[key]))
        assert not any(a in ('dependencies','allow_branch','potential') or
                       (a == 'allow' and key not in COMPANY_LINKS) for a,b in blocks), key
        for a,b in blocks:
            if a == 'path':
                child = field(b,'leads_to_tech')
                if child not in routes:
                    routes[child] = routes[key] + [child]
                    pending.append(child)
    assert len(routes) == 74, len(routes)
    # Check each first unlock on its own route, before any mutually exclusive studies.
    assert field(models['infantry_equipment_0'], 'active') == 'yes'
    for key, unit in companies.items():
        available = {field(models['infantry_equipment_0'],'archetype')}
        for step in routes[key]:
            blocks = list(direct_blocks(tech[step]))
            assert not any(a.lower() == 'xor' for a,b in blocks), step
            for a,b in blocks:
                if a == 'enable_equipments':
                    available.update(field(models[m],'archetype') for m in b.split())
        grants = [b for a,b in direct_blocks(tech[key]) if a == 'enable_subunits']
        assert any('limit' not in b and unit in b.split() for b in grants), unit
        assert ' | '.join(' '.join(b.split()) for b in grants) == rows[key]['Units'], key
        need = dict(direct_blocks(units[unit]))['need']
        required = set(re.findall(r'(\w+)\s*=', need))
        assert required and required <= available, (unit, required - available)
    print('Access PASS: nine ordinary companies with supply routes, 74 individually reachable studies.')


def check_workshop_names(tech, models):
    """Keep personal items and city project rewards out of common Support production."""
    source = ROOT / 'documentation/technology-990/990 champion workshop models.csv'
    with source.open(encoding='utf-8-sig') as file:
        entries = list(csv.DictReader(file))
    issued = {model: key for key, body in tech.items()
              for kind, group in direct_blocks(body) if kind == 'enable_equipments'
              for model in group.split()}
    assert len(entries) == len(issued) == 29
    assert {r['Model']: r['Study'] for r in entries} == issued
    personal = re.compile(
        r"\b(?:Pow[- ]Pow|Fishbones|Mercury (?:Hammer|Cannon)|Boomer|Atlas Gauntlets|"
        r"Z-Drive|H-28 G Evolution Turret|Mega Inferno Bomb|The Equalizer|Skaarl|"
        r"Hexlyene Caliver|Hex Carbine|Hextech Micro-Rockets|Sump Raider|Valor)\b", re.I)
    projects = {'azir_plt_caliver_equipment','azir_zau_carbine_equipment'}
    labels = {}
    for path in (ROOT / 'localisation/english').rglob('*_l_english.yml'):
        labels.update(re.findall(r'(?m)^[ \t]*(\w+):\d*\s+"([^"\n]*)"',
                                 path.read_text(encoding='utf-8-sig',errors='replace')))
    for row in entries:
        model = row['Model']
        assert field(models[model],'archetype') not in projects, model
        assert labels[model] == row['Common'], model
        for key in (model, row['Study']):
            for prefix in ('', 'PLT_', 'ZAU_'):
                for suffix in ('','_short'):
                    label = labels.get(prefix+key+suffix,'')
                    assert not personal.search(label), (key, label)
        for style in ('Hextech','Chemtech'):
            label = row[style]
            assert label and not personal.search(label), (model,label)
            assert row['Champion'].lower() not in label.lower(), label
        if model.startswith('dogs_equipment_'):
            assert row['Hextech'] == row['Chemtech'] == row['Common']
    print('Names PASS: 29 shared models, two workshop catalogues, no reserved names on checked labels.')


def check_city_patterns(tech, models, sprites, loc):
    """Regional presentation must never change which equipment a company needs."""
    path = ROOT/'localisation/english/rt_city_support_l_english.yml'
    assert path.read_bytes().startswith(b'\xef\xbb\xbf')
    entries = re.findall(r'(?m)^ (\w+):0 "([^"\n]+)"$', path.read_text(encoding='utf-8-sig'))
    labels = dict(entries)
    assert len(entries) == len(labels) == 59
    paths = set()

    def icon(name):
        sprite, = sprites[name]
        texture = texture_path(sprite[1])
        assert texture.parent == ROOT/'gfx/interface/techtree', texture
        assert texture.read_bytes()[84:88] == b'DXT5', texture
        with Image.open(texture) as im:
            assert im.size == (60, 60), texture
            lo,hi = im.convert('RGBA').getchannel('A').getextrema()
            assert lo == 0 and hi >= 245, texture
        paths.add(texture)
        return texture

    count = 0
    for tag in ('PLT_', 'ZAU_'):
        for key,body in tech.items():
            name = tag + key
            if name not in labels:
                continue
            count += 1
            assert labels[name+'_desc']
            icon('GFX_'+name+'_medium')
            for model in dict(direct_blocks(body)).get('enable_equipments','').split():
                assert field(models[model],'picture') == key
                assert labels[tag+model] == labels[tag+model+'_short'] == labels[name]
                assert labels[tag+model+'_desc'] == labels[name+'_desc']
    assert count == 13
    spotters = 'energy_fireteam_rapid_charge_tech'
    assert loc[spotters] == 'Spotter Teams'
    icon('GFX_'+spotters+'_medium')
    effect = dict(direct_blocks(tech[spotters]))['category_fireteams']
    for stat in ('soft_attack','hard_attack','air_attack'):
        assert re.search(r'\b'+stat+r'\s*=\s*0\.05\b', effect), stat
    naval = dict(records([ROOT/'common/technologies/owb_tech_naval_modules.txt'],'technologies'))
    modules = (ROOT/'localisation/english/owb_ship_modules_l_english.yml').read_text(encoding='utf-8-sig')
    for size in ('heavy','super_heavy'):
        key = 'naval_'+size+'_weapon_module_tech_4'
        model = 'ship_'+size+'_weapon_module_4'
        assert dict(direct_blocks(naval[key]))['enable_equipment_modules'].strip() == model
        assert model+':0 "'+loc[key]+'"' in modules
        assert icon('GFX_'+key+'_medium') == icon('GFX_SMI_'+model)
    assert len(paths) == 14
    print('City patterns PASS: 13 regional labels, shared spotters, two naval modules, 14 textures.')


def main():
    tech = dict(records([ROOT/'common/technologies/owb_support_research.txt'], 'technologies'))
    with (ROOT/'documentation/technology-990/990 support counterparts.csv').open(encoding='utf-8-sig') as source:
        rows = {r['ID']: r for r in csv.DictReader(source)}
    assert len(tech) == 80 and tech.keys() == rows.keys()
    equipment = list(records(effective('common/units/equipment'), 'equipments'))
    assert [field(b,'is_archetype') for k,b in equipment if k == 'support_equipment'] == ['yes']
    assert not any(k == 'owb_support_equipment' for k,b in equipment)
    models = dict(equipment)
    starter = dict(records([ROOT/'common/technologies/support.txt'], 'technologies'))['tech_support']
    for study in (starter, tech['support_weaponry']):
        assert dict(direct_blocks(study))['enable_equipments'].split() == ['owb_support_equipment_1']
    assert field(models['support_equipment_1'], 'is_buildable') == 'no'
    assert field(models['support_equipment_1'], 'active') == 'no'
    assert (ROOT/'gfx/interface/technologies/support_equipment_1.dds').read_bytes() == (
        ROOT/'gfx/interface/techtree/rt_support_support_weaponry.dds').read_bytes()
    for key in ('support_equipment_1','owb_support_equipment_1'):
        assert field(models[key],'archetype') == 'support_equipment'
        assert field(models[key],'picture') == 'support_weaponry'
    check_company_access(tech, models, rows)
    check_workshop_names(tech, models)
    users = []
    for key,body in records(effective('common/units'), 'sub_units'):
        need = dict(direct_blocks(body)).get('need','')
        assert not field(need,'owb_support_equipment'), key
        if field(need,'support_equipment'):
            users.append(key)
    assert {'engineer','logistics_company','maintenance_company'} <= set(users)
    signal = dict(records([ROOT/'common/units/signal.txt'], 'sub_units'))['signal_company']
    needs = dict(direct_blocks(signal))
    assert needs['need'].split() == ['support_equipment', '=', '20']
    assert needs['essential'].split() == ['support_equipment']
    study = dict(records([ROOT/'common/technologies/support.txt'], 'technologies'))['tech_signal_company']
    assert 'dependencies' not in dict(direct_blocks(study))
    assert field(models['heavy_motorized_equipment_1'], 'picture') == 'heavy_motorized_equipment_vehicle_tech_1'
    sprites = effective_sprites()
    labels = (ROOT/'localisation/english/owb_creature_research_l_english.yml').read_text(encoding='utf-8-sig')
    loc = dict(re.findall(r'(?m)^\s*(\w+):\d*\s+"(.*?)"', labels))
    for names, size in [
        (['med_company_tech_1', 'tech_field_hospital'], (60, 60)),
        (['tech_engineers'], (64, 64)),
        (['tech_signal_company'], (64, 64)),
        (['logistics_company_tech_1', 'tech_logistics_company'], (64, 64)),
        (['heavy_motorized_equipment_vehicle_tech_1', 'heavy_motorized_equipment_1'], (130, 60)),
    ]:
        textures = set()
        for name in names:
            sprite, = sprites['GFX_' + name + '_medium']
            path = texture_path(sprite[1])
            assert path.is_relative_to(ROOT), name
            textures.add(path.read_bytes())
            with Image.open(path) as image:
                assert image.size == size and image.convert('RGBA').getchannel('A').getextrema() == (0, 255), name
        assert len(textures) == 1, names
    check_city_patterns(tech, models, sprites, loc)
    artwork = set()
    grants = set()
    for key,body in tech.items():
        assert 'fallout_support_folder' in body and loc[key] == rows[key]['Runeterra'], key
        assert loc.get(key+'_desc'), key
        sprite, = sprites['GFX_'+key+'_medium']
        path = texture_path(sprite[1])
        if not key.startswith(('dog_', 'maintenance_company_', 'logistics_company_', 'recon_company_')):
            assert path.stem == 'rt_support_'+key, key
            with Image.open(path) as image:
                low, high = image.convert('RGBA').getchannel('A').getextrema()
                assert image.size == (60,60) and low == 0 and high >= 250, key
            artwork.add(path)
        granted = dict(direct_blocks(body)).get('enable_equipments','').split()
        assert ' '.join(granted) == rows[key]['Equipment'], key
        for model in granted:
            assert field(models[model],'picture') == key, model
            grants.add(model)
    assert len(artwork) == 56 and len(grants) == 29
    assert sprites['GFX_SHI_explosive_demolitions_weaponry_tech_3_medium'][0][1] == sprites['GFX_explosive_demolitions_weaponry_tech_3_medium'][0][1]
    print(f'Support PASS: {len(tech)} studies, {len(artwork)} custom icons, {len(grants)} matching models, {len(users)} unit types using shared supplies.')


if __name__ == '__main__':
    main()

