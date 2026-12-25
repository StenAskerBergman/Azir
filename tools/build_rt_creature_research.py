"""Build the Runeterra Beasts & Creatures research page.

Run with: python -B tools/build_rt_creature_research.py [--check]

Runeterra has no general access to trucks, armoured cars, mechanised infantry
or tanks (the OWB vehicle tree sits behind tech levels no Runeterra country
holds). Creatures fill those roles here without copying them: every family has
its own equipment, battalion, speed, protection, supply cost and terrain
behaviour. Structure follows the OWB Creatures page (unlock -> improve ->
new form); the tiered progression of protected mounts and creature carriers
follows Road to 56's armoured-car and half-track/APC/IFV ladder.

Five lanes: Animal Husbandry, Mounted Warfare, Armored War Beasts, Monstrous
Creatures and Magical Creatures. The first four are generic. Magical creatures
are restricted by country or an explicit campaign flag; dragons stay on the Air
Combat page behind their own named routes.

The existing Mounted Practice (rt_mounted_*) and Void Hybridization
(rt_void_hybrid*) nodes keep their IDs, effects and positions; their trees are
only placed inside the new lanes. Icons use League ability art from Riot Data
Dragon, as the other rt_ research pages do.

The output files are generated; edit this table, not the generated files.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path
from rt_research_tabs import PAGE_Y

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
GAME = Path("E:/SteamLibrary/steamapps/common/Hearts of Iron IV")
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/doctrine-ability-icons")
CDN = "https://ddragon.leagueoflegends.com/cdn/16.23.1"

TECH = ROOT / "common/technologies/rt_creature_research.txt"
EQUIP = ROOT / "common/units/equipment/rt_creature_equipment.txt"
UNITS = ROOT / "common/units/rt_creature_units.txt"
TAGS = ROOT / "common/unit_tags/rt_creature_categories.txt"
LOC = ROOT / "localisation/english/rt_creature_research_l_english.yml"
GFX = ROOT / "interface/rt_creature_research.gfx"
GUI = ROOT / "interface/countrytechtreeview.gui"
ICON_DIR = ROOT / "gfx/interface/technologies/rt_creatures"
ICON_PATH = "gfx/interface/technologies/rt_creatures"

FOLDER = "rt_beasts_research_folder"
CATEGORIES = "creatures_tech_category beasts_tech_category"
LANE_WIDTH = 384
SLOT = 60

BRACKERN = "OR = { original_tag = IXT has_country_flag = rt_creature_brackern_access has_tech = rt_creature_brackern_bond }"
SPIRIT = "OR = { original_tag = ION has_country_flag = rt_creature_spirit_beast_access has_tech = rt_creature_spirit_beast_pacts }"

ALL_CREATURE_ARCHETYPES = [
    "rt_pack_beast_equipment", "rt_riding_beast_equipment", "rt_protected_mount_equipment",
    "rt_carrier_beast_equipment", "rt_war_beast_equipment", "rt_colossal_beast_equipment",
    "rt_brackern_equipment",
]

# ---------------------------------------------------------------------------
# Lanes: title, one-line role caption, and gridbox trees (root, lane column,
# optional sub-label). Existing trees are listed with their unchanged roots.
# ---------------------------------------------------------------------------
LANES = [
    ("Animal Husbandry", "Breeding, fodder and handlers. Pack beasts do the work of trucks.",
     [("rt_creature_domestication", 0, None)]),
    ("Riding Beasts", "Raise mounts for scouts and mounted infantry.",
     [("rt_creature_riding_beasts", 0, None)]),
    ("Armored War Beasts", "Barded mounts and creature carriers: protected mobility and breakthrough.",
     [("rt_creature_barded_mounts", 0, None)]),
    ("Monstrous Creatures", "Huge beasts for assault and shock. Slow, hungry and hard to control.",
     [("rt_creature_monster_taming", 0, None)]),
    ("Magical Creatures", "Regional bonds, not mass production. Dragons are on the Air Combat page.",
     [("rt_creature_brackern_bond", 0, "Brackern"), ("rt_creature_spirit_beast_pacts", 2, "Spirit Beasts"),
      ("rt_void_hybridization", 4, "Void Hybrids")]),
]

# ---------------------------------------------------------------------------
# Technologies. kind: unlock (new unit or equipment), improve (better existing
# units/equipment), capability (specialised battlefield ability).
# ---------------------------------------------------------------------------
NODES = [
    # --- Animal Husbandry (generic) ---
    dict(id="rt_creature_domestication", x=0, y=0, kind="unlock", year=990, cost=1.5, icon="Ivern:P",
         paths=["rt_creature_selective_breeding", "rt_creature_pack_trains"],
         equip=["rt_pack_beast_equipment_1"],
         name="Beast Domestication",
         desc="Herders, drovers and stable hands are organised for war. Pack beasts carry what trucks carry elsewhere: they need no fuel, but they eat, tire and keep to a walking pace."),
    dict(id="rt_creature_selective_breeding", x=0, y=2, kind="improve", year=992, cost=1.5, icon="Ivern:R",
         paths=["rt_creature_hardy_pack_strains"],
         bonus={"rt_eq_selective_breeding": "reliability = 0.05 build_cost_ic = -0.10"},
         name="Selective Breeding",
         desc="Studbooks and breeding pens produce calmer, sturdier pack and riding beasts at a lower cost."),
    dict(id="rt_creature_pack_trains", x=2, y=2, kind="unlock", year=991, cost=1.5, icon="Nunu:P",
         paths=["rt_creature_beast_handlers"], units=["rt_creature_pack_train_company"],
         name="Pack Trains",
         desc="Strings of pack beasts follow the division with its rations and ammunition. A Pack Train company does the work of a logistics company without any fuel."),
    dict(id="rt_creature_hardy_pack_strains", x=0, y=4, kind="unlock", year=994, cost=1.75, icon="Nunu:Q",
         paths=["rt_creature_fodder_and_forage"], equip=["rt_pack_beast_equipment_2"],
         name="Hardy Pack Strains",
         desc="Beasts bred for endurance carry heavier loads over worse roads."),
    dict(id="rt_creature_beast_handlers", x=2, y=4, kind="unlock", year=993, cost=1.5, icon="Ivern:Q",
         paths=["rt_creature_veterinary_practice"], units=["rt_creature_handler_company"],
         name="Beast Handlers",
         desc="Grooms, farriers and keepers travel with the army. A Beast Handler company keeps a division's animals and their tack in working order."),
    dict(id="rt_creature_fodder_and_forage", x=0, y=6, kind="capability", year=995, cost=1.75, icon="Ivern:W",
         paths=["rt_creature_great_caravans"],
         effects=["attrition = -0.05", "supply_consumption_factor = -0.03"],
         name="Fodder and Forage",
         desc="Fodder depots and foraging parties keep the animals fed without emptying the army's own stores."),
    dict(id="rt_creature_veterinary_practice", x=2, y=6, kind="improve", year=996, cost=1.75, icon="Ivern:E",
         bonus={"rt_eq_veterinary_practice": "reliability = 0.05"},
         name="Veterinary Practice",
         desc="Field veterinarians treat wounds, sickness and lameness, so fewer of the army's creatures are lost on the march."),
    dict(id="rt_creature_great_caravans", x=0, y=8, kind="unlock", year=998, cost=2.0, icon="Nunu:W",
         equip=["rt_pack_beast_equipment_3"], effects=["out_of_supply_factor = -0.05"],
         name="Great Caravans",
         desc="Caravan masters bring desert-crossing methods to the army: the largest pack strains, watered routes and the patience to keep moving when supply runs short."),

    # --- Mounted Warfare (generic) ---
    dict(id="rt_creature_riding_beasts", x=0, y=0, kind="unlock", year=990, cost=1.5, icon="Rell:E",
         deps=["rt_creature_domestication"],
         paths=["rt_creature_riding_strains_2"],
         equip=["rt_riding_beast_equipment_1"], units=["rt_creature_scout_company"],
         name="Riding Beasts",
         desc="Saddles, tack and trained mounts become standard army issue. Mounted scouts can join any division as a reconnaissance company."),
    dict(id="rt_creature_mounted_infantry", folder="rt_riders_folder", x=4, y=8, kind="unlock", year=991, cost=1.75, icon="Rell:W",
         deps=["rt_creature_riding_beasts"], paths=["rt_creature_outrider_screens", "rt_creature_mounted_drill"], units=["rt_mounted_infantry"],
         name="Mounted Infantry",
         desc="Infantry ride to the battle and fight on foot. Mounted Infantry move far faster than marching troops and use no fuel, but they eat more, need forage and struggle in jungle, marsh and mountains."),
    dict(id="rt_creature_outrider_screens", folder="rt_riders_folder", x=0, y=14, kind="capability", year=992, cost=1.5, icon="Nidalee:P",
         paths=["rt_creature_mounted_raiding", "rt_creature_light_cavalry"],
         effects=["recon_factor = 0.05", "rt_creature_scout_company = { defense = 0.10 max_organisation = 5 }"],
         name="Outrider Screens",
         desc="Mounted outriders ride ahead of the army, find the enemy first and fall back before they are pinned."),
    dict(id="rt_creature_light_cavalry", folder="rt_riders_folder", x=0, y=20, kind="unlock", year=993, cost=1.75,
         deps=["rt_mounted_scouts"], units=["rt_light_cavalry"], icon="original:light_cavalry",
         name="Light Cavalry",
         desc="Train riders to fight from the saddle. On open ground they can turn an exposed flank and ride down retreating troops. Existing cavalry formations keep their equipment and training."),
    dict(id="rt_creature_riding_strains_2", x=0, y=4, kind="unlock", year=994, cost=1.75, icon="Rell:Q",
         paths=["rt_creature_riding_strains_3"], equip=["rt_riding_beast_equipment_2"],
         name="Bred Chargers",
         desc="Larger, faster mounts from the army's own studs replace animals bought or requisitioned locally."),
    dict(id="rt_creature_mounted_raiding", folder="rt_riders_folder", x=4, y=17, kind="capability", year=996, cost=1.75, icon="Nidalee:W",
         effects=["rt_mounted_infantry = { breakthrough = 0.10 plains = { attack = 0.05 } desert = { attack = 0.05 } }"],
         name="Mounted Raiding",
         desc="Mounted columns cut across open ground to strike flanks, depots and stragglers."),
    dict(id="rt_creature_riding_strains_3", x=0, y=6, kind="unlock", year=998, cost=2.0, icon="Rell:R",
         equip=["rt_riding_beast_equipment_3"],
         name="Endurance Strains",
         desc="Mounts bred to cover long distances on little water let mounted formations keep their pace for weeks."),
    dict(id="rt_creature_mounted_drill", folder="rt_riders_folder", x=4, y=11, kind="improve", year=995, cost=1.75, icon="Rell:P",
         effects=["rt_mounted_infantry = { max_organisation = 5 defense = 0.05 }"],
         name="Dismount Drill",
         desc="Riders practise dismounting, sending the horses back and forming a firing line in moments."),

    # --- Armored War Beasts (generic) ---
    dict(id="rt_creature_barded_mounts", x=0, y=0, kind="unlock", year=992, cost=2.0, icon="Sejuani:Q",
         deps=["rt_creature_riding_beasts"],
         paths=["rt_creature_plated_mounts", "rt_creature_howdah_carriers"],
         equip=["rt_protected_mount_equipment_1"], units=["rt_barded_beast_riders"],
         name="Barded Mounts",
         desc="Mail and boiled-leather barding protect both rider and mount. Barded Beast Riders screen and scout like armoured cars: they are fast and can withstand light weapons, but they cannot hold a line."),
    dict(id="rt_creature_plated_mounts", x=0, y=2, kind="unlock", year=995, cost=2.0, icon="Sejuani:P",
         paths=["rt_creature_lamellar_mounts"], equip=["rt_protected_mount_equipment_2"],
         name="Plated Mounts",
         desc="Riveted plates over the mount's chest and flanks turn spears and arrows."),
    dict(id="rt_creature_howdah_carriers", x=2, y=2, kind="unlock", year=993, cost=2.25, icon="Rammus:Q",
         deps=["rt_creature_mounted_infantry"],
         paths=["rt_creature_plated_carriers", "rt_creature_dismount_drills"],
         equip=["rt_carrier_beast_equipment_1"], units=["rt_beastborne_infantry"],
         name="Howdah Carriers",
         desc="Large beasts carry a section of infantry in a protected howdah. Beastborne Infantry play the role of mechanised infantry: hard to break and steady in defence, but slow, costly and hungry."),
    dict(id="rt_creature_lamellar_mounts", x=0, y=4, kind="unlock", year=999, cost=2.25, icon="Sejuani:E",
         paths=["rt_creature_screening_tactics"], equip=["rt_protected_mount_equipment_3"],
         name="Lamellar War Mounts",
         desc="Fitted lamellar armour covers the mount completely without slowing it."),
    dict(id="rt_creature_plated_carriers", x=2, y=4, kind="unlock", year=996, cost=2.25, icon="Rammus:P",
         paths=["rt_creature_fortress_carriers"], equip=["rt_carrier_beast_equipment_2"],
         name="Plated Carrier Beasts",
         desc="Armoured carriers protect the beast as well as its passengers. They are the equivalent of an armoured personnel carrier."),
    dict(id="rt_creature_dismount_drills", x=4, y=4, kind="improve", year=995, cost=1.75, icon="Rammus:E",
         effects=["rt_beastborne_infantry = { defense = 0.10 max_organisation = 5 }"],
         name="Carrier Dismount Drills",
         desc="Sections leave the howdah under the beast's cover and take position behind it."),
    dict(id="rt_creature_fortress_carriers", x=2, y=6, kind="unlock", year=1000, cost=2.5, icon="Rammus:W",
         equip=["rt_carrier_beast_equipment_3"],
         name="Fortress Carriers",
         desc="Walled howdahs with firing slits let the passengers fight from the back of the beast."),
    dict(id="rt_creature_screening_tactics", x=0, y=6, kind="capability", year=997, cost=2.0, icon="Sejuani:W",
         effects=["rt_barded_beast_riders = { breakthrough = 0.10 soft_attack = 0.05 }"],
         name="Armoured Screening",
         desc="Barded riders probe and push through screens, then hand the gap to the infantry."),

    # --- Monstrous Creatures (generic) ---
    dict(id="rt_creature_monster_taming", x=0, y=0, kind="unlock", year=993, cost=2.25, icon="Gnar:P",
         deps=["rt_creature_selective_breeding"],
         paths=["rt_creature_war_beast_strains_2", "rt_creature_war_beast_conditioning"],
         equip=["rt_war_beast_equipment_1"], units=["rt_war_beast_battalion"],
         name="Monster Taming",
         desc="Captured or raised predators are broken to the goad. War Beast battalions are heavily armoured shock troops that break lines, but they are slow, need a great deal of food and do not take orders well."),
    dict(id="rt_creature_war_beast_strains_2", x=0, y=2, kind="unlock", year=996, cost=2.25, icon="Gnar:R",
         paths=["rt_creature_war_beast_strains_3", "rt_creature_colossal_beasts"], equip=["rt_war_beast_equipment_2"],
         name="Bred War Beasts",
         desc="Beasts raised in captivity from birth tolerate drums, fire and crowds."),
    dict(id="rt_creature_war_beast_conditioning", x=4, y=2, kind="improve", year=994, cost=2.0, icon="Volibear:P",
         paths=["rt_creature_frenzy_handling"],
         effects=["rt_war_beast_battalion = { max_organisation = 5 defense = 0.05 }",
                  "rt_colossal_beast_battalion = { max_organisation = 5 defense = 0.05 }"],
         name="War Beast Conditioning",
         desc="Handlers condition the beasts to stay in formation and to stop when recalled."),
    dict(id="rt_creature_war_beast_strains_3", x=0, y=4, kind="unlock", year=1000, cost=2.5, icon="Gnar:E",
         equip=["rt_war_beast_equipment_3"],
         name="Apex War Beasts",
         desc="Only the largest and steadiest animals are kept for breeding."),
    dict(id="rt_creature_colossal_beasts", x=2, y=4, kind="unlock", year=998, cost=2.75, icon="Volibear:R",
         paths=["rt_creature_elder_colossi"], equip=["rt_colossal_beast_equipment_1"], units=["rt_colossal_beast_battalion"],
         name="Colossal Beasts",
         desc="Creatures the size of a siege tower take the place of heavy tanks. Each eats as much as a company of men, cannot cross soft ground quickly and is very dangerous once it reaches the enemy."),
    dict(id="rt_creature_frenzy_handling", x=4, y=4, kind="capability", year=997, cost=2.0, icon="Volibear:W",
         effects=["rt_war_beast_battalion = { breakthrough = 0.10 soft_attack = 0.05 }",
                  "rt_colossal_beast_battalion = { breakthrough = 0.10 }"],
         name="Frenzy Handling",
         desc="Handlers learn to provoke and direct a beast's rage at the moment of the charge."),
    dict(id="rt_creature_elder_colossi", x=2, y=6, kind="unlock", year=1002, cost=3.0, icon="Gnar:W",
         paths=["rt_creature_siege_beasts"], equip=["rt_colossal_beast_equipment_2"],
         name="Elder Colossi",
         desc="Old, scarred colossi that have survived several campaigns lead the herd."),
    dict(id="rt_creature_siege_beasts", x=2, y=8, kind="capability", year=1002, cost=2.5, icon="Volibear:Q",
         effects=["rt_colossal_beast_battalion = { hard_attack = 0.10 urban = { attack = 0.15 } }"],
         name="Siege Beasts",
         desc="Colossi trained against gates and walls give an assault on a defended city its weight."),

    # --- Magical Creatures: Brackern (Ixtal, or an explicit campaign flag) ---
    dict(id="rt_creature_brackern_bond", x=0, y=0, kind="unlock", year=992, cost=2.5, icon="Skarner:P",
         allow_branch=BRACKERN, deps=["rt_creature_domestication"],
         paths=["rt_creature_brackern_elders"],
         equip=["rt_brackern_equipment_1"], units=["rt_brackern_crystal_riders"],
         name="Brackern Bond",
         desc="The Brackern are ancient and intelligent crystal-bodied beings, not beasts of burden. Only an agreement with them can field Brackern Crystal Riders: few in number, armoured in living crystal and deadly against armour."),
    dict(id="rt_creature_brackern_elders", x=0, y=2, kind="unlock", year=997, cost=2.5, icon="Skarner:W",
         allow_branch=BRACKERN,  equip=["rt_brackern_equipment_2"],
         name="Brackern Elders",
         desc="Older Brackern with thicker crystal growth join the pact."),
    dict(id="rt_creature_brackern_resonance", folder="rt_riders_folder", x=9, y=36, kind="capability", year=999, cost=2.5, icon="Skarner:R",
         deps=["rt_creature_brackern_elders", "rt_creature_mounted_infantry"], allow_branch=BRACKERN,
         effects=["rt_brackern_crystal_riders = { max_organisation = 5 mountain = { attack = 0.10 } hills = { attack = 0.10 } }"],
         name="Crystal Resonance",
         desc="The Brackern sense movement through the rock, and their riders fight best where the ground is stone."),

    # --- Magical Creatures: Ionian spirit beasts (Ionia, or an explicit campaign flag) ---
    dict(id="rt_creature_spirit_beast_pacts", x=0, y=0, kind="capability", year=992, cost=2.0, icon="Udyr:P",
         allow_branch=SPIRIT, deps=["rt_creature_riding_beasts"],
         
         effects=["category_cavalry = { max_organisation = 5 }",
                  "rt_mounted_infantry = { forest = { attack = 0.10 } jungle = { attack = 0.10 } }"],
         name="Spirit Beast Pacts",
         desc="Ionian riders honour the spirits of the animals that carry them. The pact steadies mounted troops and guides them through the forests of the First Lands."),
    dict(id="rt_creature_spirit_guided_hunts", folder="rt_riders_folder", x=6, y=36, kind="capability", year=995, cost=2.0, icon="Udyr:E",
         deps=["rt_creature_spirit_beast_pacts", "rt_creature_mounted_infantry"], allow_branch=SPIRIT,
         effects=["recon_factor = 0.10", "category_rt_creatures = { defense = 0.05 }"],
         name="Spirit-Guided Hunts",
         desc="Spirit animals lead scouts to the enemy's camp and warn of danger before it arrives."),
]

# ---------------------------------------------------------------------------
# Equipment: archetype stats are inherited; models override them.
# ---------------------------------------------------------------------------
EQUIPMENT = [
    dict(id="rt_pack_beast_equipment", name="Pack Beasts", supply_truck=True,
         desc="Pack animals that carry an army's supplies. They take the place of trucks: no fuel, a slower pace and an appetite of their own.",
         base="maximum_speed = 6\n\t\treliability = 0.8\n\t\tbreakthrough = 2\n\t\thardness = 0.05\n\t\tbuild_cost_ic = 1.2",
         resources="", models=[
             ("Pack Beasts", "Pack Beasts", "rt_creature_domestication", 990, "", "Mules, oxen and their local equivalents carry the army's loads."),
             ("Hardy Pack Strains", "Hardy Pack", "rt_creature_hardy_pack_strains", 994, "maximum_speed = 6.5\n\t\treliability = 0.85\n\t\tbuild_cost_ic = 1.4", "Beasts bred for endurance carry more over bad roads."),
             ("Caravan Beasts", "Caravan", "rt_creature_great_caravans", 998, "maximum_speed = 7\n\t\treliability = 0.9\n\t\tbuild_cost_ic = 1.6", "The largest pack strains, raised to cross deserts on little water."),
         ]),
    dict(id="rt_riding_beast_equipment", name="Riding Beasts",
         desc="Trained mounts for scouts and mounted infantry. They make a unit faster but not tougher.",
         base="maximum_speed = 7\n\t\treliability = 0.8\n\t\tdefense = 2\n\t\tbreakthrough = 3\n\t\thardness = 0.05\n\t\tbuild_cost_ic = 1.5",
         resources="", models=[
             ("Riding Beasts", "Mounts", "rt_creature_riding_beasts", 990, "", "Saddled mounts for scouts and mounted infantry."),
             ("Bred Chargers", "Chargers", "rt_creature_riding_strains_2", 994, "maximum_speed = 7.5\n\t\treliability = 0.85\n\t\tbreakthrough = 4\n\t\tbuild_cost_ic = 1.8", "Larger, faster mounts from the army's own studs."),
             ("Endurance Strains", "Endurance", "rt_creature_riding_strains_3", 998, "maximum_speed = 8\n\t\treliability = 0.85\n\t\tbreakthrough = 5\n\t\tbuild_cost_ic = 2.1", "Mounts that keep their pace for weeks on little water."),
         ]),
    dict(id="rt_protected_mount_equipment", name="Protected Mounts",
         desc="Barded war mounts for armoured cavalry. Fast and protected against light weapons, but weak in a sustained fight.",
         base="maximum_speed = 7\n\t\treliability = 0.8\n\t\tdefense = 4\n\t\tbreakthrough = 10\n\t\thardness = 0.35\n\t\tarmor_value = 6\n\t\tsoft_attack = 8\n\t\thard_attack = 1\n\t\tap_attack = 3\n\t\tbuild_cost_ic = 4",
         resources="steel = 1", models=[
             ("Barded Mounts", "Barded", "rt_creature_barded_mounts", 992, "", "Mail and boiled-leather barding over a war mount."),
             ("Plated Mounts", "Plated", "rt_creature_plated_mounts", 995, "maximum_speed = 7.5\n\t\tdefense = 5\n\t\tbreakthrough = 13\n\t\thardness = 0.4\n\t\tarmor_value = 9\n\t\tsoft_attack = 10\n\t\thard_attack = 2\n\t\tap_attack = 4\n\t\tbuild_cost_ic = 5", "Riveted plates over chest and flanks."),
             ("Lamellar War Mounts", "Lamellar", "rt_creature_lamellar_mounts", 999, "maximum_speed = 8\n\t\tdefense = 6\n\t\tbreakthrough = 16\n\t\thardness = 0.45\n\t\tarmor_value = 12\n\t\tsoft_attack = 12\n\t\thard_attack = 3\n\t\tap_attack = 5\n\t\tbuild_cost_ic = 6", "Fitted lamellar armour covering the whole mount."),
         ]),
    dict(id="rt_carrier_beast_equipment", name="Carrier Beasts",
         desc="Large beasts that carry a protected infantry section. They take the place of half-tracks and armoured carriers.",
         base="maximum_speed = 5.5\n\t\treliability = 0.8\n\t\tdefense = 18\n\t\tbreakthrough = 4\n\t\thardness = 0.5\n\t\tarmor_value = 8\n\t\tap_attack = 4\n\t\tbuild_cost_ic = 6",
         resources="steel = 1", models=[
             ("Howdah Carriers", "Howdah", "rt_creature_howdah_carriers", 993, "", "A big beast with an open, padded howdah."),
             ("Plated Carrier Beasts", "Plated Carrier", "rt_creature_plated_carriers", 996, "maximum_speed = 6\n\t\tdefense = 22\n\t\tbreakthrough = 5\n\t\thardness = 0.55\n\t\tarmor_value = 11\n\t\tap_attack = 6\n\t\tbuild_cost_ic = 7.5", "Armour for the beast as well as the passengers."),
             ("Fortress Carriers", "Fortress", "rt_creature_fortress_carriers", 1000, "maximum_speed = 6.5\n\t\tdefense = 26\n\t\tbreakthrough = 6\n\t\thardness = 0.6\n\t\tarmor_value = 14\n\t\tap_attack = 8\n\t\tbuild_cost_ic = 9", "A walled howdah with firing slits."),
         ]),
    dict(id="rt_war_beast_equipment", name="War Beasts",
         desc="Large predators broken to the goad. Armoured shock creatures for assault and breakthrough.",
         base="maximum_speed = 5\n\t\treliability = 0.7\n\t\tdefense = 6\n\t\tbreakthrough = 26\n\t\thardness = 0.65\n\t\tarmor_value = 15\n\t\tsoft_attack = 16\n\t\thard_attack = 6\n\t\tap_attack = 10\n\t\tbuild_cost_ic = 9",
         resources="steel = 1", models=[
             ("War Beasts", "War Beasts", "rt_creature_monster_taming", 993, "", "Captured predators, trained to charge."),
             ("Bred War Beasts", "Bred Beasts", "rt_creature_war_beast_strains_2", 996, "reliability = 0.75\n\t\tdefense = 8\n\t\tbreakthrough = 32\n\t\thardness = 0.7\n\t\tarmor_value = 20\n\t\tsoft_attack = 20\n\t\thard_attack = 8\n\t\tap_attack = 14\n\t\tbuild_cost_ic = 11", "Raised in captivity and used to the noise of battle."),
             ("Apex War Beasts", "Apex Beasts", "rt_creature_war_beast_strains_3", 1000, "maximum_speed = 5.5\n\t\treliability = 0.8\n\t\tdefense = 10\n\t\tbreakthrough = 38\n\t\thardness = 0.75\n\t\tarmor_value = 25\n\t\tsoft_attack = 24\n\t\thard_attack = 10\n\t\tap_attack = 18\n\t\tbuild_cost_ic = 13", "The largest and steadiest of the war herds."),
         ]),
    dict(id="rt_colossal_beast_equipment", name="Colossal Beasts",
         desc="Creatures the size of siege towers. They do the work of heavy tanks at a crawl and a great cost in food.",
         base="maximum_speed = 4\n\t\treliability = 0.65\n\t\tdefense = 10\n\t\tbreakthrough = 44\n\t\thardness = 0.85\n\t\tarmor_value = 32\n\t\tsoft_attack = 24\n\t\thard_attack = 12\n\t\tap_attack = 18\n\t\tbuild_cost_ic = 18",
         resources="steel = 2\n\t\t\tchromium = 1", models=[
             ("Colossal Beasts", "Colossi", "rt_creature_colossal_beasts", 998, "", "Huge beasts led by teams of handlers."),
             ("Elder Colossi", "Elder Colossi", "rt_creature_elder_colossi", 1002, "reliability = 0.7\n\t\tdefense = 14\n\t\tbreakthrough = 52\n\t\thardness = 0.88\n\t\tarmor_value = 40\n\t\tsoft_attack = 30\n\t\thard_attack = 16\n\t\tap_attack = 24\n\t\tbuild_cost_ic = 22", "Old, scarred veterans of several campaigns."),
         ]),
    dict(id="rt_brackern_equipment", name="Brackern",
         desc="Crystal-bodied Brackern who have agreed to carry riders into battle. Rare and slow to replace.",
         base="maximum_speed = 5.5\n\t\treliability = 0.85\n\t\tdefense = 14\n\t\tbreakthrough = 24\n\t\thardness = 0.8\n\t\tarmor_value = 26\n\t\tsoft_attack = 14\n\t\thard_attack = 12\n\t\tap_attack = 24\n\t\tbuild_cost_ic = 16",
         resources="chromium = 2", models=[
             ("Brackern", "Brackern", "rt_creature_brackern_bond", 992, "", "Young Brackern bound by a pact."),
             ("Brackern Elders", "Elders", "rt_creature_brackern_elders", 997, "maximum_speed = 6\n\t\tdefense = 18\n\t\tbreakthrough = 30\n\t\thardness = 0.82\n\t\tarmor_value = 32\n\t\tsoft_attack = 18\n\t\thard_attack = 16\n\t\tap_attack = 30\n\t\tbuild_cost_ic = 20", "Older Brackern with thick crystal growth."),
         ]),
]

# ---------------------------------------------------------------------------
# Sub-units. icon = (large counter, on-map counter or None, small texticon)
# from the installed game; every path is checked before writing.
# ---------------------------------------------------------------------------
SUPPORT_CATS = "category_support_battalions\n\t\t\tcategory_divisional_support_battalions\n\t\t\tcategory_army\n\t\t\tcategory_rt_creatures"
UNITS_DEF = [
    dict(id="rt_creature_pack_train_company", abbr="PACK", sprite="infantry", icon_cat="infantry", group="support",
         type="infantry\n\t\t\tsupport", cats=SUPPORT_CATS + "\n\t\t\tcategory_rt_husbandry", support=True,
         stats="max_strength = 1\n\t\tmax_organisation = 10\n\t\tdefault_morale = 0.3\n\t\tmanpower = 400\n\t\ttraining_time = 90\n\t\tweight = 0.1\n\t\tsupply_consumption = 0.02\n\t\tcan_be_parachuted = no\n\t\tsupply_consumption_factor = -0.08",
         need={"support_equipment": 10, "rt_pack_beast_equipment": 20}, essential=["support_equipment", "rt_pack_beast_equipment"],
         same="logistics_company",
         icons=("support_unit_logistics_company_icon.dds", None, "gfx/texticons/support_logistics_small.dds"),
         name="Pack Train Company",
         desc="Pack beasts and drovers carry the division's supplies. Reduces supply use like a logistics company, but its animals also have to be fed. Cannot be combined with a logistics company."),
    dict(id="rt_creature_handler_company", abbr="HNDL", sprite="infantry", icon_cat="infantry", group="support",
         type="infantry\n\t\t\tsupport", cats=SUPPORT_CATS + "\n\t\t\tcategory_rt_husbandry", support=True,
         stats="max_strength = 1\n\t\tmax_organisation = 20\n\t\tdefault_morale = 0.3\n\t\tmanpower = 300\n\t\ttraining_time = 120\n\t\tweight = 0.1\n\t\tsupply_consumption = 0.03\n\t\tcan_be_parachuted = no\n\t\treliability_factor = 0.08",
         need={"support_equipment": 15, "rt_pack_beast_equipment": 5}, essential=["support_equipment"],
         same="maintenance_company",
         icons=("support_unit_maintenance_company_icon.dds", None, "gfx/texticons/support_maintenance_small.dds"),
         name="Beast Handler Company",
         desc="Grooms, farriers and keepers look after the division's creatures and tack, improving the reliability of all its equipment. Cannot be combined with a maintenance company."),
    dict(id="rt_creature_scout_company", abbr="MSCT", sprite="cavalry", icon_cat="other", group="support", cavalry=True,
         type="infantry\n\t\t\tsupport", cats="category_front_line\n\t\t\t" + SUPPORT_CATS + "\n\t\t\tcategory_recon\n\t\t\tcategory_cavalry\n\t\t\tcategory_rt_mounted", support=True,
         stats="max_strength = 2\n\t\tmax_organisation = 25\n\t\tdefault_morale = 0.3\n\t\tmanpower = 400\n\t\ttraining_time = 120\n\t\tweight = 0.1\n\t\tsupply_consumption = 0.03\n\t\tcan_be_parachuted = no\n\t\trecon = 1",
         need={"infantry_equipment": 40, "rt_riding_beast_equipment": 15}, essential=["infantry_equipment", "rt_riding_beast_equipment"],
         same="recon",
         icons=("unit_recon_icon.dds", "onmap_unit_recon_icon.dds", "gfx/texticons/unit_recon_icon_small.dds"),
         name="Mounted Scout Company",
         desc="Riders who scout ahead of the division. Cheap reconnaissance for armies without motorcycles or armoured cars."),
    dict(id="rt_mounted_infantry", abbr="MINF", sprite="cavalry", icon_cat="infantry", group="mobile",
         type="infantry", cats="category_front_line\n\t\t\tcategory_all_infantry\n\t\t\tcategory_army\n\t\t\tcategory_cavalry\n\t\t\tcategory_rt_creatures\n\t\t\tcategory_rt_mounted",
         stats="combat_width = 2\n\t\tmax_strength = 25\n\t\tmax_organisation = 55\n\t\tdefault_morale = 0.3\n\t\tmanpower = 1000\n\t\ttraining_time = 120\n\t\tsuppression = 1.5\n\t\tweight = 0.7\n\t\tsupply_consumption = 0.08\n\t\tcan_be_parachuted = no",
         transport="rt_riding_beast_equipment",
         need={"infantry_equipment": 100, "rt_riding_beast_equipment": 35}, essential=["infantry_equipment", "rt_riding_beast_equipment"],
         terrain={"forest": "attack = -0.05\n\t\t\tmovement = -0.2", "jungle": "attack = -0.1\n\t\t\tmovement = -0.3",
                  "marsh": "attack = -0.1\n\t\t\tmovement = -0.3", "mountain": "attack = -0.05\n\t\t\tmovement = -0.2",
                  "urban": "attack = -0.1", "river": "attack = -0.1\n\t\t\tmovement = -0.1",
                  "desert": "movement = 0.1", "amphibious": "attack = -0.3"},
         icons=("unit_camelry_icon.dds", "onmap_unit_camelry_icon.dds", "gfx/texticons/unit_camelry_icon_small.dds"),
         name="Mounted Infantry",
         desc="Infantry who ride to battle and fight on foot: the fuel-free counterpart of motorised infantry. Fast on open ground, slowed by forest, jungle, marsh and mountains, and hungrier than foot troops."),
    dict(id="rt_light_cavalry", abbr="LCAV", sprite="cavalry", icon_cat="other", group="mobile", cavalry=True,
         type="infantry", cats="category_front_line\n\t\t\tcategory_army\n\t\t\tcategory_cavalry\n\t\t\tcategory_rt_mounted",
         stats="combat_width = 2\n\t\tmax_strength = 25\n\t\tmax_organisation = 65\n\t\tmaximum_speed = 0.142857\n\t\tbreakthrough = 0.35\n\t\trecon = 0.5\n\t\tdefault_morale = 0.3\n\t\tmanpower = 1000\n\t\ttraining_time = 120\n\t\tsuppression = 2\n\t\tweight = 0.6\n\t\tsupply_consumption = 0.08\n\t\tcan_be_parachuted = no",
         transport="rt_riding_beast_equipment",
         need={"infantry_equipment": 100, "rt_riding_beast_equipment": 35}, essential=["infantry_equipment", "rt_riding_beast_equipment"],
         terrain={"plains": "attack = 0.05\n\t\t\tmovement = 0.1", "desert": "movement = 0.1",
                  "forest": "attack = -0.1\n\t\t\tmovement = -0.2", "jungle": "attack = -0.2\n\t\t\tmovement = -0.3",
                  "marsh": "attack = -0.2\n\t\t\tmovement = -0.3", "mountain": "attack = -0.15\n\t\t\tmovement = -0.2",
                  "urban": "attack = -0.2", "river": "attack = -0.1\n\t\t\tmovement = -0.1", "amphibious": "attack = -0.3"},
         icons=("unit_cavalry_icon.dds", "onmap_unit_cavalry_icon.dds", "gfx/texticons/unit_cavalry_icon_small.dds"),
         name="Light Cavalry", desc="Lightly equipped riders fight from the saddle. They move quickly across open plains but struggle in dense terrain and city streets."),
    dict(id="rt_barded_beast_riders", abbr="BARD", sprite="cavalry", icon_cat="armored", group="mobile", cavalry=True,
         type="infantry", cats="category_front_line\n\t\t\tcategory_army\n\t\t\tcategory_cavalry\n\t\t\tcategory_rt_creatures\n\t\t\tcategory_rt_armored_beasts",
         stats="combat_width = 2\n\t\tmax_strength = 8\n\t\tmax_organisation = 30\n\t\tdefault_morale = 0.3\n\t\tmanpower = 600\n\t\ttraining_time = 150\n\t\tsuppression = 2\n\t\tweight = 0.8\n\t\tsupply_consumption = 0.1\n\t\tcan_be_parachuted = no",
         need={"rt_protected_mount_equipment": 50}, essential=["rt_protected_mount_equipment"],
         terrain={"forest": "attack = -0.15\n\t\t\tmovement = -0.25", "jungle": "attack = -0.2\n\t\t\tmovement = -0.35",
                  "marsh": "attack = -0.1\n\t\t\tmovement = -0.3", "mountain": "attack = -0.1\n\t\t\tmovement = -0.2",
                  "urban": "attack = -0.25", "river": "attack = -0.15\n\t\t\tmovement = -0.15",
                  "desert": "movement = 0.1", "plains": "attack = 0.05", "amphibious": "attack = -0.4"},
         icons=("unit_cavalry_icon.dds", "onmap_unit_cavalry_icon.dds", "gfx/texticons/unit_cavalry_icon_small.dds"),
         name="Barded Beast Riders",
         desc="Armoured cavalry on protected mounts, filling the armoured car's role. Fast, hard for light weapons to hurt and good at exploiting a gap, but they have little staying power."),
    dict(id="rt_beastborne_infantry", abbr="BBI", sprite="cavalry", icon_cat="infantry", group="mobile",
         type="infantry", cats="category_front_line\n\t\t\tcategory_all_infantry\n\t\t\tcategory_army\n\t\t\tcategory_rt_creatures\n\t\t\tcategory_rt_armored_beasts",
         stats="combat_width = 2\n\t\tmax_strength = 28\n\t\tmax_organisation = 55\n\t\tdefault_morale = 0.3\n\t\tmanpower = 1100\n\t\ttraining_time = 150\n\t\tsuppression = 2\n\t\tweight = 1\n\t\tsupply_consumption = 0.12\n\t\tcan_be_parachuted = no",
         transport="rt_carrier_beast_equipment",
         need={"infantry_equipment": 100, "rt_carrier_beast_equipment": 40}, essential=["infantry_equipment", "rt_carrier_beast_equipment"],
         terrain={"forest": "attack = -0.15\n\t\t\tmovement = -0.2", "jungle": "attack = -0.25\n\t\t\tmovement = -0.3",
                  "marsh": "attack = -0.15\n\t\t\tmovement = -0.3", "mountain": "attack = -0.05\n\t\t\tmovement = -0.2",
                  "urban": "attack = -0.15", "river": "attack = -0.2\n\t\t\tmovement = -0.2", "amphibious": "attack = -0.4"},
         icons=("unit_mechanized_icon.dds", "onmap_unit_mechanized_icon.dds", "gfx/texticons/unit_mechanized_icon_small.dds"),
         name="Beastborne Infantry",
         desc="Infantry carried in protected howdahs on great beasts: the creature counterpart of mechanised infantry. Hard to break and steady in defence, but slow, costly and expensive to feed."),
    dict(id="rt_war_beast_battalion", abbr="WBST", sprite="cavalry", icon_cat="armored", group="armor",
         type="infantry", cats="category_front_line\n\t\t\tcategory_army\n\t\t\tcategory_rt_creatures\n\t\t\tcategory_rt_monstrous",
         stats="combat_width = 2\n\t\tmax_strength = 4\n\t\tmax_organisation = 15\n\t\tdefault_morale = 0.3\n\t\tmanpower = 400\n\t\ttraining_time = 180\n\t\tsuppression = 1\n\t\tweight = 1\n\t\tsupply_consumption = 0.2\n\t\tcan_be_parachuted = no",
         need={"rt_war_beast_equipment": 40}, essential=["rt_war_beast_equipment"],
         terrain={"forest": "attack = -0.15\n\t\t\tmovement = -0.2", "jungle": "attack = -0.2\n\t\t\tmovement = -0.3",
                  "marsh": "attack = -0.2\n\t\t\tmovement = -0.5", "mountain": "attack = -0.15\n\t\t\tmovement = -0.25",
                  "urban": "attack = -0.25", "river": "attack = -0.2\n\t\t\tmovement = -0.3",
                  "plains": "attack = 0.05", "amphibious": "attack = -0.5"},
         icons=("unit_medium_tank_icon.dds", "onmap_unit_medium_tank_icon.dds", "gfx/texticons/unit_medium_armor_icon_small.dds"),
         name="War Beast Battalion",
         desc="Armoured predators that smash through enemy lines. Breakthrough and protection like a tank battalion, but slow, hungry, unreliable and poor in towns and on soft ground."),
    dict(id="rt_colossal_beast_battalion", abbr="COLS", sprite="cavalry", icon_cat="armored", group="armor",
         type="infantry", cats="category_front_line\n\t\t\tcategory_army\n\t\t\tcategory_rt_creatures\n\t\t\tcategory_rt_monstrous",
         stats="combat_width = 2\n\t\tmax_strength = 3\n\t\tmax_organisation = 10\n\t\tdefault_morale = 0.3\n\t\tmanpower = 300\n\t\ttraining_time = 240\n\t\tsuppression = 1\n\t\tweight = 1.5\n\t\tsupply_consumption = 0.35\n\t\tcan_be_parachuted = no",
         need={"rt_colossal_beast_equipment": 20}, essential=["rt_colossal_beast_equipment"],
         terrain={"forest": "attack = -0.15\n\t\t\tmovement = -0.3", "jungle": "attack = -0.25\n\t\t\tmovement = -0.4",
                  "marsh": "attack = -0.3\n\t\t\tmovement = -0.6", "mountain": "attack = -0.2\n\t\t\tmovement = -0.35",
                  "urban": "attack = -0.3", "river": "attack = -0.3\n\t\t\tmovement = -0.5",
                  "plains": "attack = 0.1", "amphibious": "attack = -0.6"},
         icons=("unit_heavy_armor_icon.dds", "onmap_unit_heavy_armor_icon.dds", "gfx/texticons/unit_heavy_armor_icon_small.dds"),
         name="Colossal Beast Battalion",
         desc="A few enormous creatures that do the work of heavy tanks. Unmatched in a breakthrough, but they crawl, eat enormous amounts and are nearly useless on soft ground or across rivers."),
    dict(id="rt_brackern_crystal_riders", abbr="BRAK", sprite="cavalry", icon_cat="armored", group="armor",
         type="infantry", cats="category_front_line\n\t\t\tcategory_army\n\t\t\tcategory_rt_creatures\n\t\t\tcategory_rt_magical_creatures",
         stats="combat_width = 2\n\t\tmax_strength = 4\n\t\tmax_organisation = 25\n\t\tdefault_morale = 0.35\n\t\tmanpower = 200\n\t\ttraining_time = 240\n\t\tsuppression = 1\n\t\tweight = 1.2\n\t\tsupply_consumption = 0.25\n\t\tcan_be_parachuted = no",
         need={"rt_brackern_equipment": 20}, essential=["rt_brackern_equipment"],
         terrain={"mountain": "attack = 0.1", "hills": "attack = 0.1", "desert": "attack = 0.05\n\t\t\tmovement = 0.1",
                  "jungle": "attack = -0.15\n\t\t\tmovement = -0.3", "marsh": "attack = -0.2\n\t\t\tmovement = -0.4",
                  "river": "attack = -0.2\n\t\t\tmovement = -0.3", "amphibious": "attack = -0.5"},
         icons=("unit_super_heavy_armor_icon.dds", "onmap_unit_super_heavy_armor_icon.dds", "gfx/texticons/super_heavy_armor_icon_small.dds"),
         name="Brackern Crystal Riders",
         desc="Riders on Brackern bound by pact. Armoured in living crystal, strong against armour and best in stony hills and mountains. They are few, slow to replace and cannot be raised outside the pact."),
]

CATEGORY_LOC = {
    "category_rt_creatures": "Creature Units",
    "category_rt_husbandry": "Pack and Handler Companies",
    "category_rt_mounted": "Mounted Units",
    "category_rt_armored_beasts": "Armored War Beast Units",
    "category_rt_monstrous": "Monstrous Creature Units",
    "category_rt_magical_creatures": "Magical Creature Units",
}

SUB_LABELS = {"Mounted Practice": "MOUNTED_PRACTICE", "Brackern": "BRACKERN",
              "Spirit Beasts": "SPIRIT", "Void Hybrids": "VOID"}


def unlocks_of(node: dict) -> tuple[list[str], list[str]]:
    return node.get("equip", []), node.get("units", [])


def render_tech(node: dict) -> str:
    out = [f"\t{node['id']} = {{"]
    out.append(f"\t\tresearch_cost = {node['cost']}")
    out.append(f"\t\tstart_year = {node['year']}")
    if "allow_branch" in node:
        out.append(f"\t\tallow_branch = {{ {node['allow_branch']} }}")
    if node.get("deps"):
        out.append("\t\tdependencies = { " + " ".join(f"{d} = 1" for d in node["deps"]) + " }")
    for target in node.get("paths", []):
        out.append(f"\t\tpath = {{ leads_to_tech = {target} research_cost_coeff = 1 }}")
    equip, units = unlocks_of(node)
    if equip:
        out.append("\t\tenable_equipments = { " + " ".join(equip) + " }")
        out.append("\t\tshow_equipment_icon = yes")
    if units:
        out.append("\t\tenable_subunits = { " + " ".join(units) + " }")
    for effect in node.get("effects", []):
        out.append(f"\t\t{effect}")
    if node.get("bonus"):
        out.append("\t\ton_research_complete = {")
        out.append(f"\t\t\tadd_equipment_bonus = {{ name = {node['id']} bonus = {{")
        for group, stats in node["bonus"].items():
            out.append(f"\t\t\t\t{group} = {{ instant = yes {stats} }}")
        out.append("\t\t\t} }")
        out.append("\t\t}")
    out.append(f"\t\tfolder = {{ name = {node.get('folder', FOLDER)} position = {{ x = {node['x']} y = {node['y']} }} }}")
    out.append(f"\t\tcategories = {{ {CATEGORIES} }}")
    out.append("\t\tai_will_do = { factor = 2 }")
    out.append("\t}")
    return "\n".join(out)


def render_equipment() -> str:
    out = ["# Generated by tools/build_rt_creature_research.py.", "equipments = {"]
    for eq in EQUIPMENT:
        first_tech = eq["models"][0][2]
        out += [
            f"\t{eq['id']} = {{",
            "\t\tyear = 990",
            "\t\tis_archetype = yes",
            "\t\tis_buildable = no",
            f"\t\tpicture = {first_tech}",
            "\t\ttype = infantry",
            "\t\tgroup_by = archetype",
            "\t\tinterface_category = interface_category_land",
            f"\t\t{eq['base']}",
        ]
        if eq.get("supply_truck"):
            out.append("\t\tsupply_truck = yes")
        out.append("\t\tresources = {" + (f"\n\t\t\t{eq['resources']}\n\t\t}}" if eq["resources"] else " }"))
        out.append("\t}")
        for index, (_, _, tech, year, stats, _) in enumerate(eq["models"], 1):
            out += [
                f"\t{eq['id']}_{index} = {{",
                f"\t\tarchetype = {eq['id']}",
                f"\t\tpicture = {tech}",
                f"\t\tyear = {year}",
                f"\t\tpriority = {index * 10}",
                f"\t\tvisual_level = {index - 1}",
            ]
            if index > 1:
                out.append(f"\t\tparent = {eq['id']}_{index - 1}")
            if stats:
                out.append(f"\t\t{stats}")
            out.append("\t}")
    out.append("}")
    return "\n".join(out) + "\n"


def render_units() -> str:
    out = ["# Generated by tools/build_rt_creature_research.py.", "sub_units = {"]
    for unit in UNITS_DEF:
        out += [
            f"\t{unit['id']} = {{",
            f"\t\tabbreviation = \"{unit['abbr']}\"",
            f"\t\tsprite = {unit['sprite']}",
            f"\t\tmap_icon_category = {unit['icon_cat']}",
            "\t\tpriority = 600",
            "\t\tai_priority = 100",
            "\t\tactive = no",
        ]
        if unit.get("support"):
            out.append("\t\taffects_speed = no")
        if unit.get("cavalry"):
            out.append("\t\tcavalry = yes")
        out += [f"\t\ttype = {{\n\t\t\t{unit['type']}\n\t\t}}", f"\t\tgroup = {unit['group']}",
                f"\t\tcategories = {{\n\t\t\t{unit['cats']}\n\t\t}}"]
        if unit.get("support"):
            out += ["\t\tregimental = no", "\t\tcombat_width = 0"]
        out.append(f"\t\t{unit['stats']}")
        if unit.get("transport"):
            out.append(f"\t\ttransport = {unit['transport']}")
        out.append("\t\tessential = { " + " ".join(unit["essential"]) + " }")
        out.append("\t\tneed = {")
        out += [f"\t\t\t{k} = {v}" for k, v in unit["need"].items()]
        out.append("\t\t}")
        for terrain, block in unit.get("terrain", {}).items():
            out.append(f"\t\t{terrain} = {{\n\t\t\t{block}\n\t\t}}")
        if unit.get("same"):
            out.append(f"\t\tsame_support_type = {unit['same']}")
        out.append("\t}")
    out.append("}")
    return "\n".join(out) + "\n"


def render_tags() -> str:
    return ("# Generated by tools/build_rt_creature_research.py.\nsub_unit_categories = {\n"
            + "".join(f"\t{c}\n" for c in CATEGORY_LOC) + "}\n")


def render_loc() -> str:
    q = lambda s: s.replace('"', "'")
    out = ["l_english:"]
    for index, (title, caption, trees) in enumerate(LANES):
        out.append(f' RT_RT_BEASTS_{index}_TITLE:0 "{title}"')
        out.append(f' RT_RT_BEASTS_{index}_CAPTION:0 "{q(caption)}"')
    for label, key in SUB_LABELS.items():
        out.append(f' RT_RT_BEASTS_SUB_{key}:0 "{label}"')
    for node in NODES:
        out.append(f' {node["id"]}:0 "{node["name"]}"')
        out.append(f' {node["id"]}_desc:0 "{q(node["desc"])}"')
    for eq in EQUIPMENT:
        out.append(f' {eq["id"]}:0 "{eq["name"]}"')
        out.append(f' {eq["id"]}_desc:0 "{q(eq["desc"])}"')
        for index, (name, short, _, _, _, desc) in enumerate(eq["models"], 1):
            out.append(f' {eq["id"]}_{index}:0 "{name}"')
            out.append(f' {eq["id"]}_{index}_short:0 "{short}"')
            out.append(f' {eq["id"]}_{index}_desc:0 "{q(desc)}"')
    for unit in UNITS_DEF:
        out.append(f' {unit["id"]}:0 "{unit["name"]}"')
        out.append(f' {unit["id"]}_desc:0 "{q(unit["desc"])}"')
    for key, value in CATEGORY_LOC.items():
        out.append(f' {key}:0 "{value}"')
    return "\n".join(out) + "\n"


def unit_icon_gfx() -> list[str]:
    out = []
    for unit in UNITS_DEF:
        large, onmap, small = unit["icons"]
        out.append(f'    spriteType = {{ name = "GFX_unit_{unit["id"]}_icon_medium" texturefile = "gfx/interface/counters/divisions_large/{large}" noOfFrames = 2 }}')
        if onmap:
            out.append(f'    spriteType = {{ name = "GFX_unit_{unit["id"]}_icon_medium_white" texturefile = "gfx/interface/counters/divisions_small/{onmap}" noOfFrames = 2 }}')
        out.append(f'    spriteType = {{ name = "GFX_unit_{unit["id"]}_icon_small" texturefile = "{small}" noOfFrames = 2 legacy_lazy_load = no }}')
    return out


def render_gfx() -> str:
    out = ["# Generated by tools/build_rt_creature_research.py.", "spriteTypes = {"]
    for node in NODES:
        out.append(f'    spriteType = {{ name = "GFX_{node["id"]}_medium" texturefile = "{ICON_PATH}/{node["id"]}.dds" }}')
    out += unit_icon_gfx()
    out.append("}")
    return "\n".join(out) + "\n"


def page_gui() -> str:
    """The beasts container, in the same shape build_rt_capability_pages emits."""
    lines = [
        "\t\tcontainerWindowType = {",
        f'\t\t\tname = "{FOLDER}"',
        f"\t\t\tposition = {{ x=0 y={PAGE_Y} }}",
        "\t\t\tsize = { width = 100%% height = 100%% }",
        "\t\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
        "\t\t\tdrag_scroll = { left middle }",
        '\t\t\tverticalScrollbar = "right_vertical_slider"',
        '\t\t\thorizontalScrollbar = "bottom_horizontal_slider"',
        "\t\t\tscroll_wheel_factor = 40",
        '\t\t\tbackground = { name = "Background" quadTextureSprite = "GFX_tiled_window_2b_border" }',
        '\t\t\tcontainerWindowType = { name = "size_filler" position = { x=0 y=0 } size = { width = 1920 height = 1350 } }',
        '\t\t\ticonType = { name = "rt_beasts_wallpaper" spriteType = "GFX_rt_beasts_page_bg" position = { x = 0 y = 0 } alwaystransparent = yes }',
    ]
    for index, (_, _, trees) in enumerate(LANES):
        left = index * LANE_WIDTH
        lines += [
            f'\t\t\tinstantTextBoxType = {{ name = "rt_beasts_{index}_title" position = {{ x = {left + 12} y = 20 }} '
            f'font = "hoi_24header" text = "RT_RT_BEASTS_{index}_TITLE" maxWidth = {LANE_WIDTH - 24} maxHeight = 32 format = center }}',
            f'\t\t\tinstantTextBoxType = {{ name = "rt_beasts_{index}_caption" position = {{ x = {left + 12} y = 58 }} '
            f'font = "hoi_16mbs" text = "RT_RT_BEASTS_{index}_CAPTION" maxWidth = {LANE_WIDTH - 24} maxHeight = 40 format = center }}',
        ]
        columns = [column for _, column, _ in trees] + [LANE_WIDTH // SLOT]
        for tree, (root, column, label) in enumerate(trees):
            x = left + column * SLOT + 3
            width = (columns[tree + 1] - column) * SLOT - 2
            if label:
                lines.append(
                    f'\t\t\tinstantTextBoxType = {{ name = "{root}_label" position = {{ x = {x} y = 112 }} '
                    f'font = "hoi_16mbs" text = "RT_RT_BEASTS_SUB_{SUB_LABELS[label]}" maxWidth = {max(width, 110)} maxHeight = 20 format = left }}')
            lines.append(
                f'\t\t\tgridboxtype = {{ name = "{root}_tree" position = {{ x = {x} y = 153 }} '
                f'size = {{ width = {width} height = 1180 }} slotsize = {{ width={SLOT} height={SLOT} }} format = "UP" }}')
    lines += ["\t\t}", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
def read(path: Path) -> tuple[str, bool, str]:
    raw = path.read_bytes()
    eol = "\r\n" if b"\r\n" in raw else "\n"
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), raw.startswith(b"\xef\xbb\xbf"), eol


def encode(text: str, bom: bool = False, eol: str = "\n") -> bytes:
    """New generated files use LF, like the other rt_ research outputs."""
    return (b"\xef\xbb\xbf" if bom else b"") + text.replace("\n", eol).encode("utf-8")


def patched_gui() -> bytes:
    """Replace only the beasts container; keep the GUI's own BOM and line endings."""
    text, bom, eol = read(GUI)
    start = f'\t\tcontainerWindowType = {{\n\t\t\tname = "{FOLDER}"'
    end = "\t\t# END Runeterra capability pages"
    assert text.count(start) == 1 and text.count(end) == 1, "beasts container or capability marker missing"
    left, rest = text.split(start, 1)
    _, right = rest.split(end, 1)
    return encode(left + page_gui() + "\n" + end + right, bom, eol)


