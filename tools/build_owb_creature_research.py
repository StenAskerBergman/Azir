"""Build the cumulative native OWB research preview against live Azir."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
from io import BytesIO

from PIL import Image

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions, inherited_file
from import_owb_support import equipment_links, localization, rename_atoms
from import_owb_tech_levels import ASSETS, FOLDER as TECH_LEVELS, GAME, ROOT, SOURCE, insert_section, named_block, research_scene
from owb_research_ids import inventory
from owb_equipment_presentation import country_equipment_labels, model_pictures
from owb_doctrine_dependencies import build_doctrine_dependencies
from owb_air_research import build_aircraft
from owb_land_models import build_land_models
from owb_industry_research import build_generators
from owb_enclave_research import LEGACY_TECH_IDS, build_enclave_research
from owb_implant_research import build_implant_events
from owb_research_decisions import build_research_decisions
from owb_research_scenario import build_research_scenario
from owb_research_registries import build_registries
from owb_logistics_rules import build_logistics_rules
from owb_equipment_combat_rules import build_equipment_combat_rules
from owb_research_audio import build_sound_categories
from owb_production_resource_filters import build_production_resource_filters
from owb_coring_runtime import build_coring_runtime
from owb_coring_presentation import build_coring_presentation
from owb_coring_test_scenario import build_coring_test_scenario
from owb_research_tooltip_icons import build_research_tooltip_icons
from owb_coring_identity import rewrite_game_identities
from rt_research_tabs import CUSTOM_TABS, ORIGINAL_COLUMNS, PAGE_Y, campaign_slot, normalize_layout, tab_position

CREATURES = "fallout_tech_creatures_folder"
REWARDS = "fallout_focus_tree_folder"
SUPPORT = "fallout_support_folder"
NAVAL = "fallout_naval_folder"
NAVAL_MODULES = "fallout_naval_modules_folder"
ROBOTICS = "fallout_robotics_folder"
ELECTRONICS = "fallout_engineering_folder"
LAND = "fallout_land_doctrine_folder"
AIR = "fallout_air_folder"
AIR_DOCTRINE = "fallout_air_doctrine_folder"
NAVAL_DOCTRINE = "fallout_naval_doctrine_folder"
PERKS = "fallout_perks_doctrine_folder"
HORSE = "fallout_horse_tech_folder"
INFANTRY = "fallout_infantry_folder"
VEHICLES = "fallout_vehicle_folder"
INDUSTRY = "fallout_industry_folder"
TRIBAL = "fallout_tech_tribal_folder"
IMPLANTS = "fallout_tech_implant_folder"
# OWB supplies no standalone medium sprite for this successor and three sub-technologies.
SECURITRON_UPGRADES = {"robot_securitron_cnp_tech", "robot_securitron_grenade_software_tech",
                       "robot_securitron_missile_software_tech", "robot_securitron_self_repair_tech"}
REWARDS_WITHOUT_MEDIUM_SPRITES = {"attis_jungle_fighting", "louisiana_terrain_buff", "tohono_fedaykin_tech",
                                  "tohono_ranger_armourers", "tohono_ranger_comms", "tohono_ranger_support"}
UNLABELLED_REWARDS = {"hea_infantry_footman_tech_1", "hea_infantry_footman_tech_2", "hea_infantry_footman_tech_3",
                      "crazy_horns_fire_warriors", "alamo_defenders_unlock_tech", "drug_technology_coffee",
                      "crusader_unit_tech_2", "crusader_unit_tech_3", "nuke_unlock_tech"}


def equipment_page(filename, catalog, outputs, relative):
    source = (SOURCE / f"common/technologies/{filename}.txt").read_bytes().decode("utf-8")
    records = definitions(source, "technologies")
    substitutions = {key: catalog["technologies"][key]["target"] for key in records
                     if catalog["technologies"][key]["target"] != key}
    for body in records.values():
        for need in re.findall(r'\bneed\s*=\s*\{([^{}]*)\}', body):
            for key in re.findall(r'(\w+)\s*=', need):
                if key == "Implant_equipment" and filename == "tech_implant":
                    continue
                substitutions[key] = catalog["equipments"][key]["target"]
        for field, group in direct_blocks(body):
            if field in ("enable_equipments", "enable_subunits"):
                domain = "equipments" if field == "enable_equipments" else "sub_units"
                for key in re.findall(r"\b\w+\b", group):
                    if key in catalog[domain]:
                        substitutions[key] = catalog[domain][key]["target"]
            if field in catalog["sub_units"]:
                substitutions[field] = catalog["sub_units"][field]["target"]
        for prefix, unit, suffix in re.findall(
                r'\b(unit_|experience_gain_)(\w+?)(_design_cost_factor|_combat_factor)\s*=', body):
            if unit in catalog["sub_units"]:
                substitutions[prefix + unit + suffix] = prefix + catalog["sub_units"][unit]["target"] + suffix
    live = rename_atoms(source, substitutions)
    if rename_atoms(live, {v: k for k, v in substitutions.items()}) != source:
        raise ValueError(f"Non-reversible substitutions in {filename}")
    if filename == "tech_implant":
        # OWB capitalizes this key only in battalion demand. Resolve it to the declared archetype.
        live = re.sub(r'(\bneed\s*=\s*\{[^{}]*?)\bImplant_equipment(?=\s*=)',
                      lambda m: m[1] + catalog["equipments"]["implant_equipment"]["target"], live)
        # Expose the page for navigation while retaining the source folder's
        # eligibility restriction on each researchable technology.
        guard = catalog["technologies"]["implant_tech_visibility_tech"]["target"]
        for key in definitions(live, "technologies"):
            pattern = rf'(?m)^(\s*{re.escape(key)}\s*=\s*\{{)'
            live, count = re.subn(pattern, rf'\1\n\t\tallow = {{ has_tech = {guard} }}', live, count=1)
            if count != 1:
                raise ValueError(f"Cannot guard implant technology {key}")
    outputs[relative] = live.encode("utf-8")
    return definitions(live, "technologies")


def build_support(catalog, outputs):
    records = equipment_page("tech_support", catalog, outputs, "common/technologies/owb_support_research.txt")
    effect = SOURCE / "common/scripted_effects/utah_scripted_effects.txt"
    outputs["common/scripted_effects/owb_support_medical_research.txt"] = effect.read_bytes()
    effects = dict(direct_blocks(strip_comments(effect.read_text("utf-8-sig"))))
    if set(effects) != {"boost_sickness_of_soot_recovery_rate", "calculate_soot_weight_delta",
                        "recalculate_soot_remaining_weeks"}:
        raise ValueError("Review updated Utah medical effect dependencies")
    ideas = definitions((SOURCE / "common/ideas/zzz_utah_ideas.txt").read_text("utf-8-sig"), "ideas")
    body = dict(direct_blocks(ideas["country"]))["sickness_of_soot"]
    body = body.replace("picture = generic_catastrophe", "picture = owb_generic_catastrophe")
    outputs["common/ideas/owb_support_medical_research.txt"] = (
        "ideas = {\n\tcountry = {\n\t\tsickness_of_soot = {" + body + "}\n\t}\n}\n").encode()
    return records


def research_ideas(nodes, outputs, catalog):
    needed = {key for body in nodes.values()
              for key in re.findall(r"\b(?:has_idea|add_ideas|add_idea|remove_idea)\s*=\s*(\w+)", body)}
    found = set()
    sections = {}
    categories = set()
    for file, section in (("zzz_tech_ideas", "hidden_ideas"), ("zzz_legion_ideas", "country"),
                          ("fake_tech_ideas", "hidden_ideas"), ("ncr_ideas", "country"), ("zzz_WDN_ideas", "country")):
        source = (SOURCE / f"common/ideas/{file}.txt").read_text("utf-8-sig")
        entries = sections.setdefault(section, [])
        for key, body in direct_blocks(definitions(source, "ideas")[section]):
            if key in needed:
                found.add(key)
                body = body.replace("picture = rejection_of_automation", "picture = owb_rejection_of_automation")
                body = body.replace("picture = legacy_of_navarro", "picture = owb_legacy_of_navarro")
                body = body.replace("picture = han_riot_hounds", "picture = owb_han_riot_hounds")
                bonuses = dict(direct_blocks(body)).get("equipment_bonus", "")
                body = rename_atoms(body, {item: catalog["equipments"][item]["target"] for item, _ in direct_blocks(bonuses)})
                entries.append(f"\t\t{key} = {{{body}}}")
                bonuses = dict(direct_blocks(body)).get("research_bonus", "")
                categories.update(re.findall(r"(\w+)\s*=", bonuses))
    if needed != found:
        raise ValueError(f"Unresolved research ideas {needed - found}")
    groups = [f"\t{section} = {{\n" + "\n".join(entries) + "\n\t}" for section, entries in sections.items()]
    outputs["common/ideas/owb_robot_research.txt"] = ("ideas = {\n" + "\n".join(groups) + "\n}\n").encode()
    return categories


def basic_panel_texture(data):
    with Image.open(BytesIO(data)) as original:
        image = original.convert("RGBA")
    red, green, blue, alpha = image.split()
    # Retain the bevel, transparency and texture of OWB's original nine-slice panel.
    image = Image.merge("RGBA", (red.point(lambda v: round(v * .75)),
                                 green.point(lambda v: round(v * .49)),
                                 blue.point(lambda v: round(v * .38)), alpha))
    encoded = BytesIO()
    image.save(encoded, format="DDS")
    return encoded.getvalue()


def source_page_gui():
    gui = strip_comments((SOURCE / "interface/countrytechtreeview.gui").read_text("utf-8-sig"))
    # Two source doctrine windows indent the opening line more deeply than their body.
    return re.sub(r'(?m)^\t+containerWindowType = \{\n(\t+)name = ',
                  lambda m: m[1][1:] + "containerWindowType = {\n" + m[1] + "name = ", gui)


TAB_ORDER = (INFANTRY, SUPPORT, VEHICLES, ROBOTICS, CREATURES, LAND, AIR, NAVAL,
             NAVAL_MODULES, INDUSTRY, ELECTRONICS, IMPLANTS,
             PERKS, NAVAL_DOCTRINE, AIR_DOCTRINE, TRIBAL, HORSE, TECH_LEVELS, REWARDS)


def preview_navigation(gui, tags, pages, source_gui, source_folders):
    """Keep button positions and keyboard navigation in the campaign's display order."""
    visible = set(pages) | {TECH_LEVELS}
    original_strip = named_block(strip_comments(source_gui), "containerWindowType", "folder_tabs")
    order = TAB_ORDER
    source_tabs = re.findall(r'\bname\s*=\s*"(\w+)_tab"', original_strip)
    if set(order) != set(source_tabs) or visible != set(order) or len(order) != len(set(order)):
        raise ValueError("Every research folder needs one navigation slot")
    for index, key in enumerate(order):
        if key not in visible:
            continue
        button = named_block(gui, "buttonType", key + "_tab")
        positioned, count = re.subn(r'position\s*=\s*\{[^}]*\}', tab_position(campaign_slot(index), False), button)
        if count != 1:
            raise ValueError(f"Ambiguous button position for {key}")
        gui = gui.replace(button, positioned)

    key = []
    strip = named_block(gui, "containerWindowType", "folder_tabs")
    updated_strip = strip
    highlights = [(name, folder, strip) for name, folder in (
        ("highlight_infantry_folder", INFANTRY), ("highlight_engineering_folder", ELECTRONICS),
        ("highlight_industry_folder", INDUSTRY))]
    for folder in (INFANTRY, AIR):
        highlights.append(("highlight_" + folder, folder, original_strip))
    for name, folder, origin in highlights:
        glow = named_block(origin, "iconType", name)
        if origin == strip:
            updated_strip = updated_strip.replace(glow, "")
        key.append(re.sub(r'position\s*=\s*\{[^}]*\}', tab_position(campaign_slot(order.index(folder)), False), glow))
    gui = gui.replace(strip, updated_strip.rstrip()[:-1] + "\n" + "\n".join(key) + "\n\t\t}")
    folders = definitions(tags, "technology_folders")
    host = set(CUSTOM_TABS) | {key for group in ORIGINAL_COLUMNS for key in group}
    entries = [(key, re.sub(r'available\s*=\s*\{[^{}]*\}', 'available = { always = yes }', source_folders[key])
                if key == IMPLANTS else rewrite_game_identities(source_folders[key], context="trigger"))
               for key in order if key in visible]
    for key, body in folders.items():
        if key in visible:
            continue
        if key in host:
            # Keep registered panels and their research. The normal campaign uses the live tags file.
            if "available" in dict(direct_blocks(body)):
                body = re.sub(r'\bavailable\s*=\s*\{', 'available = { always = no ', body, count=1)
            else:
                body += "\n\t\tavailable = { always = no }\n\t"
        entries.append((key, body))
    section = "technology_folders = {\n" + "\n".join(f"\t{key} = {{{body}}}" for key, body in entries) + "\n}"
    tags, count = re.subn(r'(?ms)^technology_folders\s*=\s*\{.*?^\}', lambda m: section, tags)
    if count != 1:
        raise ValueError("Expected a single technology_folders section")
    return gui, tags


