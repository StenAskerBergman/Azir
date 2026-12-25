"""Build DLC-independent Runeterra doctrine specializations in the research tab.

Run with: python -B tools/build_rt_doctrine_specializations.py
The native AAT/NCNS special-forces doctrine is optional; these technologies
live in the ordinary research page and keep identical rules across playsets.
"""

from __future__ import annotations

import io
import json
import subprocess
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "common/technologies/rt_land_doctrine_specializations.txt"
LOC = ROOT / "localisation/english/rt_land_doctrine_specializations_l_english.yml"
GFX = ROOT / "interface/rt_land_doctrine_specializations.gfx"
BG_GFX = ROOT / "interface/rt_land_doctrine_specialization_backgrounds.gfx"
GUI = ROOT / "interface/countrytechtreeview.gui"
ICON_DIR = ROOT / "gfx/interface/doctrines/icons"
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/doctrine-ability-icons")
CDN = "https://ddragon.leagueoflegends.com/cdn/16.23.1"

ROOT_IDS = ["rt_elite_army", "rt_grand_army", "rt_hextech_warfare",
            "rt_void_swarm", "rt_irregular_warfare",
            "rt_warband_command", "rt_mobile_maneuver", "rt_stronghold_warfare",
            "rt_siege_warfare", "rt_expedition_warfare", "rt_integrated_host"]

# id | title | description | effects separated by ; | x | y | parent | icon.
# This is a separate capability axis: no entry belongs in the root XOR set.
FIELD = """
rt_guard_selection|Elite Guard|Select a small specialist corps without changing the whole army's doctrine.|special_forces_cap = 0.02|-2|1||Fiora:P
rt_guard_training|Elite Training|Long drill helps special forces keep formation under pressure.|category_special_forces = { max_organisation = 5 }|-2|3|rt_guard_selection|Fiora:W
rt_guard_gear|Elite Gear|Specialist troops carry protection and supplies fitted to their missions.|category_special_forces = { defense = 0.05 }|-2|5|rt_guard_training|Fiora:E
rt_guard_weapons|Elite Weapons|Issued specialist arms improve the attack of units actually classed as special forces.|category_special_forces = { soft_attack = 0.05 }|-2|7|rt_guard_gear|Fiora:Q
rt_guard_formation|Elite Formation|Specialist formations practice attacking as a coherent unit.|category_special_forces = { breakthrough = 0.05 }|-2|9|rt_guard_weapons|Fiora:R
rt_guard_tradition|Elite Culture|Experienced guards preserve the corps' habits for new recruits.|experience_loss_factor = -0.05|-2|11|rt_guard_formation|Riven:P
rt_mounted_scouts|Mounted Scouts|Riders find routes and screen the army when cavalry is fielded.|category_cavalry = { maximum_speed = 0.05 }|2|1||Hecarim:P
rt_mounted_maneuvers|Mounted Maneuvers|Mounted formations can flank faster than a marching line.|category_cavalry = { breakthrough = 0.05 }|2|3||Hecarim:E
rt_mounted_pursuit|Mounted Pursuit|Riders pursue a broken enemy while the main body regroups.|category_cavalry = { soft_attack = 0.05 }|2|5|rt_mounted_maneuvers|Hecarim:R
"""

SIGNATURE = """
rt_hextech_deployment|Hextech Deployment|Portable stabilized crystals power a limited set of field devices; workshops adapt them to deployed support formations.|category_support_battalions = { max_organisation = 5 }; supply_consumption_factor = 0.02|-2|1||Jayce:P
rt_hextech_charges|Stabilized Hextech Charges|Skilled workshops fit small crystal charges to existing artillery, providing a limited explosive application without mass-producing Hextech devices.|category_artillery = { soft_attack = 0.05 }|-2|3|rt_hextech_deployment|Jayce:E
rt_hextech_precision|Hextech Precision|Calibrated sights and powered instruments improve the accuracy of available support arms.|category_support_battalions = { breakthrough = 0.05 }|-2|5|rt_hextech_charges|Jayce:Q
rt_hextech_industrial|Hextech Instrumentation|A few calibrated crystal regulators improve output at existing factories while preserving Hextech's rarity.|industrial_capacity_factory = 0.05|-2|7|rt_hextech_precision|Jayce:W
rt_chemical_warfare|Chemical Warfare|Zaunite devices increase the effect and supply needs of fielded artillery.|category_artillery = { soft_attack = 0.05 }; supply_consumption_factor = 0.02|2|1||Singed:Q
rt_chemical_containment|Chemical Containment|Better handling reduces losses from dangerous field mixtures.|attrition = -0.05|2|3|rt_chemical_warfare|Singed:R
rt_shimmer_assault|Shimmer Technology|Dosed assault troops push harder but require a supply of augmentation.|category_light_infantry = { breakthrough = 0.05 }; supply_consumption_factor = 0.03|-2|5||Renata:W
rt_shimmer_recovery|Shimmer Recovery|Organized dosing helps enhanced assault formations return to action.|land_reinforce_rate = 0.01|-2|7|rt_shimmer_assault|Renata:R
rt_robotic_support|Construct Support|Piltover-derived machines help support formations maintain their equipment.|category_support_battalions = { reliability = 0.05 }|2|5||Orianna:P
rt_robotic_fieldwork|Construct Fieldwork|Mechanical assistants help engineers work while the army moves.|dig_in_speed_factor = 0.10|2|7|rt_robotic_support|Orianna:Q
rt_void_hybridization|Void Hybridization|Icathian Resistance volunteers take a dangerous path to face the Void.|category_special_forces = { breakthrough = 0.05 }; supply_consumption_factor = 0.03|-2|9||Kassadin:P
rt_void_hybrid_control|Hybrid Control|Training limits the disruption that a hybrid unit brings to its allies.|category_special_forces = { max_organisation = 5 }|-2|11|rt_void_hybridization|Kassadin:W
"""

