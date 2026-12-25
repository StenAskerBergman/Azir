"""Static integrity check for the Runeterra doctrine expansion and its assets."""

from __future__ import annotations

import re
from pathlib import Path

import build_rt_doctrine_expansion as army
import build_rt_doctrine_specializations as specialist
import build_rt_capability_pages as capability
import build_rt_legacy_air_gates as inherited_air
import build_rt_drake_air_routes as drakes
import build_rt_research_finish_pages as pages
import build_rt_silverwing_focus as silverwing
from rt_research_tabs import PAGE_Y
from validate_rt_research_tabs import main as verify_tab_strip
from validate_rt_research_tabs import effective_sprites, texture_path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "common/technologies/rt_land_doctrine.txt"
EXPANSION = army.OUT
SPECIALIZATIONS = specialist.OUT
GUI = ROOT / "interface/countrytechtreeview.gui"
TAGS = ROOT / "common/technology_tags/00_technology.txt"


def block(text: str, ident: str) -> str:
    match = re.search(rf"(?m)^\s*{re.escape(ident)} = \{{", text)
    if not match:
        raise AssertionError(f"Missing technology {ident}")
    depth = 0
    quoted = False
    comment = False
    for pos in range(match.end() - 1, len(text)):
        char = text[pos]
        if char == "\n":
            comment = False
        if comment:
            continue
        if char == "#" and not quoted:
            comment = True
        elif char == '"':
            quoted = not quoted
        elif not quoted:
            if char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    return text[match.start():pos + 1]
    raise AssertionError(f"Unclosed technology {ident}")


def dds(path: Path, width: int, height: int) -> None:
    data = path.read_bytes()[:128]
    assert data[:4] == b"DDS " and data[84:88] == b"DXT5", path
    assert int.from_bytes(data[16:20], "little") == width, path
    assert int.from_bytes(data[12:16], "little") == height, path


def balanced(path: Path) -> None:
    depth = 0
    quoted = False
    escaped = False
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        for char in line:
            if char == '"' and not escaped:
                quoted = not quoted
            if not quoted and char == "#":
                break
            if not quoted:
                depth += (char == "{") - (char == "}")
                assert depth >= 0, path
            escaped = char == "\\" and not escaped
        escaped = False
    assert depth == 0 and not quoted, path