def verify_preview_tabs(gui, tags, folders, bindings, outputs):
    seen = set()
    registered = definitions(tags, "technology_folders")
    strip = named_block(gui, "containerWindowType", "folder_tabs")
    if "tier_key_" in strip:
        raise ValueError("Standalone tier legend occupies the navigation strip")
    if "always = yes" not in dict(direct_blocks(registered[IMPLANTS])).get("available", ""):
        raise ValueError("Artifact navigation is not generally visible")
    if [key for key in registered if key in folders] != list(TAB_ORDER):
        raise ValueError("Research folder cycling differs from the displayed tab order")
    for folder in folders:
        button = named_block(gui, "buttonType", folder + "_tab")
        pos = re.search(r'position = \{ x = (\d+) y = (\d+) \}', button)
        x, y = map(int, pos.groups())
        if (x, y) != (22 + campaign_slot(TAB_ORDER.index(folder)) * 91, 0):
            raise ValueError(f"{folder} is outside its assigned tab slot")
        if (x, y) in seen or y != 0 or (x - 22) % 91 or not 22 <= x <= 22 + campaign_slot(len(TAB_ORDER) - 1) * 91:
            raise ValueError(f"{folder} has an invalid or overlapping preview tab")
        seen.add((x, y))
        sprite = re.search(r'quadTextureSprite\s*=\s*"([^"]+)"', button)[1]
        spec = named_block(bindings, "spriteType", sprite)
        path = re.search(r'texturefile\s*=\s*"([^"]+)"', spec, re.I)[1]
        if not re.search(r'noOfFrames\s*=\s*2\b', spec, re.I):
            raise ValueError(f"Missing second frame for {folder}")
        with Image.open(BytesIO(outputs[path]) if path in outputs else ROOT / path) as sheet:
            if sheet.size != (182, 61):
                raise ValueError(f"{folder} tab sheet is {sheet.size}")
        panel = named_block(gui, "containerWindowType", folder)
        if f"position = {{ x=0 y={PAGE_Y} }}" not in panel or "bottom = 24" not in panel:
            raise ValueError(f"{folder} overlaps the strip or clips its viewport")
    for folder in ({key for group in ORIGINAL_COLUMNS for key in group} | set(CUSTOM_TABS)) - folders:
        if "always = no" not in dict(direct_blocks(registered[folder])).get("available", ""):
            raise ValueError(f"Unexpected active campaign tab {folder} in the preview")