OPERATIONS = """
rt_ops_prepared_campaigns|Prepared Campaigns|Plan the timing of an offensive and keep its objectives clear.|max_planning = 0.05|-3|1||Swain:E
rt_ops_campaign_staff|Campaign Staff|A trained staff turns a prepared attack into a repeatable practice.|planning_speed = 0.05|-3|3|rt_ops_prepared_campaigns|Swain:R
rt_ops_levy_assault|Levy Assault|Raise and direct many ordinary troops without assuming superior equipment.|category_light_infantry = { breakthrough = 0.03 }|-1|1||Azir:W
rt_ops_reserve_waves|Reserve Waves|Fresh formations enter a long engagement before the first line fails.|land_reinforce_rate = 0.02|-1|3|rt_ops_levy_assault|Azir:R
rt_ops_mobile_campaigns|Mobile Campaigns|A campaign built around tempo values movement over fixed positions.|army_speed_factor = 0.03|1|1||Sivir:P
rt_ops_march_tempo|March Tempo|Units conserve cohesion while following a moving front.|org_loss_when_moving = -0.05|1|3|rt_ops_mobile_campaigns|Sivir:R
rt_ops_concentrated_fire|Concentrated Fire|Fielded engines focus on a chosen sector; the armory still has to supply them.|category_artillery = { soft_attack = 0.05 }; supply_consumption_factor = 0.02|3|1||Gangplank:R
rt_ops_fire_control|Fire Control|Scouts and gunners coordinate targets before the assault.|category_artillery = { breakthrough = 0.03 }|3|3|rt_ops_concentrated_fire|Gangplank:E
"""

PANELS = {
    "field": (FIELD, "Field Specializations", "Train guards and mounted troops alongside any eligible army method."),
    "signature": (SIGNATURE, "Signature Arms", "Research military applications only where the corresponding access is established."),
    "operations": (OPERATIONS, "Operational Schools", "Choose one campaign style after adopting an army method."),
}
PANEL_ROOTS = {
    "field": ["rt_guard_selection"],
    "signature": ["rt_hextech_deployment", "rt_chemical_warfare",
                  "rt_shimmer_assault", "rt_robotic_support",
                  "rt_void_hybridization"],
    "operations": [],
}

ACCESS = {
    "rt_hextech_": "has_country_flag = rt_doctrine_show_hextech",
    "rt_chemical_": "has_country_flag = rt_doctrine_show_chemtech",
    "rt_shimmer_": "has_country_flag = rt_doctrine_show_shimmer",
    "rt_robotic_": "has_country_flag = rt_doctrine_show_robotics",
    "rt_void_hybrid": "has_completed_focus = VOI_Resist_the_Void NOT = { has_country_flag = embraced_the_void }",
    "rt_ops_": "OR = { " + " ".join(f"has_tech = {ident}" for ident in ROOT_IDS) + " }",
}
OP_ROOTS = ["rt_ops_prepared_campaigns", "rt_ops_levy_assault",
            "rt_ops_mobile_campaigns", "rt_ops_concentrated_fire"]
PANEL_ROOTS["operations"] = OP_ROOTS

PAGE_FOLDERS = {
    "rt_hextech_": "rt_hextech_research_folder",
    "rt_chemical_": "rt_chemical_research_folder",
    "rt_shimmer_": "rt_chemical_research_folder",
    "rt_robotic_": "rt_robotics_research_folder",
    "rt_mounted_": "rt_riders_folder",
    "rt_void_hybrid": "rt_beasts_research_folder",
}
EXTERNAL_PATHS = {
    "rt_hextech_industrial": ["PIL_bramble_crawler_design"],
}