def verify_finish_pages(gui: str, categories: str) -> None:
    loc_path = ROOT / "localisation/english/rt_research_records_l_english.yml"
    loc = loc_path.read_text(encoding="utf-8-sig")
    assert loc_path.read_bytes().startswith(b"\xef\xbb\xbf")
    folder_tabs = [gui.index(f'name = "{folder}_tab"') for folder in pages.CUSTOM_TABS]
    assert folder_tabs == sorted(folder_tabs)  # validate_rt_research_tabs.py checks the folder cycle order.
    assert all(f"{folder} = {{" in categories for folder in pages.CUSTOM_TABS)
    assert pages.move_tabs(gui) == gui
    for folder in pages.CUSTOM_TABS:
        assert re.search(rf'name = "{folder}"\s+position = \{{ x=0 y={PAGE_Y} \}}', gui), folder

    tech = ROOT / "common/technologies/rt_ranged_arms.txt"
    equipment = ROOT / "common/units/equipment/rt_ranged_arms.txt"
    companies = ROOT / "common/units/rt_ranged_companies.txt"
    gates = ROOT / "common/scripted_triggers/rt_ranged_arms.txt"
    scripted_loc = ROOT / "common/scripted_localisation/rt_research_records.txt"
    for path in (tech, equipment, companies, gates, scripted_loc, pages.GFX):
        balanced(path)
    for tech_id, family, company in (
        ("rt_sling_drills", "infantry_equipment", "rt_slinger_company"),
        ("rt_bow_workshops", "infantry_equipment", "rt_archer_company"),
        ("rt_powder_armories", "rt_powder_kit", "rt_powder_company"),
    ):
        tech_body = block(tech.read_text(), tech_id)
        shared = family == "infantry_equipment"
        model = {"rt_sling_drills": "owb_infantry_equipment_1", "rt_bow_workshops": "ballistic_equipment_1"}.get(tech_id, f"{family}_1")
        assert f"enable_equipments = {{ {model} }}" in tech_body
        assert f"enable_subunits = {{ {company} }}" in tech_body
        source = equipment.with_name("owb_inf_infantry_eq.txt") if shared else equipment
        assert f"archetype = {family}" in block(source.read_text(), model)
        assert f"need = {{ {family} =" in block(companies.read_text(), company)
        assert gui.count(f'name = "{tech_id}_tree"') == 1
        assert f'GFX_{tech_id}_medium' in pages.GFX.read_text()
        assert f" {company}:0 " in loc
    assert "allow_branch = { rt_has_powder_armories = yes }" in block(tech.read_text(), "rt_powder_armories")
    powder_kit = block(equipment.read_text(), "rt_powder_kit")
    production_gate = block(powder_kit, "can_be_produced")
    scripted_gate = block(gates.read_text(), "rt_has_powder_armories")
    normalize = lambda value: re.sub(r"\s+", "", value.split("=", 1)[1])
    assert normalize(production_gate) == normalize(scripted_gate), "powder production gate differs from shared eligibility"
    for folder in pages.TAB_ICONS:
        dds(ROOT / f"gfx/interface/techtree/{folder}_tab.dds", 182, 61)
    for entries in pages.RECORDS.values():
        for entry in entries:
            assert f'text = "RT_{entry}_BODY"' in gui
            assert f" RT_{entry}_BODY:0 " in loc
    for function in re.findall(r"\[(GetRt\w+)\]", loc):
        assert f"name = {function}" in scripted_loc.read_text()
    relic_tech = ROOT / "common/technologies/rt_mythic_relics.txt"
    relic_equipment = ROOT / "common/units/equipment/rt_mythic_relics.txt"
    relic_company = ROOT / "common/units/rt_mythic_companies.txt"
    for path in (relic_tech, relic_equipment, relic_company):
        balanced(path)
    assert "enable_subunits = { rt_iceborn_retainer_company }" in block(relic_tech.read_text(), "rt_true_ice_retainers")
    assert "can_be_produced = { always = no }" in block(relic_equipment.read_text(), "rt_true_ice_armament")
    assert "need = { rt_true_ice_armament = 24 }" in block(relic_company.read_text(), "rt_iceborn_retainer_company")
    freljord = (ROOT / "common/decisions/FRE_freljord_decisions.txt").read_text()
    requisition = block(freljord, "FRO_equip_iceborn_retainers")
    for required in ("fire_only_once = yes", "has_idea = FRO_true_ice_harvest",
                     "rt_true_ice_retainers = 1", "type = rt_true_ice_armament_1 amount = 24"):
        assert required in requisition


