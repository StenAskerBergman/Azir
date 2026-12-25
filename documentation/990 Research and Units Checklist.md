# 990 Research and Units Checklist

25 December 2026. Static checks only. **The game has not been loaded.**

"Done" means that the records are reachable or awarded, and that each has a name and a working picture. It does not mean that a native test passed. Every record is in the [node register](<technology-990/990 node dispositions.csv>). Every unit route is in the [unit register](<technology-990/990 generic unit routes.csv>). Rebuild both with [the register tool](../tools/build_rt_research_register.py).

## Open and conditional pages

| Page ID | Page | Done | Records | Kept for saves only |
| --- | --- | --- | --- | --- |
| `fallout_engineering_folder` | Engineering | yes | 30 | 0 |
| `fallout_industry_folder` | Industry | yes | 87 | 8 |
| `fallout_infantry_folder` | Infantry | yes | 78 | 11 |
| `fallout_naval_folder` | Naval | yes | 30 | 2 |
| `fallout_naval_modules_folder` | Naval Modules | yes | 44 | 0 |
| `fallout_robotics_folder` | Man-Made Horrors | yes | 34 | 0 |
| `fallout_support_folder` | Support | yes | 78 | 2 |
| `fallout_tech_level_folder` | Tech Levels | yes | 39 | 13 |
| `rt_air_combat_folder` | Air Combat | yes | 12 | 0 |
| `rt_arcane_magic_folder` | Arcane Magic | yes | 15 | 0 |
| `rt_beasts_research_folder` | Beasts & Creatures | yes | 32 | 0 |
| `rt_chemical_research_folder` | Chemical Arts | yes | 4 | 0 |
| `rt_hextech_research_folder` | Hextech | yes | 5 | 0 |
| `rt_land_doctrine_folder` | Doctrine | yes | 147 | 0 |
| `rt_ranged_arms_folder` | Ranged Arms | yes | 3 | 0 |
| `rt_riders_folder` | Riders | yes | 30 | 0 |
| `rt_robotics_research_folder` | Robotics | yes | 2 | 0 |

Records kept for saves are blocked by an earlier decision, such as the Gauss, Plasma and Enclave studies. They cannot be researched.

## Closed pages

| Page ID | Page | Done | Blocker |
| --- | --- | --- | --- |
| `fallout_air_doctrine_folder` | Air Doctrine | no | Imported page, closed. |
| `fallout_air_folder` | Air | no | Generic flight stays closed. |
| `fallout_focus_tree_folder` | Reward Technologies | no | Focus rewards. Closed so that it does not reveal them. |
| `fallout_land_doctrine_folder` | Land Doctrine | no | Closed page |
| `fallout_naval_doctrine_folder` | Naval Doctrine | no | Imported page, closed. |
| `fallout_perks_doctrine_folder` | Perks | no | Imported page, closed. |
| `fallout_tech_creatures_folder` | Creatures | no | Replaced by Man-Made Horrors and Beasts. |
| `fallout_tech_implant_folder` | Artifacts | no | Imported page, closed. |
| `fallout_tech_tribal_folder` | Tribal | no | Conditional on an access study which nothing grants. |
| `fallout_vehicle_folder` | Vehicles | no | Its live studies moved to Riders and Freight. |
| `rt_earned_powers_folder` | Earned Powers | no | Sten to decide. Opening it would list champion rewards early. |
| `rt_mythic_relics_folder` | Mythic Arms & Relics | no | Sten to decide. The Darkin and Enchanted entries have no tracked reward. |

The imported Land Doctrine page opens only for a country which already owns one of its commands. Army Methods is the page for everyone else.

## Generic units

