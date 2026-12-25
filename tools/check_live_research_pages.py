"""Validate the authored Runeterra research UI against live content and approved infantry labels."""
import re
from build_owb_creature_research import TAB_ORDER, HORSE, VEHICLES
from report_owb_equipment import read_english
from check_champion_formation_links import direct_blocks, strip_comments
from owb_research_ids import CAMPAIGN_RETIRED

INFANTRY_LABELS = (
    'OWB_HEADER_INFANTRY_TRAINING', 'RT_INFANTRY_TOWN_GUARD_HEADER',
    'OWB_HEADER_ENERGY_EQUIPMENT', 'OWB_HEADER_BALLISTIC_EQUIPMENT',
    'OWB_HEADER_MELEE_WEAPONS', 'OWB_HEADER_SPECIAL_FORCES_ARMOUR',
    'OWB_HEADER_SPECIAL_FORCES_EQUIPMENT', 'OWB_HEADER_POWER_ARMOUR',
    'RT_INFANTRY_BASIC_HEADER', 'RT_INFANTRY_INTERMEDIATE_HEADER',
    'RT_INFANTRY_ADVANCED_HEADER', 'RT_INFANTRY_SOPHISTICATED_HEADER',
    'RT_INFANTRY_UNIQUE_HEADER',
)


def verify_live_pages(gui):
    # Import lazily to retain the original independent source-preview comparison.
    from check_owb_research_pages import LABELS, ART, FONT, art_bindings, named_block
    from validate_rt_research_tabs import LAYERS, texture_path
    english_paths = {}
    for layer in LAYERS:
        for path in (layer / 'localisation/english').rglob('*.yml'):
            english_paths[path.relative_to(layer)] = path
    english = read_english(english_paths.values())
    technologies = {}
    for layer in LAYERS:
        for path in (layer / 'common/technologies').glob('*.txt'):
            technologies[path.name] = path
    technology_ids = set()
    rider_cells = {}
    for path in technologies.values():
        for wrapper, body in direct_blocks(strip_comments(path.read_text(encoding='utf-8-sig'))):
            if wrapper == 'technologies':
                for key, study in direct_blocks(body):
                    technology_ids.add(key)
                    if 'rt_riders_folder' in study:
                        pos = re.search(r'name\s*=\s*rt_riders_folder\s+position\s*=\s*\{\s*x\s*=\s*(\d+)\s+y\s*=\s*(\d+)', study)
                        assert pos, ('missing Riders cell', key)
                        rider_cells[key] = tuple(map(int, pos.groups()))
    folders = [('rt_riders_folder' if folder == VEHICLES else folder)
               for folder in TAB_ORDER if folder != HORSE]
    grids = labels = retired_grids = 0
    sprites = set()
    fonts = set()
    for folder in folders:
        page = named_block(gui, 'containerWindowType', folder)
        page_labels = LABELS.findall(page)
        if folder == 'fallout_infantry_folder':
            assert tuple(page_labels) == INFANTRY_LABELS, ('Infantry label contract', page_labels)
        for key in page_labels:
            assert key in english and english[key].strip(), (folder, 'missing English text', key)
        labels += len(page_labels)
        names = re.findall(r'gridboxtype\s*=\s*\{\s*name\s*=\s*"(\w+)_tree"', page, re.I)
        assert len(names) == len(set(names)), (folder, 'duplicate grids')
        for key in names:
            if key in CAMPAIGN_RETIRED:
                assert key not in technology_ids, (folder, 'retired study reactivated', key)
                retired_grids += 1
            else:
                assert key in technology_ids, (folder, 'undefined research grid', key)
        grids += len(names)
        if folder == 'fallout_infantry_folder':
            assert len(names) == 16 and 'rt_unique_true_ice' in names
        if folder == 'rt_riders_folder':
            assert set(names) == {'rt_creature_mounted_infantry', 'rt_creature_brackern_resonance',
                                  'rt_creature_spirit_guided_hunts', 'basic_supply_transport_tech',
                                  'rt_mounted_scouts', 'rt_mounted_maneuvers', 'rt_fuel_depots'}, names
            # LEFT uses x for the row and y for the column. Explicit grid widths
            # centre the tree a second time and displace it from the tier panels.
            for name in names:
                grid = named_block(page, 'gridboxtype', name + '_tree')
                compact = re.sub(r'\s+', '', grid)
                assert not re.search(r'\bsize\s*=', grid), ('centred Riders grid', name)
                assert 'position={x=0y=150}' in compact and 'slotsize={width=70height=70}' in compact and 'format="LEFT"' in compact, name
            assert len(set(rider_cells.values())) == len(rider_cells), rider_cells
            for key, (row, column) in rider_cells.items():
                assert row in range(0, 20, 2) and column in (8, 11, 14, 17, 20, 22, 23, 25, 28, 31, 34, 38, 48), (key, row, column)
            for key, cell in [('rt_mounted_scouts', (0, 8)), ('rt_creature_outrider_screens', (0, 14)),
                              ('rt_creature_light_cavalry', (0, 20)), ('basic_supply_transport_tech', (16, 8)),
                              ('railways_construction_tech', (18, 8)),
                              ('rt_fuel_depots', (12, 22)), ('motorisation_vehicle_tech', (12, 25)),
                              ('light_motorized_equipment_vehicle_tech_1', (10, 28)),
                              ('heavy_motorized_equipment_vehicle_tech_1', (12, 28)),
                              ('sp_armored_motorized_military_police_tech', (10, 31)),
                              ('light_motorized_equipment_vehicle_tech_2', (12, 31)),
                              ('armored_car1', (10, 34)), ('tank_equipment_vehicle_tech_1', (14, 34)),
                              ('heavy_motorized_equipment_vehicle_tech_3', (12, 38))]:
                assert rider_cells.get(key) == cell, (key, rider_cells.get(key))
            small = named_block(gui, 'containerWindowType', 'techtree_rt_riders_folder_small_item')
            assert 'GFX_technology_rt_riders_folder_small_unavailable_item_bg' in ART.findall(small)
            sprites.update(f'GFX_technology_rt_riders_folder_small_{state}_item_bg'
                           for state in ('available', 'unavailable', 'currently_researching', 'researched'))
        sprites.update(ART.findall(page))
        fonts.update(FONT.findall(page))
    bindings = art_bindings(LAYERS, sprites | fonts)
    for key, body in bindings.items():
        font = body.lower().startswith('bitmapfont')
        pattern = r'"(gfx/(?:fonts|interface)/[^"]+)"' if font else r'\btexturefile\s*=\s*"([^"]+)"'
        resources = re.findall(pattern, body, re.I)
        assert resources, (key, 'no bound resource')
        for relative in resources:
            for suffix in (('.fnt', '.dds') if font else ('',)):
                texture_path(relative + suffix)
    print(f'Runeterra research pages PASS: {len(folders)} folders, {grids - retired_grids} defined grids, {retired_grids} explicit retired slots, '
          f'{labels} resolved English labels, {len(sprites)} sprite and {len(fonts)} font bindings; '
          'approved Infantry and Riders contracts verified.')