def main() -> None:
    original = ORIGINAL.read_text(encoding="utf-8-sig")
    expansion = EXPANSION.read_text(encoding="utf-8-sig")
    specials = SPECIALIZATIONS.read_text(encoding="utf-8-sig")
    gui = GUI.read_text(encoding="utf-8-sig")
    categories = TAGS.read_text(encoding="utf-8-sig")
    all_text = original + expansion + specials
    for path in (ORIGINAL, EXPANSION, SPECIALIZATIONS, GUI,
                 ROOT / "common/scripted_triggers/rt_land_doctrine_triggers.txt",
                 ROOT / "common/on_actions/rt_land_doctrine_on_actions.txt",
                 ROOT / "events/Icathian_events.txt", army.GFX, specialist.GFX,
                 army.BG_GFX, specialist.BG_GFX, capability.GFX):
        balanced(path)
    roots = army.OLD_ROOTS + [f"rt_{key}_{army.parse_nodes(value['nodes'])[0][0]}" for key, value in army.ROOTS.items()]
    expansion_ids = [f"rt_{root}_{suffix}" for root, value in army.ROOTS.items()
                     for suffix, *_ in army.parse_nodes(value["nodes"])]
    specialization_ids = [node[0] for raw, _, _ in specialist.PANELS.values()
                          for node in specialist.rows(raw)]
    all_ids = set(re.findall(r"(?m)^\s+(rt_[a-z0-9_]+) = \{", all_text))
    assert len(roots) == 11 and len(expansion_ids) == 77 and len(specialization_ids) == 29
    assert len(all_ids) == 70 + 77 + 29, (len(all_ids), 176)
    for ident in roots:
        body = block(all_text, ident)
        found = re.search(r"\bXOR = \{([^}]*)\}", body)
        assert found, ident
        choices = set(found.group(1).split())
        assert choices == set(roots) - {ident}, (ident, choices)
        assert gui.count(f'name = "{ident}_tree"') == 1, ident
    arcane = block(original, "rt_arcane_cadres")
    assert "XOR =" not in arcane
    assert "name = rt_arcane_magic_folder" in arcane
    assert "has_country_flag = rt_magic_practice_access" in arcane
    assert "has_tech = rt_arcane_cadres" in arcane
    assert "tag = MRE" in arcane
    assert "rt_arcane_cadres" not in " ".join(block(all_text, ident).split("XOR = {", 1)[1].split("}", 1)[0] for ident in roots)
    assert gui.count('name = "rt_arcane_cadres_tree"') == 1
    assert gui.count('name = "rt_arcane_magic_folder"') == 1
    assert gui.count('name = "IXT_elemental_engineering_design_tree"') == 1
    ixtali = block((ROOT / "common/technologies/IXT_elemental_engineers.txt").read_text(encoding="utf-8-sig"),
                   "IXT_elemental_engineering_design")
    assert "name = rt_arcane_magic_folder" in ixtali
    assert "IXT_is_elemental_engineering_owner = yes" in ixtali
    assert "rt_arcane_magic_folder = {" in categories
    dds(ROOT / "gfx/interface/techtree/rt_arcane_magic_page_bg.dds", 1920, 1350)
    dds(ROOT / "gfx/interface/techtree/rt_arcane_magic_tab.dds", 182, 61)
    for folder, _, _, _, _, _, roots_for_page in capability.PAGES:
        assert f"{folder} = {{" in categories, folder
        assert gui.count(f'name = "{folder}"') == 1, folder
        for root_id, _ in roots_for_page:
            assert gui.count(f'name = "{root_id}_tree"') == 1, root_id
            assert f"name = {folder}" in block(specials, root_id), root_id
        key = folder.removesuffix("_research_folder")
        dds(ROOT / f"gfx/interface/techtree/{key}_page_bg.dds", 1920, 1350)
        dds(ROOT / f"gfx/interface/techtree/{key}_tab.dds", 182, 61)
    sprites = effective_sprites()
    for ident in expansion_ids + specialization_ids:
        body = block(all_text, ident)
        for target in re.findall(r"leads_to_tech = (rt_[a-z0-9_]+)", body):
            assert target in all_ids, (ident, target)
        assert (f" {ident}:0 " in army.LOC.read_text(encoding="utf-8-sig")
                or f" {ident}:0 " in specialist.LOC.read_text(encoding="utf-8-sig")), ident
        icon_override = re.search(r'\bicon\s*=\s*"([^"]+)"', body)
        icon = icon_override[1] if icon_override else f"GFX_{ident}_medium"
        bindings = sprites.get(icon, [])
        assert len(bindings) == 1, (ident, icon, bindings)
        dds(texture_path(bindings[0][1]), 64, 64)
    for root, value in army.ROOTS.items():
        nodes = army.parse_nodes(value["nodes"])
        for index, target in army.XOR.items():
            ident = f"rt_{root}_{nodes[index][0]}"
            partner = f"rt_{root}_{nodes[target][0]}"
            assert f"XOR = {{ {partner} }}" in block(expansion, ident), ident
        assert f"rt_cat_{root}" in categories, root
        assert f'GFX_rt_{root}_doctrine_bg' in army.BG_GFX.read_text(encoding="utf-8"), root
        dds(ROOT / f"gfx/interface/techtree/rt_doctrine_{root}_bg.dds", 460, 1406)
    for panel, roots_for_panel in specialist.PANEL_ROOTS.items():
        assert f"rt_cat_{panel}_doctrine" in categories, panel
        for ident in roots_for_panel:
            assert gui.count(f'name = "{ident}_tree"') == 1, ident
        assert f'GFX_rt_{panel}_doctrine_bg' in specialist.BG_GFX.read_text(encoding="utf-8"), panel
        dds(ROOT / f"gfx/interface/techtree/rt_doctrine_{panel}_bg.dds", 460, 1406)
    assert "has_dlc" not in expansion + specials
    for prefix, gate in specialist.ACCESS.items():
        for ident in specialization_ids:
            if ident.startswith(prefix):
                assert f"allow_branch = {{ {gate} }}" in block(specials, ident), ident
    assert "has_completed_focus = VOI_Resist_the_Void" in block(specials, "rt_void_hybridization")
    assert "NOT = { has_country_flag = embraced_the_void }" in block(specials, "rt_void_hybridization")
    triggers = (ROOT / "common/scripted_triggers/rt_land_doctrine_triggers.txt").read_text()
    startup = (ROOT / "common/on_actions/rt_land_doctrine_on_actions.txt").read_text()
    icathia_events = (ROOT / "events/Icathian_events.txt").read_text()
    void_selector = block(triggers, "rt_doctrine_show_void")
    assert "has_country_flag = embraced_the_void" in void_selector
    assert "has_country_flag = rt_doctrine_show_void" in void_selector
    assert "rt_doctrine_ai_void" not in void_selector
    assert re.search(r"NOR = \{\s+has_country_flag = resisted_the_void\s+has_completed_focus = VOI_Resist_the_Void",
                     void_selector)
    assert "has_completed_focus = VOI_Resist_the_Void" in block(triggers, "rt_doctrine_ai_icathia_unresolved")
    assert "set_country_flag = rt_doctrine_show_void" not in startup
    assert "set_country_flag = embraced_the_void" in icathia_events
    assert "set_country_flag = resisted_the_void" in icathia_events
    assert icathia_events.count("rt_clear_resistance_void_doctrine = yes") == 1
    clear_void = ROOT / "common/scripted_effects/rt_clear_resistance_void_doctrine.txt"
    balanced(clear_void)
    void_techs = set(re.findall(r"^\t(rt_void_\w+) = \{", original, re.M))
    assert set(re.findall(r"^\s+(rt_void_\w+) = 0$", clear_void.read_text(), re.M)) == void_techs
    for ident in roots:
        if ident != "rt_void_swarm":
            assert "rt_doctrine_ai_icathia_unresolved = yes" in block(all_text, ident), ident
    assert "set_country_flag = rt_doctrine_show_robotics" in startup
    assert startup.count("set_country_flag = rt_magic_practice_access") == 1
    piltover = block(startup, "on_startup")
    assert piltover.count("rt_grant_airship_route = yes") == 1
    airship_reward = ROOT / "common/scripted_effects/rt_airship_route.txt"
    balanced(airship_reward)
    airship_reward_text = block(airship_reward.read_text(encoding="utf-8-sig"), "rt_grant_airship_route")
    assert "set_country_flag = rt_airship_knowledge" in airship_reward_text
    assert "set_country_flag = rt_airship_production_access" in airship_reward_text
    assert "set_technology = { rt_airship_design = 1 popup = no }" in airship_reward_text
    assert "create_air_wing" not in piltover and "add_equipment_to_stockpile" not in piltover
    assert "set_technology = { early_fighter = 0 cv_early_fighter = 0 popup = no }" in piltover
    for filename in inherited_air.FILES:
        local = ROOT / "common/technologies" / filename
        balanced(local)
        expected, count = inherited_air.gate_file(inherited_air.SOURCE / filename)
        actual = local.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        assert actual == expected, filename
        assert actual.count("has_country_flag = rt_general_aircraft_access") == count, filename
    air_tech = ROOT / "common/technologies/rt_air_combat.txt"
    air_equipment = ROOT / "common/units/equipment/rt_airships.txt"
    air_gfx = ROOT / "interface/rt_air_combat.gfx"
    for path in (air_tech, air_equipment, air_gfx, TAGS):
        balanced(path)
    air_design = block(air_tech.read_text(encoding="utf-8-sig"), "rt_airship_design")
    assert "allow_branch = { has_country_flag = rt_airship_knowledge }" in air_design
    assert "rt_airship_transport_1" in air_design
    assert "leads_to_tech = rt_airship_long_range" in air_design
    assert "rt_airship_transport_2" in block(air_tech.read_text(), "rt_airship_long_range")
    assert "name = rt_air_combat_folder" in air_design
    assert gui.count('name = "rt_ground_air_watch_tree"') == 1
    ground_watch = block(air_tech.read_text(encoding="utf-8-sig"), "rt_ground_air_watch")
    ground_screens = block(air_tech.read_text(encoding="utf-8-sig"), "rt_ground_air_screens")
    assert "has_country_flag" not in ground_watch + ground_screens
    assert "anti_air = { air_attack = 0.05 }" in ground_watch + ground_screens
    assert "rt_ground_air_screens" in ground_watch
    air_archetype = block(air_equipment.read_text(encoding="utf-8-sig"), "rt_airship_transport")
    assert "has_country_flag = rt_airship_production_access" in air_archetype
    assert "type = air_transport" in air_archetype
    assert "picture = rt_airship_design" in air_archetype
    assert "rt_air_combat_folder = {" in categories
    assert gui.count('name = "rt_air_combat_folder"') == 1
    assert gui.count('name = "rt_airship_design_tree"') == 1
    assert gui.count('name = "rt_air_combat_folder_tab"') == 1
    for name, dimensions in {"rt_air_combat_page_bg": (1920, 1350),
                             "rt_air_combat_tab": (182, 61),
                             "rt_airship_design": (64, 64)}.items():
        dds(ROOT / f"gfx/interface/techtree/{name}.dds", *dimensions)
    assert 'GFX_rt_airship_design_medium' in air_gfx.read_text(encoding="utf-8")
    assert 'GFX_rt_ground_air_watch_medium' in air_gfx.read_text(encoding="utf-8")
    assert 'GFX_rt_ground_air_screens_medium' in air_gfx.read_text(encoding="utf-8")
    assert ' rt_airship_design:0 ' in (ROOT / "localisation/english/rt_air_combat_l_english.yml").read_text(encoding="utf-8-sig")
    drake_tech = drakes.TECH.read_text(encoding="utf-8-sig")
    drake_equipment = drakes.EQUIPMENT.read_text(encoding="utf-8-sig")
    drake_effects = drakes.EFFECT.read_text(encoding="utf-8-sig")
    drake_gfx = drakes.GFX.read_text(encoding="utf-8-sig")
    for path in (drakes.TECH, drakes.EQUIPMENT, drakes.EFFECT, drakes.GFX):
        balanced(path)
    assert len(drakes.ROUTES) == 6
    for name, *_ in drakes.ROUTES:
        tech_id = f"rt_drake_{name}_flight"
        equipment_id = f"rt_drake_{name}"
        flag = f"rt_air_route_{name}"
        assert f"has_country_flag = {flag}" in block(drake_tech, tech_id)
        assert f"{equipment_id}_1" in block(drake_tech, tech_id)
        assert f"has_country_flag = {flag}" in block(drake_equipment, equipment_id)
        assert f"picture = {tech_id}" in block(drake_equipment, equipment_id)
        assert "allow_mission_type = {" in block(drake_equipment, f"{equipment_id}_1")
        reward = block(drake_effects, f"rt_grant_{name}_drake_route")
        assert f"set_country_flag = {flag}" in reward
        assert f"{tech_id} = 1" in reward
        assert gui.count(f'name = "{tech_id}_tree"') == 1
        assert f'GFX_{tech_id}_medium' in drake_gfx
        assert f' {tech_id}:0 ' in drakes.LOC.read_text(encoding="utf-8-sig")
        dds(ROOT / f"gfx/interface/techtree/{tech_id}.dds", 64, 64)
    assert "rt_drake_elder" not in drake_tech + drake_equipment + drake_effects
    pact = ROOT / "events/rt_drake_pact.txt"
    balanced(pact)
    assert pact.read_text().count("rt_grant_") == 4
    for name in ("cloud", "infernal", "mountain", "ocean"):
        assert f"rt_grant_{name}_drake_route = yes" in pact.read_text()
    focuses = ROOT / "common/national_focus"
    for filename, focus_id, indent, required_reward in (
        ("IXT_campaign_development_shared.txt", "IXT_negotiate_the_drake_pact", 0, "country_event = { id = rt_drake_pact.1 }"),
        ("PIL_focus.txt", "PIL_hextech_drake_field_trials", 4, "rt_grant_hextech_drake_route = yes"),
        ("ZAU_focus.txt", "ZAU_chemtech_drake_field_trials", 4, "rt_grant_chemtech_drake_route = yes"),
    ):
        data = (focuses / filename).read_text(encoding="utf-8-sig")
        closing = re.escape(" " * indent + "}")
        match = re.search(rf"(?ms)^ +id = {focus_id}\n.*?^{closing}$", data)
        assert match and required_reward in match[0], focus_id
    balanced(silverwing.TARGET)
    demacia = silverwing.TARGET.read_text(encoding="utf-8-sig")
    assert silverwing.build() == demacia
    for focus_id, reward in (
        ("DEM_quality_over_quantity", "category = infantry_weapons_tech_category"),
        ("DEM_naval_modernization", "category = naval_light_hull_tech_category"),
        ("DEM_naval_modernization", "category = naval_medium_hull_tech_category"),
        ("DEM_raptor_training", "technology = rt_swiftwing_combat_drills"),
        ("DEM_silverwing_bonding", "set_technology = { rt_swiftwing_flight = 1 popup = no }"),
        ("DEM_develop_a_stockpile", "type = rt_swiftwing_1"),
    ):
        focus = re.search(rf"(?ms)^\tid = {focus_id}\n.*?^\}}$", demacia)
        assert focus and focus[0].count(reward) == 1, focus_id
    flight = block(air_tech.read_text(), "rt_swiftwing_flight")
    assert "rt_swiftwing_1" in flight and "leads_to_tech = rt_swiftwing_combat_drills" in flight
    drills = block(air_tech.read_text(), "rt_swiftwing_combat_drills")
    assert "has_completed_focus = DEM_silverwing_bonding" in drills
    effects = block(drills, "rt_swiftwing_wing")
    assert "air_attack = 0.05" in effects and "air_agility = 0.05" in effects
    wing = block((ROOT / "common/units/rt_swiftwing_wing.txt").read_text(), "rt_swiftwing_wing")
    assert "rt_swiftwing = 1" in block(wing, "need") and "land_air_wing_size = 50" in wing
    assert "GFX_rt_swiftwing_combat_drills_medium" in air_gfx.read_text()
    assert gui.count('name = "rt_swiftwing_flight_tree"') == 1
    nazumah = (focuses / "nazumah_focus.txt").read_text(encoding="utf-8-sig")
    airport = re.search(r"(?ms)^\t\tid = NAZ_the_capital_city_airport\n.*?^\t\}$", nazumah)
    assert airport and "type = rt_airship_transport_1" in airport[0] and "producer = PLT" in airport[0]
    verify_tab_strip()
    verify_finish_pages(gui, categories)
    assert gui.count("BEGIN generated Runeterra army-method columns") == 1
    assert gui.count("BEGIN generated Runeterra specialization columns") == 1
    print("Validated ten research pages, eleven army roots, Void routing, ranged equipment and focus rewards for creature flight")


if __name__ == "__main__":
    main()