EQUIPMENT_GROUPS = {
    "rt_eq_selective_breeding": ("rt_pack_beast_equipment", "rt_riding_beast_equipment"),
    "rt_eq_veterinary_practice": ALL_CREATURE_ARCHETYPES,
}
GROUPS_FILE = ROOT / "common/equipment_groups/rt_creature_equipment_groups.txt"


def outputs() -> dict[Path, bytes]:
    tech = "# Generated by tools/build_rt_creature_research.py; stable IDs.\ntechnologies = {\n\n" \
        + "\n\n".join(render_tech(n) for n in NODES) + "\n}\n"
    groups = "# Generated by tools/build_rt_creature_research.py.\n"
    for group, members in EQUIPMENT_GROUPS.items():
        groups += f"{group} = {{\n\tequipment_type = {{\n"
        groups += "".join(f"\t\t{member}\n" for member in members)
        groups += "\t}\n}\n"
    return {
        TECH: encode(tech), EQUIP: encode(render_equipment()), UNITS: encode(render_units()),
        TAGS: encode(render_tags()), LOC: encode(render_loc(), bom=True), GFX: encode(render_gfx()),
        GUI: patched_gui(),
        GROUPS_FILE: encode(groups),
    }


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def build_icons() -> None:
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    meta: dict[str, dict] = {}
    for node in NODES:
        if node["id"] in {"rt_creature_outrider_screens", "rt_creature_light_cavalry"}:
            source = ROOT / "documentation/research-design-reference/riders" / (node["id"].removeprefix("rt_creature_") + ".png")
            subprocess.run(["magick", str(source), "-define", "dds:compression=dxt5", str(ICON_DIR / (node["id"] + ".dds"))], check=True)
            continue
        champion, slot = node["icon"].split(":")
        if champion not in meta:
            path = CACHE / f"champion-{champion}.json"
            if not path.exists():
                path.write_bytes(fetch(f"{CDN}/data/en_US/champion/{champion}.json"))
            meta[champion] = json.loads(path.read_text(encoding="utf-8"))["data"][champion]
        data = meta[champion]
        ability = data["passive"] if slot == "P" else data["spells"]["QWER".index(slot)]
        node["icon_source"] = f"{champion} {slot}: {ability['name']}"
        filename = ability["image"]["full"]
        kind = "passive" if slot == "P" else "spell"
        node["icon_url"] = f"{CDN}/img/{kind}/{filename}"
        source = CACHE / filename
        if not source.exists():
            source.write_bytes(fetch(node["icon_url"]))
        dds = ICON_DIR / f"{node['id']}.dds"
        png = CACHE / f"{node['id']}.png"
        Image.open(io.BytesIO(source.read_bytes())).convert("RGBA").resize((64, 64), Image.Resampling.LANCZOS).save(png)
        subprocess.run(["magick", str(png), "-define", "dds:compression=dxt5", str(dds)], check=True, capture_output=True)


