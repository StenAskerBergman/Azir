"""Build six focus-granted drake flight routes from the author's supplied icons.

Each scripted effect is intended to be called from a named focus reward. It
grants route access and the design, but does not deploy or stockpile creatures.
Elder Dragon is deliberately excluded from repeatable production.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "tools/art_sources/drakes"
ART = ROOT / "gfx/interface/techtree"
PREVIEW = Path("E:/Local Repo/Runeterra-diagnostics/air-art-source")
TECH = ROOT / "common/technologies/rt_drake_air_routes.txt"
EQUIPMENT = ROOT / "common/units/equipment/rt_drake_air_routes.txt"
EFFECT = ROOT / "common/scripted_effects/rt_drake_air_routes.txt"
LOC = ROOT / "localisation/english/rt_drake_air_routes_l_english.yml"
GFX = ROOT / "interface/rt_drake_air_routes.gfx"

# Name, role, IC, speed, range, agility, defence, air attack, ground attack,
# naval attack, naval targeting, resources, fuel, player-facing route description.
ROUTES = [
    ("cloud", "fighter", 70, 360, 600, 35, 16, 24, 0, 0, 0, "", 0,
     "A negotiated Cloud Drake rookery provides fast aerial scouts and interceptors. The focus reward grants a breeding and handling route, not every wild drake."),
    ("infernal", "cas", 90, 280, 450, 15, 18, 10, 20, 0, 0, "", 0,
     "An Infernal Drake pact permits a small flight to strike troops and fortifications. Keeping handlers and feeding grounds is costly."),
    ("mountain", "cas", 95, 220, 380, 8, 32, 8, 16, 0, 0, "", 0,
     "Mountain Drakes trade speed and range for resilience. A route requires a specific habitat and handlers."),
    ("ocean", "naval_bomber", 90, 250, 750, 18, 18, 8, 4, 12, 6, "", 0,
     "Ocean Drakes can patrol coasts and threaten ships once an authored pact or nesting route secures them."),
    ("chemtech", "cas", 110, 310, 480, 17, 20, 12, 19, 0, 0, "steel = 1 coal = 1", 0.2,
     "Chemtech alteration requires a drake source, Zaunite apparatus and ongoing maintenance. It does not arise from an ordinary elemental rookery."),
    ("hextech", "fighter", 130, 420, 650, 32, 22, 36, 0, 0, 0, "steel = 1 chromium = 2", 0.25,
     "Hextech alteration requires a drake source, crystal engineering and trained handlers. The design is costly to replace."),
]


def build() -> None:
    ART.mkdir(parents=True, exist_ok=True)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    tech = ["# Focus rewards grant the route flags and the designs; no country starts with a drake wing.", "technologies = {"]
    equipment = ["# Drake production represents organized recruitment, handling and care, not a factory creating wild dragons.", "equipments = {"]
    effects = [
        "# Call one of the route effects from an authored focus in country scope.",
        "rt_prepare_drake_roost = {",
        "    if = {",
        "        limit = { capital_scope = { is_owned_and_controlled_by = ROOT air_base < 1 } }",
        "        capital_scope = { add_building_construction = { type = air_base level = 1 instant_build = yes } }",
        "    }",
        "}", "",
    ]
    loc = ["l_english:"]
    gfx = ["spriteTypes = {"]
    for name, role, cost, speed, air_range, agility, defence, attack, ground, naval, targeting, resources, fuel, description in ROUTES:
        technology = f"rt_drake_{name}_flight"
        archetype = f"rt_drake_{name}"
        model = f"{archetype}_1"
        flag = f"rt_air_route_{name}"
        extra_gate = ("\n        has_country_flag = rt_doctrine_show_chemtech" if name == "chemtech" else
                      "\n        has_country_flag = rt_doctrine_show_hextech" if name == "hextech" else "")
        tech += [f"    {technology} = {{",
                 f"        allow_branch = {{ has_country_flag = {flag}{extra_gate} }}",
                 f"        enable_equipments = {{ {model} }}",
                 "        show_equipment_icon = yes",
                 "        research_cost = 2.5", "        start_year = 990",
                 f"        folder = {{ name = rt_air_combat_folder position = {{ x = 0 y = 1 }} }}",
                 "        categories = { air_equipment }", "        ai_will_do = { factor = 1 }",
                 "    }", ""]
        frame, index = {"fighter": (1, 1), "cas": (2, 0), "naval_bomber": (3, 2)}[role]
        missions = {"fighter": "air_superiority interception",
                    "cas": "cas",
                    "naval_bomber": "naval_bomber naval_patrol port_strike"}[role]
        resource_line = f"        resources = {{ {resources} }}" if resources else ""
        equipment += [f"    {archetype} = {{", "        year = 990", "        is_archetype = yes", "        is_buildable = no", "        can_license = no",
                      f"        can_be_produced = {{ has_country_flag = {flag} }}",
                      f"        picture = {technology}", f"        type = {role}",
                      "        group_by = archetype", "        sprite = medium_plane",
                      f"        air_map_icon_frame = {frame}",
                      "        interface_category = interface_category_air",
                      f"        interface_overview_category_index = {index}",
                      f"        air_superiority = {1 if role == 'fighter' else 0.01}",
                      "        reliability = 0.62", f"        build_cost_ic = {cost}",
                      resource_line, "        manpower = 60", f"        fuel_consumption = {fuel}",
                      "    }",
                      f"    {model} = {{", "        year = 990", f"        archetype = {archetype}",
                      "        active = no", "        priority = 90",
                      f"        allow_mission_type = {{ {missions} }}",
                      f"        air_range = {air_range}",
                      f"        maximum_speed = {speed}", f"        air_agility = {agility}",
                      f"        air_defence = {defence}", f"        air_attack = {attack}",
                      f"        air_ground_attack = {ground}",
                      f"        naval_strike_attack = {naval}",
                      f"        naval_strike_targetting = {targeting}", "    }", ""]
        effects += [f"rt_grant_{name}_drake_route = {{",
                    *(["    set_country_flag = rt_doctrine_show_chemtech"] if name == "chemtech" else []),
                    *(["    set_country_flag = rt_doctrine_show_hextech"] if name == "hextech" else []),
                    f"    set_country_flag = {flag}",
                    f"    set_technology = {{ {technology} = 1 popup = no }}",
                    "    rt_prepare_drake_roost = yes",
                    "}", ""]
        title = name.title()
        loc += [f' {technology}:0 "{title} Drake Flight"',
                f' {technology}_desc:0 "{description}"',
                f' {archetype}:0 "{title} Drake"',
                f' {model}:0 "{title} Drake Flight"',
                f' {model}_short:0 "{title} Drake"']
        source = SOURCE / f"{name}_portrait.webp"
        if not source.is_file():
            raise FileNotFoundError(source)
        with Image.open(source) as image:
            icon = ImageOps.fit(image.convert("RGB"), (64, 64), method=Image.Resampling.LANCZOS)
        png = PREVIEW / f"{technology}.png"
        icon.save(png)
        subprocess.run(["magick", str(png), "-define", "dds:compression=dxt5", str(ART / f"{technology}.dds")], check=True)
        gfx.append(f'    spriteType = {{ name = "GFX_{technology}_medium" texturefile = "gfx/interface/techtree/{technology}.dds" }}')
    tech.append("}")
    equipment.append("}")
    gfx.append("}")
    TECH.write_text("\n".join(tech) + "\n", encoding="utf-8")
    EQUIPMENT.write_text("\n".join(line for line in equipment if line) + "\n", encoding="utf-8")
    EFFECT.write_text("\n".join(effects) + "\n", encoding="utf-8")
    LOC.write_text("\n".join(loc) + "\n", encoding="utf-8-sig")
    GFX.write_text("\n".join(gfx) + "\n", encoding="utf-8")
    print("Built six focus-granted drake air routes; Elder remains unique")


if __name__ == "__main__":
    build()