# Basic knowledge which opens each independent track.
ENTRY_LEVELS = {"rt_guard_selection": "special_forces_tech_level_tribal",
                "rt_robotic_support": "robotics_tech_level_tribal"}


def rows(raw: str) -> list[tuple[str, str, str, str, int, int, str, str]]:
    result = []
    for line in raw.strip().splitlines():
        parts = line.split("|", 7)
        if len(parts) != 8:
            raise ValueError(f"Incomplete technology: {line}")
        ident, title, description, effects, x, y, parent, icon = parts
        result.append((ident, title, description, effects, int(x), int(y), parent, icon))
    return result


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def update_gui() -> None:
    raw = GUI.read_bytes()
    eol = "\r\n" if b"\r\n" in raw else "\n"
    content = raw.decode("utf-8-sig").replace("\r\n", "\n")
    for width in (5770, 6730):
        content = content.replace(f"size = {{ width = {width} height = 1350 }}",
                                  "size = { width = 6250 height = 1350 }", 1)
    start = "\t\t\t# BEGIN generated Runeterra specialization columns"
    end = "\t\t\t# END generated Runeterra specialization columns"
    markup = [start]
    for index, key in enumerate(("field", "operations"), 11):
        _, title, description = PANELS[key]
        left = index * 480
        markup += [
            "\t\t\ticonType = {",
            f'\t\t\t\tname = "rt_{key}_doctrine_bg"',
            f'\t\t\t\tspriteType = "GFX_rt_{key}_doctrine_bg"',
            f"\t\t\t\tposition = {{ x = {left + 13} y = 14 }}",
            "\t\t\t}",
        ]
        for label, y, height, font in (("LABEL", 20, 40, "hoi_36header"),
                                       ("DESC", 70, 70, "hoi_16mbs")):
            markup += [
                "\t\t\tinstantTextBoxType = {",
                f'\t\t\t\tname = "rt_{key}_doctrine_{label.lower()}"',
                f"\t\t\t\tposition = {{ x = {left + 40} y = {y} }}",
                f'\t\t\t\tfont = "{font}"',
                "\t\t\t\tborderSize = { x = 0 y = 4 }",
                f'\t\t\t\ttext = "RT_{key.upper()}_TREE_{label}"',
                "\t\t\t\tmaxWidth = 400",
                f"\t\t\t\tmaxHeight = {height}",
                "\t\t\t\tformat = center",
                "\t\t\t}",
            ]
        for root_id in PANEL_ROOTS[key]:
            markup += [
                "\t\t\tgridboxtype = {",
                f'\t\t\t\tname = "{root_id}_tree"',
                f"\t\t\t\tposition = {{ x = {left + 3} y = 153 }}",
                "\t\t\t\tsize = { width = 478 height = 1180 }",
                "\t\t\t\tslotsize = { width=60 height= 60 }",
                '\t\t\t\tformat = "UP"',
                "\t\t\t}",
            ]
    markup.append(end)
    section = "\n".join(markup)
    if start in content:
        left, remainder = content.split(start, 1)
        _, right = remainder.split(end, 1)
        content = left + section + right
    else:
        anchor = '\t\t}\n\n\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"'
        if content.count(anchor) != 1:
            raise ValueError("Could not find unique doctrine-folder end in GUI")
        content = content.replace(anchor, section + "\n" + anchor, 1)
    GUI.write_bytes(content.replace("\n", eol).encode("utf-8"))