# ---------------------------------------------------------------------------
def check() -> list[str]:
    """Static consistency checks over the table and the generated files."""
    errors: list[str] = []
    ids = [n["id"] for n in NODES]
    if len(ids) != len(set(ids)):
        errors.append("duplicate technology id")
    known = set(ids)
    existing = (ROOT / "common/technologies/rt_land_doctrine_specializations.txt").read_text(encoding="utf-8")
    for keep in ["rt_mounted_scouts", "rt_mounted_maneuvers", "rt_mounted_pursuit", "rt_void_hybridization", "rt_void_hybrid_control"]:
        if not re.search(rf"^\s*{keep} = \{{", existing, re.M):
            errors.append(f"preserved node {keep} missing")
    if re.search(r"^\s*rt_mounted_scouts = \{", existing, re.M):
        known.add("rt_mounted_scouts")
    for node in NODES:
        for ref in node.get("paths", []) + node.get("deps", []):
            if ref not in known:
                errors.append(f"{node['id']} refers to unknown {ref}")
        if not (ICON_DIR / f"{node['id']}.dds").is_file():
            errors.append(f"icon missing for {node['id']}")
    # Each lane tree: every node reachable from its root via paths only.
    children = {n["id"]: n.get("paths", []) for n in NODES}
    roots = [root for _, _, trees in LANES for root, _, _ in trees if root in known]
    roots.extend(n["id"] for n in NODES if n.get("folder") and not any(n["id"] in targets for targets in children.values()))
    reached: dict[str, str] = {}
    for root in roots:
        stack = [root]
        while stack:
            current = stack.pop()
            if current in reached and reached[current] != root:
                errors.append(f"{current} reachable from two trees")
            reached[current] = root
            stack += [c for c in children[current] if c not in reached]
    for node in NODES:
        if node["id"] not in reached:
            errors.append(f"{node['id']} is not in any gridbox tree")
    # Unique grid cell per tree.
    cells: dict[tuple[str, int, int], str] = {}
    for node in NODES:
        key = (reached.get(node["id"], "?"), node["x"], node["y"])
        if key in cells:
            errors.append(f"{node['id']} overlaps {cells[key]}")
        cells[key] = node["id"]
        # LEFT grids use x for the row and y for the column.
        if node.get("folder") == "rt_riders_folder":
            valid = 0 <= node["x"] <= 13 and 8 <= node["y"] <= 36
        else:
            valid = 0 <= node["x"] < LANE_WIDTH // SLOT
        if not valid:
            errors.append(f"{node['id']} outside its lane")
    # Every equipment model and sub-unit is unlocked exactly once.
    unlocked_eq = [e for n in NODES for e in n.get("equip", [])]
    unlocked_units = [u for n in NODES for u in n.get("units", [])]
    models = [f"{eq['id']}_{i}" for eq in EQUIPMENT for i in range(1, len(eq["models"]) + 1)]
    if sorted(unlocked_eq) != sorted(models):
        errors.append(f"equipment unlock mismatch: {sorted(set(models) ^ set(unlocked_eq))}")
    if sorted(unlocked_units) != sorted(u["id"] for u in UNITS_DEF):
        errors.append("sub-unit unlock mismatch")
    for eq in EQUIPMENT:
        for _, _, tech, _, _, _ in eq["models"]:
            if tech not in known:
                errors.append(f"{eq['id']} picture refers to unknown tech {tech}")
    # Equipment named by units, bonuses and modifiers exists.
    archetypes = {eq["id"] for eq in EQUIPMENT} | {"infantry_equipment", "support_equipment"}
    for unit in UNITS_DEF:
        for item in list(unit["need"]) + unit["essential"] + ([unit["transport"]] if unit.get("transport") else []):
            if item not in archetypes:
                errors.append(f"{unit['id']} needs unknown {item}")
        for path in unit["icons"]:
            if path is None:
                continue
            full = GAME / (path if path.startswith("gfx/") else
                           f"gfx/interface/counters/{'divisions_small' if path.startswith('onmap_') else 'divisions_large'}/{path}")
            if not full.is_file():
                errors.append(f"{unit['id']} icon texture missing: {full}")
    unit_ids = {u["id"] for u in UNITS_DEF}
    for group, members in EQUIPMENT_GROUPS.items():
        for archetype in members:
            if archetype not in archetypes:
                errors.append(f"{group} contains unknown {archetype}")
    for node in NODES:
        for group in node.get("bonus", {}):
            if group not in EQUIPMENT_GROUPS:
                errors.append(f"{node['id']} bonus targets unknown group {group}")
        for effect in node.get("effects", []):
            head = effect.split(" =", 1)[0]
            if head.startswith("rt_") and head not in unit_ids:
                errors.append(f"{node['id']} modifies unknown unit {head}")
            if head.startswith("category_rt_") and head not in CATEGORY_LOC:
                errors.append(f"{node['id']} modifies unknown category {head}")
            if effect.count("{") != effect.count("}"):
                errors.append(f"{node['id']} unbalanced effect {effect}")
    # Generated files are current and brace-balanced.
    for path, data in outputs().items():
        if not path.is_file() or path.read_bytes() != data:
            errors.append(f"{path.relative_to(ROOT)} is not up to date")
        if path.suffix == ".txt":
            text = data.decode("utf-8-sig")
            if text.count("{") != text.count("}"):
                errors.append(f"{path.relative_to(ROOT)} has unbalanced braces")
    # Every tree root named by the page has its gridbox.
    gui = GUI.read_text(encoding="utf-8")
    for root in [r for _, _, trees in LANES for r, _, _ in trees]:
        if gui.count(f'name = "{root}_tree"') != 1:
            errors.append(f"gridbox for {root} missing or duplicated")
    # No other file defines these IDs.
    pattern = re.compile(r"^\s*(" + "|".join(map(re.escape, ids + list(unit_ids) + [eq["id"] for eq in EQUIPMENT])) + r")(?:_\d)? = \{", re.M)
    for folder in ["common/technologies", "common/units", "common/units/equipment"]:
        for file in (ROOT / folder).glob("*.txt"):
            if file in (TECH, UNITS, EQUIP):
                continue
            match = pattern.search(file.read_text(encoding="utf-8", errors="ignore"))
            if match:
                errors.append(f"{match[1]} also defined in {file.relative_to(ROOT)}")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="validate without writing")
    args = parser.parse_args()
    if not args.check:
        build_icons()
        for path, data in outputs().items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    errors = check()
    for error in errors:
        print("ERROR:", error)
    if errors:
        sys.exit(1)
    print(f"Creature research: {len(NODES)} new technologies, {len(EQUIPMENT)} equipment families "
          f"({sum(len(e['models']) for e in EQUIPMENT)} models), {len(UNITS_DEF)} sub-units, "
          f"{sum(len(t) for _, _, t in LANES)} trees in {len(LANES)} lanes: OK")


if __name__ == "__main__":
    main()
