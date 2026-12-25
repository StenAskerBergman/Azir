"""Build the seven additional Runeterra army-method columns and League icons.

The generated technology IDs are stable. This builder does not touch the four
original army trees or the independent Arcane Magic track; root XOR links and
AI selectors are maintained separately.
Run with: python -B tools/build_rt_doctrine_expansion.py
"""

from __future__ import annotations

import io
import json
import subprocess
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "common/technologies/rt_land_doctrine_expansion.txt"
LOC = ROOT / "localisation/english/rt_land_doctrine_expansion_l_english.yml"
GFX = ROOT / "interface/rt_land_doctrine_expansion.gfx"
BG_GFX = ROOT / "interface/rt_land_doctrine_expansion_backgrounds.gfx"
GUI = ROOT / "interface/countrytechtreeview.gui"
ICON_DIR = ROOT / "gfx/interface/doctrines/icons"
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/doctrine-ability-icons")
CDN = "https://ddragon.leagueoflegends.com/cdn/16.23.1"

# Slot order: root, shared, first fork left (2), first fork right (2),
# reunion, second fork left (2), second fork right (2).
SLOTS = [(0, 1), (0, 3), (-2, 5), (-2, 7), (2, 5), (2, 7),
         (0, 9), (-2, 11), (-2, 13), (2, 11), (2, 13)]
NEXT = {0: [1], 1: [2, 4], 2: [3], 3: [6], 4: [5], 5: [6],
        6: [7, 9], 7: [8], 9: [10]}
XOR = {2: 4, 4: 2, 7: 9, 9: 7}
OLD_ROOTS = ["rt_elite_army", "rt_grand_army", "rt_hextech_warfare",
             "rt_void_swarm"]

