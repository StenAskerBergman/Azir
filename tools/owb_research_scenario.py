"""Use OWB's technology costs and calendar in the optional native research playset."""
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_support import rename_atoms
from import_owb_tech_levels import SOURCE, ROOT, GAME, WORKSHOP
from import_owb_support_research_units import DEFINE as RAILWAY_RANGES


# Rules used when producing equipment and training or upgrading the divisions
# granted by the imported research. Values come from the installed OWB scripts.
FORMATION_RULES = {
    "NProduction.MIN_POSSIBLE_TRAINING_MANPOWER",
    "NProduction.MIN_FIELD_TO_TRAINING_MANPOWER_RATIO",
    "NProduction.MAX_EQUIPMENT_RESOURCES_NEED",
    "NAI.PRODUCTION_EQUIPMENT_SURPLUS_FACTOR",
    "NAI.START_TRAINING_EQUIPMENT_LEVEL",
    "NAI.STOP_TRAINING_EQUIPMENT_LEVEL",
    "NAI.UPGRADE_DIVISION_RELUCTANCE",
    "NAI.DIVISION_UPGRADE_MIN_XP",
    *(f"NAI.DEPLOY_MIN_{resource}_{situation}_FACTOR"
      for resource in ("TRAINING", "EQUIPMENT")
      for situation in ("PEACE", "WAR", "SURRENDER")),
}


FLEET_AND_WING_RULES = {
    "NAir.AIR_WING_AVERAGE_SIZE", "NAir.AIR_WING_MAX_SIZE",
    "NBuildings.AIRBASE_CAPACITY_MULT", "NNavy.NAVAL_RANGE_TO_INGAME_DISTANCE",
    "NNavy.IN_COMBAT_FUEL_COST", "NNavy.MAX_FUEL_FLOW_MULT", "NNavy.FUEL_COST_MULT",
    "NNavy.AMPHIBIOUS_LANDING_PENALTY", "NAI.MISSING_CONVOYS_BOOST_FACTOR",
}

PRODUCTION_RULES = {
    "NGame.ENERGY_RESOURCE",
    "NProduction.RESOURCE_TO_ENERGY_COEFFICIENT",
    "NProduction.ENERGY_SCALING_COST_BY_FACTORY_COUNT",
    "NProduction.BASE_ENERGY_COST",
    "NProduction.BASE_FACTORY_MAX_EFFICIENCY_FACTOR",
    "NProduction.BASE_FACTORY_START_EFFICIENCY_FACTOR",
    "NProduction.BASE_FACTORY_EFFICIENCY_GAIN",
    *(f"NProduction.{prefix}FACTORY_SPEED{suffix}"
      for prefix in ("BASE_", "POWERED_") for suffix in ("", "_MIL", "_NAV")),
}


BUILDING_RULES = {
    f"NBuildings.{field}" for field in (
        "RADAR_RANGE_BASE", "RADAR_RANGE_MIN", "RADAR_RANGE_MAX",
        "ANTI_AIR_SUPERIORITY_MULT", "INFRASTRUCTURE_RESOURCE_BONUS", "MAX_SHARED_SLOTS",
        "BASE_FACTORY_REPAIR", "BASE_FACTORY_REPAIR_FACTOR", "DESTRUCTION_COOLDOWN_IN_WAR",
    )
}


def research_rules(layers):
    files = {}
    for layer in layers:
        for path in (layer / "common/defines").glob("*.lua"):
            files[path.name.lower()] = path
    settings = {}
    for filename in sorted(files):
        code = files[filename].read_text("utf-8-sig")
        for line in re.sub(r'--\[(=*)\[.*?\]\1\]', '', code, flags=re.S).splitlines():
            definition = re.fullmatch(r'\s*NDefines\.(\w+\.\w+)\s*=\s*(.+?)\s*', line.partition("--")[0])
            if definition:
                key, value = definition.groups()
                group, field = key.split(".")
                # The imported equipment indexes the combined host/OWB range table.
                # All other railway modifiers and AI production rules use their source values.
                if (key in FORMATION_RULES or key in FLEET_AND_WING_RULES or key in PRODUCTION_RULES
                        or key in BUILDING_RULES
                        or key in {"NGame.START_DATE", "NGame.END_DATE"} or group == "NTechnology"
                        or (group == "NAI" and ("RESEARCH" in field or field.startswith("RAILWAY_GUN_")))
                        or (group == "NRailwayGun" and field != RAILWAY_RANGES)
                        or (group == "NMilitary" and (field.startswith("BASE_DIVISION_")
                            or field in {"MAX_ARMY_EXPERIENCE", "MAX_NAVY_EXPERIENCE", "MAX_AIR_EXPERIENCE"}))):
                    settings[key] = value
    return settings