def build():
    catalog = inventory()
    tech_dir = SOURCE / "common/technologies"
    original = (tech_dir / "tech_creatures.txt").read_bytes().decode("utf-8")
    creatures = definitions(original, "technologies")
    robots = definitions((tech_dir / "tech_robotics.txt").read_text("utf-8-sig"), "technologies")
    land = definitions((tech_dir / "tech_fallout_land_doctrine.txt").read_text("utf-8-sig"), "technologies")
    air = definitions((tech_dir / "tech_air.txt").read_text("utf-8-sig"), "technologies")
    air_doctrine = definitions((tech_dir / "fallout_air_doctrine.txt").read_text("utf-8-sig"), "technologies")
    perks = definitions((tech_dir / "fallout_perks_doctrine.txt").read_text("utf-8-sig"), "technologies")
    infantry = definitions((tech_dir / "tech_infantry.txt").read_text("utf-8-sig"), "technologies")
    vehicles = definitions((tech_dir / "tech_vehicle.txt").read_text("utf-8-sig"), "technologies")
    source_hidden = (tech_dir / "tech_hidden.txt").read_text("utf-8-sig")
    hidden = definitions(source_hidden, "technologies")

    # Only two colliding company modifiers occur in these trees. A generic rename
    # of all global IDs would corrupt scope names, such as the infantry unit type.
    props = {key for body in creatures.values() for key, _ in direct_blocks(body)}
    unit_keys = props & catalog["sub_units"].keys()
    renames = {key: catalog["sub_units"][key]["target"] for key in unit_keys
               if key != catalog["sub_units"][key]["target"]}
    live = rename_atoms(original, renames)
    if rename_atoms(live, {v: k for k, v in renames.items()}) != original:
        raise ValueError("Creature research mapping was not reversible")
    outputs = {"common/technologies/owb_creature_research.txt": live.encode("utf-8")}
    build_registries(catalog, outputs)
    build_research_scenario(catalog, outputs)
    build_logistics_rules(outputs)
    build_equipment_combat_rules(outputs)
    projects = equipment_page("special_projects_tech", catalog, outputs, "common/technologies/owb_special_projects_tech.txt")
    if any("folder" in dict(direct_blocks(body)) for body in projects.values()):
        raise ValueError("Review newly visible OWB special project technology")
    project_names = {key: item["target"] for key, item in catalog["technologies"].items() if item["target"] in projects}
    project_labels, found = localization([*sorted((GAME / "localisation/english").glob("*special*english.yml")),
                                      SOURCE / "localisation/replace/replace_buildings_l_english.yml"], project_names, ())
    if project_names.keys() - found != {"commercial_nuclear_reactor_tech", "stronghold_network_tech", "mega_ship_hull_carrier"}:
        raise ValueError("Review updated special project localization")
    outputs["localisation/english/owb_special_project_tech_l_english.yml"] = project_labels
    # Native trade and supply use the canonical convoy family. Override its file only in the comparison playset.
    convoy = EQUIPMENT_DIR + "/convoys.txt"
    convoy_source = (SOURCE / EQUIPMENT_DIR / "ship_convoys.txt").read_bytes()
    if definitions(convoy_source.decode("utf-8-sig"), "equipments").keys() != {"convoy", "convoy_1"}:
        raise ValueError("Review updated OWB convoy equipment")
    for key in ("convoy", "convoy_1"):
        if catalog["equipments"][key]["existing"] != [f"{GAME.name}/{convoy}"]:
            raise ValueError(f"Review changed host ownership of {key}")
    if definitions((GAME / convoy).read_text("utf-8-sig"), "equipments").keys() != {"convoy", "convoy_1"}:
        raise ValueError("Overriding convoys would hide unrelated host equipment")
    outputs[convoy] = convoy_source
    gate_defs = equipment_page("tech_hidden", catalog, outputs, "common/technologies/owb_creature_reward_gates.txt")
    support = build_support(catalog, outputs)
    pages = {CREATURES: creatures, REWARDS: gate_defs, SUPPORT: support}
    for folder, filename in [(NAVAL, "tech_naval"), (NAVAL_MODULES, "tech_naval_modules"), (ROBOTICS, "tech_robotics"),
                             (ELECTRONICS, "tech_engineering"), (LAND, "tech_fallout_land_doctrine"),
                             (AIR, "tech_air"), (AIR_DOCTRINE, "fallout_air_doctrine"),
                             (NAVAL_DOCTRINE, "fallout_naval_doctrine"), (PERKS, "fallout_perks_doctrine"),
                             (HORSE, "tech_horse"), (INFANTRY, "tech_infantry"), (VEHICLES, "tech_vehicle"),
                             (INDUSTRY, "tech_industry"), (TRIBAL, "tech_tribal"), (IMPLANTS, "tech_implant")]:
        pages[folder] = equipment_page(filename, catalog, outputs, f"common/technologies/owb_{filename}.txt")
    idea_categories = research_ideas(robots | air | air_doctrine | infantry | vehicles | hidden | pages[TRIBAL], outputs, catalog)
    build_generators(pages[INDUSTRY], outputs)
    build_enclave_research(catalog, outputs)
    trigger = (SOURCE / "common/scripted_triggers/country_triggers.txt").read_text("utf-8-sig")
    country_triggers = dict(direct_blocks(strip_comments(trigger)))
    body = country_triggers["is_naval_tag"]
    outputs["common/scripted_triggers/owb_naval_research.txt"] = f"is_naval_tag = {{{body}}}\n".encode()
    robotic = country_triggers["is_robotic_civilization"]
    outputs["common/scripted_triggers/owb_infantry_research.txt"] = f"is_robotic_civilization = {{{robotic}}}\n".encode()
    research_country_triggers = ("is_brotherhood_nation", "is_tribal_nation", "is_super_mutant_nation")
    outputs["common/scripted_triggers/owb_research_dependencies.txt"] = (
        "\n".join(f"{key} = {{{country_triggers[key]}}}" for key in research_country_triggers) + "\n"
    ).encode()
    rules = (SOURCE / "common/game_rules/00_game_rules.txt").read_text("utf-8-sig")
    logger = dict(direct_blocks(strip_comments(rules)))["unit_logger_rule"]
    outputs["common/game_rules/owb_research_logger.txt"] = f"unit_logger_rule = {{{logger}}}\n".encode()
    # This descriptor belongs to the standalone QA overlay; never replace Azir's own.
    host = (ROOT / "descriptor.mod").read_text("utf-8-sig")
    dependency = re.search(r'(?m)^name\s*=\s*"([^"]+)"', host)[1]
    version = re.search(r'(?m)^supported_version\s*=\s*"([^"]+)"', host)[1]
    outputs["descriptor.mod"] = (f'name="Azir - OWB Research Preview"\nversion="1"\n'
                                 f'dependencies={{ "{dependency}" }}\nsupported_version="{version}"\n').encode()

    source_gui = source_page_gui()
    folder_gfx = (SOURCE / "interface/z_fallout_technology_folders.gfx").read_text("utf-8-sig")
    tech_gfx = (SOURCE / "interface/z_fallout_technologies.gfx").read_text("utf-8-sig")
    horse_gfx = (SOURCE / "interface/z_fallout_technologies_horse.gfx").read_text("utf-8-sig")
    sounds = []
    for kind, file in (("sound", "fallout_sound"), ("soundeffect", "fallout_soundeffects")):
        script = (SOURCE / f"sound/{file}.asset").read_text("utf-8-sig")
        sounds.append(named_block(script, kind, "click_horse"))
    outputs["sound/owb_horse_research.asset"] = ("\n".join(sounds) + "\n").encode()
    clip = re.search(r'\bfile\s*=\s*"([^"]+)"', sounds[0])[1]
    outputs["sound/" + clip] = (SOURCE / "sound" / clip).read_bytes()
    doctrine_gfx = (SOURCE / "interface/z_fallout_doctrines.gfx").read_text("utf-8-sig")
    faction_gfx = (SOURCE / "interface/z_fallout_technologies_faction.gfx").read_text("utf-8-sig")
    active_sprites = (ROOT / "interface/owb_tech_levels.gfx").read_text("utf-8-sig")
    sprites = {"GFX_idea_owb_generic_catastrophe": '\tspriteType = {\n\t\tname = "GFX_idea_owb_generic_catastrophe"\n'
               '\t\ttexturefile = "gfx/interface/ideas/generic_catastrophe.dds"\n\t}'}
    headers = set()
    build_implant_events(pages[IMPLANTS], outputs, sprites)
    build_research_decisions(catalog, outputs, sprites)
    build_doctrine_dependencies(land | perks, catalog, outputs, sprites, infantry | vehicles | hidden)
    build_aircraft(catalog, outputs)
    build_land_models(outputs)
    modifier_dir = SOURCE / "common/modifier_definitions"
    modifiers = {}
    uses = [*pages[ELECTRONICS].values(), *pages[INDUSTRY].values(),
            outputs["common/decisions/owb_research_caps.txt"].decode()]
    for file in ("distance_modifiers_definitions", "exodus_modifier_definitions"):
        for key, body in direct_blocks(strip_comments((modifier_dir / (file + ".txt")).read_text("utf-8-sig"))):
            if any(re.search(rf'\b{key}\s*=', text) for text in uses):
                modifiers[key] = body
    outputs["common/modifier_definitions/owb_electronics.txt"] = "\n".join(
        f"{key} = {{{body}}}\n" for key, body in modifiers.items()).encode()
    font_script = (SOURCE / "interface/z_fallout_font.gfx").read_text("utf-8-sig")
    _, fonts = next(direct_blocks(strip_comments(font_script)))
    for kind, body in direct_blocks(fonts):
        if kind.lower() != "bitmapfont":
            continue
        font = re.search(r'\bname\s*=\s*"(monofont_(?:16|24))"', body)
        if font:
            key = font[1]
            body = body.replace(f'"{key}"', f'"owb_{key}"').replace("gfx/fonts/", ASSETS + "/fonts/")
            sprites["owb_" + key] = f"bitmapfont = {{{body}}}"
            for ext in ("dds", "fnt"):
                outputs[f"{ASSETS}/fonts/{key}.{ext}"] = (SOURCE / f"gfx/fonts/{key}.{ext}").read_bytes()
    idea_art = (SOURCE / "interface/z_fallout_ideas.gfx").read_text("utf-8-sig")
    _, registry = next(direct_blocks(strip_comments(idea_art)))
    for picture in ("rejection_of_automation", "legacy_of_navarro", "han_riot_hounds"):
        name, target = f"GFX_idea_{picture}", f"GFX_idea_owb_{picture}"
        matches = {body.strip() for kind, body in direct_blocks(registry)
                   if kind.lower() == "spritetype" and f'"{name}"' in body}
        if len(matches) != 1:
            raise ValueError(f"Missing or conflicting source artwork for {name}")
        sprites[target] = "spriteType = {\n" + matches.pop().replace(name, target) + "\n}"
    panels, buttons, items = [], [], []
    tech_aliases = {info["target"]: key for key, info in catalog["technologies"].items() if key != info["target"]}
    for folder, nodes in pages.items():
        panel = named_block(source_gui, "containerWindowType", folder)
        for target, key in tech_aliases.items():
            if target in nodes:
                panel = panel.replace(f'"{key}_tree"', f'"{target}_tree"')
        panel = panel.replace('"pipboy_32"', '"owb_levels_32"')
        panel = re.sub(r'"(monofont_(?:16|24))"', r'"owb_\1"', panel)
        def bind_label(match):
            headers.add(match[2])
            return f'{match[1]}"OWB_{match[2]}"'

        panel = re.sub(r'(\b(?:text|pdx_tooltip)\s*=\s*)"(\w+)"', bind_label, panel)
        for name in set(re.findall(r'(?:spriteType|quadTextureSprite)\s*=\s*"(GFX_\w+)"', panel)):
            target = name.replace("GFX_", "GFX_owb_", 1)
            panel = panel.replace(f'"{name}"', f'"{target}"')
            if f'"{target}"' not in active_sprites:
                kind = "corneredTileSpriteType" if "tiled" in name else "spriteType"
                registry = folder_gfx + "\n" + horse_gfx
                if name == "GFX_strategic_destruction_bg":
                    registry = (GAME / "interface/countrytechnologyview.gfx").read_text("utf-8-sig")
                sprites[target] = named_block(registry, kind, name).replace(name, target)
        panels.append(panel)
        tab = named_block(source_gui, "buttonType", folder + "_tab")
        buttons.append(tab)
        name = re.search(r'quadTextureSprite\s*=\s*"([^"]+)"', tab)[1]
        sprites[name] = named_block(folder_gfx, "spriteType", name)
        registry = dict(direct_blocks(strip_comments(folder_gfx)))["spriteTypes"]
        for kind, body in direct_blocks(registry):
            widget = re.search(rf'\bname\s*=\s*"(GFX_technology_{folder}_\w+)"', body)
            if widget:
                name = widget[1]
                block = f"{kind} = {{{body}}}".replace("//", "/")
                if name in sprites and sprites[name].split() != block.split():
                    raise ValueError(f"Conflicting source definitions for {name}")
                sprites[name] = block
        for suffix in (("item",) if folder in (LAND, INDUSTRY) else ("item", "small_item")):
            items.append(named_block(source_gui, "containerWindowType", f"techtree_{folder}_{suffix}"))
    all_nodes = {key: body for page in pages.values() for key, body in page.items()}
    node_art = {}
    for source in (horse_gfx, doctrine_gfx, faction_gfx, tech_gfx):
        for section, registry in direct_blocks(strip_comments(source)):
            if section.lower() != "spritetypes":
                continue
            for kind, body in direct_blocks(registry):
                match = re.search(r'\bname\s*=\s*"(GFX_\w+_medium)"', body)
                if kind.lower() == "spritetype" and match:
                    # The source supplies a later custom counter for its placeholder civilization icon.
                    node_art[match[1]] = f"{kind} = {{{body}}}"
    for key, body in all_nodes.items():
        name = f"GFX_{tech_aliases.get(key, key)}_medium"
        if name in node_art:
            target = f"GFX_{key}_medium"
            sprites[target] = node_art[name].replace(f'"{name}"', f'"{target}"')
        elif "folder" in dict(direct_blocks(body)) and key not in SECURITRON_UPGRADES | REWARDS_WITHOUT_MEDIUM_SPRITES:
            raise ValueError(f"Missing visible technology sprite {key}")

    models = model_pictures(node_art, catalog["technologies"], catalog["equipments"])
    sprites.update(models)
    outputs["localisation/english/owb_country_equipment_l_english.yml"] = country_equipment_labels(
        catalog["technologies"], catalog["equipments"])

    def relocate(m):
        old = Path(m[1]).as_posix()
        if scene := research_scene(old):
            return m[0].replace(m[1], scene)
        texture = SOURCE / old
        if not texture.is_file():
            texture = GAME / old
        rel = ASSETS + "/" + old.removeprefix("gfx/interface/")
        outputs[rel] = texture.read_bytes()
        if old.endswith("/yellow_tiled_research_bg.dds"):
            outputs[rel] = basic_panel_texture(outputs[rel])
        if old.endswith(("/techtree_tab_horse_tree.dds", "/techtree_tab_tribal.dds", "/techtree_tab_implant.dds")):
            # Keep the narrower source glyphs at native size in both standard hit boxes.
            with Image.open(BytesIO(outputs[rel])) as source:
                if source.size != (126, 61):
                    raise ValueError(f"Review {old} dimensions {source.size}")
                sheet = Image.new("RGBA", (182, 61))
                for frame in range(2):
                    tile = source.crop((frame * 63, 0, (frame + 1) * 63, 61)).convert("RGBA")
                    sheet.paste(tile, (frame * 91 + 14, 0))
                encoded = BytesIO()
                sheet.save(encoded, format="DDS")
                outputs[rel] = encoded.getvalue()
        return m[0].replace(m[1], rel)

    bindings = "\n".join(re.sub(r'(?:texturefile|animationmaskfile)\s*=\s*"([^"]+)"', relocate, sprites[k], flags=re.I)
                         for k in sorted(sprites))
    # Tech Levels inherits the older orange Basic frame from Azir.
    outputs[ASSETS + "/tiled_research_bg.dds"] = basic_panel_texture(
        (SOURCE / "gfx/interface/tiled_research_bg.dds").read_bytes())
    outputs["interface/owb_creature_research.gfx"] = ("spriteTypes = {\n" + bindings + "\n}\n").encode()
    gui_rel = "interface/countrytechtreeview.gui"
    gui = (ROOT / gui_rel).read_text("utf-8-sig")
    for key, blocks, anchor in [
        ("creature research panels", panels, '\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"'),
        ("creature preview tabs", buttons, '\t\t\tbuttonType = {\n\t\t\t\tname = "infantry_folder_tab"'),
        ("creature research widgets", items, '\tcontainerWindowType = {\n\t\tname = "techtree_infantry_folder_small_item"'),
    ]:
        gui = insert_section(gui, key, "\n\n".join(blocks), anchor)
    categories = {key for records in pages.values() for body in records.values() for prop, group in direct_blocks(body)
                  if prop == "categories" for key in group.split()}
    categories.update(idea_categories)
    tags_rel = "common/technology_tags/00_technology.txt"
    tags = (ROOT / tags_rel).read_text("utf-8-sig")
    host_categories = set(dict(direct_blocks(strip_comments(tags)))["technology_categories"].split())
    tags = insert_section(tags, "creature categories", "\n".join("\t" + k for k in sorted(categories-host_categories)),
                          "\tlight_air\n")
    source_folders = definitions((SOURCE / tags_rel).read_text("utf-8-sig"), "technology_folders")
    gui, tags = preview_navigation(normalize_layout(gui), tags, pages, source_gui, source_folders)
    verify_preview_tabs(gui, tags, set(pages) | {TECH_LEVELS}, bindings + "\n" + active_sprites, outputs)
    outputs[gui_rel] = gui.encode()
    outputs[tags_rel] = tags.encode()
    labels = ({tech_aliases.get(key, key) for key in all_nodes} | pages.keys() | headers |
              {"sickness_of_soot", "boost_sickness_of_soot_recovery_rate_tt", "UNLOCK_DIVISION_TEMPLATE"})
    labels.add("national_spirit_rejection_of_automation")
    labels.update(modifiers)
    labels.update({"ncr_brotherhood_hegemony", "is_robotic_civilization_tt", "is_brotherhood_nation_tt",
                   "is_tribal_nation_tt", "is_super_mutant_nation_tt", "warden_doggos_cost_idea"})
    labels.update(re.findall(r'"(RULE_\w+)"', logger))
    labels.update(key for body in (robots | gate_defs | pages[ELECTRONICS] | land | perks | air | air_doctrine |
                                   infantry | vehicles | pages[TRIBAL] | pages[INDUSTRY] | pages[IMPLANTS]).values()
                  for key in re.findall(r"\bcustom_(?:effect|modifier)_tooltip\s*=\s*(\w+)", body))
    keys = {key: key for key in labels | categories}
    keys.update({key: target for target, key in tech_aliases.items() if target in all_nodes})
    keys.update({header: "OWB_" + header for header in headers})
    loc_dir = SOURCE / "localisation"
    tech_loc = loc_dir / "english/Technology_and_Equipment"
    loc, found = localization([tech_loc / "technology_creatures_l_english.yml",
                               tech_loc / "technology_support_l_english.yml",
                               tech_loc / "technology_naval_l_english.yml",
                               tech_loc / "technology_robotics_l_english.yml",
                               tech_loc / "technology_air_l_english.yml",
                               tech_loc / "technology_infantry_l_english.yml",
                               tech_loc / "technology_vehicles_l_english.yml",
                               tech_loc / "technology_industry_l_english.yml",
                               tech_loc / "technology_tribal_l_english.yml",
                               tech_loc / "technology_implants_l_english.yml",
                               loc_dir / "english/NCR/NCR_l_english.yml",
                               loc_dir / "english/CAF/CAF_l_english.yml", loc_dir / "english/GRD/focus_GRD_l_english.yml",
                               loc_dir / "english/ORO/focus_ORO_l_english.yml", loc_dir / "english/WOO/WOO_loc_l_english.yml",
                               loc_dir / "english/fallout_game_rules_l_english.yml",
                               loc_dir / "english/tooltips_country_triggers_l_english.yml",
                               tech_loc / "technology_horse_l_english.yml",
                               loc_dir / "replace/technology_engineering_l_english.yml",
                               tech_loc / "technology_doctrines_l_english.yml",
                               loc_dir / "english/caps_l_english.yml",
                               loc_dir / "english/tooltips_generic_l_english.yml",
                               loc_dir / "english/exodus_l_english.yml",
                               loc_dir / "english/modifiers_distance_l_english.yml",
                               loc_dir / "english/CES/ideas_CES_l_english.yml",
                               loc_dir / "replace/technology_navalmodules_l_english.yml",
                               tech_loc / "technology_hidden_l_english.yml",
                               loc_dir / "english/Utah/ideas_utah_l_english.yml",
                               loc_dir / "english/Utah/tooltips_utah_l_english.yml",
                               loc_dir / "replace/technology_core_l_english.yml",
                               loc_dir / "replace/fallout_equipment_l_english.yml",
                               loc_dir / "replace/fallout_units_l_english.yml",
                               loc_dir / "replace/replace_equipment_l_english.yml",
                               loc_dir / "replace/replace_core_l_english.yml"], keys, [])
    missing = labels - found
    wing_labels = outputs["localisation/english/owb_air_wings_l_english.yml"].decode("utf-8-sig")
    for key in missing & air.keys():
        fields = dict(direct_blocks(pages[AIR][key]))
        model = fields.get("enable_equipments", "").strip()
        if "folder" not in fields and re.search(rf"(?m)^\s*{re.escape(model)}:", wing_labels):
            # OWB's unlabelled aircraft variants display the enabled equipment.
            missing.remove(key)
    if missing != {"railway_gun_tech_4", "brk_black_flag_ships_tech", "brk_palace_ships_tech"} | UNLABELLED_REWARDS:
        raise ValueError(f"Review source localization coverage {missing}")
    for key, wording in ((IMPLANTS, "Artifacts"), (IMPLANTS + "_desc", "Research artifacts and their upgrades.")):
        loc, count = re.subn(rb'(?m)^(\s*' + key.encode() + rb':\d* )"[^"\r\n]*"',
                             rb'\g<1>"' + wording.encode() + b'"', loc)
        if count != 1:
            raise ValueError(f"Expected one research tab localization for {key}")
    outputs["localisation/english/owb_creature_research_l_english.yml"] = loc
    pages[CREATURES] = definitions(live, "technologies")
    verify_links(pages, outputs, renames, catalog)
    build_coring_runtime(catalog, outputs)
    build_coring_presentation(outputs)
    build_coring_test_scenario(outputs)
    build_research_tooltip_icons(outputs)
    build_sound_categories(outputs)
    build_production_resource_filters(outputs)
    return outputs