# Each row: suffix | displayed name | production effect(s) | explanation.
# Effects use modifiers already present in the installed game or existing mod.
ROOTS = {
    "irregular": {
        "title": "Irregular Warfare", "champions": ("Teemo", "Talon", "Taliyah"),
        "description": "Concealment, local supply and selective violence keep a lightly equipped force alive. Choose predatory raids or defense of the communities that sustain it.",
        "branches": ("Predatory raids", "Territorial resistance", "Ambush warfare", "Popular defense"),
        "nodes": """
warfare|Irregular Warfare|land_night_attack = 0.05; max_planning = -0.05|Small formations avoid a set-piece battle and fight where the enemy cannot assemble its full strength.
local_scouts|Local Scouts|recon_factor = 0.05|Guides and scouts know which roads, passes and camps the enemy actually uses.
predatory_raids|Predatory Raids|category_light_infantry = { breakthrough = 0.05 }|Raiders strike stores and exposed detachments before a field army can respond.
hit_and_withdraw|Hit and Withdraw|org_loss_when_moving = -0.10|A raid ends before the counterattack arrives, preserving the band for its next target.
territorial_resistance|Territorial Resistance|category_militia = { defense = 0.10 }|Residents defend familiar ground and make occupation costly.
hidden_paths|Hidden Paths|no_supply_grace = 12|Local paths and concealed stores let defenders endure a brief break in supply.
scattered_cells|Scattered Cells|attrition = -0.05|Independent cells can disperse and regroup after a hard season.
night_ambushes|Night Ambushes|enable_tactic = tactic_guerrilla_tactics; land_night_attack = 0.05|Night attacks punish columns that expose their flanks and baggage.
shadow_screens|Shadow Screens|recon_factor = 0.10|Scouts hide the main band's movement while identifying a vulnerable target.
village_warnings|Village Warnings|land_reinforce_rate = 0.02|Warning networks bring nearby defenders to a threatened settlement.
people_of_the_land|People of the Land|category_militia = { max_organisation = 5 }|A defending population keeps its militia together when the first line bends.
""",
    },
    "warband": {
        "title": "Warband Command", "champions": ("Kled", "Riven", "Darius"),
        "description": "Captains direct self-contained bands that can change targets quickly. Choose coordinated hosts or captains trusted to act alone.",
        "branches": ("Coordinated host", "Autonomous captains", "Champion vanguard", "Flexible bands"),
        "nodes": """
command|Warband Command|land_reinforce_rate = 0.02; max_planning = -0.05|A captain can act before a distant headquarters has finished issuing orders.
captains_council|Captains' Council|planning_speed = 0.05|Band leaders share reports and agree on the next point of attack.
shared_banners|Shared Banners|category_front_line = { max_organisation = 5 }|A visible signal keeps separate bands aligned in the same engagement.
warband_muster|Warband Muster|land_reinforce_rate = 0.02|Neighboring bands can assemble quickly when a captain calls them.
free_captains|Free Captains|recon_factor = 0.10|Captains choose local routes and targets without waiting for a central plan.
rapid_redirect|Rapid Redirect|org_loss_when_moving = -0.10|A band leaves an unfavorable engagement and strikes elsewhere.
oaths_of_command|Oaths of Command|army_morale_factor = 0.05|Personal loyalty helps the host remain intact through reverses.
champion_vanguard|Champion Vanguard|category_front_line = { breakthrough = 0.05 }|The strongest band opens a gap for the rest to exploit.
decisive_challenge|Decisive Challenge|category_front_line = { soft_attack = 0.05 }|A committed vanguard tries to break the opposing center at close range.
loose_formation|Loose Formation|category_light_infantry = { defense = 0.05 }|Bands keep enough distance to maneuver without losing mutual support.
roving_reserve|Roving Reserve|land_reinforce_rate = 0.02|A reserve band arrives wherever the fight turns hardest.
""",
    },
    "mobile": {
        "title": "Mobile Maneuver", "champions": ("Hecarim", "Quinn", "Sivir"),
        "description": "Screen, flank and pursue with whatever fast troops the armory can support. Mounted troops help, but are not required for this army-wide method.",
        "branches": ("Screen and harass", "Shock pursuit", "Wide envelopment", "Rapid exploitation"),
        "nodes": """
maneuver|Mobile Maneuver|army_speed_factor = 0.05; supply_consumption_factor = 0.05|Speed gains ground but a moving army consumes more transport and provisions.
march_discipline|March Discipline|org_loss_when_moving = -0.05|Units train to arrive ready to fight after a long march.
forward_screens|Forward Screens|recon_factor = 0.10|Scouts identify weak approaches and shield the main body.
harrying_fires|Harrying Fires|category_cavalry = { soft_attack = 0.05 }|Mounted detachments harry an exposed enemy when available.
shock_pursuit|Shock Pursuit|category_cavalry = { breakthrough = 0.05 }|Mounted troops press a retreat before the enemy can form a new line.
rolling_advance|Rolling Advance|army_speed_factor = 0.05|The main body follows quickly enough to keep pressure on a broken front.
tempo_command|Tempo Command|planning_speed = 0.05|Staff work keeps roads, reserves and objectives synchronized.
wide_envelopment|Wide Envelopment|category_front_line = { maximum_speed = 0.05 }|Flanking formations move around a fixed defense instead of forcing its strongest point.
cut_the_road|Cut the Road|recon_factor = 0.05|Scouts locate routes whose loss will isolate the opponent.
rapid_exploitation|Rapid Exploitation|category_front_line = { breakthrough = 0.05 }|A prepared reserve moves through a breach before it closes.
relentless_pursuit|Relentless Pursuit|org_loss_when_moving = -0.05|Pursuit continues without exhausting the units needed for the next engagement.
""",
    },
    "stronghold": {
        "title": "Stronghold Warfare", "champions": ("Braum", "Ornn", "Poppy"),
        "description": "Hold passes, towns and layered works, then counterattack on chosen ground. Fortifications buy time at the cost of distant exploitation.",
        "branches": ("Deep defense", "Fortress counterstroke", "Protected approaches", "Reserve bastions"),
        "nodes": """
warfare|Stronghold Warfare|max_dig_in = 2; army_speed_factor = -0.05|Prepared positions secure ground but slow the force's distant movement.
field_works|Field Works|dig_in_speed_factor = 0.20|Soldiers improve a position before an attacking army arrives.
layered_lines|Layered Lines|category_front_line = { defense = 0.05 }|A second line receives troops that must yield the first.
covered_retreats|Covered Retreats|enable_tactic = tactic_elastic_defense|Ordered withdrawal preserves defenders for the next prepared position.
counterstroke|Fortress Counterstroke|category_front_line = { breakthrough = 0.05 }|A reserve attacks an enemy already weakened against the works.
reserve_gates|Reserve Gates|land_reinforce_rate = 0.02|Routes behind the walls bring reserves to the threatened sector.
stone_and_earth|Stone and Earth|max_dig_in = 1|Even a modest stronghold is strengthened by earth, stone and patient labor.
guarded_passes|Guarded Passes|category_army = { defense = 0.05 }|The force holds narrow approaches where its reserves can respond.
watchtowers|Watchtowers|recon_factor = 0.05|Early warning prevents a surprise attack on the works.
reserve_bastions|Reserve Bastions|land_reinforce_rate = 0.02|Rear positions keep a fresh defender near the front.
last_line|The Last Line|category_front_line = { max_organisation = 5 }|The final line holds while the rest of the host regroups.
""",
    },
    "siege": {
        "title": "Siege Warfare", "champions": ("Ziggs", "Xerath", "Gangplank"),
        "description": "Prepare, isolate and breach defended places. Sappers and bombardment are different solutions, each demanding an armory and supply line.",
        "branches": ("Sapper breach", "Sustained bombardment", "Assault parties", "Encirclement works"),
        "nodes": """
warfare|Siege Warfare|max_planning = 0.05; supply_consumption_factor = 0.05|A siege gathers tools and supplies before the assault begins.
survey_the_walls|Survey the Walls|recon_factor = 0.05|Engineers study approaches and identify a practicable breach.
sapper_teams|Sapper Teams|category_support_battalions = { breakthrough = 0.05 }|Small teams clear obstacles so the infantry can reach the wall.
breach_signals|Breach Signals|planning_speed = 0.05|Signals time the assault to the moment the gap is opened.
siege_batteries|Siege Batteries|category_artillery = { soft_attack = 0.05 }|Fielded engines concentrate on a defended sector when the country can equip them.
measured_barrage|Measured Barrage|enable_tactic = tactic_barrage|Measured fire keeps defenders pinned as the assault closes.
investment_lines|Investment Lines|max_dig_in = 1|Encircling works protect supplies and restrict the garrison's movement.
assault_parties|Assault Parties|category_front_line = { breakthrough = 0.05 }|Selected troops exploit a breach before it can be sealed.
hold_the_gap|Hold the Gap|category_front_line = { max_organisation = 5 }|The first party holds long enough for a larger formation to pass.
encirclement_works|Encirclement Works|category_army = { defense = 0.05 }|Siege lines defend against both sorties and a relieving army.
long_investment|Long Investment|no_supply_grace = 12|Prepared stores keep the investment in place through a brief interruption.
""",
    },
    "expedition": {
        "title": "Expeditionary Warfare", "champions": ("Ashe", "Taliyah", "MissFortune"),
        "description": "Sustain an army beyond its home depots. Choose guarded transport or field independence for campaigns across difficult distances.",
        "branches": ("Guarded supply lines", "Local sustainment", "Transport columns", "Forward depots"),
        "nodes": """
warfare|Expeditionary Warfare|no_supply_grace = 12; training_time_factor = 0.05|Long expeditions require additional preparation before departure.
route_survey|Route Survey|recon_factor = 0.05|Guides identify water, roads and seasonal obstacles before the army moves.
guarded_convoys|Guarded Convoys|supply_consumption_factor = -0.05|Protected transport reduces the supplies lost along the route.
relay_stations|Relay Stations|no_supply_grace = 12|A chain of depots keeps the march going when one link fails.
local_sustainment|Local Sustainment|attrition = -0.05|Field commanders adapt rations and shelter to the country they cross.
field_repair|Field Repair|category_support_battalions = { reliability = 0.05 }|Repair crews restore useful equipment far from home workshops.
distant_command|Distant Command|planning_speed = 0.05|Orders account for the delay between the capital and the expedition.
transport_columns|Transport Columns|army_speed_factor = 0.05|Organized carriers prevent supplies from slowing the fighting force.
march_reserves|March Reserves|org_loss_when_moving = -0.05|Units rotate along the column and arrive ready for action.
forward_depots|Forward Depots|no_supply_grace = 12|Supplies stored near the front keep the force active beyond its own borders.
the_long_road|The Long Road|category_army = { max_organisation = 5 }|Experience with hardship keeps an expedition together late in the campaign.
""",
    },
    "integrated": {
        "title": "Integrated Host", "champions": ("JarvanIV", "Swain", "Karma"),
        "description": "Line troops, support and specialists train as one force. A mixed army earns the advantage; the investment is greater than a single-arm host.",
        "branches": ("Combined formations", "Support network", "Field coordination", "Resilient reserves"),
        "nodes": """
host|Integrated Host|coordination_bonus = 0.05; training_time_factor = 0.05|A mixed force needs longer training to make its arms work together.
shared_staff|Shared Staff|planning_speed = 0.05|One staff plans the timing of line, support and reserve movements.
combined_formations|Combined Formations|category_front_line = { breakthrough = 0.05 }|Line troops advance when their supporting arms create an opening.
attached_support|Attached Support|category_support_battalions = { max_organisation = 5 }|Support units practice fighting alongside the line they assist.
support_network|Support Network|category_support_battalions = { defense = 0.05 }|The support line stays protected while the main force maneuvers.
reliable_reserves|Reliable Reserves|land_reinforce_rate = 0.02|Reserve units know which formation they are expected to reinforce.
common_signals|Common Signals|coordination_bonus = 0.05|Every arm understands the same orders and timing signals.
field_coordination|Field Coordination|category_front_line = { soft_attack = 0.05 }|The line attacks when supporting fire and reconnaissance agree on a target.
staff_exercises|Staff Exercises|experience_gain_army_factor = 0.05|Regular exercises teach officers to combine arms without confusion.
resilient_reserves|Resilient Reserves|category_support_battalions = { max_organisation = 5 }|Rear services continue functioning when the line must withdraw.
second_echelon|Second Echelon|land_reinforce_rate = 0.02|A prepared second formation enters battle before a gap widens.
""",
    },
}