| Unit ID | Name | Done | Blocker |
| --- | --- | --- | --- |
| `infantry` | Men-At-Arms | yes |  |
| `owb_militia` | Militia Platoon | yes |  |
| `heavy_infantry` | Enforcers | yes |  |
| `spec_ops` | Special Ops Platoon | yes |  |
| `cavalry` | Cavalry | yes |  |
| `rt_light_cavalry` | Light Cavalry | yes |  |
| `rt_mounted_infantry` | Mounted Infantry | yes |  |
| `spec_ops_cavalry` | Mounted Scout Battalion | yes |  |
| `rt_barded_beast_riders` | Barded Beast Riders | yes |  |
| `rt_beastborne_infantry` | Beastborne Infantry | yes |  |
| `rt_war_beast_battalion` | War Beast Battalion | yes |  |
| `rt_colossal_beast_battalion` | Colossal Beast Battalion | yes |  |
| `rt_brackern_crystal_riders` | Brackern Crystal Riders | yes |  |
| `rt_creature_scout_company` | Mounted Scout Company | yes |  |
| `rt_creature_pack_train_company` | Pack Train Company | yes |  |
| `rt_creature_handler_company` | Beast Handler Company | yes |  |
| `fireteam_infantry` | Ranged Platoon | yes |  |
| `demolitions_infantry` | Sapper Platoon | yes |  |
| `anti_armor_infantry` | Armour Hunter Platoon | yes |  |
| `rt_volley_battalion` | Volley Battalion | yes |  |
| `rt_volley_company` | Volley Company | yes |  |
| `power_armour` | Armored Battalion | yes |  |
| `power_armour_fireteam_infantry` | Armoured Ranged Platoon | yes |  |
| `power_armour_demolitions_infantry` | Armoured Sapper Platoon | yes |  |
| `power_armour_support` | Armored Support Company | yes |  |
| `rt_elite_armoured_battalion` | Armored Elite Battalion | yes |  |
| `support_robot` | Support Constructs | yes |  |
| `combat_robot` | Heavy Constructs | yes |  |
| `security_robot` | Watch Constructs | yes |  |
| `super_heavy_robot` | Colossal Constructs | yes |  |
| `owb_motorized` | Carriage Infantry | yes |  |
| `motorized_heavy_infantry` | Carriage Enforcers | yes |  |
| `mechanized` | Carrier Infantry | yes |  |
| `armored_car` | Armoured Scout Cars | yes |  |
| `light_armor` | Light Siege Battalion | yes |  |
| `tank` | Tank Platoon | no | Pairs 32 to 36 cover medium and heavy engines. They need approval. |
| `chariot_unit` | Legion Chariots | no | Production routes list it as legacy only. No country has been chosen for it. |
| `azir_xer_arcane_siege_battery` | Arcane Siege Battery | yes |  |
| `owb_railway_gun` | $owb_railway_gun_equipment_1$ | yes |  |
| `anti_tank_company` | Armour Hunters | yes |  |
| `anti_air_support` | Sky Watch | yes |  |
| `engineer` | Engineer Company | yes |  |
| `recon` | Cavalry Recon Detachment | yes |  |
| `recon_company` | Scout Support | yes |  |
| `field_hospital` | Wagon Aid Stations | yes |  |
| `medical_chem_company` | Field Herbalists | yes |  |
| `logistics_company` | Quartermaster Wagon Train | yes |  |
| `owb_logistics_company` | Quartermasters | yes |  |
| `owb_maintenance_company` | Armourer Support | yes |  |
| `fireteam_support` | Ranged Support | yes |  |
| `demolitions_support` | Sapper Support | yes |  |
| `rt_slinger_company` | Slinger Company | yes |  |
| `rt_archer_company` | Archer Company | yes |  |
| `rt_powder_company` | Powder Company | yes |  |
| Pairs 32 to 36 | Medium and heavy siege engines, siege fortress, bombard and volley engines, siege hunter | no | Design proposals. See below. |

## What blocks pairs 32 to 36

- **Approval.** [The equipment record](<technology-990/990 starting equipment decisions.md>) calls these pairs proposals.
- **Countries.** `tank` needs `tank_equipment_vehicle_tech_2`, which sits on the closed Vehicles page. Choose who may study it.
- **Equipment.** `tank_equipment` has no reachable model. Light Siege Engine I is the last working step before it.
- **Shape.** Decide whether each pair is a line battalion, a support company or a special project.

## Decisions for Sten

1. Should imported elite battalions get realistic headcounts in new games? Nothing was changed.
2. Are the small opening armies right for GES (2 divisions), GWS (1) and JKL (1)? The size is inferred. The recruitment record describes an armed body for each. If an empty start is intended, remove the `oob` line from the three country files.
3. Pairs 32 to 36, as above.
4. Which country gets chariots, if any?
5. Should Mythic Relics and Earned Powers open?
6. The Industry record said to keep five Prospecting studies as they were until approved. They now ask for Advanced instead of Sophisticated, like the other studies in their fields. Confirm or reverse this.
7. Should some Naval, Robotics and Siege Train studies ask for Advanced? None does today, so the school awards it with Sophisticated.

## Validation

Research page, tab, doctrine, equipment, support, mount, naval start, country start, template fit and all generator checks pass.

- `validate_hoi4_mod.py` reports 92 issues, down from 94. The two fixed ones were duplicate `owb_infantry` text keys. 91 of the rest are focus texts in `generic-shared_focus.txt` which exist in the base game. The last is `DEM_fordemacia` in `DEM.txt`, which has no reward. It is outside this work.
- `check_native_error_repairs.py` fails with source drift in `common/technologies/owb_tech_naval.txt`. This work did not touch that file. The file matches commit 4caafb4.

## Art

The [Astra manifest](<technology-990/990 Astra art manifest.csv>) lists 106 reference sheets and 115 animated land models, as in the earlier audit. It adds 70 research pictures and 2 equipment pictures. 62 of the research pictures were marked by eye because they show a modern object, such as a circuit board for Bench Standards. Their bindings work today. Five construct units, the armoured infantry battalion and the chariot use stand-in map models because their own models do not exist.