def verify_research_rules(preview):
    original = research_rules([SOURCE])
    missing = (FORMATION_RULES | FLEET_AND_WING_RULES | PRODUCTION_RULES | BUILDING_RULES) - original.keys()
    if missing:
        raise ValueError(f"Missing OWB research scenario rules: {sorted(missing)}")
    effective = research_rules([GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT, preview])
    for key, value in original.items():
        if effective.get(key) != value:
            raise ValueError(f"{key}: expected OWB value {value}, found {effective.get(key)}")
    print(f"{len(original)} source research scenario rules match the preview.")


def production_test_deposits():
    # NCR state 1 contains all six materials at the 2275 start.
    path = SOURCE / "history/states/1-State.txt"
    state, = (body for key, body in direct_blocks(strip_comments(path.read_text("utf-8-sig"))) if key == "state")
    resources = dict(direct_blocks(state))["resources"]
    amounts = dict(re.findall(r"\b(\w+)\s*=\s*(\d+)\b", resources))
    if amounts.keys() != {"advanced", "circuitry", "composites", "energy", "metal", "water"}:
        raise ValueError(f"Review NCR production test deposits in {path}")
    deposits = "\n                ".join(
        f"add_resource = {{ type = {name} amount = {amount} }}" for name, amount in amounts.items())
    return f"""capital_scope = {{
            if = {{
                limit = {{ NOT = {{ has_state_flag = owb_research_test_deposits }} }}
                {deposits}
                set_state_flag = owb_research_test_deposits
            }}
        }}"""


def build_research_scenario(catalog, outputs):
    settings = research_rules([SOURCE])
    date = settings["NGame.START_DATE"].strip('"')
    source_bookmarks = (SOURCE / "common/bookmarks/old_world_blues.txt").read_text("utf-8-sig")
    if not re.search(rf'(?m)^\s*date\s*=\s*{re.escape(date)}\s*$', source_bookmarks):
        raise ValueError(f"No installed OWB bookmark starts on {date}")
    outputs["common/defines/zzzz_owb_research.lua"] = "".join(
        f"NDefines.{key} = {value}\n" for key, value in settings.items()).encode()
    outputs["common/bookmarks/990.txt"] = f'''bookmarks = {{
    bookmark = {{
        name = "OWB_RESEARCH_COMPARISON_NAME"
        desc = "OWB_RESEARCH_COMPARISON_DESC"
        date = {date}
        picture = "GFX_990_bookmark"
        default_country = "PLT"
        default = yes
        effect = {{ randomize_weather = 12345 }}
        "PLT" = {{ history = "OWB_RESEARCH_COMPARISON_PLT" }}
        "---" = {{ history = "OWB_RESEARCH_COMPARISON_DESC" }}
    }}
}}
'''.encode()
    outputs["localisation/english/owb_research_scenario_l_english.yml"] = (
        'l_english:\n OWB_RESEARCH_COMPARISON_NAME: "OWB research comparison"\n'
        ' OWB_RESEARCH_COMPARISON_DESC: "Compare Old World Blues research on the Runeterra map '
        'using the original OWB calendar and research costs."\n'
        ' OWB_RESEARCH_COMPARISON_PLT: "Piltover hosts the research tests. In a disposable game, '
        'use event owb_research_test.1 PLT to grant the starting research of the New California Republic. '
        'Use event owb_research_test.6 PLT to add the six deposits from NCR state 1 to the capital for production tests."\n'
    ).encode("utf-8-sig")
    history = strip_comments((SOURCE / "history/countries/NCR - New California Republic.txt").read_text("utf-8-sig"))
    starting, = (body for key, body in direct_blocks(history) if key == "set_technology")
    ids = {key: catalog["technologies"][key]["target"] for key in re.findall(r'\b(\w+)\s*=\s*1\b', starting)}
    if not ids or re.sub(r'\b\w+\s*=\s*1\b', '', starting).strip():
        raise ValueError("Review updated NCR starting research")
    slots = re.search(r'(?m)^set_research_slots\s*=\s*(\d+)', history)[1]
    radar = catalog["technologies"]["decimetric_radar"]["target"]
    # Each event is invoked explicitly by the player on a disposable comparison save.
    # The funding and direct radar grant isolate the original decision's strict >200 threshold.
    effects = [
        f"set_research_slots = {slots}\n        set_technology = {{{rename_atoms(starting, ids)}}}",
        "set_global_flag = caps_enabled_global_flag\n        set_variable = { caps_number_display = 200 }",
        f"set_technology = {{ {radar} = 1 }}",
        "set_temp_variable = { caps_to_add = 1 }\n        add_caps = yes",
        # A controlled capital with a 100-cap base value exercises the original ledger math.
        "capital_scope = { set_variable = { node_base_value = 100 } update_node_value = yes }\n        update_caps = yes",
        production_test_deposits(),
    ]
    events = [f"""country_event = {{
    id = owb_research_test.{n}
    hidden = yes
    is_triggered_only = yes
    immediate = {{
        {effect}
    }}
}}""" for n, effect in enumerate(effects, 1)]
    outputs["events/owb_research_test.txt"] = ("add_namespace = owb_research_test\n" + "\n".join(events) + "\n").encode()