def parse_nodes(raw: str) -> list[tuple[str, str, str, str]]:
    rows = [tuple(part.strip() for part in line.split("|", 3))
            for line in raw.strip().splitlines()]
    if len(rows) != len(SLOTS) or any(len(row) != 4 for row in rows):
        raise ValueError("Every root needs eleven complete nodes")
    return rows  # type: ignore[return-value]


def render_tech(root: str, index: int, nodes: list[tuple[str, str, str, str]]) -> str:
    suffix, _, effects, _ = nodes[index]
    ident = f"rt_{root}_{suffix}"
    x, y = SLOTS[index]
    lines = [f"    {ident} = {{"]
    if index == 0:
        lines += ["        dependencies = { infantry_tech_level_tribal = 1 }",
                  "        allow = { rt_follows_imported_command = no }"]
        others = [*OLD_ROOTS, *(f"rt_{key}_{parse_nodes(value['nodes'])[0][0]}" for key, value in ROOTS.items())]
        lines.append("        XOR = { " + " ".join(item for item in others if item != ident) + " }")
    if index in XOR:
        lines.append(f"        XOR = {{ rt_{root}_{nodes[XOR[index]][0]} }}")
    for effect in effects.split("; "):
        lines.append(f"        {effect}")
    for target in NEXT.get(index, []):
        lines.append(f"        path = {{ leads_to_tech = rt_{root}_{nodes[target][0]} research_cost_coeff = 1 }}")
    lines += [
        "        research_cost = 2.0",
        "        xp_research_type = army",
        "        xp_boost_cost = 25",
        "        xp_research_bonus = 0.5",
        f"        folder = {{ name = rt_land_doctrine_folder position = {{ x = {x} y = {y} }} }}",
        f"        categories = {{ land_doctrine rt_cat_{root} }}",
    ]
    if index == 0:
        lines += ["        ai_will_do = {", "            factor = 1",
                  "            modifier = { factor = 0 rt_doctrine_ai_void = yes }",
                  "            modifier = { factor = 0 rt_doctrine_ai_icathia_unresolved = yes }"]
        if root == "irregular":
            lines.append("            modifier = { factor = 60 has_country_flag = rt_doctrine_ai_irregular }")
        others = [*OLD_ROOTS, *(f"rt_{key}_{parse_nodes(value['nodes'])[0][0]}" for key, value in ROOTS.items())]
        research = " ".join(f"is_researching_technology = {item}" for item in others if item != ident)
        lines.append(f"            modifier = {{ factor = 0 OR = {{ {research} }} }}")
        lines += ["        }"]
    else:
        lines.append(f"        ai_will_do = {{ factor = 10 modifier = {{ factor = 0 NOT = {{ has_tech = rt_{root}_{nodes[0][0]} }} }} }}")
    lines.append("    }")
    return "\n".join(lines)


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def build_gui() -> None:
    raw = GUI.read_bytes()
    eol = "\r\n" if b"\r\n" in raw else "\n"
    content = raw.decode("utf-8-sig").replace("\r\n", "\n")
    for width in (2410, 6250, 7210, 6730):
        content = content.replace(f"size = {{ width = {width} height = 1350 }}",
                                  "size = { width = 5770 height = 1350 }", 1)
    start = "\t\t\t# BEGIN generated Runeterra army-method columns"
    end = "\t\t\t# END generated Runeterra army-method columns"
    markup = [start]
    for index, (root, value) in enumerate(ROOTS.items(), 4):
        left = index * 480
        prefix = f"RT_{root.upper()}"
        markup += [
            "\t\t\ticonType = {",
            f'\t\t\t\tname = "rt_{root}_doctrine_bg"',
            f'\t\t\t\tspriteType = "GFX_rt_{root}_doctrine_bg"',
            f"\t\t\t\tposition = {{ x = {left + 13} y = 14 }}",
            "\t\t\t}",
        ]
        for title, y, key, height in (("title", 20, f"{prefix}_TREE_LABEL", 40),
                                      ("desc", 70, f"{prefix}_TREE_DESC", 70)):
            markup += [
                "\t\t\tinstantTextBoxType = {",
                f'\t\t\t\tname = "rt_{root}_doctrine_{title}"',
                f"\t\t\t\tposition = {{ x = {left + 40} y = {y} }}",
                f'\t\t\t\tfont = "{"hoi_36header" if title == "title" else "hoi_16mbs"}"',
                "\t\t\t\tborderSize = { x = 0 y = 4 }",
                f'\t\t\t\ttext = "{key}"',
                "\t\t\t\tmaxWidth = 400",
                f"\t\t\t\tmaxHeight = {height}",
                "\t\t\t\tformat = center",
                "\t\t\t}",
            ]
        for number, (x, y) in enumerate(((30, 356), (270, 356),
                                          (30, 716), (270, 716)), 1):
            markup += [
                "\t\t\tinstantTextBoxType = {",
                f'\t\t\t\tname = "rt_{root}_branch_{number}"',
                f"\t\t\t\tposition = {{ x = {left + x} y = {y} }}",
                '\t\t\t\tfont = "hoi_16mbs"',
                "\t\t\t\tborderSize = { x = 0 y = 4 }",
                f'\t\t\t\ttext = "{prefix}_BRANCH_{number}"',
                "\t\t\t\tmaxWidth = 180",
                "\t\t\t\tmaxHeight = 48",
                "\t\t\t\tformat = center",
                "\t\t\t}",
            ]
        root_id = f"rt_{root}_{parse_nodes(value['nodes'])[0][0]}"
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
    tech = ["# Generated by tools/build_rt_doctrine_expansion.py; stable IDs.", "technologies = {"]
    loc = ["l_english:"]
    gfx = ["spriteTypes = {"]
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, dict] = {}
    for value in ROOTS.values():
        for champion in value["champions"]:
            if champion not in metadata:
                path = CACHE / f"champion-{champion}.json"
                if not path.exists():
                    path.write_bytes(fetch(f"{CDN}/data/en_US/champion/{champion}.json"))
                metadata[champion] = json.loads(path.read_text(encoding="utf-8"))["data"][champion]
    for root, value in ROOTS.items():
        nodes = parse_nodes(value["nodes"])
        tech.append(f"    # {value['title']}")
        loc.extend([f" rt_cat_{root}:0 \"{value['title']} Doctrine\"",
                    f" RT_{root.upper()}_TREE_LABEL:0 \"{value['title']}\"",
                    f" RT_{root.upper()}_TREE_DESC:0 \"{value['description']}\""])
        for index, (suffix, name, _, description) in enumerate(nodes):
            ident = f"rt_{root}_{suffix}"
            tech.append(render_tech(root, index, nodes))
            loc += [f" {ident}:0 \"{name}\"", f" {ident}_desc:0 \"{description}\""]
            champion = value["champions"][index // 5]
            slot = "PQWER"[index % 5]
            data = metadata[champion]
            ability = data["passive"] if slot == "P" else data["spells"]["QWER".index(slot)]
            filename = ability["image"]["full"]
            kind = "passive" if slot == "P" else "spell"
            source = CACHE / filename
            if not source.exists():
                source.write_bytes(fetch(f"{CDN}/img/{kind}/{filename}"))
            image = Image.open(io.BytesIO(source.read_bytes())).convert("RGBA").resize((64, 64), Image.Resampling.LANCZOS)
            png = CACHE / f"{ident}.png"
            dds = ICON_DIR / f"{ident}.dds"
            image.save(png)
            subprocess.run(["magick", str(png), "-define", "dds:compression=dxt5", str(dds)], check=True, capture_output=True)
            gfx.append(f'    SpriteType = {{ name = "GFX_{ident}_medium" texturefile = "gfx/interface/doctrines/icons/{ident}.dds" }}')
        for number, label in enumerate(value["branches"], 1):
            loc.append(f" RT_{root.upper()}_BRANCH_{number}:0 \"{label}\"")
    tech.append("}")
    gfx.append("}")
    OUT.write_text("\n\n".join(tech) + "\n", encoding="utf-8")
    LOC.write_text("\n".join(loc) + "\n", encoding="utf-8-sig")
    GFX.write_text("\n".join(gfx) + "\n", encoding="utf-8")
    backgrounds = ["spriteTypes = {"]
    for root in ROOTS:
        backgrounds.append(
            f'    SpriteType = {{ name = "GFX_rt_{root}_doctrine_bg" '
            f'texturefile = "gfx/interface/techtree/rt_doctrine_{root}_bg.dds" '
            'alwaystransparent = yes }'
        )
    backgrounds.append("}")
    BG_GFX.write_text("\n".join(backgrounds) + "\n", encoding="utf-8")
    build_gui()
    print(f"Built {sum(len(parse_nodes(r['nodes'])) for r in ROOTS.values())} doctrine nodes, icons and localization")


if __name__ == "__main__":
    build()