def verify_links(pages, outputs, renames, catalog):
    gui = outputs["interface/countrytechtreeview.gui"].decode()
    def installed(folder, wrapper):
        result = {}
        for file in (ROOT / folder).glob("owb_*.txt"):
            result.update(definitions(file.read_text("utf-8-sig"), wrapper))
        for rel, data in outputs.items():
            path = Path(rel)
            if path.parent.as_posix() == folder and path.suffix == ".txt":
                result.update(definitions(data.decode("utf-8-sig"), wrapper))
        return result

    equipment = installed(EQUIPMENT_DIR, "equipments")
    units = installed("common/units", "sub_units")
    modules = installed(EQUIPMENT_DIR + "/modules", "equipment_modules")
    equipment_links(equipment, units)
    techs = installed("common/technologies", "technologies")
    for domain, records in (("sub_units", units), ("equipments", equipment),
                            ("technologies", techs), ("equipment_modules", modules)):
        expected = {item["target"] for item in catalog[domain].values()}
        if domain == "technologies":
            expected.update(LEGACY_TECH_IDS)
        if expected != records.keys():
            raise ValueError(f"{domain} differs from OWB inventory: {expected ^ records.keys()}")
    equipment_names = {key: item["target"] for key, item in catalog["equipments"].items()}
    for file in sorted((SOURCE / "common/units").glob("*.txt")):
        for wrapper, group in direct_blocks(strip_comments(file.read_text("utf-8-sig"))):
            if wrapper != "sub_units":
                continue
            for key, original in direct_blocks(group):
                target = catalog["sub_units"][key]["target"]
                mapped = rename_atoms(original, equipment_names)
                for field in ("need", "essential"):
                    expected = dict(direct_blocks(mapped)).get(field, "").split()
                    actual = dict(direct_blocks(units[target])).get(field, "").split()
                    if expected != actual:
                        raise ValueError(f"{target}: {field} differs from installed OWB")
    def host_file(relative, wrapper):
        source = ROOT / relative
        if not source.is_file():
            source = inherited_file(relative)
        return definitions(source.read_text("utf-8-sig"), wrapper)
    buildings = host_file("common/buildings/00_buildings.txt", "buildings") | installed("common/buildings", "buildings")
    # OWB's hidden Habakkuk reward references these two stock definitions.
    # Limit the fallback to that reward so it cannot hide a missing OWB item elsewhere.
    carrier = host_file(EQUIPMENT_DIR + "/ship_hull_carrier.txt", "equipments")
    deck = host_file(EQUIPMENT_DIR + "/modules/00_ship_modules.txt", "equipment_modules")
    incoming = set()
    unlocks = {"enable_subunits": units, "enable_equipments": equipment, "enable_equipment_modules": modules}
    for ident, body in techs.items():
        for prop, group in direct_blocks(body):
            if prop in unlocks:
                allowed = unlocks[prop]
                if ident == "mega_ship_hull_carrier" and prop == "enable_equipments":
                    allowed = allowed | {"ship_hull_mega_carrier": carrier["ship_hull_mega_carrier"]}
                if ident == "mega_ship_hull_carrier" and prop == "enable_equipment_modules":
                    allowed = allowed | {"big_ship_deck_space": deck["big_ship_deck_space"]}
                group = re.sub(r'\blimit\s*=\s*\{\s*has_dlc\s*=\s*"Thunder at Our Gates"\s*\}', "", group)
                if missing := set(group.split()) - allowed.keys():
                    raise ValueError(f"{ident} has missing {prop} {missing}")
            if prop == "enable_building":
                building = re.search(r'\bbuilding\s*=\s*(\w+)', group)[1]
                if building not in buildings:
                    raise ValueError(f"{ident} enables missing building {building}")
            if prop == "path":
                incoming.update(re.findall(r"\bleads_to_tech\s*=\s*(\w+)", group))
            if prop == "dependencies":
                if missing := set(re.findall(r"(\w+)\s*=", group)) - techs.keys():
                    raise ValueError(f"{ident} requires missing technologies {missing}")
            if prop.lower() in ("xor", "sub_technologies") and set(group.split()) - techs.keys():
                raise ValueError(f"{ident} has an unresolved {prop}")
        for reward in re.findall(r'\bload_oob\s*=\s*"([^"]+)"', body):
            path = f"history/units/{reward}.txt"
            if path not in outputs and not (ROOT / path).is_file():
                raise ValueError(f"Missing template reward {reward}")
        if missing := set(re.findall(r"\b(?:has_tech|is_researching_technology)\s*=\s*(\w+)", body)) - techs.keys():
            raise ValueError(f"{ident} tests missing technologies {missing}")
    if incoming - techs.keys() or set(renames.values()) - units.keys():
        raise ValueError("Unresolved path or support modifier")
    for folder, records in pages.items():
        roots = {i for i, body in records.items() if "folder" in dict(direct_blocks(body))} - incoming
        panel = named_block(gui, "containerWindowType", folder)
        grids = set(re.findall(r'\bgridboxtype\s*=\s*\{\s*name\s*=\s*"(\w+)_tree"', panel, re.I))
        # OWB retains some empty grids for technologies absent from its own scripts.
        if roots != grids & techs.keys():
            raise ValueError(f"Active grid mismatch for {folder}: {roots ^ (grids & techs.keys())}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="directory for the native research overlay")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--register-preview", action="store_true",
                        help="also write or check the local mod descriptor for manual launcher selection")
    args = parser.parse_args()
    if args.output.resolve() == ROOT.resolve():
        parser.error("Choose a separate preview directory; the overlay has its own descriptor and navigation.")
    if args.output.resolve().is_relative_to(SOURCE.resolve()):
        parser.error("Choose an output outside the verified OWB baseline.")
    outputs = build()
    files = {args.output / rel: data for rel, data in outputs.items()}
    if args.register_preview:
        descriptor = ROOT.parent / "azir_owb_research_preview.mod"
        data = outputs["descriptor.mod"] + f'path="{args.output.resolve().as_posix()}"\n'.encode()
        if descriptor.exists() and not descriptor.read_bytes().startswith(b'name="Azir - OWB Research Preview"\n'):
            parser.error(f"Existing launcher descriptor belongs to another mod: {descriptor}")
        files[descriptor] = data
    for path, data in files.items():
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"Overlay differs at {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    for name, data in outputs.items():
        if name.startswith("common/technologies/"):
            print(f"{Path(name).stem}: {len(definitions(data.decode('utf-8-sig'), 'technologies'))} technologies")
    print(f"Verified {len(outputs)} preview files.")


if __name__ == "__main__":
    main()
