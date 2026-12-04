# OWB unit equipment and research

This is the generic OWB 5.1.13 catalogue. The unit tables give base demand per unit and the technologies that change it. Select an equipment family to see its models, their parent models and direct research unlocks. Research links lead to the node’s incoming paths, explicit dependencies, exclusive alternatives and original source file. Country-specific equipment names can differ.

A dash in a research column means OWB lists no direct technology grant for that entry. Starting technology, country grants, designers and other access conditions can still affect availability. The Active column reproduces the unit’s scripted starting flag.

[Units](#units) · [Research-granted divisions](#research-granted-divisions) · [Equipment families and models](#equipment-families-and-models) · [Ship modules](#ship-modules) · [Research nodes](#research-nodes)

## Units

### Air

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Recon Aircraft (`spotter_plane`) | yes | 1 × [Recon Aircraft](#eq-spotter_plane_equipment) | — | — | — | — |
| Fighter Plane (`fighter`) | yes | 1 × [Fighter](#eq-fighter_equipment) | — | — | — | — |
| Carrier Fighter (`car_fighter`) | yes | 1 × [Carrier Fighter](#eq-car_fighter_equipment) | — | — | — | — |
| Heavy Fighter (`hev_fighter`) | yes | 1 × [Heavy Fighter](#eq-hev_fighter_equipment) | — | — | — | — |
| Long Range Fighter (`long_fighter`) | yes | 1 × [Long Range Fighter](#eq-long_fighter_equipment) | — | — | — | — |
| Close Air Support (`cas`) | yes | 1 × [Close Air Support Plane](#eq-cas_equipment) | — | — | — | — |
| Carrier CAS Plane (`car_cas`) | yes | 1 × [Carrier CAS Plane](#eq-car_cas_equipment) | — | — | — | — |
| Heavy CAS Plane (`hev_cas`) | yes | 1 × [Heavy CAS Plane](#eq-hev_cas_equipment) | — | — | — | — |
| Long Range CAS Plane (`long_cas`) | yes | 1 × [Long Range CAS Plane](#eq-long_cas_equipment) | — | — | — | — |
| Cargo Plane (`transport_plane`) | yes | 1 × [Cargo Plane](#eq-cargo_plane_equipment) | — | — | — | — |
| Strategic Bomber (`strat_bomber`) | yes | 1 × [Bomber Plane](#eq-strategic_bomber_equipment) | — | — | — | — |
| `long_strat_bomber` | yes | 1 × [Long Range Bomber](#eq-long_strategic_bomber_equipment) | — | — | — | — |
| `hev_strat_bomber` | yes | 1 × [Heavy Turboprop Bomber](#eq-hev_strategic_bomber_equipment) | — | — | — | — |
| `nav_strat_bomber` | yes | 1 × [Torpedo Bomber](#eq-nav_strategic_bomber_equipment) | — | — | — | — |
| Airship (`blimp_bomber`) | yes | 1 × [Airship](#eq-blimp_equipment) | — | — | — | — |
| Support Airship (`ground_blimp_bomber`) | yes | 1 × [Infantry Support Blimp](#eq-ground_blimp_equipment) | — | — | — | — |
| `air_blimp_bomber` | yes | 1 × [Tactical Air Coverage Blimp](#eq-air_blimp_equipment) | — | — | — | — |
| `cheap_blimp_bomber` | yes | 1 × [Light Zeppelin](#eq-cheap_blimp_equipment) | — | — | — | — |
| Payload Gliders (`payload_glider`) | yes | 1 × [Payload Gliders](#eq-air_payload_equipment) | — | — | — | — |
| Barrage Balloons (`chaff_glider`) | yes | 1 × [Aerial Obstacles](#eq-air_chaff_equipment) | — | — | — | — |
| `mininuke` | yes | 1 × [Mini-Nuke](#eq-mininuke_equipment) | — | — | — | — |
| Ballistic Missile (`ballistic_missile`) | yes | 1 × [Ballistic Missile](#eq-ballistic_missile_equipment) | — | — | — | — |
| Nuclear Missile (`nuclear_missile`) | yes | 1 × [Nuclear Ballistic Missile](#eq-nuclear_missile_equipment) | — | — | — | — |
| `explosive_ammo` | yes | 1 × [Heavy Artillery Ammo](#eq-explosive_ammo_equipment) | — | — | — | — |

### Behemoth

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Behemoth (`behemoth`) | yes | 25 × [Behemoth](#eq-behemoth_equipment) | — | [Behemoth](#eq-behemoth_equipment) | [Super Mutant Behemoth](#tech-super_mutant_behemoth) | — |

### Creatures

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Burrowing Cohort (`burrowing_beast_creature`) | no | 40 × [Burrowing Creatures](#eq-burrowing_beast_equipment) | — | [Burrowing Creatures](#eq-burrowing_beast_equipment) | [Burrowing Cohort](#tech-burrowing_beast_unlock_tech) | — |
| Insect Swarms (`insect_creature`) | no | 100 × [Insect Swarms](#eq-insect_equipment) | — | [Insect Swarms](#eq-insect_equipment) | [Insect Swarming](#tech-insect_creature_unlock_tech) | — |
| Amphibious Platoon (`amphibious_beast_creature`) | no | 25 × [Amphibious Creatures](#eq-amphibious_beast_equipment) | — | [Amphibious Creatures](#eq-amphibious_beast_equipment) | [Amphibious Creatures](#tech-amphibious_beast_unlock_tech) | — |
| Deathclaw Mess (`deathclaw_creature`) | no | 25 × [Deathclaws](#eq-deathclaw_equipment) | — | [Deathclaws](#eq-deathclaw_equipment) | [Deathclaw Civilization](#tech-deathclaw_infantry_unlock_tech) | — |
| Alpha Deathclaws (`deathclaw_special_forces`) | no | 25 × [Deathclaws](#eq-deathclaw_equipment)<br>50 × [Alpha Feed](#eq-deathclaw_special_equipment) | — | [Deathclaws](#eq-deathclaw_equipment) | [Alpha Deathclaws](#tech-deathclaw_special_forces_unlock_tech) | — |
| Feral Horde (`feral_ghoul`) | no | 15 × [Feral Ghouls](#eq-feral_ghoul_equipment) | — | [Feral Ghouls](#eq-feral_ghoul_equipment) | [Sheparding Ferals](#tech-feral_ghouls_unlock_tech) | — |
| War Beast Pack (`beast_creature`) | no | 40 × [War Beasts](#eq-beast_creature_equipment) | — | [War Beasts](#eq-beast_creature_equipment) | [Training War Beasts](#tech-war_beasts_first_form_tech) | — |
| Gecko Support (`gecko_support_company`) | yes | 15 × [Gecko Clutters](#eq-gecko_creature_equipment) | [Gecko Clutters](#eq-gecko_creature_equipment) | — | [Gecko Husbandry](#tech-gecko_support_unlock_tech) | — |

### Doctrine units

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Forward Firebase (`forward_firebase_support`) | no | 15 × [Fireteam Weaponry](#eq-fireteam_equipment)<br>15 × [Anti-tank Weaponry](#eq-anti_tank_equipment)<br>10 × [Mobile Fortifications](#eq-forward_firebase_equipment) | [Fireteam Weaponry](#eq-fireteam_equipment), [Anti-tank Weaponry](#eq-anti_tank_equipment), [Mobile Fortifications](#eq-forward_firebase_equipment) | [Mobile Fortifications](#eq-forward_firebase_equipment) | [Mobile Fortifications](#tech-forward_fire_base_unlock_tech) | — |

### Electorate uniques

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Faerie Platoon (`faerie_infantry`) | no | 25 × [Faeries](#eq-faerie_equipment)<br>25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Faeries](#eq-faerie_equipment) | [Faeries](#tech-faerie_unlock_tech) | — |
| The Great Leshy (`leshy_unit`) | no | 425 × [Leshy Offerings](#eq-leshy_equipment) | [Leshy Offerings](#eq-leshy_equipment) | [Leshy Offerings](#eq-leshy_equipment) | — | — |
| Hatchlings Of The Great Leshy (`leshy_baby_unit`) | yes | 10 × [Leshy Offerings](#eq-leshy_equipment) | [Leshy Offerings](#eq-leshy_equipment) | — | [Spawn Of Leshy](#tech-leshy_baby_support_unlock_tech) | — |
| The Steel Dame (`dun_robot_unit`) | no | 50 × [Steel Dame Parts](#eq-dun_robot_equipment) | [Steel Dame Parts](#eq-dun_robot_equipment) | [Steel Dame Parts](#eq-dun_robot_equipment) | — | — |

### Hq units

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Infantry HQ Security (`hq_infantry`) | yes | 25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | — | [Give Infantry Implants](#tech-implant_infantry_supply_tech) · +15 [Cybermetic Implants](#eq-implant_equipment) |
| Motorized HQ Security (`hq_motorized`) | no | 12 × [Motorized Vehicle](#eq-motorized_equipment)<br>25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Motorized Vehicle](#eq-motorized_equipment) | [Bicycle](#tech-bike_tech_1) · requires Thunder at Our Gates | [Give Vehicle Crews Implants](#tech-implant_vehicles_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Robot HQ Security (`hq_robot`) | no | 25 × [Support Robot](#eq-support_robot_equipment) | — | [Support Robot](#eq-support_robot_equipment) | [Automatons](#tech-robot_makeshift_automatons_tech) · requires Thunder at Our Gates | — |
| Super Mutant Lieutenants (`hq_super_mutant`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Super Mutant Civilization](#tech-super_mutant_civilization) · requires Thunder at Our Gates | — |
| Power Armour HQ Security (`hq_power_armour`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>20 × [Infantry Equipment](#eq-infantry_equipment) | — | [Power Armour](#eq-power_armor_equipment) | [Stripped Power Armor](#tech-stripped_pa_tech) · requires Thunder at Our Gates | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Elite Ops HQ Security (`hq_elite_ops`) | no | 20 × [Infantry Equipment](#eq-infantry_equipment)<br>20 × [Special Forces Equipment](#eq-spec_ops_equipment) | — | [Special Forces Equipment](#eq-spec_ops_equipment) | [Elite Ops HQ Security](#tech-hq_elite_ops_unlock_tech) | [Give Special Forces Implants](#tech-implant_spec_ops_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| `hq_support_company` | yes | 10 × [Infantry Equipment](#eq-infantry_equipment)<br>10 × [Support Equipment](#eq-support_equipment) | — | — | — | — |
| `hq_engineer` | no | 10 × [Infantry Equipment](#eq-infantry_equipment)<br>10 × [Support Equipment](#eq-support_equipment) | — | — | [Maintenance Companies](#tech-maintenance_company_tech_1) · requires Thunder at Our Gates | — |
| `hq_recon` | no | 10 × [Infantry Equipment](#eq-infantry_equipment)<br>10 × [Support Equipment](#eq-support_equipment) | — | — | [Reconnaissance Companies](#tech-recon_company_tech_1) · requires Thunder at Our Gates | — |
| Pathfinder Teams (`hq_military_police`) | no | 10 × [Support Equipment](#eq-support_equipment) | — | — | [Trained Mongrel](#tech-dog_equipment_tech_1) · requires Thunder at Our Gates | — |
| `hq_maintenance` | no | 10 × [Support Equipment](#eq-support_equipment) | — | — | [Maintenance Companies](#tech-maintenance_company_tech_1) · requires Thunder at Our Gates | — |
| `hq_field_hospital` | no | 10 × [Support Equipment](#eq-support_equipment) | — | — | [Healing Powder](#tech-med_company_tech_1) · requires Thunder at Our Gates | — |
| `hq_logistics` | no | 10 × [Support Equipment](#eq-support_equipment) | — | — | [Logistics Companies](#tech-logistics_company_tech_1) · requires Thunder at Our Gates | — |
| `hq_signal` | no | 10 × [Support Equipment](#eq-support_equipment) | — | — | [Logistics Companies](#tech-logistics_company_tech_1) · requires Thunder at Our Gates | — |
| `hq_naval_liaison` | yes | 10 × [Support Equipment](#eq-support_equipment) | — | — | — | — |
| `hq_air_liaison` | yes | 10 × [Support Equipment](#eq-support_equipment) | — | — | — | — |
| `hq_specops` | yes | 10 × [Support Equipment](#eq-support_equipment) | — | — | — | — |

### Infantry

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Infantry (`infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Standard Weaponry](#tech-standard_weaponry_tech)<br>[Basic Melee Weaponry](#tech-melee_weaponry_tech_1) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Enforcers (`heavy_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Infantry Armour](#eq-heavy_infantry_equipment) | — | [Infantry Armour](#eq-heavy_infantry_equipment) | [Enforcers](#tech-heavy_infantry_tech_1) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Dog](#eq-dogs_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Infantry Armour](#eq-heavy_infantry_equipment)<br>[Give Enforcers Implants](#tech-implant_enforcer_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Warhound Platoon (`dog_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>30 × [Dog](#eq-dogs_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Warhound Platoon](#tech-dog_infantry_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Militia Platoon (`militia`) | no | 17 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Standard Weaponry](#tech-standard_weaponry_tech)<br>[Basic Melee Weaponry](#tech-melee_weaponry_tech_1) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +3 [Portable Radios](#eq-radio_equipment)<br>[Give Militia Implants](#tech-implant_militia_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Skate Infantry (`skate_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Skate Equipment](#eq-skate_equipment) | — | [Skate Equipment](#eq-skate_equipment) | [Roller Skates](#tech-skater_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| `fake_intel_unit` | no | 1 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | — | — |

### Infantry special forces

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Power Armour Platoon (`power_armour`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>20 × [Infantry Equipment](#eq-infantry_equipment) | — | [Power Armour](#eq-power_armor_equipment) | [Stripped Power Armor](#tech-stripped_pa_tech)<br>[Scavenged Power Armor](#tech-wasteland_pa_tech)<br>[Vault-Tec Power Armor](#tech-texas_brotherhood_pa_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +20 [Dog](#eq-dogs_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +20 [Power Armour](#eq-power_armor_equipment)<br>[Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Special Ops Platoon (`spec_ops`) | no | 20 × [Infantry Equipment](#eq-infantry_equipment)<br>20 × [Special Forces Equipment](#eq-spec_ops_equipment) | — | [Special Forces Equipment](#eq-spec_ops_equipment) | [Special Forces Gear Tier 1](#tech-spec_ops_equipment_tech_1) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Steel Rangers](#tech-bag_steelrangers) · +10 [Special Forces Equipment](#eq-spec_ops_equipment)<br>[Steel Rangers](#tech-bag_steelrangers) · +10 [Power Armour](#eq-power_armor_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Dog](#eq-dogs_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Special Forces Equipment](#eq-spec_ops_equipment)<br>[Give Special Forces Implants](#tech-implant_spec_ops_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Powered Fireteam Platoon (`power_armour_fireteam_infantry`) | no | 20 × [Fireteam Weaponry](#eq-fireteam_equipment)<br>20 × [Power Armour](#eq-power_armor_equipment) | — | [Power Armour](#eq-power_armor_equipment) | [Squad Automatic Weapon](#tech-fireteam_weaponry_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Powered Demolitions Platoon (`power_armour_demolitions_infantry`) | no | 20 × [Demolition Equipment](#eq-demolitions_equipment)<br>20 × [Power Armour](#eq-power_armor_equipment) | — | [Power Armour](#eq-power_armor_equipment) | [Dynamite](#tech-demolitions_weaponry_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Horsemen (`spec_ops_cavalry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Horses](#eq-horse_equipment) | — | — | [Horsemen](#tech-spec_ops_horses_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Power Armored Horses](#tech-woo_power_armored_horses) · +25 [Power Armour](#eq-power_armor_equipment)<br>[Give Special Forces Implants](#tech-implant_spec_ops_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |

### Infantry specialists

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Fireteam Platoon (`fireteam_infantry`) | no | 20 × [Fireteam Weaponry](#eq-fireteam_equipment) | [Fireteam Weaponry](#eq-fireteam_equipment) | [Fireteam Weaponry](#eq-fireteam_equipment) | [Squad Automatic Weapon](#tech-fireteam_weaponry_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Demolitions Platoon (`demolitions_infantry`) | no | 20 × [Demolition Equipment](#eq-demolitions_equipment) | [Demolition Equipment](#eq-demolitions_equipment) | [Demolition Equipment](#eq-demolitions_equipment) | [Dynamite](#tech-demolitions_weaponry_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Combined Arms Platoon (`anti_armor_infantry`) | no | 5 × [Fireteam Weaponry](#eq-fireteam_equipment)<br>15 × [Anti-tank Weaponry](#eq-anti_tank_equipment)<br>5 × [Demolition Equipment](#eq-demolitions_equipment) | [Fireteam Weaponry](#eq-fireteam_equipment), [Anti-tank Weaponry](#eq-anti_tank_equipment), [Demolition Equipment](#eq-demolitions_equipment) | [Demolition Equipment](#eq-demolitions_equipment) | [Anti-tank Rifles](#tech-anti_tank_equipment_tech_1) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Gary Horde (`gary_unit`) | no | 250 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | — | — |

### Infantry tohono special forces

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Tohono Rangers (`tohono_rangers`) | no | 20 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Special Forces Equipment](#eq-spec_ops_equipment)<br>5 × [Demolition Equipment](#eq-demolitions_equipment) | — | [Special Forces Equipment](#eq-spec_ops_equipment) | — | — |

### Monster

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Colorado Mutant Support (`monster_support`) | no | 30 × [Monster Equipment](#eq-monster_equipment) | [Monster Equipment](#eq-monster_equipment) | — | [Colorado Mutant Support](#tech-gehenna_molech_tech) | — |

### Motorized

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Motorized Infantry (`motorized`) | no | 12 × [Motorized Vehicle](#eq-motorized_equipment)<br>25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Motorized Vehicle](#eq-motorized_equipment) | [Bicycle](#tech-bike_tech_1) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Vehicle Crews Implants](#tech-implant_vehicles_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Motorized Enforcers (`motorized_heavy_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Infantry Armour](#eq-heavy_infantry_equipment)<br>12 × [Motorized Vehicle](#eq-motorized_equipment) | — | [Motorized Vehicle](#eq-motorized_equipment) | [Motorisation](#tech-motorisation_vehicle_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Dog](#eq-dogs_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Infantry Armour](#eq-heavy_infantry_equipment)<br>[Give Enforcers Implants](#tech-implant_enforcer_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Motorized Fireteams (`motorized_fireteam`) | no | 25 × [Fireteam Weaponry](#eq-fireteam_equipment)<br>12 × [Motorized Vehicle](#eq-motorized_equipment) | [Fireteam Weaponry](#eq-fireteam_equipment) | [Motorized Vehicle](#eq-motorized_equipment) | [Mobile Assault Weaponry](#tech-mobile_weapons_vehicle_tech) | [Give Vehicle Crews Implants](#tech-implant_vehicles_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Motorized Demolitions (`motorized_demoteam`) | no | 25 × [Demolition Equipment](#eq-demolitions_equipment)<br>12 × [Motorized Vehicle](#eq-motorized_equipment) | [Demolition Equipment](#eq-demolitions_equipment) | [Motorized Vehicle](#eq-motorized_equipment) | [Mobile Assault Weaponry](#tech-mobile_weapons_vehicle_tech) | [Give Vehicle Crews Implants](#tech-implant_vehicles_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |

### Mutants

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Ghoul Infantry Platoon (`ghoul_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Ghoul Civilization](#tech-ghoul_civilization) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Infantry Implants](#tech-implant_infantry_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Super Mutant Infantry Platoon (`super_mutant_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Super Mutant Civilization](#tech-super_mutant_civilization) | — |
| Super Mutant Breacher Platoon (`heavy_super_mutant_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Infantry Armour](#eq-heavy_infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Super Mutant Civilization](#tech-super_mutant_civilization) | — |
| Airborne Ghoul Infantry (`ghoul_paratrooper`) | no | 20 × [Infantry Equipment](#eq-infantry_equipment)<br>20 × [Special Forces Equipment](#eq-spec_ops_equipment) | — | [Special Forces Equipment](#eq-spec_ops_equipment) | [Ghoul Paratroopers](#tech-ghoul_paratrooper_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Steel Rangers](#tech-bag_steelrangers) · +10 [Special Forces Equipment](#eq-spec_ops_equipment)<br>[Steel Rangers](#tech-bag_steelrangers) · +10 [Power Armour](#eq-power_armor_equipment)<br>[Give Special Forces Implants](#tech-implant_spec_ops_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Nightkin Infantry (`super_mutant_nightkin_infantry`) | no | 25 × [Infantry Equipment](#eq-infantry_equipment)<br>25 × [Special Forces Equipment](#eq-spec_ops_equipment) | — | [Special Forces Equipment](#eq-spec_ops_equipment) | [Nightkin](#tech-super_mutant_nightkin_tech) | — |
| Super Mutant Auxiliary Platoon (`super_mutant_aux_infantry`) | no | 40 × [Infantry Equipment](#eq-infantry_equipment) | — | [Infantry Equipment](#eq-infantry_equipment) | [Super Mutant Auxilaries](#tech-super_mutant_aux_infantry_tech) | — |
| Cybernetic Warform (`cybernetic_warform`) | no | 25 × [Motorized Vehicle](#eq-motorized_equipment)<br>25 × [Demolition Equipment](#eq-demolitions_equipment)<br>25 × [Anti-tank Weaponry](#eq-anti_tank_equipment)<br>25 × [Fireteam Weaponry](#eq-fireteam_equipment)<br>25 × [Cybermetic Implants](#eq-implant_equipment) | [Motorized Vehicle](#eq-motorized_equipment), [Demolition Equipment](#eq-demolitions_equipment), [Anti-tank Weaponry](#eq-anti_tank_equipment), [Fireteam Weaponry](#eq-fireteam_equipment) | [Motorized Vehicle](#eq-motorized_equipment) | [Cybernetic Warform](#tech-implant_cybernetic_warform_tech) | — |

### Railway gun

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| `railway_gun` | yes | 1 × [railway_gun_equipment](#eq-railway_gun_equipment) | — | — | — | — |

### Robots

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Combat Robot Platoon (`combat_robot`) | no | 25 × [Combat Robot](#eq-combat_robot_equipment) | — | [Combat Robot](#eq-combat_robot_equipment) | [Heavy Lifter Bot](#tech-robot_lifter_equipment_tech) | [Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Dog](#eq-dogs_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Support Equipment](#eq-support_equipment) |
| Support Robot Platoon (`support_robot`) | no | 25 × [Support Robot](#eq-support_robot_equipment) | — | [Support Robot](#eq-support_robot_equipment) | [Automatons](#tech-robot_makeshift_automatons_tech) | [Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Dog](#eq-dogs_equipment)<br>[Total K-9 Integration](#tech-warden_doggos_tech) · +25 [Support Equipment](#eq-support_equipment) |
| Command and Control Attachment (`cnc_robot`) | no | 15 × [Command and Control Robot](#eq-cnc_robot_equipment) | — | — | [CnC-Bot](#tech-robot_command_equipment_tech_1) | — |
| Command and Control Attachment (`cnc_robot_2`) | no | 15 × [Command and Control Robot](#eq-cnc_robot_equipment) | — | — | [Information Relays](#tech-advanced_cnc_focus_doctrine_2) | — |
| Command and Control Attachment (`cnc_robot_3`) | no | 15 × [Command and Control Robot](#eq-cnc_robot_equipment) | — | — | [Robust Network](#tech-advanced_cnc_focus_doctrine_3) | — |
| Security Robot Platoon (`security_robot`) | no | 25 × [Security Robots](#eq-security_robot_equipment) | — | [Security Robots](#eq-security_robot_equipment) | [Securitron](#tech-robot_securitron_tech_1) | — |
| Super-Heavy Robot Platoon (`super_heavy_robot`) | no | 15 × [Super-Heavy Robot](#eq-super_heavy_robot_equipment) | — | [Super-Heavy Robot](#eq-super_heavy_robot_equipment) | [Super-Heavy Quadrupeds](#tech-robot_pacification_bot_tech) | — |

### Ship heavy

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Heavy Ship (`heavy_ship_unit`) | yes | 1 × [ship_hull_heavy](#eq-ship_hull_heavy) | — | — | — | — |

### Ship light

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Light Ship (`light_ship_unit`) | yes | 1 × [Light Ship Hulls](#eq-ship_hull_light) | — | — | — | — |

### Ship medium screen

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Medium Ship (`medium_ship_screen_unit`) | yes | 1 × [Medium Ship Hulls](#eq-ship_hull_medium) | — | — | — | — |

### Ship super heavy

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Superheavy Ship (`super_heavy_ship_unit`) | yes | 1 × [Superheavy Refurbished Tanker](#eq-ship_hull_super_heavy) | — | — | — | — |

### Support combat company

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Fireteam Support (`fireteam_support`) | yes | 10 × [Fireteam Weaponry](#eq-fireteam_equipment) | [Fireteam Weaponry](#eq-fireteam_equipment) | — | [Squad Automatic Weapon](#tech-fireteam_weaponry_tech) | [Give Infantry Implants](#tech-implant_infantry_supply_tech) · +15 [Cybermetic Implants](#eq-implant_equipment) |
| Demolitions Support (`demolitions_support`) | yes | 10 × [Demolition Equipment](#eq-demolitions_equipment) | [Demolition Equipment](#eq-demolitions_equipment) | — | [Dynamite](#tech-demolitions_weaponry_tech) | [Give Infantry Implants](#tech-implant_infantry_supply_tech) · +15 [Cybermetic Implants](#eq-implant_equipment) |
| Anti Air Support (`anti_air_support`) | no | 15 × [Anti-Air Weaponry](#eq-anti_air_equipment) | [Anti-Air Weaponry](#eq-anti_air_equipment) | — | [AA Equipment T1](#tech-aa_fireteam_equipment_tech) | — |
| Anti-tank Support (`anti_tank_company`) | yes | 15 × [Anti-tank Weaponry](#eq-anti_tank_equipment) | [Anti-tank Weaponry](#eq-anti_tank_equipment) | — | [Anti-tank Rifles](#tech-anti_tank_equipment_tech_1) | [Give Infantry Implants](#tech-implant_infantry_supply_tech) · +15 [Cybermetic Implants](#eq-implant_equipment) |
| Dog Support (`dog_company`) | yes | 15 × [Dog](#eq-dogs_equipment) | [Dog](#eq-dogs_equipment) | — | [Trained Mongrel](#tech-dog_equipment_tech_1) | — |
| Power Armour Support (`power_armour_support`) | no | 15 × [Power Armour](#eq-power_armor_equipment) | [Power Armour](#eq-power_armor_equipment) | — | [Stripped Power Armor](#tech-stripped_pa_tech)<br>[Scavenged Power Armor](#tech-wasteland_pa_tech)<br>[Vault-Tec Power Armor](#tech-texas_brotherhood_pa_tech) | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Cybernetic Implants (`cybernetic_support`) | no | 4 × [Cybermetic Implants](#eq-implant_equipment) | [Cybermetic Implants](#eq-implant_equipment) | — | — | — |
| Monstrous Plants (`plant_support`) | no | 8 × [Infantry Equipment](#eq-infantry_equipment)<br>15 × [Support Equipment](#eq-support_equipment) | [Support Equipment](#eq-support_equipment) | — | [Monstrous Plants](#tech-plant_support_tech) | — |
| Marines Support (`marine_support`) | no | 30 × [Support Equipment](#eq-support_equipment) | [Support Equipment](#eq-support_equipment) | — | [Landing Specialists](#tech-naval_invasion_support_tech_1) | — |

### Support non combat companies

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Recon Support (`recon_company`) | no | 8 × [Infantry Equipment](#eq-infantry_equipment)<br>15 × [Support Equipment](#eq-support_equipment) | [Infantry Equipment](#eq-infantry_equipment), [Support Equipment](#eq-support_equipment) | — | [Reconnaissance Companies](#tech-recon_company_tech_1) | [Give Infantry Implants](#tech-implant_infantry_supply_tech) · +15 [Cybermetic Implants](#eq-implant_equipment) |
| Mobile Recon Support (`motorized_recon_company`) | no | 8 × [Infantry Equipment](#eq-infantry_equipment)<br>15 × [Support Equipment](#eq-support_equipment)<br>15 × [Motorized Vehicle](#eq-motorized_equipment) | [Infantry Equipment](#eq-infantry_equipment), [Support Equipment](#eq-support_equipment), [Motorized Vehicle](#eq-motorized_equipment) | [Motorized Vehicle](#eq-motorized_equipment) | [Mobile Reconnaissance Corps](#tech-mobile_recon_vehicle_tech) | — |
| Logistics Support (`logistics_company`) | no | 15 × [Support Equipment](#eq-support_equipment) | [Support Equipment](#eq-support_equipment) | — | [Logistics Companies](#tech-logistics_company_tech_1) | — |
| Mobile Logistics Support (`motorized_logistics_company`) | no | 15 × [Support Equipment](#eq-support_equipment)<br>15 × [Motorized Vehicle](#eq-motorized_equipment) | [Support Equipment](#eq-support_equipment), [Motorized Vehicle](#eq-motorized_equipment) | [Motorized Vehicle](#eq-motorized_equipment) | [Mobile Logistical Company](#tech-mobile_logistics_vehicle_tech) | — |
| Maintenance Support (`maintenance_company`) | no | 15 × [Support Equipment](#eq-support_equipment) | [Support Equipment](#eq-support_equipment) | — | [Maintenance Companies](#tech-maintenance_company_tech_1) | — |
| Mobile Maintenance  Support (`motorized_maintenance_company`) | no | 15 × [Support Equipment](#eq-support_equipment)<br>15 × [Motorized Vehicle](#eq-motorized_equipment) | [Support Equipment](#eq-support_equipment), [Motorized Vehicle](#eq-motorized_equipment) | — | [Mobile Maintenance Crews](#tech-mobile_maintenance_vehicle_tech) | — |
| Medical Chem Support (`medical_chem_company`) | no | 15 × [Support Equipment](#eq-support_equipment) | [Support Equipment](#eq-support_equipment) | — | [Healing Powder](#tech-med_company_tech_1) | — |
| Mobile Medical Chem  Support (`motorized_medical_chem_company`) | no | 15 × [Support Equipment](#eq-support_equipment)<br>15 × [Motorized Vehicle](#eq-motorized_equipment) | [Support Equipment](#eq-support_equipment), [Motorized Vehicle](#eq-motorized_equipment) | — | [Mobile Paramedic Teams](#tech-mobile_medical_vehicle_tech) | — |

### Unique units

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Sentinel Automated Power Armour Unit (`sentinel_unit`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>20 × [Infantry Equipment](#eq-infantry_equipment)<br>5 × [Sentinel Command Slave](#eq-sentinel_command_slave_equipment) · exact model `sentinel_command_slave_equipment_1` | [Sentinel Command Slave](#eq-sentinel_command_slave_equipment) | [Power Armour](#eq-power_armor_equipment) | [Sentinel Combat System](#tech-sentinel_unit_tech) | — |
| Lawkeeper Platoon (`police_infantry`) | no | 18 × [Infantry Equipment](#eq-infantry_equipment) | — | — | [Lawkeeper Infantry](#tech-police_infantry_tech) | [Soldier Level Radio Integration](#tech-grunt_level_radio_integration_doctrine_tech) · +5 [Portable Radios](#eq-radio_equipment)<br>[Give Militia Implants](#tech-implant_militia_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Alamo Volunteers (`alamo_defenders`) | no | 18 × [Power Armour](#eq-power_armor_equipment)<br>8 × [Infantry Equipment](#eq-infantry_equipment)<br>5 × [Demolition Equipment](#eq-demolitions_equipment)<br>5 × [Fireteam Weaponry](#eq-fireteam_equipment) | — | [Power Armour](#eq-power_armor_equipment) | [alamo_defenders_unlock_tech](#tech-alamo_defenders_unlock_tech) | — |
| Paladin Platoon (`paladin_unit`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>15 × [Infantry Equipment](#eq-infantry_equipment)<br>5 × [Anti-tank Weaponry](#eq-anti_tank_equipment) | — | [Power Armour](#eq-power_armor_equipment) | — | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Paladin Fireteams (`Paladin_fireteam_unit`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>20 × [Fireteam Weaponry](#eq-fireteam_equipment) | — | [Power Armour](#eq-power_armor_equipment) | — | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Paladin Demoteams (`Paladin_demo_unit`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>20 × [Demolition Equipment](#eq-demolitions_equipment) | — | [Power Armour](#eq-power_armor_equipment) | — | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Brotherhood Knights (`knight_support_unit`) | no | 10 × [Infantry Equipment](#eq-infantry_equipment)<br>10 × [Special Forces Equipment](#eq-spec_ops_equipment)<br>15 × [Support Equipment](#eq-support_equipment) | [Infantry Equipment](#eq-infantry_equipment), [Support Equipment](#eq-support_equipment) | — | [Brotherhood Knights](#tech-knights_unlock_tech) | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Field Scribes (`scribe_support_unit`) | no | 10 × [Infantry Equipment](#eq-infantry_equipment)<br>10 × [Special Forces Equipment](#eq-spec_ops_equipment)<br>15 × [Support Equipment](#eq-support_equipment) | [Infantry Equipment](#eq-infantry_equipment), [Support Equipment](#eq-support_equipment) | — | [Field Scribes](#tech-scribes_unlock_tech) | [Give Power Armour Implants](#tech-implant_power_armour_supply_tech) · +25 [Cybermetic Implants](#eq-implant_equipment) |
| Crusader (`crusader_unit`) | no | 20 × [Power Armour](#eq-power_armor_equipment)<br>20 × [Infantry Equipment](#eq-infantry_equipment) | — | [Power Armour](#eq-power_armor_equipment) | [Armored Crusaders](#tech-crusader_unit_tech_1) | — |
| Combat Engineers (`combat_engineer_unit`) | no | 15 × [Support Equipment](#eq-support_equipment)<br>15 × [Infantry Equipment](#eq-infantry_equipment)<br>15 × [Infantry Armour](#eq-heavy_infantry_equipment) | [Support Equipment](#eq-support_equipment) | — | [Engineering Legacy](#tech-combat_engineers_tech) | — |

### Vehicle chariot

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Legion Chariots (`chariot_unit`) | yes | 25 × [Motor Chariots](#eq-chariot_equipment)<br>25 × [Fireteam Weaponry](#eq-fireteam_equipment) | [Motor Chariots](#eq-chariot_equipment), [Fireteam Weaponry](#eq-fireteam_equipment) | [Motor Chariots](#eq-chariot_equipment) | [Motor Chariots](#tech-chariot_vehicle_tech) | [Give Vehicle Crews Implants](#tech-implant_vehicles_supply_tech) · +50 [Cybermetic Implants](#eq-implant_equipment) |

### Vehicle tank

| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |
| --- | --- | --- | --- | --- | --- | --- |
| Tank Platoon (`tank`) | yes | 20 × [Tank Equipment](#eq-tank_equipment) | [Tank Equipment](#eq-tank_equipment) | [Tank Equipment](#eq-tank_equipment) | [Improvised Tank](#tech-tank_equipment_vehicle_tech_1) | — |

## Research-granted divisions

Each row links the original division template and the research that can grant it. Totals add the base equipment demand of every occupied battalion and support slot. Research and doctrine modifiers can change what the division needs in play.

| Template | Research | Composition | Base equipment for the division |
| --- | --- | --- | --- |
| [Mantis Gearjocks](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/imo_unlock_heavy_infantry.txt>) | [Enforcers](#tech-heavy_infantry_tech_1) | 4 × Enforcers (`heavy_infantry`) | 100 × [Infantry Equipment](#eq-infantry_equipment)<br>100 × [Infantry Armour](#eq-heavy_infantry_equipment) |
| [Amphibious Beast Platoon](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_amphibious_beast_creature.txt>) | [Amphibious Creatures](#tech-amphibious_beast_unlock_tech) | 4 × Amphibious Platoon (`amphibious_beast_creature`) | 100 × [Amphibious Creatures](#eq-amphibious_beast_equipment) |
| [War Beasts](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_beast_creature.txt>) | [Training War Beasts](#tech-war_beasts_first_form_tech) | 6 × War Beast Pack (`beast_creature`) | 240 × [War Beasts](#eq-beast_creature_equipment) |
| [Burrowing Cohort](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_burrowing_beast_creature.txt>) | [Burrowing Cohort](#tech-burrowing_beast_unlock_tech) | 6 × Burrowing Cohort (`burrowing_beast_creature`) | 240 × [Burrowing Creatures](#eq-burrowing_beast_equipment) |
| [Chariot Platoon](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_chariot.txt>) | [Motor Chariots](#tech-chariot_vehicle_tech) | 4 × Legion Chariots (`chariot_unit`) | 100 × [Motor Chariots](#eq-chariot_equipment)<br>100 × [Fireteam Weaponry](#eq-fireteam_equipment) |
| [Heavy Robot Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_combat_robot.txt>) | [Heavy Lifter Bot](#tech-robot_lifter_equipment_tech) | 4 × Combat Robot Platoon (`combat_robot`) | 100 × [Combat Robot](#eq-combat_robot_equipment) |
| [Deathclaw Family](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_deathclaw_creature.txt>) | [Deathclaw Civilization](#tech-deathclaw_infantry_unlock_tech) | 4 × Deathclaw Mess (`deathclaw_creature`) | 100 × [Deathclaws](#eq-deathclaw_equipment) |
| [Deathclaw Alpha Led Pack](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_deathclaw_special_forces.txt>) | [Alpha Deathclaws](#tech-deathclaw_special_forces_unlock_tech) | 4 × Alpha Deathclaws (`deathclaw_special_forces`) | 100 × [Deathclaws](#eq-deathclaw_equipment)<br>200 × [Alpha Feed](#eq-deathclaw_special_equipment) |
| [Warhound Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_dog_infantry.txt>) | [Warhound Platoon](#tech-dog_infantry_tech) | 5 × Warhound Platoon (`dog_infantry`) | 125 × [Infantry Equipment](#eq-infantry_equipment)<br>150 × [Dog](#eq-dogs_equipment) |
| [Faerie Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_faerie.txt>) | [Faeries](#tech-faerie_unlock_tech) | 6 × Faerie Platoon (`faerie_infantry`) | 150 × [Faeries](#eq-faerie_equipment)<br>150 × [Infantry Equipment](#eq-infantry_equipment) |
| [Feral Ghouls](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_feral_ghoul.txt>) | [Sheparding Ferals](#tech-feral_ghouls_unlock_tech) | 6 × Feral Horde (`feral_ghoul`) | 90 × [Feral Ghouls](#eq-feral_ghoul_equipment) |
| [Ghoul Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_ghoul_infantry.txt>) | [Ghoul Civilization](#tech-ghoul_civilization) | 6 × Ghoul Infantry Platoon (`ghoul_infantry`) | 150 × [Infantry Equipment](#eq-infantry_equipment) |
| [Rioters](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_heavy_infantry.txt>) | [Enforcers](#tech-heavy_infantry_tech_1) | 4 × Enforcers (`heavy_infantry`) | 100 × [Infantry Equipment](#eq-infantry_equipment)<br>100 × [Infantry Armour](#eq-heavy_infantry_equipment) |
| [Supermutant Breacher Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_heavy_supermutant_infantry.txt>) | [Super Mutant Civilization](#tech-super_mutant_civilization) | 5 × Super Mutant Breacher Platoon (`heavy_super_mutant_infantry`) | 125 × [Infantry Equipment](#eq-infantry_equipment)<br>125 × [Infantry Armour](#eq-heavy_infantry_equipment) |
| [Insect Swarm](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_insect_creature.txt>) | [Insect Swarming](#tech-insect_creature_unlock_tech) | 7 × Insect Swarms (`insect_creature`) | 700 × [Insect Swarms](#eq-insect_equipment) |
| [Motorized Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_motorized.txt>) | [Bicycle](#tech-bike_tech_1) | 6 × Motorized Infantry (`motorized`) | 72 × [Motorized Vehicle](#eq-motorized_equipment)<br>150 × [Infantry Equipment](#eq-infantry_equipment) |
| [Power Armour Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_power_armour.txt>) | [Stripped Power Armor](#tech-stripped_pa_tech)<br>[Scavenged Power Armor](#tech-wasteland_pa_tech) | 4 × Power Armour Platoon (`power_armour`) | 80 × [Power Armour](#eq-power_armor_equipment)<br>80 × [Infantry Equipment](#eq-infantry_equipment) |
| [Light Robot Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_security_robot.txt>) | [Securitron](#tech-robot_securitron_tech_1) | 4 × Security Robot Platoon (`security_robot`) | 100 × [Security Robots](#eq-security_robot_equipment) |
| [Sentinel Detachment](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_sentinels.txt>) | [Sentinel Combat System](#tech-sentinel_unit_tech) | 8 × Sentinel Automated Power Armour Unit (`sentinel_unit`) | 160 × [Power Armour](#eq-power_armor_equipment)<br>160 × [Infantry Equipment](#eq-infantry_equipment)<br>40 × [Sentinel Command Slave](#eq-sentinel_command_slave_equipment) · exact model `sentinel_command_slave_equipment_1` |
| [Skate Infantry](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_skater.txt>) | [Roller Skates](#tech-skater_tech) | 4 × Skate Infantry (`skate_infantry`) | 100 × [Infantry Equipment](#eq-infantry_equipment)<br>100 × [Skate Equipment](#eq-skate_equipment) |
| [Riders](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_spec_ops_cavalry.txt>) | [Horsemen](#tech-spec_ops_horses_tech) | 5 × Horsemen (`spec_ops_cavalry`) | 125 × [Infantry Equipment](#eq-infantry_equipment)<br>125 × [Horses](#eq-horse_equipment) |
| [Spec Ops. Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_special_forces.txt>) | [Special Forces Gear Tier 1](#tech-spec_ops_equipment_tech_1) | 5 × Special Ops Platoon (`spec_ops`) | 100 × [Infantry Equipment](#eq-infantry_equipment)<br>100 × [Special Forces Equipment](#eq-spec_ops_equipment) |
| [Light Robot Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_super_heavy_robot.txt>) | [Super-Heavy Quadrupeds](#tech-robot_pacification_bot_tech) | 2 × Super-Heavy Robot Platoon (`super_heavy_robot`) | 30 × [Super-Heavy Robot](#eq-super_heavy_robot_equipment) |
| [Supermutant Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_supermutant_infantry.txt>) | [Super Mutant Civilization](#tech-super_mutant_civilization) | 5 × Super Mutant Infantry Platoon (`super_mutant_infantry`) | 125 × [Infantry Equipment](#eq-infantry_equipment) |
| [Nightkin Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_supermutant_nightkin_infantry.txt>) | [Nightkin](#tech-super_mutant_nightkin_tech) | 5 × Nightkin Infantry (`super_mutant_nightkin_infantry`) | 125 × [Infantry Equipment](#eq-infantry_equipment)<br>125 × [Special Forces Equipment](#eq-spec_ops_equipment) |
| [Light Robot Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_support_robot.txt>) | [Automatons](#tech-robot_makeshift_automatons_tech) | 6 × Support Robot Platoon (`support_robot`) | 150 × [Support Robot](#eq-support_robot_equipment) |
| [Tank Division](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/history/units/unlock_tank.txt>) | [Improvised Tank](#tech-tank_equipment_vehicle_tech_1) | 4 × Tank Platoon (`tank`)<br>2 × Motorized Infantry (`motorized`) | 80 × [Tank Equipment](#eq-tank_equipment)<br>24 × [Motorized Vehicle](#eq-motorized_equipment)<br>50 × [Infantry Equipment](#eq-infantry_equipment) |

## Equipment families and models

Each heading is a source archetype. The Parent column gives the model relationship declared by OWB. A model can have a named parent and a separate research prerequisite.

<a id="eq-air_chaff_equipment"></a>

### Aerial Obstacles (`air_chaff_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_single_use.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Aerial Obstacles (`air_chaff_equipment`) | — | — |
| Barrage Balloons (`air_chaff_equipment_1`) | — | [Barrage Baloons](#tech-air_chaff_tech) |

<a id="eq-blimp_equipment"></a>

### Airship (`blimp_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_blimp_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Airship (`blimp_equipment`) | — | — |
| Combat Blimp (`blimp_equipment_1`) | — | [Combat Blimp](#tech-blimp_tech_1) |
| Assault Airship (`blimp_equipment_2`) | Combat Blimp (`blimp_equipment_1`) | [Assault Blimp](#tech-blimp_tech_2) |
| Flying Fortress (`blimp_equipment_3`) | Assault Airship (`blimp_equipment_2`) | [Flying Fortress](#tech-blimp_tech_3) |
| Superfortress (`blimp_equipment_4`) | Flying Fortress (`blimp_equipment_3`) | [Nuclear Superfortress](#tech-blimp_tech_4) |

<a id="eq-deathclaw_special_equipment"></a>

### Alpha Feed (`deathclaw_special_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_deathclaw_special_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Alpha Feed (`deathclaw_special_equipment`) | — | — |
| Alpha Deathclaw Feed (`deathclaw_special_equipment_1`) | — | [Alpha Deathclaws](#tech-deathclaw_special_forces_unlock_tech) |
| Legendary Deathclaw Feed (`deathclaw_special_equipment_2`) | Alpha Deathclaw Feed (`deathclaw_special_equipment_1`) | [Legendary Deathclaws](#tech-deathclaw_special_forces_tech_3) |

<a id="eq-amphibious_beast_equipment"></a>

### Amphibious Creatures (`amphibious_beast_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_amphibious_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Amphibious Creatures (`amphibious_beast_equipment`) | — | — |
| Amphibious Creatures (`amphibious_beast_equipment_1`) | — | [Amphibious Creatures](#tech-amphibious_beast_unlock_tech) |
| Mirelurk Killclaws (`amphibious_beast_equipment_2`) | Amphibious Creatures (`amphibious_beast_equipment_1`) | [Mirelurk Killclaws](#tech-amphibious_beast_intermediate_form) |
| Bloodrage Mirelurks (`amphibious_beast_equipment_armor`) | Mirelurk Killclaws (`amphibious_beast_equipment_2`) | [Bloodrage Mirelurk](#tech-amphibious_beast_armor_form) |
| Mirelurk Kings (`amphibious_beast_equipment_king`) | Mirelurk Killclaws (`amphibious_beast_equipment_2`) | [Mirelurk King](#tech-amphibious_beast_king_form) |

<a id="eq-anti_air_equipment"></a>

### Anti-Air Weaponry (`anti_air_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_aa_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Anti-Air Weaponry (`anti_air_equipment`) | — | — |
| Miniature Rocket Launch System (`anti_air_equipment_1`) | — | [AA Equipment T1](#tech-aa_fireteam_equipment_tech) |
| Proximity Fuse Munitions Launch System (`anti_air_equipment_2`) | Miniature Rocket Launch System (`anti_air_equipment_1`) | [AA Equipment T2](#tech-aa_fireteam_equipment_tech_2) |

<a id="eq-anti_tank_equipment"></a>

### Anti-tank Weaponry (`anti_tank_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_anti_tank_sp_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Anti-tank Weaponry (`anti_tank_equipment`) | — | — |
| Anti-tank Rifles (`anti_tank_equipment_1`) | — | [Anti-tank Rifles](#tech-anti_tank_equipment_tech_1) |
| Rocket Launchers (`anti_tank_equipment_2`) | Anti-tank Rifles (`anti_tank_equipment_1`) | [Rocket Launchers](#tech-anti_tank_equipment_tech_2) |
| Missile Launchers (`anti_tank_equipment_3`) | Rocket Launchers (`anti_tank_equipment_2`) | [Missile Launchers](#tech-anti_tank_equipment_tech_3) |

<a id="eq-artillery_ammo_equipment"></a>

### Artillery Shell Batch (`artillery_ammo_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/special_equipments.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Artillery Shell Batch (`artillery_ammo_equipment`) | — | — |
| 155mm Artillery Shell Batch (`artillery_ammo_equipment_1`) | — | [Artillery Ammunition](#tech-artillery_ammo_unlock_tech) |

<a id="eq-ballistic_missile_equipment"></a>

### Ballistic Missile (`ballistic_missile_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/ballistic_missiles_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Ballistic Missile (`ballistic_missile_equipment`) | — | — |
| Basic Ballistic Missile (`ballistic_missile_equipment_1`) | — | [Pre-War Ballistic Missile Launching](#tech-ballistic_missile_unlock_tech) |
| Medium Range Ballistic Missile (`ballistic_missile_equipment_2`) | Basic Ballistic Missile (`ballistic_missile_equipment_1`) | [Pre-War Ballistic Missile Launching](#tech-ballistic_missile_unlock_tech) |
| Intercontinental Ballistic Missile (`ballistic_missile_equipment_3`) | Medium Range Ballistic Missile (`ballistic_missile_equipment_2`) | [Pre-War Ballistic Missile Launching](#tech-ballistic_missile_unlock_tech) |

<a id="eq-behemoth_equipment"></a>

### Behemoth (`behemoth_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_behemoth_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Behemoth (`behemoth_equipment`) | — | — |
| Super Mutant Behemoth (`behemoth_equipment_1`) | — | [Super Mutant Behemoth](#tech-super_mutant_behemoth) |

<a id="eq-strategic_bomber_equipment"></a>

### Bomber Plane (`strategic_bomber_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_strategic_bomber_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Bomber Plane (`strategic_bomber_equipment`) | — | — |
| R-plane Bomber (`strategic_bomber_equipment_1`) | — | [R-Plane Bomber](#tech-strat_bomber_tech_1) |
| Rotary-Engine Bomber (`strategic_bomber_equipment_2`) | R-plane Bomber (`strategic_bomber_equipment_1`) | [Rotary-Engine Bomber](#tech-strat_bomber_tech_2) |
| Jetbomber (`strategic_bomber_equipment_3`) | Rotary-Engine Bomber (`strategic_bomber_equipment_2`) | [Jetbomber](#tech-strat_bomber_tech_3) |
| Nuclear Jetbomber (`strategic_bomber_equipment_4`) | Jetbomber (`strategic_bomber_equipment_3`) | [Nuclear Jetbomber](#tech-strat_bomber_tech_4) |

<a id="eq-burrowing_beast_equipment"></a>

### Burrowing Creatures (`burrowing_beast_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_burrowing_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Burrowing Creatures (`burrowing_beast_equipment`) | — | — |
| Giant Mole Rats (`burrowing_beast_equipment_1`) | — | [Burrowing Cohort](#tech-burrowing_beast_unlock_tech) |
| Rabid Mole Rats (`burrowing_beast_equipment_2`) | Giant Mole Rats (`burrowing_beast_equipment_1`) | [Rabid Mole Rats](#tech-burrowing_beast_intermediate_form) |
| Glowing Mole Rats (`burrowing_beast_equipment_glowing`) | Rabid Mole Rats (`burrowing_beast_equipment_2`) | [Glowing Mole Rats](#tech-burrowing_beast_glowing_form) |
| Mole Rat Brood Mothers (`burrowing_beast_equipment_brood`) | Rabid Mole Rats (`burrowing_beast_equipment_2`) | [Mole Rat Brood Mothers](#tech-burrowing_beast_brood_form) |

<a id="eq-supply_equipment"></a>

### Caravan Equipment (`supply_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/trains.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Caravan Equipment (`supply_equipment`) | — | — |
| Basic Caravan Equipment (`supply_equipment_1`) | — | [Basic Caravan Carts](#tech-basic_supply_transport_tech) |
| Armored Caravan Equipment (`supply_equipment_2`) | Basic Caravan Equipment (`supply_equipment_1`) | [Armored Supply Caravans](#tech-armored_supply_transport_tech) |
| Train Caravan Equipment (`supply_equipment_3`) | Armored Caravan Equipment (`supply_equipment_2`) | [Train Caravan Equipment](#tech-trains_supply_transport_tech) |

<a id="eq-cargo_plane_equipment"></a>

### Cargo Plane (`cargo_plane_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_cargo_plane_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Cargo Plane (`cargo_plane_equipment`) | — | — |
| Transport Glider (`cargo_plane_equipment_1`) | — | [Transport Glider](#tech-cargo_plane_tech_1) |
| Cargo Plane (`cargo_plane_equipment_2`) | Transport Glider (`cargo_plane_equipment_1`) | [Cargo Plane](#tech-cargo_plane_tech_2) |
| Dreamlifter (`cargo_plane_equipment_3`) | Cargo Plane (`cargo_plane_equipment_2`) | [Dreamlifter](#tech-cargo_plane_tech_3) |
| VB-02 Transport (`vb_transport_plane_equipment`) | Dreamlifter (`cargo_plane_equipment_3`) | [VB-01 Transport](#tech-vertibird_tech) |

<a id="eq-car_cas_equipment"></a>

### Carrier CAS Plane (`car_cas_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_cas_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Carrier CAS Plane (`car_cas_equipment`) | — | — |
| Naval Striker (`car_cas_equipment_2`) | Triplane Attacker (`cas_equipment_1`) | [car_cas_bomber_tech_1](#tech-car_cas_bomber_tech_1) |
| Carrier Attacker (`car_cas_equipment_3`) | Naval Striker (`car_cas_equipment_2`) | [car_cas_bomber_tech_2](#tech-car_cas_bomber_tech_2) |
| Zero-Length Launch CAS (`car_cas_equipment_4`) | Carrier Attacker (`car_cas_equipment_3`) | [car_cas_bomber_tech_3](#tech-car_cas_bomber_tech_3) |

<a id="eq-car_fighter_equipment"></a>

### Carrier Fighter (`car_fighter_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_fighter_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Carrier Fighter (`car_fighter_equipment`) | — | — |
| Fleet Defense Fighter (`car_fighter_equipment_3`) | Glider (`fighter_equipment_1`) | [car_fighter_tech_1](#tech-car_fighter_tech_1) |
| Maritime Jetfighter (`car_fighter_equipment_4`) | Fleet Defense Fighter (`car_fighter_equipment_3`) | [car_fighter_tech_2](#tech-car_fighter_tech_2) |
| Strategic Projection Nuclear Fighter (`car_fighter_equipment_5`) | Maritime Jetfighter (`car_fighter_equipment_4`) | [car_fighter_tech_3](#tech-car_fighter_tech_3) |

<a id="eq-cas_equipment"></a>

### Close Air Support Plane (`cas_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_cas_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Close Air Support Plane (`cas_equipment`) | — | — |
| Triplane Attacker (`cas_equipment_1`) | — | [Triplane Attacker](#tech-cas_bomber_tech_1) |
| Monoplane Attacker (`cas_equipment_2`) | Triplane Attacker (`cas_equipment_1`) | [Monoplane Attacker](#tech-cas_bomber_tech_2) |
| Jet-Attackplane (`cas_equipment_3`) | Monoplane Attacker (`cas_equipment_2`) | [Jet-Attackplane](#tech-cas_bomber_tech_3) |
| Nuclear Powered Attackplane (`cas_equipment_4`) | Jet-Attackplane (`cas_equipment_3`) | [Nuclear Powered Attackplane](#tech-cas_bomber_tech_4) |
| Xian-85 Attackplane (`high_cas_equipment`) | Nuclear Powered Attackplane (`cas_equipment_4`) | [Xian-85 Attackplane](#tech-high_cas_tech) |
| VB-02 Gunship (`vb_gunship_equipment`) | Nuclear Powered Attackplane (`cas_equipment_4`) | [VB-02 Gunship](#tech-vertibird_cas_tech) |

<a id="eq-drug_equipment_coffee"></a>

### Coffee (`drug_equipment_coffee`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/special_equipments.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Coffee (`drug_equipment_coffee`) | — | — |
| Coffea Arabica de la Costa (`drug_equipment_coffee_1`) | — | [drug_technology_coffee](#tech-drug_technology_coffee) |

<a id="eq-combat_robot_equipment"></a>

### Combat Robot (`combat_robot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_combat_robot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Combat Robot (`combat_robot_equipment`) | — | — |
| Heavy Lifter Bot (`combat_robot_equipment_1`) | — | [Heavy Lifter Bot](#tech-robot_lifter_equipment_tech) |
| Sentry Bot Mk I (`combat_robot_equipment_2`) | Heavy Lifter Bot (`combat_robot_equipment_1`) | [Sentry Bot](#tech-robot_sentry_bot_equipment_tech_1) |
| Sentry Bot Mk II (`combat_robot_equipment_3`) | Sentry Bot Mk I (`combat_robot_equipment_2`) | [Sentry Bot Mk2](#tech-robot_sentry_bot_equipment_tech_2) |
| Pacification Robot (`combat_robot_pacification_equipment`) | Sentry Bot Mk II (`combat_robot_equipment_3`) | — |

<a id="eq-cnc_robot_equipment"></a>

### Command and Control Robot (`cnc_robot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_cnc_robot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Command and Control Robot (`cnc_robot_equipment`) | — | — |
| CnC Scrap-bot (`cnc_robot_equipment_1`) | — | [CnC-Bot](#tech-robot_command_equipment_tech_1) |
| CnC Eyebot (`cnc_robot_equipment_2`) | CnC Scrap-bot (`cnc_robot_equipment_1`) | [Eyebot](#tech-robot_command_equipment_tech_2) |
| RobCo Robobrain (`cnc_robot_equipment_3`) | CnC Eyebot (`cnc_robot_equipment_2`) | [Robobrain](#tech-robot_command_equipment_tech_3) |

<a id="eq-convoy"></a>

### `convoy`

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/ship_convoys.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| `convoy` | — | — |
| `convoy_1` | — | — |

<a id="eq-implant_equipment"></a>

### Cybermetic Implants (`implant_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_implant_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Cybermetic Implants (`implant_equipment`) | — | — |
| Mark II Implant Kit (`implant_equipment_1`) | — | [Mark II Implant Kit](#tech-implant_shock_absorbers_equipment_tech) |
| Mark III Implant Kit (`implant_equipment_2`) | Mark II Implant Kit (`implant_equipment_1`) | [Mark III Implant Kit](#tech-implant_occulus_enhancers_equipment_tech) |
| Mark IV Implant Kit (`implant_equipment_3`) | Mark III Implant Kit (`implant_equipment_2`) | [Mark IV Implant Kit](#tech-implant_subdermal_armour_equipment_tech) |
| Mark V Implant Kit (`implant_equipment_4`) | Mark IV Implant Kit (`implant_equipment_3`) | [Mark V Implant Kit](#tech-implant_advanced_cybernetic_warfare_module) |

<a id="eq-deathclaw_equipment"></a>

### Deathclaws (`deathclaw_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_deathclaw_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Deathclaws (`deathclaw_equipment`) | — | — |
| Young Deathclaws (`deathclaw_equipment_1`) | — | [Young Deathclaws](#tech-deathclaw_unlock_tech) |
| Deathclaws (`deathclaw_equipment_2`) | Young Deathclaws (`deathclaw_equipment_1`) | [Deathclaws](#tech-deathclaw_creature_tech_2) |
| Savage Deathclaws (`deathclaw_equipment_3`) | Deathclaws (`deathclaw_equipment_2`) | [Alpha Deathclaws](#tech-deathclaw_creature_tech_3) |

<a id="eq-demolitions_equipment"></a>

### Demolition Equipment (`demolitions_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_demolitions_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Demolition Equipment (`demolitions_equipment`) | — | — |
| Dynamite (`demolitions_equipment_1`) | — | [Dynamite](#tech-demolitions_weaponry_tech) |
| Flamethrower (`flamer_demolitions_equipment_2`) | Dynamite (`demolitions_equipment_1`) | [Flamers](#tech-flamer_demolitions_weaponry_tech_2) |
| Incinerator (`flamer_demolitions_equipment_3`) | Flamethrower (`flamer_demolitions_equipment_2`) | [Incinerator](#tech-flamer_demolitions_weaponry_tech_3) |
| Heavy Incinerator (`flamer_demolitions_equipment_4`) | Incinerator (`flamer_demolitions_equipment_3`) | [Heavy Incinerator](#tech-flamer_demolitions_weaponry_tech_4) |
| Fragmentation Grenade (`explosive_demolitions_equipment_2`) | Dynamite (`demolitions_equipment_1`) | [Frag Grenades](#tech-explosive_demolitions_weaponry_tech_2) |
| Grenade Rifle (`explosive_demolitions_equipment_3`) | Fragmentation Grenade (`explosive_demolitions_equipment_2`) | [Grenade Rifle](#tech-explosive_demolitions_weaponry_tech_3) |
| Grenade Machine-Gun (`explosive_demolitions_equipment_4`) | Grenade Rifle (`explosive_demolitions_equipment_3`) | [Grenade Machine-Gun](#tech-explosive_demolitions_weaponry_tech_4) |
| Red Glare Rocket Launcher (`demolitions_equipment_5`) | Grenade Machine-Gun (`explosive_demolitions_equipment_4`) | [Red Glare Rocket Launcher](#tech-demolitions_elite_weaponry_tech) |

<a id="eq-dogs_equipment"></a>

### Dog (`dogs_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_dog_sp_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Dog (`dogs_equipment`) | — | — |
| Trained Mongrel (`dogs_equipment_1`) | — | [Trained Mongrel](#tech-dog_equipment_tech_1) |
| Pure Bred Mutt (`dogs_equipment_2`) | Trained Mongrel (`dogs_equipment_1`) | [Trained Dog](#tech-dog_equipment_tech_2) |
| Cyberdog (`dogs_equipment_3`) | Pure Bred Mutt (`dogs_equipment_2`) | [Cyberdog](#tech-dog_equipment_tech_3) |

<a id="eq-faerie_equipment"></a>

### Faeries (`faerie_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_faerie_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Faeries (`faerie_equipment`) | — | — |
| Faeries (`faerie_equipment_1`) | — | [Faeries](#tech-faerie_unlock_tech) |

<a id="eq-drug_equipment_coffee2"></a>

### Fancy Coffee (`drug_equipment_coffee2`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/special_equipments.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Fancy Coffee (`drug_equipment_coffee2`) | — | — |
| Coffea Arabica - Raider Roast (`drug_equipment_coffee_2`) | — | [Raider Roast Blend](#tech-drug_technology_coffee_2) |

<a id="eq-feral_ghoul_equipment"></a>

### Feral Ghouls (`feral_ghoul_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_feral_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Feral Ghouls (`feral_ghoul_equipment`) | — | — |
| Feral Ghouls (`feral_ghoul_equipment_1`) | — | [Sheparding Ferals](#tech-feral_ghouls_unlock_tech) |
| Feral Ghoul Roamers (`feral_ghoul_equipment_2`) | Feral Ghouls (`feral_ghoul_equipment_1`) | [Feral Ghoul Roamers](#tech-feral_ghouls_intermediate_form) |
| Feral Ghoul Reavers (`feral_ghoul_equipment_armored`) | Feral Ghoul Roamers (`feral_ghoul_equipment_2`) | [Feral Ghoul Reavers](#tech-feral_ghouls_armored_form) |
| Glowing Ones (`feral_ghoul_equipment_glowing`) | Feral Ghoul Roamers (`feral_ghoul_equipment_2`) | [Glowing Ones](#tech-feral_ghouls_glowing_form) |

<a id="eq-fighter_equipment"></a>

### Fighter (`fighter_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_fighter_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Fighter (`fighter_equipment`) | — | — |
| Glider (`fighter_equipment_1`) | — | [Glider](#tech-glider_tech) |
| Biplane Fighter (`fighter_equipment_2`) | Glider (`fighter_equipment_1`) | [Biplane Fighter](#tech-fighter_tech_1) |
| Monoplane Fighter (`fighter_equipment_3`) | Biplane Fighter (`fighter_equipment_2`) | [Monoplane Fighter](#tech-fighter_tech_2) |
| Jetfighter (`fighter_equipment_4`) | Monoplane Fighter (`fighter_equipment_3`) | [Jetfighter](#tech-fighter_tech_3) |
| Nuclear Jetfighter (`fighter_equipment_5`) | Jetfighter (`fighter_equipment_4`) | [Nuclear Jetfighter](#tech-fighter_tech_4) |
| Xian-85 Fighter (`high_fighter_equipment`) | Nuclear Jetfighter (`fighter_equipment_5`) | [Xian-85 Fighter](#tech-high_fighter_tech) |

<a id="eq-fireteam_equipment"></a>

### Fireteam Weaponry (`fireteam_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_fireteam_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Fireteam Weaponry (`fireteam_equipment`) | — | — |
| Makeshift Squad Automatic Weapon (`fireteam_equipment_1`) | — | [Squad Automatic Weapon](#tech-fireteam_weaponry_tech) |
| Light Machine Gun (`ballistic_fireteam_equipment_2`) | Makeshift Squad Automatic Weapon (`fireteam_equipment_1`) | [Light Machine Gun](#tech-ballistic_fireteam_weaponry_tech_2) |
| Heavy Machine Gun (`ballistic_fireteam_equipment_3`) | Light Machine Gun (`ballistic_fireteam_equipment_2`) | [Heavy Machine Gun](#tech-ballistic_fireteam_weaponry_tech_3) |
| Minigun (`ballistic_fireteam_equipment_4`) | Heavy Machine Gun (`ballistic_fireteam_equipment_3`) | [Minigun](#tech-ballistic_fireteam_weaponry_tech_4) |
| Heavy Rapid Capacitor Weapon (`energy_fireteam_equipment_2`) | Makeshift Squad Automatic Weapon (`fireteam_equipment_1`) | [Heavy RCW](#tech-energy_fireteam_weaponry_tech_2) |
| Gatling Laser (`energy_fireteam_equipment_3`) | Heavy Rapid Capacitor Weapon (`energy_fireteam_equipment_2`) | [Gatling Laser](#tech-energy_fireteam_weaponry_tech_3) |
| Tesla Cannon (`energy_fireteam_equipment_4`) | Gatling Laser (`energy_fireteam_equipment_3`) | [Tesla Cannon](#tech-energy_fireteam_weaponry_tech_4) |
| Shoulder Mounted Machine Gun (`fireteam_equipment_5`) | Tesla Cannon (`energy_fireteam_equipment_4`) | [Shoulder Mounted Machine Gun](#tech-fireteam_elite_weaponry_tech) |

<a id="eq-gecko_creature_equipment"></a>

### Gecko Clutters (`gecko_creature_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_beast_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Gecko Clutters (`gecko_creature_equipment`) | — | — |
| Geckos (`gecko_creature_equipment_1`) | — | [Gecko Husbandry](#tech-gecko_support_unlock_tech) |
| Golden Geckos (`gecko_creature_equipment_2`) | Geckos (`gecko_creature_equipment_1`) | [Golden Geckos](#tech-gecko_support_golden_tech) |
| Fire Geckos (`gecko_creature_equipment_fire`) | Golden Geckos (`gecko_creature_equipment_2`) | [Fire Geckos](#tech-gecko_support_fire_tech) |
| Green Geckos (`gecko_creature_equipment_green`) | Golden Geckos (`gecko_creature_equipment_2`) | [Green Geckos](#tech-gecko_support_green_tech) |

<a id="eq-explosive_ammo_equipment"></a>

### Heavy Artillery Ammo (`explosive_ammo_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/emplacement_gun_ammo_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Heavy Artillery Ammo (`explosive_ammo_equipment`) | — | — |
| Heavy Artillery Ammo (`explosive_ammo_equipment_1`) | — | — |

<a id="eq-hev_cas_equipment"></a>

### Heavy CAS Plane (`hev_cas_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_cas_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Heavy CAS Plane (`hev_cas_equipment`) | — | — |
| Ground Pounder (`hev_cas_equipment_2`) | Triplane Attacker (`cas_equipment_1`) | [hev_cas_bomber_tech_1](#tech-hev_cas_bomber_tech_1) |
| Interdiction Jet Striker (`hev_cas_equipment_3`) | Ground Pounder (`hev_cas_equipment_2`) | [hev_cas_bomber_tech_2](#tech-hev_cas_bomber_tech_2) |
| Armoured Annihilator (`hev_cas_equipment_4`) | Interdiction Jet Striker (`hev_cas_equipment_3`) | [hev_cas_bomber_tech_3](#tech-hev_cas_bomber_tech_3) |

<a id="eq-hev_fighter_equipment"></a>

### Heavy Fighter (`hev_fighter_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_fighter_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Heavy Fighter (`hev_fighter_equipment`) | — | — |
| Heavy Monoplane Fighter (`hev_fighter_equipment_3`) | Glider (`fighter_equipment_1`) | [hev_fighter_tech_1](#tech-hev_fighter_tech_1) |
| Bomber Interceptor (`hev_fighter_equipment_4`) | Heavy Monoplane Fighter (`hev_fighter_equipment_3`) | [hev_fighter_tech_2](#tech-hev_fighter_tech_2) |
| Nuclear Strike Fighter (`hev_fighter_equipment_5`) | Bomber Interceptor (`hev_fighter_equipment_4`) | [hev_fighter_tech_3](#tech-hev_fighter_tech_3) |

<a id="eq-hev_strategic_bomber_equipment"></a>

### Heavy Turboprop Bomber (`hev_strategic_bomber_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_strategic_bomber_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Heavy Turboprop Bomber (`hev_strategic_bomber_equipment`) | — | — |
| Heavy Turboprop Bomber (`hev_strategic_bomber_equipment_2`) | R-plane Bomber (`strategic_bomber_equipment_1`) | [hev_strat_bomber_tech_1](#tech-hev_strat_bomber_tech_1) |
| Tactical Destructor (`hev_strategic_bomber_equipment_3`) | Heavy Turboprop Bomber (`hev_strategic_bomber_equipment_2`) | [hev_strat_bomber_tech_2](#tech-hev_strat_bomber_tech_2) |
| Strategical Annihilator (`hev_strategic_bomber_equipment_4`) | Tactical Destructor (`hev_strategic_bomber_equipment_3`) | [hev_strat_bomber_tech_3](#tech-hev_strat_bomber_tech_3) |

<a id="eq-horse_equipment"></a>

### Horses (`horse_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_horse_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Horses (`horse_equipment`) | — | — |
| Horses (`horse_equipment_1`) | — | [Horsemen](#tech-spec_ops_horses_tech) |
| Horses II (`horse_equipment_2`) | Horses (`horse_equipment_1`) | [Horsemen II](#tech-spec_ops_horses_tech_2) |
| Horses III (`horse_equipment_3`) | Horses II (`horse_equipment_2`) | [Horsemen III](#tech-spec_ops_horses_tech_3) |

<a id="eq-heavy_infantry_equipment"></a>

### Infantry Armour (`heavy_infantry_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_heavy_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Infantry Armour (`heavy_infantry_equipment`) | — | — |
| Crowd Control Gear (`heavy_infantry_equipment_1`) | — | [Enforcers](#tech-heavy_infantry_tech_1) |
| Riot Control Gear (`heavy_infantry_equipment_2`) | Crowd Control Gear (`heavy_infantry_equipment_1`) | [Riot Control Gear](#tech-heavy_infantry_tech_4) |

<a id="eq-infantry_equipment"></a>

### Infantry Equipment (`infantry_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_infantry_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Infantry Equipment (`infantry_equipment`) | — | — |
| Basic Melee Weaponry (`melee_equipment_1`) | — | [Basic Melee Weaponry](#tech-melee_weaponry_tech_1) |
| Pipe Guns (`infantry_equipment_1`) | Basic Melee Weaponry (`melee_equipment_1`) | [Standard Weaponry](#tech-standard_weaponry_tech) |
| Slashing Melee Weaponry (`melee_equipment_2`) | Pipe Guns (`infantry_equipment_1`) | [Slashing Melee Weaponry](#tech-melee_weaponry_tech_2) |
| Basic Weaponry (`ballistic_equipment_1`) | Slashing Melee Weaponry (`melee_equipment_2`) | [Basic Ballistic Weaponry](#tech-ballistic_weaponry_tech_1) |
| Basic Laser Weaponry (`energy_equipment_1`) | Basic Weaponry (`ballistic_equipment_1`) | [Basic Energy Weaponry](#tech-energy_weaponry_tech_1) |
| Heavy Melee Weaponry (`melee_equipment_3`) | Basic Laser Weaponry (`energy_equipment_1`) | [Heavy Melee Weaponry](#tech-melee_weaponry_tech_3) |
| Common Weaponry (`ballistic_equipment_2`) | Heavy Melee Weaponry (`melee_equipment_3`) | [Common Ballistic Weaponry](#tech-ballistic_weaponry_tech_2) |
| Common Energy Weaponry (`energy_equipment_2`) | Common Weaponry (`ballistic_equipment_2`) | [Common Energy Weaponry](#tech-energy_weaponry_tech_2) |
| Powered Weaponry (`melee_equipment_4`) | Common Energy Weaponry (`energy_equipment_2`) | [Powered Melee Weaponry](#tech-melee_weaponry_tech_4) |
| Advanced Weaponry (`ballistic_equipment_3`) | Powered Weaponry (`melee_equipment_4`) | [Advanced Ballistic Weaponry](#tech-ballistic_weaponry_tech_3) |
| Advanced Energy Weaponry (`energy_equipment_3`) | Advanced Weaponry (`ballistic_equipment_3`) | [Advanced Energy Weaponry](#tech-energy_weaponry_tech_3) |
| Elite Weaponry (`ballistic_equipment_4`) | Advanced Energy Weaponry (`energy_equipment_3`) | [Elite Ballistic Weaponry](#tech-ballistic_weaponry_tech_4) |
| Pulse Energy Weaponry (`energy_equipment_4`) | Elite Weaponry (`ballistic_equipment_4`) | [Elite Energy Weaponry](#tech-energy_weaponry_tech_4) |
| Improvised Mass Driver (`gauss_equipment_1`) | Pulse Energy Weaponry (`energy_equipment_4`) | [Gauss Weaponry](#tech-gauss_weaponry_1) |
| M72 Gauss Rifle (`gauss_equipment_2`) | Improvised Mass Driver (`gauss_equipment_1`) | [Gauss Weaponry 2](#tech-gauss_weaponry_2) |
| Winchester P94 Plasma Rifle (`plasma_equipment_1`) | Pulse Energy Weaponry (`energy_equipment_4`) | [Plasma Weaponry](#tech-plasma_weaponry_1) |
| Winchester P94T Turbo Plasma Rifle (`plasma_equipment_2`) | Winchester P94 Plasma Rifle (`plasma_equipment_1`) | [Plasma Weaponry 2](#tech-plasma_weaponry_2) |

<a id="eq-ground_blimp_equipment"></a>

### Infantry Support Blimp (`ground_blimp_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_blimp_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Infantry Support Blimp (`ground_blimp_equipment`) | — | — |
| Infantry Support Blimp (`ground_blimp_equipment_1`) | — | [ground_blimp_tech_1](#tech-ground_blimp_tech_1) |
| Tactical Anti-Armour Blimp (`ground_blimp_equipment_2`) | Infantry Support Blimp (`ground_blimp_equipment_1`) | [ground_blimp_tech_2](#tech-ground_blimp_tech_2) |
| Flying Artillery Blimp (`ground_blimp_equipment_3`) | Tactical Anti-Armour Blimp (`ground_blimp_equipment_2`) | [ground_blimp_tech_3](#tech-ground_blimp_tech_3) |
| Battery Carrier (`ground_blimp_equipment_4`) | Flying Artillery Blimp (`ground_blimp_equipment_3`) | [ground_blimp_tech_4](#tech-ground_blimp_tech_4) |

<a id="eq-insect_equipment"></a>

### Insect Swarms (`insect_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_insect_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Insect Swarms (`insect_equipment`) | — | — |
| Insect Swarms (`insect_equipment_1`) | — | [Insect Swarming](#tech-insect_creature_unlock_tech) |
| Irradiated Insects (`insect_equipment_2`) | Insect Swarms (`insect_equipment_1`) | [Irradiated Radroaches](#tech-insects_intermediate_tech) |
| Giant Insects (`insect_equipment_3`) | Irradiated Insects (`insect_equipment_2`) | [Giant Cockroaches](#tech-insects_giant_tech) |

<a id="eq-leshy_equipment"></a>

### Leshy Offerings (`leshy_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_electorate_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Leshy Offerings (`leshy_equipment`) | — | — |
| Leshy Offerings (`leshy_equipment_1`) | — | [Offerings For The Leshy](#tech-leshy_unlock_tech)<br>[Spawn Of Leshy](#tech-leshy_baby_support_unlock_tech) |

<a id="eq-ship_hull_light"></a>

### Light Ship Hulls (`ship_hull_light`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/ship_hull_light.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Light Ship Hulls (`ship_hull_light`) | — | — |
| Light Canoe Hull (`ship_hull_light_1`) | — | [Light Hull 1](#tech-light_navy_hull_tech_1) |
| Light Cutter Hull (`ship_hull_light_2`) | Light Canoe Hull (`ship_hull_light_1`) | [Light Hull 2](#tech-light_navy_hull_tech_2) |
| Light Tug Boat Hull (`ship_hull_light_3`) | Light Canoe Hull (`ship_hull_light_1`) | [Light Hull 3](#tech-light_navy_hull_tech_3) |
| Light Patrol Boat Hull (`ship_hull_light_4`) | Light Canoe Hull (`ship_hull_light_1`) | [Light Hull 4](#tech-light_navy_hull_tech_4) |
| Light Torpedo Boat Hull (`ship_hull_light_5`) | Light Canoe Hull (`ship_hull_light_1`) | [Light Hull 5](#tech-light_navy_hull_tech_5) |

<a id="eq-cheap_blimp_equipment"></a>

### Light Zeppelin (`cheap_blimp_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_blimp_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Light Zeppelin (`cheap_blimp_equipment`) | — | — |
| Light Zeppelin (`cheap_blimp_equipment_1`) | — | [cheap_blimp_tech_1](#tech-cheap_blimp_tech_1) |
| Division Support Blimp (`cheap_blimp_equipment_2`) | Light Zeppelin (`cheap_blimp_equipment_1`) | [cheap_blimp_tech_2](#tech-cheap_blimp_tech_2) |
| Frontline Attacker (`cheap_blimp_equipment_3`) | Division Support Blimp (`cheap_blimp_equipment_2`) | [cheap_blimp_tech_3](#tech-cheap_blimp_tech_3) |
| Strategical Coverage Zeppelin (`cheap_blimp_equipment_4`) | Frontline Attacker (`cheap_blimp_equipment_3`) | [cheap_blimp_tech_4](#tech-cheap_blimp_tech_4) |

<a id="eq-long_strategic_bomber_equipment"></a>

### Long Range Bomber (`long_strategic_bomber_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_strategic_bomber_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Long Range Bomber (`long_strategic_bomber_equipment`) | — | — |
| Long Range Bomber (`long_strategic_bomber_equipment_2`) | R-plane Bomber (`strategic_bomber_equipment_1`) | [long_strat_bomber_tech_1](#tech-long_strat_bomber_tech_1) |
| Strike Jet Bomber (`long_strategic_bomber_equipment_3`) | Long Range Bomber (`long_strategic_bomber_equipment_2`) | [long_strat_bomber_tech_2](#tech-long_strat_bomber_tech_2) |
| Heartland Striker (`long_strategic_bomber_equipment_4`) | Strike Jet Bomber (`long_strategic_bomber_equipment_3`) | [long_strat_bomber_tech_3](#tech-long_strat_bomber_tech_3) |

<a id="eq-long_cas_equipment"></a>

### Long Range CAS Plane (`long_cas_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_cas_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Long Range CAS Plane (`long_cas_equipment`) | — | — |
| Light Attacker (`long_cas_equipment_2`) | Triplane Attacker (`cas_equipment_1`) | [long_cas_bomber_tech_1](#tech-long_cas_bomber_tech_1) |
| Deep Strike Ground Support (`long_cas_equipment_3`) | Light Attacker (`long_cas_equipment_2`) | [long_cas_bomber_tech_2](#tech-long_cas_bomber_tech_2) |
| DAS Interdictor (`long_cas_equipment_4`) | Deep Strike Ground Support (`long_cas_equipment_3`) | [long_cas_bomber_tech_3](#tech-long_cas_bomber_tech_3) |

<a id="eq-long_fighter_equipment"></a>

### Long Range Fighter (`long_fighter_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_fighter_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Long Range Fighter (`long_fighter_equipment`) | — | — |
| Monoplane Escort Fighter (`long_fighter_equipment_3`) | Glider (`fighter_equipment_1`) | [long_fighter_tech_1](#tech-long_fighter_tech_1) |
| Light Jetfighter (`long_fighter_equipment_4`) | Monoplane Escort Fighter (`long_fighter_equipment_3`) | [long_fighter_tech_2](#tech-long_fighter_tech_2) |
| Long-Range Superiority Fighter (`long_fighter_equipment_5`) | Light Jetfighter (`long_fighter_equipment_4`) | [long_fighter_tech_3](#tech-long_fighter_tech_3) |

<a id="eq-ship_hull_medium"></a>

### Medium Ship Hulls (`ship_hull_medium`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/ship_hull_medium.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Medium Ship Hulls (`ship_hull_medium`) | — | — |
| Medium Longboat Hull (`ship_hull_medium_1`) | — | [Medium Hull 1](#tech-medium_navy_hull_tech_1) |
| Medium Schooner Hull (`ship_hull_medium_2`) | Medium Longboat Hull (`ship_hull_medium_1`) | [Medium Hull 2](#tech-medium_navy_hull_tech_2) |
| Medium River Barge (`ship_hull_medium_3`) | Medium Schooner Hull (`ship_hull_medium_2`) | [Medium Hull 3](#tech-medium_navy_hull_tech_3) |
| Medium Combat Barge (`ship_hull_medium_4`) | Medium River Barge (`ship_hull_medium_3`) | [Medium Hull 4](#tech-medium_navy_hull_tech_4) |
| Medium Assault Craft (`ship_hull_medium_5`) | Medium Combat Barge (`ship_hull_medium_4`) | [Medium Hull 5](#tech-medium_navy_hull_tech_5) |
| Black Flag Frigate (`ship_hull_medium_brk_raiding`) | — | [brk_black_flag_ships_tech](#tech-brk_black_flag_ships_tech) |

<a id="eq-mininuke_equipment"></a>

### Mini-Nuke (`mininuke_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/special_equipments.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Mini-Nuke (`mininuke_equipment`) | — | — |
| Mini-Nuke (`mininuke_equipment_1`) | — | [Mini-nuke](#tech-mininuke_unlock_tech) |

<a id="eq-forward_firebase_equipment"></a>

### Mobile Fortifications (`forward_firebase_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/doc_doctrine_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Mobile Fortifications (`forward_firebase_equipment`) | — | — |
| Mobile Fortifications (`forward_firebase_equipment_1`) | — | [Mobile Fortifications](#tech-forward_fire_base_unlock_tech) |

<a id="eq-monster_equipment"></a>

### Monster Equipment (`monster_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_monster_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Monster Equipment (`monster_equipment`) | — | — |
| Gehennas (`gehenna_molech_equipment`) | — | [Colorado Mutant Support](#tech-gehenna_molech_tech) |

<a id="eq-chariot_equipment"></a>

### Motor Chariots (`chariot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/mot_chariot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Motor Chariots (`chariot_equipment`) | — | — |
| Motor Chariots (`chariot_equipment_1`) | — | [Motor Chariots](#tech-chariot_vehicle_tech) |

<a id="eq-motorized_equipment"></a>

### Motorized Vehicle (`motorized_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/mot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Motorized Vehicle (`motorized_equipment`) | — | — |
| Scrap Bicycle (`bike_equipment_1`) | — | [Bicycle](#tech-bike_tech_1) |
| Salvaged Motorcycle (`light_motorized_equipment_1`) | Scrap Bicycle (`bike_equipment_1`) | [Salvaged Motorcycle](#tech-light_motorized_equipment_vehicle_tech_1) |
| Salvaged Car (`light_motorized_equipment_2`) | Salvaged Motorcycle (`light_motorized_equipment_1`) | [Salvaged Car](#tech-light_motorized_equipment_vehicle_tech_2) |
| Wasteland Car (`light_motorized_equipment_3`) | Salvaged Car (`light_motorized_equipment_2`) | [Wasteland Car](#tech-light_motorized_equipment_vehicle_tech_3) |
| Military Car (`light_motorized_equipment_4`) | Wasteland Car (`light_motorized_equipment_3`) | [Military Car](#tech-light_motorized_equipment_vehicle_tech_4) |
| Scrap Truck (`heavy_motorized_equipment_1`) | Scrap Bicycle (`bike_equipment_1`) | [Scrap Truck](#tech-heavy_motorized_equipment_vehicle_tech_1) |
| Salvaged Truck (`heavy_motorized_equipment_2`) | Scrap Truck (`heavy_motorized_equipment_1`) | [Salvaged Truck](#tech-heavy_motorized_equipment_vehicle_tech_2) |
| Wasteland APC (`heavy_motorized_equipment_3`) | Salvaged Truck (`heavy_motorized_equipment_2`) | [Wasteland APC](#tech-heavy_motorized_equipment_vehicle_tech_3) |
| Great War APC (`heavy_motorized_equipment_4`) | Wasteland APC (`heavy_motorized_equipment_3`) | [Great War APC](#tech-heavy_motorized_equipment_vehicle_tech_4) |
| `bubblefish_heavy_motorized_equipment` | Great War APC (`heavy_motorized_equipment_4`) | — |

<a id="eq-nuclear_missile_equipment"></a>

### Nuclear Ballistic Missile (`nuclear_missile_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/nuclear_missiles_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Nuclear Ballistic Missile (`nuclear_missile_equipment`) | — | — |
| Nuclear Medium Range Ballistic Missile (`nuclear_missile_equipment_1`) | — | [Pre-War Nuclear Missile Launching](#tech-nuclear_missile_unlock_tech) |
| Intercontinental Nuclear Missile (`nuclear_missile_equipment_2`) | — | [Pre-War Nuclear Missile Launching](#tech-nuclear_missile_unlock_tech) |

<a id="eq-air_payload_equipment"></a>

### Payload Gliders (`air_payload_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_single_use.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Payload Gliders (`air_payload_equipment`) | — | — |
| Payload Gliders (`payload_glider_equipment_1`) | — | [Bomb Gliders](#tech-payload_glider_tech) |

<a id="eq-radio_equipment"></a>

### Portable Radios (`radio_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/doc_doctrine_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Portable Radios (`radio_equipment`) | — | — |
| Portable Radio (`radio_equipment_1`) | — | [Portable Radios](#tech-grunt_level_radio_unlock_tech) |

<a id="eq-power_armor_equipment"></a>

### Power Armour (`power_armor_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_power_armour_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Power Armour (`power_armor_equipment`) | — | — |
| Stripped Power Armour (`power_armor_equipment_0`) | — | [Stripped Power Armor](#tech-stripped_pa_tech) |
| Scavenged Power Armour (`power_armor_equipment_1`) | Stripped Power Armour (`power_armor_equipment_0`) | [Scavenged Power Armor](#tech-wasteland_pa_tech) |
| Wasteland Power Armor (`power_armor_equipment_2`) | Scavenged Power Armour (`power_armor_equipment_1`) | [Wasteland Power Armor](#tech-scav_pa_tech) |
| T-45d Power Armour (`power_armor_equipment_3`) | Wasteland Power Armor (`power_armor_equipment_2`) | [T-45d Power Armor](#tech-t45d_pa_tech) |
| T-45d Composite (`power_armor_equipment_3_light`) | T-45d Power Armour (`power_armor_equipment_3`) | [T-45d Composite](#tech-c_t45d_pa_tech) |
| T-60 Power Armour (`power_armor_equipment_4`) | T-45d Power Armour (`power_armor_equipment_3`) | [T-60 Power Armor](#tech-t60_pa_tech) |
| T-51b Power Armour (`power_armor_equipment_5`) | T-60 Power Armour (`power_armor_equipment_4`) | [T-51b Hardened Power Armour](#tech-t51b_pa_tech) |
| Vault-Tec Power Armour (`power_armor_equipment_tbh`) | Scavenged Power Armour (`power_armor_equipment_1`) | [Vault-Tec Power Armor](#tech-texas_brotherhood_pa_tech) |
| Advanced Technical Armour (`power_armor_equipment_midwest`) | T-45d Power Armour (`power_armor_equipment_3`) | [Advanced Technical Armour](#tech-midwest_pa_tech) |
| X-01 Power Armour (`enclave_power_armour_equipment_0`) | Wasteland Power Armor (`power_armor_equipment_2`) | [X-01 Power Armor](#tech-power_armour_enclave_0) |
| Advanced Power Armour MKII (`enclave_power_armour_equipment_1`) | X-01 Power Armour (`enclave_power_armour_equipment_0`) | [Advanced Power Armor MKII](#tech-power_armour_enclave_1) |
| Advanced Power Armour (`enclave_power_armour_equipment_2`) | Advanced Power Armour MKII (`enclave_power_armour_equipment_1`) | [Advanced Power Armor](#tech-power_armour_enclave_2) |
| Hellfire Power Armour (`enclave_power_armour_equipment_3`) | Advanced Power Armour (`enclave_power_armour_equipment_2`) | [Hellfire Power Armor](#tech-power_armour_enclave_3) |

<a id="eq-railway_gun_equipment"></a>

### `railway_gun_equipment`

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/railway_gun_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| `railway_gun_equipment` | — | — |
| Brahmin-Drawn Siege Engines (`railway_gun_equipment_1`) | — | [Brahmin-Drawn Siege Engines](#tech-railway_gun_unlock_tech) |
| Pack Mortar (`railway_gun_equipment_2`) | Brahmin-Drawn Siege Engines (`railway_gun_equipment_1`) | [Pack Mortar](#tech-railway_gun_tech_2) |
| Field Howitzer (`railway_gun_equipment_3`) | Pack Mortar (`railway_gun_equipment_2`) | [Field Howitzer](#tech-railway_gun_tech_3) |
| Nuclear Artillery (`railway_gun_equipment_4`) | Field Howitzer (`railway_gun_equipment_3`) | [railway_gun_tech_4](#tech-railway_gun_tech_4) |

<a id="eq-spotter_plane_equipment"></a>

### Recon Aircraft (`spotter_plane_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_scout_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Recon Aircraft (`spotter_plane_equipment`) | — | — |
| Recon Glider (`spotter_plane_equipment_1`) | — | [spotter_plane_equipment_tech_1](#tech-spotter_plane_equipment_tech_1) |
| Recon Plane (`spotter_plane_equipment_2`) | Recon Glider (`spotter_plane_equipment_1`) | [spotter_plane_equipment_tech_2](#tech-spotter_plane_equipment_tech_2) |
| Advanced Recon Plane (`spotter_plane_equipment_3`) | Recon Plane (`spotter_plane_equipment_2`) | [spotter_plane_equipment_tech_3](#tech-spotter_plane_equipment_tech_3) |

<a id="eq-security_robot_equipment"></a>

### Security Robots (`security_robot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_security_robot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Security Robots (`security_robot_equipment`) | — | — |
| RobCo PDQ-88b Securitron (`security_robot_securitron_equipment_1`) | — | [Securitron](#tech-robot_securitron_tech_1) |

<a id="eq-sentinel_command_slave_equipment"></a>

### Sentinel Command Slave (`sentinel_command_slave_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/special_equipments.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Sentinel Command Slave (`sentinel_command_slave_equipment`) | — | — |
| Sentinel Command Slave (`sentinel_command_slave_equipment_1`) | — | [Sentinel Combat System](#tech-sentinel_unit_tech) |

<a id="eq-ship_hull_heavy"></a>

### `ship_hull_heavy`

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/ship_hull_heavy.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| `ship_hull_heavy` | — | — |
| Heavy Trireme (`ship_hull_heavy_1`) | — | [Heavy Hull 1](#tech-heavy_navy_hull_tech_1) |
| Heavy Brig (`ship_hull_heavy_2`) | Heavy Trireme (`ship_hull_heavy_1`) | [Heavy Hull 2](#tech-heavy_navy_hull_tech_2) |
| Heavy Paddle Steamer (`ship_hull_heavy_3`) | Heavy Brig (`ship_hull_heavy_2`) | [Heavy Hull 3](#tech-heavy_navy_hull_tech_3) |
| Heavy Battle Barge (`ship_hull_heavy_4`) | Heavy Paddle Steamer (`ship_hull_heavy_3`) | [Heavy Hull 4](#tech-heavy_navy_hull_tech_4) |
| Heavy Floating Fortress (`ship_hull_heavy_5`) | Heavy Battle Barge (`ship_hull_heavy_4`) | [Heavy Hull 5](#tech-heavy_navy_hull_tech_5) |

<a id="eq-skate_equipment"></a>

### Skate Equipment (`skate_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_skate_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Skate Equipment (`skate_equipment`) | — | — |
| Roller Skates (`skate_equipment_1`) | — | [Roller Skates](#tech-skater_tech) |
| Rocket Skates (`skate_equipment_2`) | Roller Skates (`skate_equipment_1`) | [Rocket Skates](#tech-rocket_skater_tech) |

<a id="eq-spec_ops_equipment"></a>

### Special Forces Equipment (`spec_ops_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_spec_ops_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Special Forces Equipment (`spec_ops_equipment`) | — | — |
| Tribal Scout Kit (`spec_ops_equipment_1`) | — | [Special Forces Gear Tier 1](#tech-spec_ops_equipment_tech_1) |
| Pioneer Kit (`spec_ops_equipment_2`) | Tribal Scout Kit (`spec_ops_equipment_1`) | [Special Forces Gear Tier 2](#tech-spec_ops_equipment_tech_2) |
| Recon Team Kit (`spec_ops_equipment_3`) | Pioneer Kit (`spec_ops_equipment_2`) | [Special Forces Gear Tier 3](#tech-spec_ops_equipment_tech_3) |
| Special Forces Kit (`spec_ops_equipment_4`) | Recon Team Kit (`spec_ops_equipment_3`) | [Special Forces Gear Tier 4](#tech-spec_ops_equipment_tech_4) |
| Advanced Special Forces Kit (`spec_ops_equipment_5`) | Special Forces Kit (`spec_ops_equipment_4`) | [Special Forces Gear Tier 5](#tech-spec_ops_equipment_tech_5) |
| HERMES Armour Kit (`enclave_spec_ops_equipment_1`) | Advanced Special Forces Kit (`spec_ops_equipment_5`) | [Special Forces HERMES Armour](#tech-spec_ops_enclave_1) |

<a id="eq-dun_robot_equipment"></a>

### Steel Dame Parts (`dun_robot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_electorate_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Steel Dame Parts (`dun_robot_equipment`) | — | — |
| Steel Dame Parts (`dun_robot_equipment_1`) | — | [Steel Dame Upkeep](#tech-gloria_robot_unlock_tech) |

<a id="eq-super_heavy_robot_equipment"></a>

### Super-Heavy Robot (`super_heavy_robot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_super_heavy_robot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Super-Heavy Robot (`super_heavy_robot_equipment`) | — | — |
| Super-Heavy Quadrupeds (`super_heavy_robot_equipment_1`) | — | [Super-Heavy Quadrupeds](#tech-robot_pacification_bot_tech) |
| Super-Heavy Colossals (`super_heavy_robot_equipment_2`) | — | [Super-Heavy Colossals](#tech-robot_behemoth_robot_tech) |

<a id="eq-ship_hull_super_heavy"></a>

### Superheavy Refurbished Tanker (`ship_hull_super_heavy`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/ship_hull_super_heavy.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Superheavy Refurbished Tanker (`ship_hull_super_heavy`) | — | — |
| Superheavy Refurbished Tanker (`ship_hull_super_heavy_1`) | — | [Super Heavy Hull](#tech-super_heavy_navy_hull_tech_1) |
| Personal Floating Palace (`ship_hull_super_heavy_brk_palace`) | — | [brk_palace_ships_tech](#tech-brk_palace_ships_tech) |

<a id="eq-support_equipment"></a>

### Support Equipment (`support_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/inf_support_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Support Equipment (`support_equipment`) | — | — |
| Support Equipment (`support_equipment_1`) | — | [Support Equipment](#tech-support_weaponry) |

<a id="eq-support_robot_equipment"></a>

### Support Robot (`support_robot_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_support_robot_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Support Robot (`support_robot_equipment`) | — | — |
| Scrap-bot (`support_robot_scrap_equipment`) | — | [Automatons](#tech-robot_makeshift_automatons_tech) |
| Commercial Protectron (`support_robot_two_legs_equipment_1`) | Scrap-bot (`support_robot_scrap_equipment`) | [Commercial Protectron](#tech-robot_protectron_equipment_tech_1) |
| Police Protectron (`support_robot_two_legs_equipment_2`) | Commercial Protectron (`support_robot_two_legs_equipment_1`) | [Security Protectron](#tech-robot_protectron_equipment_tech_2) |
| RobCo Assaultron (`support_robot_two_legs_equipment_3`) | Police Protectron (`support_robot_two_legs_equipment_2`) | [Assaultron](#tech-robot_assaultron_equipment_tech_1) |
| RobCo Assaultron Mk2 (`support_robot_two_legs_equipment_4`) | RobCo Assaultron (`support_robot_two_legs_equipment_3`) | [Assaultron Mk2](#tech-robot_assaultron_equipment_tech_2) |
| Mister Handy (`support_robot_thruster_equipment_1`) | Scrap-bot (`support_robot_scrap_equipment`) | [Mr Handy](#tech-robot_handy_equipment_tech_1) |
| Mister Gutsy (`support_robot_thruster_equipment_2`) | Mister Handy (`support_robot_thruster_equipment_1`) | [Mr Gutsy](#tech-robot_handy_equipment_tech_2) |
| Mister Blasto (`support_robot_thruster_equipment_3`) | Mister Gutsy (`support_robot_thruster_equipment_2`) | [Mr Blasto](#tech-robot_handy_equipment_tech_3) |
| Mister Blasto Mk2 (`support_robot_thruster_equipment_4`) | Mister Blasto (`support_robot_thruster_equipment_3`) | [Mr Blasto Mk2](#tech-robot_handy_equipment_tech_4) |
| Scurry Salvager Bot (`support_robot_scurry_equipment`) | RobCo Assaultron Mk2 (`support_robot_two_legs_equipment_4`) | [Scurry Salvager Bot](#tech-robot_scurry_tech) |
| C-27 Humanoid Combat Platform (`support_robot_humanoid_equipment`) | RobCo Assaultron Mk2 (`support_robot_two_legs_equipment_4`) | [C-27 Humanoid Robot](#tech-robot_humanoid_tech) |

<a id="eq-air_blimp_equipment"></a>

### Tactical Air Coverage Blimp (`air_blimp_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_blimp_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Tactical Air Coverage Blimp (`air_blimp_equipment`) | — | — |
| Tactical Air Coverage Blimp (`air_blimp_equipment_1`) | — | [air_blimp_tech_1](#tech-air_blimp_tech_1) |
| CAS Interceptor (`air_blimp_equipment_2`) | Tactical Air Coverage Blimp (`air_blimp_equipment_1`) | [air_blimp_tech_2](#tech-air_blimp_tech_2) |
| Aerial Anti-Air Battery (`air_blimp_equipment_3`) | CAS Interceptor (`air_blimp_equipment_2`) | [air_blimp_tech_3](#tech-air_blimp_tech_3) |
| Air Superiority Zeppelin (`air_blimp_equipment_4`) | Aerial Anti-Air Battery (`air_blimp_equipment_3`) | [air_blimp_tech_4](#tech-air_blimp_tech_4) |

<a id="eq-tank_equipment"></a>

### Tank Equipment (`tank_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/arm_tank_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Tank Equipment (`tank_equipment`) | — | — |
| Improvised Tank (`tank_equipment_1`) | — | [Improvised Tank](#tech-tank_equipment_vehicle_tech_1) |
| Wasteland Tank (`tank_equipment_2`) | Improvised Tank (`tank_equipment_1`) | [Wasteland Tank](#tech-tank_equipment_vehicle_tech_2) |
| Battle Tank (`tank_equipment_3`) | Wasteland Tank (`tank_equipment_2`) | [Battle Tank](#tech-tank_equipment_vehicle_tech_3) |
| Great War Tank (`tank_equipment_4`) | Battle Tank (`tank_equipment_3`) | [Great War Tank](#tech-tank_equipment_vehicle_tech_4) |

<a id="eq-nav_strategic_bomber_equipment"></a>

### Torpedo Bomber (`nav_strategic_bomber_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/air_strategic_bomber_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| Torpedo Bomber (`nav_strategic_bomber_equipment`) | — | — |
| Torpedo Bomber (`nav_strategic_bomber_equipment_2`) | R-plane Bomber (`strategic_bomber_equipment_1`) | [nav_strat_bomber_tech_1](#tech-nav_strat_bomber_tech_1) |
| Naval Patroller (`nav_strategic_bomber_equipment_3`) | Torpedo Bomber (`nav_strategic_bomber_equipment_2`) | [nav_strat_bomber_tech_2](#tech-nav_strat_bomber_tech_2) |
| Nuclear Maritime Destructor (`nav_strategic_bomber_equipment_4`) | Naval Patroller (`nav_strategic_bomber_equipment_3`) | [nav_strat_bomber_tech_3](#tech-nav_strat_bomber_tech_3) |

<a id="eq-beast_creature_equipment"></a>

### War Beasts (`beast_creature_equipment`)

[Source definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/units/equipment/cre_beast_eq.txt>)

| Equipment definition | Parent | Direct equipment unlock |
| --- | --- | --- |
| War Beasts (`beast_creature_equipment`) | — | — |
| Radstags (`beast_creature_equipment_1`) | — | [Training War Beasts](#tech-war_beasts_first_form_tech) |
| Bighorners (`beast_creature_equipment_2`) | Radstags (`beast_creature_equipment_1`) | [Bighorners](#tech-war_beasts_intermediate_form_tech) |
| Yao Guai (`beast_creature_equipment_heavy`) | Bighorners (`beast_creature_equipment_2`) | [Yao Guai](#tech-war_beasts_heavy_form_tech) |
| Dusky Yao Guai (`beast_creature_equipment_dusky`) | Yao Guai (`beast_creature_equipment_heavy`) | [Dusky Yao Guai](#tech-war_beasts_dusky_form_tech) |
| Night Stalker (`beast_creature_equipment_stalker`) | Bighorners (`beast_creature_equipment_2`) | [Night Stalkers](#tech-war_beasts_stalker_form_tech) |
| Cloaked Night Stalker (`beast_creature_equipment_cloaked`) | Night Stalker (`beast_creature_equipment_stalker`) | [Cloaked Night Stalkers](#tech-war_beasts_cloaked_form_tech) |

## Ship modules

| Module | Slot category | Direct module unlock |
| --- | --- | --- |
| Light Wooden Hide (`light_ship_armour_module_1`) | `light_ship_armour_module` | [Wood Treatment](#tech-naval_armour_tech_1) |
| Medium Wooden Hide (`medium_ship_armour_module_1`) | `medium_ship_armour_module` | [Wood Treatment](#tech-naval_armour_tech_1) |
| Heavy Wooden Hide (`heavy_ship_armour_module_1`) | `heavy_ship_armour_module` | [Wood Treatment](#tech-naval_armour_tech_1) |
| Superheavy Wooden Hide (`super_heavy_ship_armour_module_1`) | `super_heavy_ship_armour_module` | [Wood Treatment](#tech-naval_armour_tech_1) |
| Light Ironclad Hide (`light_ship_armour_module_2`) | `light_ship_armour_module` | [Wrought Iron Manufacturing](#tech-naval_armour_tech_2) |
| Medium Ironclad Hide (`medium_ship_armour_module_2`) | `medium_ship_armour_module` | [Wrought Iron Manufacturing](#tech-naval_armour_tech_2) |
| Heavy Ironclad Hide (`heavy_ship_armour_module_2`) | `heavy_ship_armour_module` | [Wrought Iron Manufacturing](#tech-naval_armour_tech_2) |
| Superheavy Ironclad Hide (`super_heavy_ship_armour_module_2`) | `super_heavy_ship_armour_module` | [Wrought Iron Manufacturing](#tech-naval_armour_tech_2) |
| Light Steel Hide (`light_ship_armour_module_3`) | `light_ship_armour_module` | [Steel Layering](#tech-naval_armour_tech_3) |
| Medium Steel Hide (`medium_ship_armour_module_3`) | `medium_ship_armour_module` | [Steel Layering](#tech-naval_armour_tech_3) |
| Heavy Steel Hide (`heavy_ship_armour_module_3`) | `heavy_ship_armour_module` | [Steel Layering](#tech-naval_armour_tech_3) |
| Superheavy Steel Hide (`super_heavy_ship_armour_module_3`) | `super_heavy_ship_armour_module` | [Steel Layering](#tech-naval_armour_tech_3) |
| Light Reinforced Hide (`light_ship_armour_module_4`) | `light_ship_armour_module` | [Alloy Smelting](#tech-naval_armour_tech_4) |
| Medium Reinforced Hide (`medium_ship_armour_module_4`) | `medium_ship_armour_module` | [Alloy Smelting](#tech-naval_armour_tech_4) |
| Heavy Reinforced Hide (`heavy_ship_armour_module_4`) | `heavy_ship_armour_module` | [Alloy Smelting](#tech-naval_armour_tech_4) |
| Superheavy Reinforced Hide (`super_heavy_ship_armour_module_4`) | `super_heavy_ship_armour_module` | [Alloy Smelting](#tech-naval_armour_tech_4) |
| Light Composite Hide (`light_ship_armour_module_5`) | `light_ship_armour_module` | [Composite Plating](#tech-naval_armour_tech_5) |
| Medium Composite Hide (`medium_ship_armour_module_5`) | `medium_ship_armour_module` | [Composite Plating](#tech-naval_armour_tech_5) |
| Heavy Composite Hide (`heavy_ship_armour_module_5`) | `heavy_ship_armour_module` | [Composite Plating](#tech-naval_armour_tech_5) |
| Superheavy Composite Hide (`super_heavy_ship_armour_module_5`) | `super_heavy_ship_armour_module` | [Composite Plating](#tech-naval_armour_tech_5) |
| Word of Mouth (`ship_command_module_1`) | `ship_command_module` | [Light Hull 1](#tech-light_navy_hull_tech_1)<br>[Medium Hull 1](#tech-medium_navy_hull_tech_1)<br>[Heavy Hull 1](#tech-heavy_navy_hull_tech_1) |
| String Telephones (`ship_command_module_2`) | `ship_command_module` | [Ohm's Law](#tech-electronic_engineering) |
| Engine Order Telegraph (`ship_command_module_3`) | `ship_command_module` | [Resistor](#tech-electronic_engineering_1) |
| Intercom (`ship_command_module_4`) | `ship_command_module` | [Complicated Circuitry](#tech-electronic_engineering_4) |
| Interlinked Systems (`ship_command_module_5`) | `ship_command_module` | [Advanced Circuitry](#tech-electronic_engineering_6) |
| Messenger Seagulls (`ship_communications_module_1`) | `ship_communication_module` | [Combat Language](#tech-communication_engineering) |
| Signal Flags (`ship_communications_module_2`) | `ship_communication_module` | [Smoke Signals](#tech-communication_engineering_1) |
| Light Signals (`ship_communications_module_3`) | `ship_communication_module` | [Primitive Radio](#tech-communication_engineering_2) |
| Radio Communication (`ship_communications_module_4`) | `ship_communication_module` | [Radio](#tech-communication_engineering_3) |
| Visual Data Feeds (`ship_communications_module_5`) | `ship_communication_module` | [Digital Data Links](#tech-communication_engineering_5) |
| Seagull Scouts (`ship_detection_module_1`) | `ship_detection_module` | [Detection And Communication Training](#tech-naval_support_module_tech) |
| Long Range Optics (`ship_detection_module_2`) | `ship_detection_module` | [Long Range Optics](#tech-naval_detection_module_tech_2) |
| Radar Arrays (`ship_detection_module_3`) | `ship_detection_module` | [Radar Arrays](#tech-naval_detection_module_tech_3) |
| Advanced Radar Arrays (`ship_detection_module_4`) | `ship_detection_module` | [Advanced Radar Arrays](#tech-naval_detection_module_tech_4) |
| Detection Avoidance Kits (`ship_detection_module_5`) | `ship_detection_module` | [Detection Avoidance Kit](#tech-naval_detection_module_tech_5) |
| Oars (`light_ship_oars_module`) | `light_ship_engine` | [Seafaring](#tech-nautics_tech_1)<br>[Light Hull 1](#tech-light_navy_hull_tech_1) |
| Oars (`medium_ship_oars_module`) | `medium_ship_engine` | [Seafaring](#tech-nautics_tech_1)<br>[Medium Hull 1](#tech-medium_navy_hull_tech_1) |
| Oars (`heavy_ship_oars_module`) | `heavy_ship_engine` | [Seafaring](#tech-nautics_tech_1)<br>[Heavy Hull 1](#tech-heavy_navy_hull_tech_1) |
| Oars (`super_heavy_ship_oars_module`) | `super_heavy_ship_engine` | [Seafaring](#tech-nautics_tech_1) |
| Sails (`light_ship_sail_module`) | `light_ship_engine` | [Light Hull 2](#tech-light_navy_hull_tech_2) |
| Sails (`medium_ship_sail_module`) | `medium_ship_engine` | [Medium Hull 2](#tech-medium_navy_hull_tech_2) |
| Sails (`heavy_ship_sail_module`) | `heavy_ship_engine` | [Heavy Hull 2](#tech-heavy_navy_hull_tech_2) |
| Sails (`super_heavy_ship_sail_module`) | `super_heavy_ship_engine` | [Heavy Hull 2](#tech-heavy_navy_hull_tech_2) |
| Paddle Wheelers (`light_ship_paddle_module`) | `light_ship_engine` | [Light Hull 3](#tech-light_navy_hull_tech_3) |
| Paddle Wheelers (`medium_ship_paddle_module`) | `medium_ship_engine` | [Medium Hull 3](#tech-medium_navy_hull_tech_3) |
| Paddle Wheelers (`heavy_ship_paddle_module`) | `heavy_ship_engine` | [Heavy Hull 3](#tech-heavy_navy_hull_tech_3) |
| Paddle Wheelers (`super_heavy_ship_paddle_module`) | `super_heavy_ship_engine` | [Heavy Hull 3](#tech-heavy_navy_hull_tech_3) |
| Subsurface Propeller (`light_ship_propeller_module`) | `light_ship_engine` | [Light Hull 4](#tech-light_navy_hull_tech_4) |
| Subsurface Propeller (`medium_ship_propeller_module`) | `medium_ship_engine` | [Medium Hull 4](#tech-medium_navy_hull_tech_4) |
| Subsurface Propeller (`heavy_ship_propeller_module`) | `heavy_ship_engine` | [Heavy Hull 4](#tech-heavy_navy_hull_tech_4) |
| Subsurface Propeller (`super_heavy_ship_propeller_module`) | `super_heavy_ship_engine` | [Heavy Hull 4](#tech-heavy_navy_hull_tech_4) |
| Subsurface Hydrojet (`light_ship_hydrojet_module`) | `light_ship_engine` | [Light Hull 5](#tech-light_navy_hull_tech_5) |
| Subsurface Hydrojet (`medium_ship_hydrojet_module`) | `medium_ship_engine` | [Medium Hull 5](#tech-medium_navy_hull_tech_5) |
| Subsurface Hydrojet (`heavy_ship_hydrojet_module`) | `heavy_ship_engine` | [Heavy Hull 5](#tech-heavy_navy_hull_tech_5) |
| Subsurface Hydrojet (`super_heavy_ship_hydrojet_module`) | `super_heavy_ship_engine` | [Super Heavy Hull](#tech-super_heavy_navy_hull_tech_1) |
| Coach Gun Point Defence (`ship_pd_module_1`) | `ship_point_defense_module` | [Light Hull 1](#tech-light_navy_hull_tech_1)<br>[Medium Hull 1](#tech-medium_navy_hull_tech_1)<br>[Heavy Hull 1](#tech-heavy_navy_hull_tech_1) |
| HMG (`ship_pd_module_2`) | `ship_point_defense_module` | [Squad Automatic Weapon](#tech-fireteam_weaponry_tech) |
| Twin-mount HMG (`ship_pd_module_3`) | `ship_point_defense_module` | [Squad Automatic Weapon](#tech-fireteam_weaponry_tech) |
| Krautmower (`ship_pd_module_4`) | `ship_point_defense_module` | [AA Equipment T1](#tech-aa_fireteam_equipment_tech) |
| 20mm Autocannon (`ship_pd_module_5`) | `ship_point_defense_module` | [Proximity Munitions](#tech-aa_fireteam_tech) |
| 20mm Rotary Autocannon (`ship_pd_module_6`) | `ship_point_defense_module` | [AA Equipment T2](#tech-aa_fireteam_equipment_tech_2) |
| Point Defence Laser (`ship_pd_module_7`) | `ship_point_defense_module` | [Guided Munitions](#tech-aa_fireteam_tech_2) |
| Mine Equipment (`light_ship_mines_module`) | `light_ship_special_module` | [Naval Mine Manufacturing](#tech-naval_special_module_tech_2) |
| Mine Equipment (`medium_ship_mines_module`) | `medium_ship_special_module` | [Naval Mine Manufacturing](#tech-naval_special_module_tech_2) |
| Torpedo Launcher (`light_ship_torpedoes_module`) | `light_ship_special_module` | [Light Hull 5](#tech-light_navy_hull_tech_5) |
| Spec Ops Team (`ship_light_harpoon_module`) | `light_ship_special_module` | [Grappling Harpoon](#tech-grappling_harpoon_module_tech) |
| Boarding Party (`ship_medium_harpoon_module`) | `medium_ship_special_module` | [Grappling Harpoon](#tech-grappling_harpoon_module_tech) |
| Speedboat Assault Team (`ship_heavy_harpoon_module`) | `heavy_ship_special_module` | [Grappling Harpoon](#tech-grappling_harpoon_module_tech) |
| Dreadnought Boarding Team (`ship_super_heavy_harpoon_module`) | `super_heavy_ship_special_module` | [Grappling Harpoon](#tech-grappling_harpoon_module_tech) |
| Storage Compartment (`light_ship_storage_module_1`) | `light_ship_storage_module` | [Storage Compartment](#tech-naval_storage_module_tech_1) |
| Storage Compartment (`medium_ship_storage_module_1`) | `medium_ship_storage_module` | [Storage Compartment](#tech-naval_storage_module_tech_1) |
| Storage Compartment (`heavy_ship_storage_module_1`) | `heavy_ship_storage_module` | [Storage Compartment](#tech-naval_storage_module_tech_1) |
| Storage Compartment (`super_heavy_ship_storage_module_1`) | `super_heavy_ship_storage_module` | [Storage Compartment](#tech-naval_storage_module_tech_1) |
| Advanced Storage Compartment (`light_ship_storage_module_2`) | `light_ship_storage_module` | [Reinforced Storage](#tech-naval_storage_module_tech_2) |
| Advanced Storage Compartment (`medium_ship_storage_module_2`) | `medium_ship_storage_module` | [Reinforced Storage](#tech-naval_storage_module_tech_2) |
| Advanced Storage Compartment (`heavy_ship_storage_module_2`) | `heavy_ship_storage_module` | [Reinforced Storage](#tech-naval_storage_module_tech_2) |
| Advanced Storage Compartment (`super_heavy_ship_storage_module_2`) | `super_heavy_ship_storage_module` | [Reinforced Storage](#tech-naval_storage_module_tech_2) |
| Naval Ram (`light_ship_subsurface_module_1`) | `light_ship_subsurface_module` | [Naval Ram](#tech-naval_subsurface_module_tech_1) |
| Naval Ram (`medium_ship_subsurface_module_1`) | `medium_ship_subsurface_module` | [Naval Ram](#tech-naval_subsurface_module_tech_1) |
| Naval Ram (`heavy_ship_subsurface_module_1`) | `heavy_ship_subsurface_module` | [Naval Ram](#tech-naval_subsurface_module_tech_1) |
| Naval Ram (`super_heavy_ship_subsurface_module_1`) | `super_heavy_ship_subsurface_module` | [Naval Ram](#tech-naval_subsurface_module_tech_1) |
| Composite Ram (`light_ship_subsurface_module_2`) | `light_ship_subsurface_module` | [Composite Ram](#tech-naval_subsurface_module_tech_2) |
| Composite Ram (`medium_ship_subsurface_module_2`) | `medium_ship_subsurface_module` | [Composite Ram](#tech-naval_subsurface_module_tech_2) |
| Composite Ram (`heavy_ship_subsurface_module_2`) | `heavy_ship_subsurface_module` | [Composite Ram](#tech-naval_subsurface_module_tech_2) |
| Composite Ram (`super_heavy_ship_subsurface_module_2`) | `super_heavy_ship_subsurface_module` | [Composite Ram](#tech-naval_subsurface_module_tech_2) |
| Torpedoes (`light_ship_subsurface_module_3`) | `light_ship_subsurface_module` | [Torpedoes](#tech-naval_subsurface_module_tech_3) |
| Torpedoes (`medium_ship_subsurface_module_3`) | `medium_ship_subsurface_module` | [Torpedoes](#tech-naval_subsurface_module_tech_3) |
| Torpedoes (`heavy_ship_subsurface_module_3`) | `heavy_ship_subsurface_module` | [Torpedoes](#tech-naval_subsurface_module_tech_3) |
| Torpedoes (`super_heavy_ship_subsurface_module_3`) | `super_heavy_ship_subsurface_module` | [Torpedoes](#tech-naval_subsurface_module_tech_3) |
| Mounted Gun (`ship_light_mounted_gun_module`) | `light_ship_deck_weapon` | [Seafaring](#tech-nautics_tech_1)<br>[Light Hull 1](#tech-light_navy_hull_tech_1) |
| Naval Scorpion (`ship_light_weapon_module_1`) | `light_ship_deck_weapon` | [Scorpio](#tech-naval_light_weapon_module_tech_1) |
| 37mm Deck Gun (`ship_light_weapon_module_2`) | `light_ship_deck_weapon` | [37mm Deck Gun](#tech-naval_light_weapon_module_tech_2) |
| 37mm Twin Mount Gun (`ship_light_weapon_module_3`) | `light_ship_deck_weapon` | [37mm Twin Mount Gun](#tech-naval_light_weapon_module_tech_3) |
| Super Heavy RCW (`ship_light_weapon_module_4`) | `light_ship_deck_weapon` | [Super Heavy RCW](#tech-naval_light_weapon_module_tech_4) |
| Two Mounted Guns (`ship_medium_mounted_gun_module`) | `medium_ship_deck_weapon` | [Seafaring](#tech-nautics_tech_1)<br>[Medium Hull 1](#tech-medium_navy_hull_tech_1) |
| Naval Ballistae (`ship_medium_weapon_module_1`) | `medium_ship_deck_weapon` | [Ballistae](#tech-naval_medium_weapon_module_tech_1) |
| 57mm Deck Cannon (`ship_medium_weapon_module_2`) | `medium_ship_deck_weapon` | [57mm Deck Cannon](#tech-naval_medium_weapon_module_tech_2) |
| 57mm Revolver Cannon (`ship_medium_weapon_module_3`) | `medium_ship_deck_weapon` | [57mm Revolver Cannon](#tech-naval_medium_weapon_module_tech_3) |
| Plasma Discharger (`ship_medium_weapon_module_4`) | `medium_ship_deck_weapon` | [Plasma Discharger](#tech-naval_medium_weapon_module_tech_4) |
| Four Mounted Guns (`ship_heavy_mounted_gun_module`) | `heavy_ship_deck_weapon` | [Seafaring](#tech-nautics_tech_1)<br>[Heavy Hull 1](#tech-heavy_navy_hull_tech_1) |
| Naval Catapult (`ship_heavy_weapon_module_1`) | `heavy_ship_deck_weapon` | [Catapult](#tech-naval_heavy_weapon_module_tech_1) |
| 75mm Deck Cannon (`ship_heavy_weapon_module_2`) | `heavy_ship_deck_weapon` | [75mm Deck Cannon](#tech-naval_heavy_weapon_module_tech_2) |
| 75mm Revolver Cannon (`ship_heavy_weapon_module_3`) | `heavy_ship_deck_weapon` | [75mm Revolver Cannon](#tech-naval_heavy_weapon_module_tech_3) |
| Microwave Lance (`ship_heavy_weapon_module_4`) | `heavy_ship_deck_weapon` | [Microwave Lance](#tech-naval_heavy_weapon_module_tech_4) |
| Naval Trebuchet (`ship_super_heavy_weapon_module_1`) | `super_heavy_ship_deck_weapon` | — |
| 90mm Deck Cannon (`ship_super_heavy_weapon_module_2`) | `super_heavy_ship_deck_weapon` | — |
| 90mm Twin Cannon (`ship_super_heavy_weapon_module_3`) | `super_heavy_ship_deck_weapon` | [90mm Twin Cannon](#tech-naval_super_heavy_weapon_module_tech_3) |
| Railgun (`ship_super_heavy_weapon_module_4`) | `super_heavy_ship_deck_weapon` | [Railgun](#tech-naval_super_heavy_weapon_module_tech_4) |

OWB’s carrier special-project technology also enables the base-game `big_ship_deck_space` and `ship_hull_mega_carrier` definitions.

## Research nodes

These technologies grant division templates, unlock units, equipment or modules, or change a unit’s equipment demand. Incoming paths follow arrows drawn by OWB. The Dependencies column gives the separately declared requirements and their source values. Consult the linked script for additional country, DLC, reward and availability rules.

### [special_projects_tech](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/special_projects_tech.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-mega_ship_hull_carrier"></a>`mega_ship_hull_carrier` | — | — | — |

### [tech_air](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_air.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-glider_tech"></a>Glider (`glider_tech`) | — | Basic Air Tech (`air_tech_level_tribal`) · 1 | — |
| <a id="tech-fighter_tech_1"></a>Biplane Fighter (`fighter_tech_1`) | Motorized Flight (`aerodynamics_tech_1`)<br>Barrage Baloons (`air_chaff_tech`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Motorized Flight (`aerodynamics_tech_1`) · 1<br>Barrage Baloons (`air_chaff_tech`) · 1 | — |
| <a id="tech-fighter_tech_2"></a>Monoplane Fighter (`fighter_tech_2`) | Lightweight Metals (`aerodynamics_tech_2`)<br>Biplane Fighter (`fighter_tech_1`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Lightweight Metals (`aerodynamics_tech_2`) · 1<br>Biplane Fighter (`fighter_tech_1`) · 1 | — |
| <a id="tech-fighter_tech_3"></a>Jetfighter (`fighter_tech_3`) | Jet-engines (`aerodynamics_tech_4`)<br>Fuel Injection (`fighter_engine_tech`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Jet-engines (`aerodynamics_tech_4`) · 1<br>Monoplane Fighter (`fighter_tech_2`) · 1 | — |
| <a id="tech-fighter_tech_4"></a>Nuclear Jetfighter (`fighter_tech_4`) | Advanced Power Systems (`aerodynamics_tech_5`)<br>Jetfighter (`fighter_tech_3`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Advanced Power Systems (`aerodynamics_tech_5`) · 1<br>Jetfighter (`fighter_tech_3`) · 1 | — |
| <a id="tech-hev_fighter_tech_1"></a>`hev_fighter_tech_1` | — | — | — |
| <a id="tech-hev_fighter_tech_2"></a>`hev_fighter_tech_2` | — | — | — |
| <a id="tech-hev_fighter_tech_3"></a>`hev_fighter_tech_3` | — | — | — |
| <a id="tech-car_fighter_tech_1"></a>`car_fighter_tech_1` | — | — | — |
| <a id="tech-car_fighter_tech_2"></a>`car_fighter_tech_2` | — | — | — |
| <a id="tech-car_fighter_tech_3"></a>`car_fighter_tech_3` | — | — | — |
| <a id="tech-long_fighter_tech_1"></a>`long_fighter_tech_1` | — | — | — |
| <a id="tech-long_fighter_tech_2"></a>`long_fighter_tech_2` | — | — | — |
| <a id="tech-long_fighter_tech_3"></a>`long_fighter_tech_3` | — | — | — |
| <a id="tech-cas_bomber_tech_1"></a>Triplane Attacker (`cas_bomber_tech_1`) | Motorized Flight (`aerodynamics_tech_1`)<br>Bomb Gliders (`payload_glider_tech`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Motorized Flight (`aerodynamics_tech_1`) · 1 | — |
| <a id="tech-cas_bomber_tech_2"></a>Monoplane Attacker (`cas_bomber_tech_2`) | Lightweight Metals (`aerodynamics_tech_2`)<br>Triplane Attacker (`cas_bomber_tech_1`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Lightweight Metals (`aerodynamics_tech_2`) · 1<br>Triplane Attacker (`cas_bomber_tech_1`) · 1 | — |
| <a id="tech-cas_bomber_tech_3"></a>Jet-Attackplane (`cas_bomber_tech_3`) | Jet-engines (`aerodynamics_tech_4`)<br>Defensive Armament (`cas_defence_tech`)<br>Offensive Armament (`cas_offence_tech`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Jet-engines (`aerodynamics_tech_4`) · 1<br>Monoplane Attacker (`cas_bomber_tech_2`) · 1 | — |
| <a id="tech-cas_bomber_tech_4"></a>Nuclear Powered Attackplane (`cas_bomber_tech_4`) | Advanced Power Systems (`aerodynamics_tech_5`)<br>Jet-Attackplane (`cas_bomber_tech_3`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Advanced Power Systems (`aerodynamics_tech_5`) · 1<br>Jet-Attackplane (`cas_bomber_tech_3`) · 1 | — |
| <a id="tech-hev_cas_bomber_tech_1"></a>`hev_cas_bomber_tech_1` | — | — | — |
| <a id="tech-hev_cas_bomber_tech_2"></a>`hev_cas_bomber_tech_2` | — | — | — |
| <a id="tech-hev_cas_bomber_tech_3"></a>`hev_cas_bomber_tech_3` | — | — | — |
| <a id="tech-car_cas_bomber_tech_1"></a>`car_cas_bomber_tech_1` | — | — | — |
| <a id="tech-car_cas_bomber_tech_2"></a>`car_cas_bomber_tech_2` | — | — | — |
| <a id="tech-car_cas_bomber_tech_3"></a>`car_cas_bomber_tech_3` | — | — | — |
| <a id="tech-long_cas_bomber_tech_1"></a>`long_cas_bomber_tech_1` | — | — | — |
| <a id="tech-long_cas_bomber_tech_2"></a>`long_cas_bomber_tech_2` | — | — | — |
| <a id="tech-long_cas_bomber_tech_3"></a>`long_cas_bomber_tech_3` | — | — | — |
| <a id="tech-strat_bomber_tech_1"></a>R-Plane Bomber (`strat_bomber_tech_1`) | Motorized Flight (`aerodynamics_tech_1`)<br>Bomb Gliders (`payload_glider_tech`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Motorized Flight (`aerodynamics_tech_1`) · 1<br>Bomb Gliders (`payload_glider_tech`) · 1 | — |
| <a id="tech-strat_bomber_tech_2"></a>Rotary-Engine Bomber (`strat_bomber_tech_2`) | Engine Advancements (`aerodynamics_tech_3`)<br>Internal Bomb Mounts (`strat_internal_tech`)<br>External Bomb Mounts (`strat_external_tech`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Engine Advancements (`aerodynamics_tech_3`) · 1<br>R-Plane Bomber (`strat_bomber_tech_1`) · 1 | — |
| <a id="tech-strat_bomber_tech_3"></a>Jetbomber (`strat_bomber_tech_3`) | Jet-engines (`aerodynamics_tech_4`)<br>Rotary-Engine Bomber (`strat_bomber_tech_2`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Jet-engines (`aerodynamics_tech_4`) · 1<br>Rotary-Engine Bomber (`strat_bomber_tech_2`) · 1 | — |
| <a id="tech-strat_bomber_tech_4"></a>Nuclear Jetbomber (`strat_bomber_tech_4`) | Advanced Power Systems (`aerodynamics_tech_5`)<br>Jetbomber (`strat_bomber_tech_3`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Advanced Power Systems (`aerodynamics_tech_5`) · 1<br>Jetbomber (`strat_bomber_tech_3`) · 1 | — |
| <a id="tech-hev_strat_bomber_tech_1"></a>`hev_strat_bomber_tech_1` | — | — | — |
| <a id="tech-hev_strat_bomber_tech_2"></a>`hev_strat_bomber_tech_2` | — | — | — |
| <a id="tech-hev_strat_bomber_tech_3"></a>`hev_strat_bomber_tech_3` | — | — | — |
| <a id="tech-nav_strat_bomber_tech_1"></a>`nav_strat_bomber_tech_1` | — | — | — |
| <a id="tech-nav_strat_bomber_tech_2"></a>`nav_strat_bomber_tech_2` | — | — | — |
| <a id="tech-nav_strat_bomber_tech_3"></a>`nav_strat_bomber_tech_3` | — | — | — |
| <a id="tech-long_strat_bomber_tech_1"></a>`long_strat_bomber_tech_1` | — | — | — |
| <a id="tech-long_strat_bomber_tech_2"></a>`long_strat_bomber_tech_2` | — | — | — |
| <a id="tech-long_strat_bomber_tech_3"></a>`long_strat_bomber_tech_3` | — | — | — |
| <a id="tech-cargo_plane_tech_1"></a>Transport Glider (`cargo_plane_tech_1`) | Glider (`glider_tech`) | Basic Air Tech (`air_tech_level_tribal`) · 1<br>Glider (`glider_tech`) · 1 | — |
| <a id="tech-cargo_plane_tech_2"></a>Cargo Plane (`cargo_plane_tech_2`) | Engine Advancements (`aerodynamics_tech_3`)<br>Drop Tanks (`air_drop_tank_tech`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Engine Advancements (`aerodynamics_tech_3`) · 1<br>Transport Glider (`cargo_plane_tech_1`) · 1 | — |
| <a id="tech-cargo_plane_tech_3"></a>Dreamlifter (`cargo_plane_tech_3`) | Advanced Power Systems (`aerodynamics_tech_5`)<br>Aerial Refuling (`air_refuling_tech`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Advanced Power Systems (`aerodynamics_tech_5`) · 1<br>Cargo Plane (`cargo_plane_tech_2`) · 1 | — |
| <a id="tech-blimp_tech_1"></a>Combat Blimp (`blimp_tech_1`) | Lightweight Metals (`aerodynamics_tech_2`)<br>Inert Lifting Gas (`inert_blimp_tech`)<br>Lightweight Lifting Gas (`flamable_blimp_tech`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Lightweight Metals (`aerodynamics_tech_2`) · 1<br>Glider (`glider_tech`) · 1 | — |
| <a id="tech-blimp_tech_2"></a>Assault Blimp (`blimp_tech_2`) | Engine Advancements (`aerodynamics_tech_3`)<br>Combat Blimp (`blimp_tech_1`) | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Engine Advancements (`aerodynamics_tech_3`) · 1<br>Combat Blimp (`blimp_tech_1`) · 1 | — |
| <a id="tech-blimp_tech_3"></a>Flying Fortress (`blimp_tech_3`) | Advanced Power Systems (`aerodynamics_tech_5`)<br>Flying Armour (`air_armor_tech`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Advanced Power Systems (`aerodynamics_tech_5`) · 1<br>Flying Armour (`air_armor_tech`) · 1 | — |
| <a id="tech-blimp_tech_4"></a>Nuclear Superfortress (`blimp_tech_4`) | Fortress Protocol (`aerodynamics_tech_7`)<br>Flying Fortress (`blimp_tech_3`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Fortress Protocol (`aerodynamics_tech_7`) · 1<br>Flying Fortress (`blimp_tech_3`) · 1 | — |
| <a id="tech-cheap_blimp_tech_1"></a>`cheap_blimp_tech_1` | — | — | — |
| <a id="tech-cheap_blimp_tech_2"></a>`cheap_blimp_tech_2` | — | — | — |
| <a id="tech-cheap_blimp_tech_3"></a>`cheap_blimp_tech_3` | — | — | — |
| <a id="tech-cheap_blimp_tech_4"></a>`cheap_blimp_tech_4` | — | — | — |
| <a id="tech-ground_blimp_tech_1"></a>`ground_blimp_tech_1` | — | — | — |
| <a id="tech-ground_blimp_tech_2"></a>`ground_blimp_tech_2` | — | — | — |
| <a id="tech-ground_blimp_tech_3"></a>`ground_blimp_tech_3` | — | — | — |
| <a id="tech-ground_blimp_tech_4"></a>`ground_blimp_tech_4` | — | — | — |
| <a id="tech-air_blimp_tech_1"></a>`air_blimp_tech_1` | — | — | — |
| <a id="tech-air_blimp_tech_2"></a>`air_blimp_tech_2` | — | — | — |
| <a id="tech-air_blimp_tech_3"></a>`air_blimp_tech_3` | — | — | — |
| <a id="tech-air_blimp_tech_4"></a>`air_blimp_tech_4` | — | — | — |
| <a id="tech-air_chaff_tech"></a>Barrage Baloons (`air_chaff_tech`) | Glider (`glider_tech`) | Basic Air Tech (`air_tech_level_tribal`) · 1 | — |
| <a id="tech-payload_glider_tech"></a>Bomb Gliders (`payload_glider_tech`) | Glider (`glider_tech`) | Basic Air Tech (`air_tech_level_tribal`) · 1 | — |
| <a id="tech-high_fighter_tech"></a>Xian-85 Fighter (`high_fighter_tech`) | — | Xian Schematics (`high_fighter_unlock_tech`) · 1<br>Jet-engines (`aerodynamics_tech_4`) · 1 | — |
| <a id="tech-high_cas_tech"></a>Xian-85 Attackplane (`high_cas_tech`) | Xian-85 Fighter (`high_fighter_tech`) | Xian Schematics (`high_fighter_unlock_tech`) · 1<br>Jet-engines (`aerodynamics_tech_4`) · 1 | — |
| <a id="tech-vertibird_tech"></a>VB-01 Transport (`vertibird_tech`) | — | Intermediate Air Tech (`air_tech_level_settler`) · 1<br>Vertibird Schematics (`vertibird_unlock_tech`) · 1<br>Engine Advancements (`aerodynamics_tech_3`) · 1 | — |
| <a id="tech-vertibird_cas_tech"></a>VB-02 Gunship (`vertibird_cas_tech`) | VB-01 Transport (`vertibird_tech`) | Sophisticated Air Tech (`air_tech_level_scientific`) · 1<br>Vertibird Schematics (`vertibird_unlock_tech`) · 1<br>Engine Advancements (`aerodynamics_tech_3`) · 1 | — |
| <a id="tech-spotter_plane_equipment_tech_1"></a>`spotter_plane_equipment_tech_1` | — | — | — |
| <a id="tech-spotter_plane_equipment_tech_2"></a>`spotter_plane_equipment_tech_2` | — | — | — |
| <a id="tech-spotter_plane_equipment_tech_3"></a>`spotter_plane_equipment_tech_3` | — | Xian Schematics (`high_fighter_unlock_tech`) · 1<br>Jet-engines (`aerodynamics_tech_4`) · 1 | — |

### [tech_creatures](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_creatures.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-burrowing_beast_unlock_tech"></a>Burrowing Cohort (`burrowing_beast_unlock_tech`) | — | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Burrowing Creature Taming (`burrowing_tech_access_tech`) · 1 | — |
| <a id="tech-burrowing_beast_intermediate_form"></a>Rabid Mole Rats (`burrowing_beast_intermediate_form`) | Stone Breakers (`burrowing_beast_upgrade_tech_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-burrowing_beast_glowing_form"></a>Glowing Mole Rats (`burrowing_beast_glowing_form`) | Burrow Instinct (`burrowing_beast_upgrade_tech_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | Mole Rat Brood Mothers (`burrowing_beast_brood_form`) |
| <a id="tech-burrowing_beast_brood_form"></a>Mole Rat Brood Mothers (`burrowing_beast_brood_form`) | Burrow Instinct (`burrowing_beast_upgrade_tech_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | Glowing Mole Rats (`burrowing_beast_glowing_form`) |
| <a id="tech-insect_creature_unlock_tech"></a>Insect Swarming (`insect_creature_unlock_tech`) | — | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Insect Taming (`insect_tech_access_tech`) · 1 | — |
| <a id="tech-insects_intermediate_tech"></a>Irradiated Radroaches (`insects_intermediate_tech`) | Unified Direction (`insect_beast_upgrade_tech_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-insects_giant_tech"></a>Giant Cockroaches (`insects_giant_tech`) | Aggressive Behavior (`insect_beast_upgrade_tech_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | — |
| <a id="tech-amphibious_beast_unlock_tech"></a>Amphibious Creatures (`amphibious_beast_unlock_tech`) | — | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Amphibious Creature Taming (`amphibious_tech_access_tech`) · 1 | — |
| <a id="tech-amphibious_beast_intermediate_form"></a>Mirelurk Killclaws (`amphibious_beast_intermediate_form`) | Proper Feed (`amphibious_beast_upgrade_tech_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-amphibious_beast_armor_form"></a>Bloodrage Mirelurk (`amphibious_beast_armor_form`) | Metabolic Boost (`amphibious_beast_upgrade_tech_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | Mirelurk King (`amphibious_beast_king_form`) |
| <a id="tech-amphibious_beast_king_form"></a>Mirelurk King (`amphibious_beast_king_form`) | Metabolic Boost (`amphibious_beast_upgrade_tech_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | Bloodrage Mirelurk (`amphibious_beast_armor_form`) |
| <a id="tech-deathclaw_unlock_tech"></a>Young Deathclaws (`deathclaw_unlock_tech`) | — | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Deathclaw Hatching (`deathclaw_tech_access_tech`) · 1 | — |
| <a id="tech-deathclaw_infantry_unlock_tech"></a>Deathclaw Civilization (`deathclaw_infantry_unlock_tech`) | Young Deathclaws (`deathclaw_unlock_tech`) | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Deathclaw Nests (`deathclaw_civilization_access_tech`) · 1 | — |
| <a id="tech-deathclaw_creature_tech_2"></a>Deathclaws (`deathclaw_creature_tech_2`) | Vicious Claws (`deathclaw_upgrade_top_1`)<br>Mighty Horns (`deathclaw_upgrade_bottom_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-deathclaw_creature_tech_3"></a>Alpha Deathclaws (`deathclaw_creature_tech_3`) | Quadrupedal Charge (`deathclaw_upgrade_top_3`)<br>Thermoregulation (`deathclaw_upgrade_bottom_3`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | — |
| <a id="tech-deathclaw_special_forces_unlock_tech"></a>Alpha Deathclaws (`deathclaw_special_forces_unlock_tech`) | Young Deathclaws (`deathclaw_unlock_tech`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1<br>Alpha Led Packs (`deathclaw_alphas_access_tech`) · 1 | — |
| <a id="tech-deathclaw_special_forces_tech_3"></a>Legendary Deathclaws (`deathclaw_special_forces_tech_3`) | — | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | — |
| <a id="tech-feral_ghouls_unlock_tech"></a>Sheparding Ferals (`feral_ghouls_unlock_tech`) | — | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Feral Ghoul Guiding (`feral_tech_access_tech`) · 1 | — |
| <a id="tech-feral_ghouls_intermediate_form"></a>Feral Ghoul Roamers (`feral_ghouls_intermediate_form`) | Fearless Violence (`feral_ghouls_upgrade_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-feral_ghouls_armored_form"></a>Feral Ghoul Reavers (`feral_ghouls_armored_form`) | Endless Walk (`feral_ghouls_upgrade_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | Glowing Ones (`feral_ghouls_glowing_form`) |
| <a id="tech-feral_ghouls_glowing_form"></a>Glowing Ones (`feral_ghouls_glowing_form`) | Endless Walk (`feral_ghouls_upgrade_2`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | Feral Ghoul Reavers (`feral_ghouls_armored_form`) |
| <a id="tech-war_beasts_first_form_tech"></a>Training War Beasts (`war_beasts_first_form_tech`) | Taming Post-War Animals (`war_beasts_unlock_tech`) | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>War Beast Taming (`beast_tech_access_tech`) · 1 | — |
| <a id="tech-war_beasts_intermediate_form_tech"></a>Bighorners (`war_beasts_intermediate_form_tech`) | Strong Collars (`war_beasts_upgrade_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-war_beasts_heavy_form_tech"></a>Yao Guai (`war_beasts_heavy_form_tech`) | Desensitization Training (`war_beasts_upgrade_2`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | Night Stalkers (`war_beasts_stalker_form_tech`) |
| <a id="tech-war_beasts_dusky_form_tech"></a>Dusky Yao Guai (`war_beasts_dusky_form_tech`) | Family Dynamic (`war_beasts_upgrade_4`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | — |
| <a id="tech-war_beasts_stalker_form_tech"></a>Night Stalkers (`war_beasts_stalker_form_tech`) | Desensitization Training (`war_beasts_upgrade_2`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | Yao Guai (`war_beasts_heavy_form_tech`) |
| <a id="tech-war_beasts_cloaked_form_tech"></a>Cloaked Night Stalkers (`war_beasts_cloaked_form_tech`) | Potent Venom (`war_beasts_upgrade_6`) | Sophisticated Creatures Tech (`creatures_tech_level_scientific`) · 1 | — |
| <a id="tech-gecko_support_unlock_tech"></a>Gecko Husbandry (`gecko_support_unlock_tech`) | Taming Post-War Animals (`war_beasts_unlock_tech`) | Basic Creatures Tech (`creatures_tech_level_tribal`) · 1<br>Gecko Taming (`gecko_tech_access_tech`) · 1 | — |
| <a id="tech-gecko_support_golden_tech"></a>Golden Geckos (`gecko_support_golden_tech`) | Favor Strength (`gecko_support_upgrade_1`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | — |
| <a id="tech-gecko_support_fire_tech"></a>Fire Geckos (`gecko_support_fire_tech`) | Personal Handlers (`gecko_support_upgrade_2`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | Green Geckos (`gecko_support_green_tech`) |
| <a id="tech-gecko_support_green_tech"></a>Green Geckos (`gecko_support_green_tech`) | Personal Handlers (`gecko_support_upgrade_2`) | Intermediate Creatures Tech (`creatures_tech_level_settler`) · 1 | Fire Geckos (`gecko_support_fire_tech`) |

### [tech_engineering](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_engineering.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-electronic_engineering"></a>Ohm's Law (`electronic_engineering`) | — | Basic Electronics Tech (`electronics_tech_level_tribal`) · 1 | — |
| <a id="tech-electronic_engineering_1"></a>Resistor (`electronic_engineering_1`) | Ohm's Law (`electronic_engineering`) | Basic Electronics Tech (`electronics_tech_level_tribal`) · 1 | — |
| <a id="tech-electronic_engineering_4"></a>Complicated Circuitry (`electronic_engineering_4`) | Simple Circuitry (`electronic_engineering_3`) | Intermediate Electronics Tech (`electronics_tech_level_settler`) · 1 | — |
| <a id="tech-electronic_engineering_6"></a>Advanced Circuitry (`electronic_engineering_6`) | Miniaturized Circuitry (`electronic_engineering_5`) | Sophisticated Electronics Tech (`electronics_tech_level_scientific`) · 1 | — |
| <a id="tech-communication_engineering"></a>Combat Language (`communication_engineering`) | — | Basic Electronics Tech (`electronics_tech_level_tribal`) · 1 | — |
| <a id="tech-communication_engineering_1"></a>Smoke Signals (`communication_engineering_1`) | Combat Language (`communication_engineering`) | Basic Electronics Tech (`electronics_tech_level_tribal`) · 1 | — |
| <a id="tech-communication_engineering_2"></a>Primitive Radio (`communication_engineering_2`) | Smoke Signals (`communication_engineering_1`) | Vacuum Tubes (`electronic_engineering_2`) · 1<br>Basic Electronics Tech (`electronics_tech_level_tribal`) · 1 | — |
| <a id="tech-communication_engineering_3"></a>Radio (`communication_engineering_3`) | Primitive Radio (`communication_engineering_2`) | Intermediate Electronics Tech (`electronics_tech_level_settler`) · 1 | — |
| <a id="tech-communication_engineering_5"></a>Digital Data Links (`communication_engineering_5`) | Long Range Radio (`communication_engineering_4`) | Sophisticated Electronics Tech (`electronics_tech_level_scientific`) · 1 | — |

### [tech_fallout_land_doctrine](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_fallout_land_doctrine.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-advanced_cnc_focus_doctrine_2"></a>Information Relays (`advanced_cnc_focus_doctrine_2`) | Robotic Commander Proxies (`advanced_cnc_focus_doctrine`) | CnC-Bot (`robot_command_equipment_tech_1`) · 1 | — |
| <a id="tech-advanced_cnc_focus_doctrine_3"></a>Robust Network (`advanced_cnc_focus_doctrine_3`) | Information Relays (`advanced_cnc_focus_doctrine_2`) | CnC-Bot (`robot_command_equipment_tech_1`) · 1 | — |
| <a id="tech-grunt_level_radio_integration_doctrine_tech"></a>Soldier Level Radio Integration (`grunt_level_radio_integration_doctrine_tech`) | Anti-Armour Tactics (`concentration_of_firepower`) | — | — |

### [tech_hidden](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_hidden.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-dog_infantry_tech"></a>Warhound Platoon (`dog_infantry_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-ghoul_civilization"></a>Ghoul Civilization (`ghoul_civilization`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-ghoul_paratrooper_tech"></a>Ghoul Paratroopers (`ghoul_paratrooper_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-super_mutant_civilization"></a>Super Mutant Civilization (`super_mutant_civilization`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-super_mutant_aux_infantry_tech"></a>Super Mutant Auxilaries (`super_mutant_aux_infantry_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-super_mutant_nightkin_tech"></a>Nightkin (`super_mutant_nightkin_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1<br>Super Mutant Civilization (`super_mutant_civilization`) · 1 | — |
| <a id="tech-plant_support_tech"></a>Monstrous Plants (`plant_support_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-police_infantry_tech"></a>Lawkeeper Infantry (`police_infantry_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-knights_unlock_tech"></a>Brotherhood Knights (`knights_unlock_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-scribes_unlock_tech"></a>Field Scribes (`scribes_unlock_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-hq_elite_ops_unlock_tech"></a>Elite Ops HQ Security (`hq_elite_ops_unlock_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-sentinel_unit_tech"></a>Sentinel Combat System (`sentinel_unit_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-mininuke_unlock_tech"></a>Mini-nuke (`mininuke_unlock_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-artillery_ammo_unlock_tech"></a>Artillery Ammunition (`artillery_ammo_unlock_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-gehenna_molech_tech"></a>Colorado Mutant Support (`gehenna_molech_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-faerie_unlock_tech"></a>Faeries (`faerie_unlock_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-forward_fire_base_unlock_tech"></a>Mobile Fortifications (`forward_fire_base_unlock_tech`) | — | Not Researchable (`blocked_tech`) · 1<br>Squad Automatic Weapon (`fireteam_weaponry_tech`) · 1<br>Anti-tank Rifles (`anti_tank_equipment_tech_1`) · 1 | — |
| <a id="tech-grunt_level_radio_unlock_tech"></a>Portable Radios (`grunt_level_radio_unlock_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-bag_steelrangers"></a>Steel Rangers (`bag_steelrangers`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-combat_engineers_tech"></a>Engineering Legacy (`combat_engineers_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-ballistic_missile_unlock_tech"></a>Pre-War Ballistic Missile Launching (`ballistic_missile_unlock_tech`) | — | — | — |
| <a id="tech-nuclear_missile_unlock_tech"></a>Pre-War Nuclear Missile Launching (`nuclear_missile_unlock_tech`) | — | — | — |
| <a id="tech-alamo_defenders_unlock_tech"></a>`alamo_defenders_unlock_tech` | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-crusader_unit_tech_1"></a>Armored Crusaders (`crusader_unit_tech_1`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-drug_technology_coffee"></a>`drug_technology_coffee` | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-drug_technology_coffee_2"></a>Raider Roast Blend (`drug_technology_coffee_2`) | `drug_technology_coffee` | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-leshy_unlock_tech"></a>Offerings For The Leshy (`leshy_unlock_tech`) | — | — | — |
| <a id="tech-leshy_baby_support_unlock_tech"></a>Spawn Of Leshy (`leshy_baby_support_unlock_tech`) | — | — | — |
| <a id="tech-gloria_robot_unlock_tech"></a>Steel Dame Upkeep (`gloria_robot_unlock_tech`) | — | — | — |
| <a id="tech-warden_doggos_tech"></a>Total K-9 Integration (`warden_doggos_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-woo_power_armored_horses"></a>Power Armored Horses (`woo_power_armored_horses`) | — | Not Researchable (`blocked_tech`) · 1 | — |

### [tech_implant](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_implant.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-implant_militia_supply_tech"></a>Give Militia Implants (`implant_militia_supply_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-implant_enforcer_supply_tech"></a>Give Enforcers Implants (`implant_enforcer_supply_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-implant_infantry_supply_tech"></a>Give Infantry Implants (`implant_infantry_supply_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-implant_spec_ops_supply_tech"></a>Give Special Forces Implants (`implant_spec_ops_supply_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-implant_power_armour_supply_tech"></a>Give Power Armour Implants (`implant_power_armour_supply_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-implant_vehicles_supply_tech"></a>Give Vehicle Crews Implants (`implant_vehicles_supply_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-implant_shock_absorbers_equipment_tech"></a>Mark II Implant Kit (`implant_shock_absorbers_equipment_tech`) | Signal Translation (`implant_signal_translation_tech`)<br>Safety Regulations (`implant_safety_regulation_tech`) | Implant Access Technology (`implant_tech_access_tech`) · 1<br>Safety Regulations (`implant_safety_regulation_tech`) · 1<br>Signal Translation (`implant_signal_translation_tech`) · 1 | — |
| <a id="tech-implant_occulus_enhancers_equipment_tech"></a>Mark III Implant Kit (`implant_occulus_enhancers_equipment_tech`) | Medical Maintenance (`implant_medical_maintenance_tech`)<br>Enhanced Combat Stimulants (`implant_biochemical_combat_boosters_tech`) | Implant Access Technology (`implant_tech_access_tech`) · 1<br>Medical Maintenance (`implant_medical_maintenance_tech`) · 1<br>Enhanced Combat Stimulants (`implant_biochemical_combat_boosters_tech`) · 1 | — |
| <a id="tech-implant_subdermal_armour_equipment_tech"></a>Mark IV Implant Kit (`implant_subdermal_armour_equipment_tech`) | Respiratory Enhancer (`implant_adaptive_respiratory_enhancer_tech`)<br>Monocyte Breeder (`implant_monocyte_breeder_tech`) | Implant Access Technology (`implant_tech_access_tech`) · 1<br>Respiratory Enhancer (`implant_adaptive_respiratory_enhancer_tech`) · 1<br>Monocyte Breeder (`implant_monocyte_breeder_tech`) · 1 | — |
| <a id="tech-implant_advanced_cybernetic_warfare_module"></a>Mark V Implant Kit (`implant_advanced_cybernetic_warfare_module`) | Biochemical Mastery (`implant_biochemical_mastery_tech`) | Implant Access Technology (`implant_tech_access_tech`) · 1 | — |
| <a id="tech-implant_cybernetic_warform_tech"></a>Cybernetic Warform (`implant_cybernetic_warform_tech`) | Should We? (`implant_a_question_of_morals_tech`) | Implant Access Technology (`implant_tech_access_tech`) · 1<br>Regulation Override (`implant_safety_regulation_override_tech`) · 1<br>Killswitches (`implant_killswitch_tech`) · 1 | — |

### [tech_infantry](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_infantry.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-heavy_infantry_tech_1"></a>Enforcers (`heavy_infantry_tech_1`) | — | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | — |
| <a id="tech-heavy_infantry_tech_4"></a>Riot Control Gear (`heavy_infantry_tech_4`) | CqC Training (`heavy_infantry_tech_3`) | Intermediate Infantry Tech (`infantry_tech_level_settler`) · 1 | — |
| <a id="tech-standard_weaponry_tech"></a>Standard Weaponry (`standard_weaponry_tech`) | — | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | — |
| <a id="tech-energy_weaponry_tech_1"></a>Basic Energy Weaponry (`energy_weaponry_tech_1`) | Basic Ballistic Weaponry (`ballistic_weaponry_tech_1`) | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | Warrior Equipment (`warrior_equipment`) |
| <a id="tech-energy_weaponry_tech_2"></a>Common Energy Weaponry (`energy_weaponry_tech_2`) | Focusing Arrays (`energy_weapon_emitter_tech`) | Intermediate Infantry Tech (`infantry_tech_level_settler`) · 1 | — |
| <a id="tech-energy_weaponry_tech_3"></a>Advanced Energy Weaponry (`energy_weaponry_tech_3`) | Overcharged Ammunition (`overcharged_ammunition`) | Sophisticated Infantry Tech (`infantry_tech_level_scientific`) · 1 | — |
| <a id="tech-energy_weaponry_tech_4"></a>Elite Energy Weaponry (`energy_weaponry_tech_4`) | Custom Built Capacitors (`custom_built_capacitors`) | Sophisticated Infantry Tech (`infantry_tech_level_scientific`) · 1 | — |
| <a id="tech-ballistic_weaponry_tech_1"></a>Basic Ballistic Weaponry (`ballistic_weaponry_tech_1`) | Standard Weaponry (`standard_weaponry_tech`) | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | Slashing Melee Weaponry (`melee_weaponry_tech_2`) |
| <a id="tech-ballistic_weaponry_tech_2"></a>Common Ballistic Weaponry (`ballistic_weaponry_tech_2`) | Warrior Equipment (`warrior_equipment`) | Intermediate Infantry Tech (`infantry_tech_level_settler`) · 1 | Simplified Designs (`warrior_melee_tech`) |
| <a id="tech-ballistic_weaponry_tech_3"></a>Advanced Ballistic Weaponry (`ballistic_weaponry_tech_3`) | Basic Infantry Equipment (`basic_infantry_equipment`) | Sophisticated Infantry Tech (`infantry_tech_level_scientific`) · 1 | — |
| <a id="tech-ballistic_weaponry_tech_4"></a>Elite Ballistic Weaponry (`ballistic_weaponry_tech_4`) | Prewar Infantry Kit (`prewar_infantry_kit`) | Sophisticated Infantry Tech (`infantry_tech_level_scientific`) · 1 | — |
| <a id="tech-melee_weaponry_tech_1"></a>Basic Melee Weaponry (`melee_weaponry_tech_1`) | — | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | — |
| <a id="tech-melee_weaponry_tech_2"></a>Slashing Melee Weaponry (`melee_weaponry_tech_2`) | Basic Melee Weaponry (`melee_weaponry_tech_1`) | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | Basic Ballistic Weaponry (`ballistic_weaponry_tech_1`) |
| <a id="tech-melee_weaponry_tech_3"></a>Heavy Melee Weaponry (`melee_weaponry_tech_3`) | Slashing Melee Weaponry (`melee_weaponry_tech_2`) | Basic Infantry Tech (`infantry_tech_level_tribal`) · 1 | — |
| <a id="tech-melee_weaponry_tech_4"></a>Powered Melee Weaponry (`melee_weaponry_tech_4`) | Simplified Designs (`warrior_melee_tech`) | Intermediate Infantry Tech (`infantry_tech_level_settler`) · 1 | — |
| <a id="tech-spec_ops_equipment_tech_1"></a>Special Forces Gear Tier 1 (`spec_ops_equipment_tech_1`) | — | Basic Special Forces Tech (`special_forces_tech_level_tribal`) · 1 | — |
| <a id="tech-spec_ops_equipment_tech_2"></a>Special Forces Gear Tier 2 (`spec_ops_equipment_tech_2`) | Special Forces Gear Tier 1 (`spec_ops_equipment_tech_1`) | Basic Special Forces Tech (`special_forces_tech_level_tribal`) · 1 | — |
| <a id="tech-spec_ops_equipment_tech_3"></a>Special Forces Gear Tier 3 (`spec_ops_equipment_tech_3`) | Armor Hardening (`hardening_armour_tech`) | Intermediate Special Forces Tech (`special_forces_tech_level_settler`) · 1 | — |
| <a id="tech-spec_ops_equipment_tech_4"></a>Special Forces Gear Tier 4 (`spec_ops_equipment_tech_4`) | Ballistic Fibres (`ballistic_fibre_tech`) | Intermediate Special Forces Tech (`special_forces_tech_level_settler`) · 1 | — |
| <a id="tech-spec_ops_equipment_tech_5"></a>Special Forces Gear Tier 5 (`spec_ops_equipment_tech_5`) | Special Forces Gear Tier 4 (`spec_ops_equipment_tech_4`) | Sophisticated Special Forces Tech (`special_forces_tech_level_scientific`) · 1 | — |
| <a id="tech-stripped_pa_tech"></a>Stripped Power Armor (`stripped_pa_tech`) | Special Forces Gear Tier 1 (`spec_ops_equipment_tech_1`) | Basic Power Armour Tech (`power_armour_tech_level_tribal`) · 1 | — |
| <a id="tech-wasteland_pa_tech"></a>Scavenged Power Armor (`wasteland_pa_tech`) | Power Armor Frame Hardening (`weight_support_frame_pa_tech_2`) | Intermediate Power Armour Tech (`power_armour_tech_level_settler`) · 1 | — |
| <a id="tech-scav_pa_tech"></a>Wasteland Power Armor (`scav_pa_tech`) | Simple Servos (`simple_servo_tech`) | Intermediate Power Armour Tech (`power_armour_tech_level_settler`) · 1 | — |
| <a id="tech-t45d_pa_tech"></a>T-45d Power Armor (`t45d_pa_tech`) | Advanced Servos (`advanced_servo_tech`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1 | — |
| <a id="tech-c_t45d_pa_tech"></a>T-45d Composite (`c_t45d_pa_tech`) | T-45d Power Armor (`t45d_pa_tech`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1 | — |
| <a id="tech-t60_pa_tech"></a>T-60 Power Armor (`t60_pa_tech`) | High Pressure Hydraulics (`high_pressure_hydraulics_tech`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1 | — |
| <a id="tech-t51b_pa_tech"></a>T-51b Hardened Power Armour (`t51b_pa_tech`) | Jetpacks (`jetpacks_pa_tech`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1 | — |
| <a id="tech-spec_ops_horses_tech"></a>Horsemen (`spec_ops_horses_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1<br>Special Forces Gear Tier 1 (`spec_ops_equipment_tech_1`) · 1 | — |
| <a id="tech-spec_ops_horses_tech_2"></a>Horsemen II (`spec_ops_horses_tech_2`) | Horsemen (`spec_ops_horses_tech`) | Horsemen (`spec_ops_horses_tech`) · 1 | — |
| <a id="tech-spec_ops_horses_tech_3"></a>Horsemen III (`spec_ops_horses_tech_3`) | Horsemen II (`spec_ops_horses_tech_2`) | Horsemen II (`spec_ops_horses_tech_2`) · 1 | — |
| <a id="tech-gauss_weaponry_1"></a>Gauss Weaponry (`gauss_weaponry_1`) | — | Intermediate Infantry Tech (`infantry_tech_level_settler`) · 1<br>Gauss Weaponry Schematics (`gauss_unlock_tech`) · 1 | — |
| <a id="tech-gauss_weaponry_2"></a>Gauss Weaponry 2 (`gauss_weaponry_2`) | Gauss Weaponry (`gauss_weaponry_1`) | Sophisticated Infantry Tech (`infantry_tech_level_scientific`) · 1<br>Gauss Weaponry Schematics (`gauss_unlock_tech`) · 1 | — |
| <a id="tech-plasma_weaponry_1"></a>Plasma Weaponry (`plasma_weaponry_1`) | — | Intermediate Infantry Tech (`infantry_tech_level_settler`) · 1<br>Plasma Weaponry Schematics (`plasma_unlock_tech`) · 1 | — |
| <a id="tech-plasma_weaponry_2"></a>Plasma Weaponry 2 (`plasma_weaponry_2`) | Plasma Weaponry (`plasma_weaponry_1`) | Sophisticated Infantry Tech (`infantry_tech_level_scientific`) · 1<br>Plasma Weaponry Schematics (`plasma_unlock_tech`) · 1 | — |
| <a id="tech-spec_ops_enclave_1"></a>Special Forces HERMES Armour (`spec_ops_enclave_1`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-power_armour_enclave_0"></a>X-01 Power Armor (`power_armour_enclave_0`) | — | Intermediate Power Armour Tech (`power_armour_tech_level_settler`) · 1<br>Simple Servos (`simple_servo_tech`) · 1<br>X-01 Power Armour Schematics (`x01_unlock_tech`) · 1 | — |
| <a id="tech-power_armour_enclave_1"></a>Advanced Power Armor MKII (`power_armour_enclave_1`) | X-01 Power Armor (`power_armour_enclave_0`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1<br>Advanced Servos (`advanced_servo_tech`) · 1<br>Advanced Power Armour Schematics (`enclave_pa_unlock_tech`) · 1 | — |
| <a id="tech-power_armour_enclave_2"></a>Advanced Power Armor (`power_armour_enclave_2`) | Advanced Power Armor MKII (`power_armour_enclave_1`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1<br>High Pressure Hydraulics (`high_pressure_hydraulics_tech`) · 1<br>Advanced Power Armour Schematics (`enclave_pa_unlock_tech`) · 1 | — |
| <a id="tech-power_armour_enclave_3"></a>Hellfire Power Armor (`power_armour_enclave_3`) | Advanced Power Armor (`power_armour_enclave_2`) | Sophisticated Power Armour Tech (`power_armour_tech_level_scientific`) · 1<br>Jetpacks (`jetpacks_pa_tech`) · 1<br>Advanced Power Armour Schematics (`enclave_pa_unlock_tech`) · 1 | — |
| <a id="tech-texas_brotherhood_pa_tech"></a>Vault-Tec Power Armor (`texas_brotherhood_pa_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-midwest_pa_tech"></a>Advanced Technical Armour (`midwest_pa_tech`) | — | Advanced Technical Armour Schematics (`midwest_pa_unlock_tech`) · 1<br>Simple Servos (`simple_servo_tech`) · 1 | — |
| <a id="tech-skater_tech"></a>Roller Skates (`skater_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1 | — |
| <a id="tech-rocket_skater_tech"></a>Rocket Skates (`rocket_skater_tech`) | Roller Skates (`skater_tech`) | Roller Skates (`skater_tech`) · 1 | — |
| <a id="tech-super_mutant_behemoth"></a>Super Mutant Behemoth (`super_mutant_behemoth`) | — | Not Researchable (`blocked_unit_tech`) · 1<br>Super Mutant Civilization (`super_mutant_civilization`) · 1 | — |

### [tech_naval](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_naval.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-nautics_tech_1"></a>Seafaring (`nautics_tech_1`) | — | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-light_navy_hull_tech_1"></a>Light Hull 1 (`light_navy_hull_tech_1`) | Seafaring (`nautics_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-light_navy_hull_tech_2"></a>Light Hull 2 (`light_navy_hull_tech_2`) | Light Hull 1 (`light_navy_hull_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-light_navy_hull_tech_3"></a>Light Hull 3 (`light_navy_hull_tech_3`) | Light Hull 2 (`light_navy_hull_tech_2`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-light_navy_hull_tech_4"></a>Light Hull 4 (`light_navy_hull_tech_4`) | Light Hull 3 (`light_navy_hull_tech_3`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-light_navy_hull_tech_5"></a>Light Hull 5 (`light_navy_hull_tech_5`) | Light Hull 4 (`light_navy_hull_tech_4`) | Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-medium_navy_hull_tech_1"></a>Medium Hull 1 (`medium_navy_hull_tech_1`) | Seafaring (`nautics_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-medium_navy_hull_tech_2"></a>Medium Hull 2 (`medium_navy_hull_tech_2`) | Medium Hull 1 (`medium_navy_hull_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-medium_navy_hull_tech_3"></a>Medium Hull 3 (`medium_navy_hull_tech_3`) | Medium Hull 2 (`medium_navy_hull_tech_2`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-medium_navy_hull_tech_4"></a>Medium Hull 4 (`medium_navy_hull_tech_4`) | Medium Hull 3 (`medium_navy_hull_tech_3`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-medium_navy_hull_tech_5"></a>Medium Hull 5 (`medium_navy_hull_tech_5`) | Medium Hull 4 (`medium_navy_hull_tech_4`) | Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-heavy_navy_hull_tech_1"></a>Heavy Hull 1 (`heavy_navy_hull_tech_1`) | Seafaring (`nautics_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-heavy_navy_hull_tech_2"></a>Heavy Hull 2 (`heavy_navy_hull_tech_2`) | Heavy Hull 1 (`heavy_navy_hull_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-heavy_navy_hull_tech_3"></a>Heavy Hull 3 (`heavy_navy_hull_tech_3`) | Heavy Hull 2 (`heavy_navy_hull_tech_2`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-heavy_navy_hull_tech_4"></a>Heavy Hull 4 (`heavy_navy_hull_tech_4`) | Heavy Hull 3 (`heavy_navy_hull_tech_3`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-heavy_navy_hull_tech_5"></a>Heavy Hull 5 (`heavy_navy_hull_tech_5`) | Heavy Hull 4 (`heavy_navy_hull_tech_4`) | Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-super_heavy_navy_hull_tech_1"></a>Super Heavy Hull (`super_heavy_navy_hull_tech_1`) | Wonders Of The Past (`naval_wonders_of_the_past_tech`) | Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_invasion_support_tech_1"></a>Landing Specialists (`naval_invasion_support_tech_1`) | Armed Crafts (`naval_invasion_tech_2`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1<br>Support Equipment (`support_weaponry`) · 1 | — |
| <a id="tech-brk_black_flag_ships_tech"></a>`brk_black_flag_ships_tech` | — | Not Researchable (`blocked_unit_tech`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-brk_palace_ships_tech"></a>`brk_palace_ships_tech` | — | Not Researchable (`blocked_unit_tech`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |

### [tech_naval_modules](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_naval_modules.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-naval_support_module_tech"></a>Detection And Communication Training (`naval_support_module_tech`) | Naval-Specific Manufacturing (`naval_module_tech`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1<br>Seafaring (`nautics_tech_1`) · 1 | — |
| <a id="tech-naval_subsurface_module_tech_1"></a>Naval Ram (`naval_subsurface_module_tech_1`) | Naval-Specific Manufacturing (`naval_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_subsurface_module_tech_2"></a>Composite Ram (`naval_subsurface_module_tech_2`) | Naval Ram (`naval_subsurface_module_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_subsurface_module_tech_3"></a>Torpedoes (`naval_subsurface_module_tech_3`) | Spar Torpedo (`naval_subsurface_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_light_weapon_module_tech_1"></a>Scorpio (`naval_light_weapon_module_tech_1`) | Naval-Specific Manufacturing (`naval_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_light_weapon_module_tech_2"></a>37mm Deck Gun (`naval_light_weapon_module_tech_2`) | Scorpio (`naval_light_weapon_module_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_light_weapon_module_tech_3"></a>37mm Twin Mount Gun (`naval_light_weapon_module_tech_3`) | Alloy Casing (`naval_light_weapon_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_light_weapon_module_tech_4"></a>Super Heavy RCW (`naval_light_weapon_module_tech_4`) | Chain Gun Mechanism (`naval_light_weapon_tech_3`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_medium_weapon_module_tech_1"></a>Ballistae (`naval_medium_weapon_module_tech_1`) | Naval-Specific Manufacturing (`naval_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_medium_weapon_module_tech_2"></a>57mm Deck Cannon (`naval_medium_weapon_module_tech_2`) | Ballistae (`naval_medium_weapon_module_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_medium_weapon_module_tech_3"></a>57mm Revolver Cannon (`naval_medium_weapon_module_tech_3`) | Spring Buffer Mechanism (`naval_medium_weapon_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_medium_weapon_module_tech_4"></a>Plasma Discharger (`naval_medium_weapon_module_tech_4`) | Plasma Warhead (`naval_medium_weapon_tech_3`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_heavy_weapon_module_tech_1"></a>Catapult (`naval_heavy_weapon_module_tech_1`) | Naval-Specific Manufacturing (`naval_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_heavy_weapon_module_tech_2"></a>75mm Deck Cannon (`naval_heavy_weapon_module_tech_2`) | Catapult (`naval_heavy_weapon_module_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_heavy_weapon_module_tech_3"></a>75mm Revolver Cannon (`naval_heavy_weapon_module_tech_3`) | Depth Fuze (`naval_heavy_weapon_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_heavy_weapon_module_tech_4"></a>Microwave Lance (`naval_heavy_weapon_module_tech_4`) | Superheated Projectile (`naval_heavy_weapon_tech_3`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_super_heavy_weapon_module_tech_3"></a>90mm Twin Cannon (`naval_super_heavy_weapon_module_tech_3`) | Depth Fuze (`naval_heavy_weapon_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_super_heavy_weapon_module_tech_4"></a>Railgun (`naval_super_heavy_weapon_module_tech_4`) | Experimental Velocity Booster (`naval_super_heavy_weapon_tech_3`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-grappling_harpoon_module_tech"></a>Grappling Harpoon (`grappling_harpoon_module_tech`) | Naval-Specific Manufacturing (`naval_module_tech`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_special_module_tech_2"></a>Naval Mine Manufacturing (`naval_special_module_tech_2`) | Grappling Harpoon (`grappling_harpoon_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_armour_tech_1"></a>Wood Treatment (`naval_armour_tech_1`) | Naval-Specific Manufacturing (`naval_module_tech`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_armour_tech_2"></a>Wrought Iron Manufacturing (`naval_armour_tech_2`) | Wood Treatment (`naval_armour_tech_1`) | Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_armour_tech_3"></a>Steel Layering (`naval_armour_tech_3`) | Wrought Iron Manufacturing (`naval_armour_tech_2`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_armour_tech_4"></a>Alloy Smelting (`naval_armour_tech_4`) | Steel Layering (`naval_armour_tech_3`) | Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_armour_tech_5"></a>Composite Plating (`naval_armour_tech_5`) | Alloy Smelting (`naval_armour_tech_4`) | Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_detection_module_tech_2"></a>Long Range Optics (`naval_detection_module_tech_2`) | Detection And Communication Training (`naval_support_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_detection_module_tech_3"></a>Radar Arrays (`naval_detection_module_tech_3`) | Optic Filters (`naval_detection_tech_1`) | Seafaring (`nautics_tech_1`) · 1<br>Intermediate Naval Tech (`naval_tech_level_settler`) · 1 | — |
| <a id="tech-naval_detection_module_tech_4"></a>Advanced Radar Arrays (`naval_detection_module_tech_4`) | Radar Arrays (`naval_detection_module_tech_3`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_detection_module_tech_5"></a>Detection Avoidance Kit (`naval_detection_module_tech_5`) | Advanced Radar Arrays (`naval_detection_module_tech_4`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |
| <a id="tech-naval_storage_module_tech_1"></a>Storage Compartment (`naval_storage_module_tech_1`) | Detection And Communication Training (`naval_support_module_tech`) | Seafaring (`nautics_tech_1`) · 1<br>Basic Naval Tech (`naval_tech_level_tribal`) · 1 | — |
| <a id="tech-naval_storage_module_tech_2"></a>Reinforced Storage (`naval_storage_module_tech_2`) | Automated Fire Prevention System (`naval_fire_protection_tech_3`) | Seafaring (`nautics_tech_1`) · 1<br>Sophisticated Naval Tech (`naval_tech_level_scientific`) · 1 | — |

### [tech_robotics](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_robotics.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-robot_makeshift_automatons_tech"></a>Automatons (`robot_makeshift_automatons_tech`) | — | Basic Robotics Tech (`robotics_tech_level_tribal`) · 1 | — |
| <a id="tech-robot_protectron_equipment_tech_1"></a>Commercial Protectron (`robot_protectron_equipment_tech_1`) | Fission Batteries (`robot_fission_batteries_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | Mr Handy (`robot_handy_equipment_tech_1`) |
| <a id="tech-robot_handy_equipment_tech_1"></a>Mr Handy (`robot_handy_equipment_tech_1`) | Fission Batteries (`robot_fission_batteries_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | Commercial Protectron (`robot_protectron_equipment_tech_1`) |
| <a id="tech-robot_protectron_equipment_tech_2"></a>Security Protectron (`robot_protectron_equipment_tech_2`) | Armour Hardening (`robot_armour_hardening_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | Mr Gutsy (`robot_handy_equipment_tech_2`) |
| <a id="tech-robot_handy_equipment_tech_2"></a>Mr Gutsy (`robot_handy_equipment_tech_2`) | Armour Hardening (`robot_armour_hardening_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | Security Protectron (`robot_protectron_equipment_tech_2`) |
| <a id="tech-robot_lifter_equipment_tech"></a>Heavy Lifter Bot (`robot_lifter_equipment_tech`) | Armour Hardening (`robot_armour_hardening_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | — |
| <a id="tech-robot_assaultron_equipment_tech_1"></a>Assaultron (`robot_assaultron_equipment_tech_1`) | Precision Motors (`robot_precision_motor_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | Mr Blasto (`robot_handy_equipment_tech_3`) |
| <a id="tech-robot_handy_equipment_tech_3"></a>Mr Blasto (`robot_handy_equipment_tech_3`) | Precision Motors (`robot_precision_motor_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | Assaultron (`robot_assaultron_equipment_tech_1`) |
| <a id="tech-robot_sentry_bot_equipment_tech_1"></a>Sentry Bot (`robot_sentry_bot_equipment_tech_1`) | Cooling Systems (`robot_cooling_systems_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | — |
| <a id="tech-robot_assaultron_equipment_tech_2"></a>Assaultron Mk2 (`robot_assaultron_equipment_tech_2`) | Advanced Power Systems (`robot_advanced_power_systems_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | Mr Blasto Mk2 (`robot_handy_equipment_tech_4`) |
| <a id="tech-robot_handy_equipment_tech_4"></a>Mr Blasto Mk2 (`robot_handy_equipment_tech_4`) | Advanced Power Systems (`robot_advanced_power_systems_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | Assaultron Mk2 (`robot_assaultron_equipment_tech_2`) |
| <a id="tech-robot_sentry_bot_equipment_tech_2"></a>Sentry Bot Mk2 (`robot_sentry_bot_equipment_tech_2`) | Military Hardware (`robot_military_hardware_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | — |
| <a id="tech-robot_command_equipment_tech_1"></a>CnC-Bot (`robot_command_equipment_tech_1`) | Fission Batteries (`robot_fission_batteries_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | — |
| <a id="tech-robot_command_equipment_tech_2"></a>Eyebot (`robot_command_equipment_tech_2`) | Thruster Engines (`robot_miniature_thruster_tech`) | Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | — |
| <a id="tech-robot_command_equipment_tech_3"></a>Robobrain (`robot_command_equipment_tech_3`) | Impact Resistant Chassis (`robot_impact_resistant_chassi_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | — |
| <a id="tech-robot_securitron_tech_1"></a>Securitron (`robot_securitron_tech_1`) | — | Not Researchable (`blocked_unit_tech`) · 1<br>Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | — |
| <a id="tech-robot_scurry_tech"></a>Scurry Salvager Bot (`robot_scurry_tech`) | — | Precision Motors (`robot_precision_motor_tech`) · 1<br>Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1<br>Scurry Robot Schematics (`scurry_robot_unlock_tech`) · 1 | — |
| <a id="tech-robot_humanoid_tech"></a>C-27 Humanoid Robot (`robot_humanoid_tech`) | — | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1<br>C-27 Schematics (`humanoid_robot_unlock_tech`) · 1<br>Advanced Power Systems (`robot_advanced_power_systems_tech`) · 1 | — |
| <a id="tech-robot_pacification_bot_tech"></a>Super-Heavy Quadrupeds (`robot_pacification_bot_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1<br>Intermediate Robotics Tech (`robotics_tech_level_settler`) · 1 | — |
| <a id="tech-robot_behemoth_robot_tech"></a>Super-Heavy Colossals (`robot_behemoth_robot_tech`) | Super-Heavy Quadrupeds (`robot_pacification_bot_tech`) | Sophisticated Robotics Tech (`robotics_tech_level_scientific`) · 1 | — |

### [tech_support](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_support.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-support_weaponry"></a>Support Equipment (`support_weaponry`) | — | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-fireteam_weaponry_tech"></a>Squad Automatic Weapon (`fireteam_weaponry_tech`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-ballistic_fireteam_weaponry_tech_2"></a>Light Machine Gun (`ballistic_fireteam_weaponry_tech_2`) | Squad Automatic Weapon (`fireteam_weaponry_tech`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | Heavy RCW (`energy_fireteam_weaponry_tech_2`) |
| <a id="tech-ballistic_fireteam_weaponry_tech_3"></a>Heavy Machine Gun (`ballistic_fireteam_weaponry_tech_3`) | High Caliber Ammunition (`ballistic_fireteam_high_caliber_tech`)<br>Low Caliber Ammunition (`ballistic_fireteam_low_caliber_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-ballistic_fireteam_weaponry_tech_4"></a>Minigun (`ballistic_fireteam_weaponry_tech_4`) | Lightweight Mantle (`ballistic_fireteam_cooling_jacket_tech`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-energy_fireteam_weaponry_tech_2"></a>Heavy RCW (`energy_fireteam_weaponry_tech_2`) | Squad Automatic Weapon (`fireteam_weaponry_tech`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | Light Machine Gun (`ballistic_fireteam_weaponry_tech_2`) |
| <a id="tech-energy_fireteam_weaponry_tech_3"></a>Gatling Laser (`energy_fireteam_weaponry_tech_3`) | Refined Focus Lenses (`energy_fireteam_focus_lens_tech`)<br>Heat Resistant Lenses (`energy_fireteam_heat_lens_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-energy_fireteam_weaponry_tech_4"></a>Tesla Cannon (`energy_fireteam_weaponry_tech_4`) | Nitrogen Cooling (`energy_fireteam_cooling_jacket_tech`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-aa_fireteam_equipment_tech"></a>AA Equipment T1 (`aa_fireteam_equipment_tech`) | Squad Automatic Weapon (`fireteam_weaponry_tech`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-aa_fireteam_tech"></a>Proximity Munitions (`aa_fireteam_tech`) | AA Equipment T1 (`aa_fireteam_equipment_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-aa_fireteam_equipment_tech_2"></a>AA Equipment T2 (`aa_fireteam_equipment_tech_2`) | Proximity Munitions (`aa_fireteam_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-aa_fireteam_tech_2"></a>Guided Munitions (`aa_fireteam_tech_2`) | AA Equipment T2 (`aa_fireteam_equipment_tech_2`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-demolitions_weaponry_tech"></a>Dynamite (`demolitions_weaponry_tech`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-flamer_demolitions_weaponry_tech_2"></a>Flamers (`flamer_demolitions_weaponry_tech_2`) | Dynamite (`demolitions_weaponry_tech`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | Frag Grenades (`explosive_demolitions_weaponry_tech_2`) |
| <a id="tech-flamer_demolitions_weaponry_tech_3"></a>Incinerator (`flamer_demolitions_weaponry_tech_3`) | High Pressure (`flamer_demolitions_high_pressure_tech`)<br>Sustained Pressure (`flamer_demolitions_sustained_pressure_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-flamer_demolitions_weaponry_tech_4"></a>Heavy Incinerator (`flamer_demolitions_weaponry_tech_4`) | Cooling Jacket (`flamer_demolitions_cooling_jacket_tech`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-explosive_demolitions_weaponry_tech_2"></a>Frag Grenades (`explosive_demolitions_weaponry_tech_2`) | Dynamite (`demolitions_weaponry_tech`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | Flamers (`flamer_demolitions_weaponry_tech_2`) |
| <a id="tech-explosive_demolitions_weaponry_tech_3"></a>Grenade Rifle (`explosive_demolitions_weaponry_tech_3`) | Operational Security (`explosive_demolitions_operational_security_tech`)<br>Volatile Explosives (`explosive_demolitions_volatility_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-explosive_demolitions_weaponry_tech_4"></a>Grenade Machine-Gun (`explosive_demolitions_weaponry_tech_4`) | Propulsion Charge Advancements (`explosive_demolitions_propulsion_charge_tech`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-dog_equipment_tech_1"></a>Trained Mongrel (`dog_equipment_tech_1`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-dog_equipment_tech_2"></a>Trained Dog (`dog_equipment_tech_2`) | Training Programs (`dog_tech_1`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-dog_equipment_tech_3"></a>Cyberdog (`dog_equipment_tech_3`) | Cybernetic Enhancements (`dog_tech_3`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-anti_tank_equipment_tech_1"></a>Anti-tank Rifles (`anti_tank_equipment_tech_1`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-anti_tank_equipment_tech_2"></a>Rocket Launchers (`anti_tank_equipment_tech_2`) | Focus Fire (`anti_tank_tech_1`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-anti_tank_equipment_tech_3"></a>Missile Launchers (`anti_tank_equipment_tech_3`) | Vital Point Targeting (`anti_tank_tech_2`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |
| <a id="tech-med_company_tech_1"></a>Healing Powder (`med_company_tech_1`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-recon_company_tech_1"></a>Reconnaissance Companies (`recon_company_tech_1`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-logistics_company_tech_1"></a>Logistics Companies (`logistics_company_tech_1`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-maintenance_company_tech_1"></a>Maintenance Companies (`maintenance_company_tech_1`) | Support Equipment (`support_weaponry`) | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-fireteam_elite_weaponry_tech"></a>Shoulder Mounted Machine Gun (`fireteam_elite_weaponry_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-demolitions_elite_weaponry_tech"></a>Red Glare Rocket Launcher (`demolitions_elite_weaponry_tech`) | — | Not Researchable (`blocked_tech`) · 1 | — |
| <a id="tech-railway_gun_unlock_tech"></a>Brahmin-Drawn Siege Engines (`railway_gun_unlock_tech`) | — | Basic Support Tech (`support_tech_level_tribal`) · 1 | — |
| <a id="tech-railway_gun_tech_2"></a>Pack Mortar (`railway_gun_tech_2`) | Brahmin-Drawn Siege Engines (`railway_gun_unlock_tech`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-railway_gun_tech_3"></a>Field Howitzer (`railway_gun_tech_3`) | Pack Mortar (`railway_gun_tech_2`) | Intermediate Support Tech (`support_tech_level_settler`) · 1 | — |
| <a id="tech-railway_gun_tech_4"></a>`railway_gun_tech_4` | Field Howitzer (`railway_gun_tech_3`) | Sophisticated Support Tech (`support_tech_level_scientific`) · 1 | — |

### [tech_vehicle](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_vehicle.txt>)

| Research node | Incoming paths | Dependencies | Exclusive alternatives |
| --- | --- | --- | --- |
| <a id="tech-basic_supply_transport_tech"></a>Basic Caravan Carts (`basic_supply_transport_tech`) | — | — | — |
| <a id="tech-armored_supply_transport_tech"></a>Armored Supply Caravans (`armored_supply_transport_tech`) | Organized Logistics (`basic_supply_upgrade_tech_1`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | — |
| <a id="tech-trains_supply_transport_tech"></a>Train Caravan Equipment (`trains_supply_transport_tech`) | Improved Storage Solutions (`basic_supply_upgrade_tech_2`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | — |
| <a id="tech-bike_tech_1"></a>Bicycle (`bike_tech_1`) | — | Basic Vehicle Tech (`vehicles_tech_level_tribal`) · 1 | — |
| <a id="tech-mobile_logistics_vehicle_tech"></a>Mobile Logistical Company (`mobile_logistics_vehicle_tech`) | Bicycle (`bike_tech_1`) | Basic Vehicle Tech (`vehicles_tech_level_tribal`) · 1<br>Logistics Companies (`logistics_company_tech_1`) · 1 | — |
| <a id="tech-mobile_recon_vehicle_tech"></a>Mobile Reconnaissance Corps (`mobile_recon_vehicle_tech`) | Bicycle (`bike_tech_1`) | Basic Vehicle Tech (`vehicles_tech_level_tribal`) · 1<br>Reconnaissance Companies (`recon_company_tech_1`) · 1 | — |
| <a id="tech-mobile_medical_vehicle_tech"></a>Mobile Paramedic Teams (`mobile_medical_vehicle_tech`) | Bicycle (`bike_tech_1`) | Basic Vehicle Tech (`vehicles_tech_level_tribal`) · 1<br>Healing Powder (`med_company_tech_1`) · 1 | — |
| <a id="tech-mobile_maintenance_vehicle_tech"></a>Mobile Maintenance Crews (`mobile_maintenance_vehicle_tech`) | Bicycle (`bike_tech_1`) | Basic Vehicle Tech (`vehicles_tech_level_tribal`) · 1<br>Maintenance Companies (`maintenance_company_tech_1`) · 1 | — |
| <a id="tech-motorisation_vehicle_tech"></a>Motorisation (`motorisation_vehicle_tech`) | Bicycle (`bike_tech_1`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | — |
| <a id="tech-light_motorized_equipment_vehicle_tech_1"></a>Salvaged Motorcycle (`light_motorized_equipment_vehicle_tech_1`) | Motorisation (`motorisation_vehicle_tech`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | Scrap Truck (`heavy_motorized_equipment_vehicle_tech_1`) |
| <a id="tech-heavy_motorized_equipment_vehicle_tech_1"></a>Scrap Truck (`heavy_motorized_equipment_vehicle_tech_1`) | Motorisation (`motorisation_vehicle_tech`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | Salvaged Motorcycle (`light_motorized_equipment_vehicle_tech_1`) |
| <a id="tech-mobile_weapons_vehicle_tech"></a>Mobile Assault Weaponry (`mobile_weapons_vehicle_tech`) | Salvaged Motorcycle (`light_motorized_equipment_vehicle_tech_1`)<br>Scrap Truck (`heavy_motorized_equipment_vehicle_tech_1`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | — |
| <a id="tech-light_motorized_equipment_vehicle_tech_2"></a>Salvaged Car (`light_motorized_equipment_vehicle_tech_2`) | Mobile Assault Weaponry (`mobile_weapons_vehicle_tech`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | Salvaged Truck (`heavy_motorized_equipment_vehicle_tech_2`) |
| <a id="tech-heavy_motorized_equipment_vehicle_tech_2"></a>Salvaged Truck (`heavy_motorized_equipment_vehicle_tech_2`) | Mobile Assault Weaponry (`mobile_weapons_vehicle_tech`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | Salvaged Car (`light_motorized_equipment_vehicle_tech_2`) |
| <a id="tech-light_motorized_equipment_vehicle_tech_3"></a>Wasteland Car (`light_motorized_equipment_vehicle_tech_3`) | Engine Overclocking (`fuel_booster_vehicle_tech`)<br>Gun Ports (`extra_gunports_vehicle_tech`) | Sophisticated Vehicle Tech (`vehicles_tech_level_scientific`) · 1 | Wasteland APC (`heavy_motorized_equipment_vehicle_tech_3`) |
| <a id="tech-heavy_motorized_equipment_vehicle_tech_3"></a>Wasteland APC (`heavy_motorized_equipment_vehicle_tech_3`) | Gun Ports (`extra_gunports_vehicle_tech`)<br>Protected Storage (`extra_plating_vehicle_tech`) | Sophisticated Vehicle Tech (`vehicles_tech_level_scientific`) · 1 | Wasteland Car (`light_motorized_equipment_vehicle_tech_3`) |
| <a id="tech-light_motorized_equipment_vehicle_tech_4"></a>Military Car (`light_motorized_equipment_vehicle_tech_4`) | Advanced Fuels (`solar_power_vehicle_tech`) | Sophisticated Vehicle Tech (`vehicles_tech_level_scientific`) · 1 | — |
| <a id="tech-heavy_motorized_equipment_vehicle_tech_4"></a>Great War APC (`heavy_motorized_equipment_vehicle_tech_4`) | Vacuum Sealing (`vaccum_sealing_vehicle_tech`) | Sophisticated Vehicle Tech (`vehicles_tech_level_scientific`) · 1 | — |
| <a id="tech-tank_equipment_vehicle_tech_1"></a>Improvised Tank (`tank_equipment_vehicle_tech_1`) | Simple Tracks (`tracks_vehicle_tech_1`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | — |
| <a id="tech-tank_equipment_vehicle_tech_2"></a>Wasteland Tank (`tank_equipment_vehicle_tech_2`) | Return Rollers (`tracks_vehicle_tech_2`) | Intermediate Vehicle Tech (`vehicles_tech_level_settler`) · 1 | — |
| <a id="tech-tank_equipment_vehicle_tech_3"></a>Battle Tank (`tank_equipment_vehicle_tech_3`) | Improved Turrets (`turret_vehicle_tech`) | Sophisticated Vehicle Tech (`vehicles_tech_level_scientific`) · 1 | — |
| <a id="tech-tank_equipment_vehicle_tech_4"></a>Great War Tank (`tank_equipment_vehicle_tech_4`) | Reinforced Armor Plates (`aps_vehicle_tech`) | Sophisticated Vehicle Tech (`vehicles_tech_level_scientific`) · 1 | — |
| <a id="tech-chariot_vehicle_tech"></a>Motor Chariots (`chariot_vehicle_tech`) | — | Not Researchable (`blocked_unit_tech`) · 1<br>Basic Vehicle Tech (`vehicles_tech_level_tribal`) · 1 | — |