def build() -> None:
    parsed = {key: rows(data[0]) for key, data in PANELS.items()}
    all_rows = [node for group in parsed.values() for node in group]
    ids = {node[0] for node in all_rows}
    if len(ids) != len(all_rows):
        raise ValueError("Duplicate specialization ID")
    children: dict[str, list[str]] = {}
    for ident, _, _, _, _, _, parent, _ in all_rows:
        if parent:
            if parent not in ids:
                raise ValueError(f"Missing parent {parent}")
            children.setdefault(parent, []).append(ident)
    tech = ["# Generated by tools/build_rt_doctrine_specializations.py.", "technologies = {"]
    loc = ["l_english:"]
    gfx = ["spriteTypes = {"]
    backgrounds = ["spriteTypes = {"]
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, dict] = {}
    for panel, (_, title, description) in PANELS.items():
        loc += [f' RT_{panel.upper()}_TREE_LABEL:0 "{title}"',
                f' RT_{panel.upper()}_TREE_DESC:0 "{description}"',
                f' rt_cat_{panel}_doctrine:0 "{title}"']
        backgrounds.append(
            f'    SpriteType = {{ name = "GFX_rt_{panel}_doctrine_bg" '
            f'texturefile = "gfx/interface/techtree/rt_doctrine_{panel}_bg.dds" '
            'alwaystransparent = yes }'
        )
        for ident, name, desc, effects, x, y, _, icon in parsed[panel]:
            lines = [f"    {ident} = {{"]
            access = next((trigger for prefix, trigger in ACCESS.items() if ident.startswith(prefix)), None)
            page_folder = next((folder for prefix, folder in PAGE_FOLDERS.items() if ident.startswith(prefix)), None)
            page_y = y - (8 if ident.startswith("rt_void_hybrid") else 4 if ident.startswith(("rt_shimmer_", "rt_robotic_")) else 0)
            page_x = 0 if page_folder else x
            if ident.startswith("rt_mounted_"):
                page_x, page_y = {
                    "rt_mounted_scouts": (0, 8),
                    "rt_mounted_maneuvers": (6, 11),
                    "rt_mounted_pursuit": (6, 17),
                }[ident]
            if access:
                lines.append(f"        allow_branch = {{ {access} }}")
            if ident in ENTRY_LEVELS:
                lines.append(f"        dependencies = {{ {ENTRY_LEVELS[ident]} = 1 }}")
            if ident == "rt_mounted_scouts":
                lines.append("        dependencies = { rt_creature_riding_beasts = 1 }")
            if ident == "rt_mounted_maneuvers":
                lines.append("        dependencies = { rt_mounted_scouts = 1 }")
            if ident in OP_ROOTS:
                lines.append("        XOR = { " + " ".join(item for item in OP_ROOTS if item != ident) + " }")
            for effect in effects.split("; "):
                lines.append(f"        {effect}")
            for child in children.get(ident, []):
                lines.append(f"        path = {{ leads_to_tech = {child} research_cost_coeff = 1 }}")
            for child in EXTERNAL_PATHS.get(ident, []):
                lines.append(f"        path = {{ leads_to_tech = {child} research_cost_coeff = 1 }}")
            lines += [
                "        research_cost = 2.0",
                "        xp_research_type = army",
                "        xp_boost_cost = 25",
                "        xp_research_bonus = 0.5",
                f"        folder = {{ name = {page_folder or 'rt_land_doctrine_folder'} position = {{ x = {page_x} y = {page_y} }} }}",
                f"        categories = {{ rt_cat_{panel}_doctrine }}",
                "        ai_will_do = { factor = 5 }",
                "    }",
            ]
            tech.append("\n".join(lines))
            loc += [f' {ident}:0 "{name}"', f' {ident}_desc:0 "{desc}"']
            dds = ICON_DIR / f"{ident}.dds"
            if ident == "rt_mounted_scouts":
                png = ROOT / "documentation/research-design-reference/riders/mounted_scouts.png"
            else:
                champion, slot = icon.split(":")
                if champion not in metadata:
                    path = CACHE / f"champion-{champion}.json"
                    if not path.exists():
                        path.write_bytes(fetch(f"{CDN}/data/en_US/champion/{champion}.json"))
                    metadata[champion] = json.loads(path.read_text(encoding="utf-8"))["data"][champion]
                data = metadata[champion]
                ability = data["passive"] if slot == "P" else data["spells"]["QWER".index(slot)]
                filename = ability["image"]["full"]
                kind = "passive" if slot == "P" else "spell"
                source = CACHE / filename
                if not source.exists():
                    source.write_bytes(fetch(f"{CDN}/img/{kind}/{filename}"))
                image = Image.open(io.BytesIO(source.read_bytes())).convert("RGBA").resize((64, 64), Image.Resampling.LANCZOS)
                png = CACHE / f"{ident}.png"
                image.save(png)
            subprocess.run(["magick", str(png), "-define", "dds:compression=dxt5", str(dds)], check=True, capture_output=True)
            gfx.append(f'    SpriteType = {{ name = "GFX_{ident}_medium" texturefile = "gfx/interface/doctrines/icons/{ident}.dds" }}')
    tech.append("}")
    gfx.append("}")
    backgrounds.append("}")
    OUT.write_text("\n\n".join(tech) + "\n", encoding="utf-8")
    LOC.write_text("\n".join(loc) + "\n", encoding="utf-8-sig")
    GFX.write_text("\n".join(gfx) + "\n", encoding="utf-8")
    BG_GFX.write_text("\n".join(backgrounds) + "\n", encoding="utf-8")
    update_gui()
    print(f"Built {len(all_rows)} specialization nodes, icons and localization")


if __name__ == "__main__":
    build()
