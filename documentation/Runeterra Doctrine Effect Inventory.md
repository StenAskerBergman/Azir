# Runeterra doctrine effect inventory

Current production effects from `common/technologies/rt_land_doctrine.txt`, captured 2 December 2026. Values are HOI4 script values: `0.05` means +5% for a factor. Tactic unlocks are listed by ID. This is an implementation inventory, not a balance approval.

| Technology ID | Current buff or tactic unlock |
| --- | --- |
| `rt_elite_army` | enable_tactic = tactic_planned_attack; enable_tactic = tactic_elastic_defense; planning_speed = 0.10; category_army: max_organisation = 5 |
| `rt_elite_officer_schools` | experience_loss_factor = -0.10; category_army: defense = 0.05 |
| `rt_elite_drilled_formations` | army_org_factor = 0.05; category_all_infantry: breakthrough = 0.05 |
| `rt_elite_champion_vanguard` | enable_tactic = tactic_breakthrough; category_front_line: soft_attack = 0.05; category_front_line: breakthrough = 0.05 |
| `rt_elite_decisive_strikes` | max_planning = 0.05; category_army: soft_attack = 0.05 |
| `rt_elite_relentless_pursuit` | org_loss_when_moving = -0.10; category_army: maximum_speed = 0.05 |
| `rt_elite_fortified_lines` | dig_in_speed_factor = 0.25; max_dig_in = 2; category_army: defense = 0.05 |
| `rt_elite_layered_defense` | enable_tactic = tactic_tactical_withdrawal; land_reinforce_rate = 0.02; category_front_line: defense = 0.05 |
| `rt_elite_unbreakable_ranks` | army_morale_factor = 0.05; category_army: max_organisation = 5 |
| `rt_elite_veteran_cadres` | experience_gain_army_factor = 0.10; category_army: max_organisation = 5 |
| `rt_elite_special_detachments` | category_special_forces: soft_attack = 0.10; category_special_forces: defense = 0.10 |
| `rt_elite_legendary_companies` | category_special_forces: max_organisation = 10; category_special_forces: breakthrough = 0.10 |
| `rt_elite_combined_arms` | category_support_battalions: max_organisation = 10; category_artillery: soft_attack = 0.05 |
| `rt_elite_integrated_command` | planning_speed = 0.15; coordination_bonus = 0.05 |
| `rt_grand_army` | enable_tactic = tactic_human_wave_tactics; enable_tactic = tactic_relentless_assault; conscription_factor = 0.05; category_light_infantry: defense = 0.05 |
| `rt_grand_levy_system` | training_time_factor = -0.10; land_reinforce_rate = 0.02 |
| `rt_grand_mass_mobilization` | conscription_factor = 0.05; category_light_infantry: max_organisation = 5 |
| `rt_grand_human_tide` | enable_tactic = tactic_infantry_charge; category_light_infantry: soft_attack = 0.05; category_light_infantry: breakthrough = 0.05 |
| `rt_grand_war_drums` | army_morale_factor = 0.05; category_army: breakthrough = 0.05 |
| `rt_grand_overwhelming_numbers` | supply_consumption_factor = -0.05; category_light_infantry: max_organisation = 5 |
| `rt_grand_defense_in_depth` | enable_tactic = tactic_elastic_defense; dig_in_speed_factor = 0.20; category_light_infantry: defense = 0.05 |
| `rt_grand_hold_every_village` | attrition = -0.05; max_dig_in = 2 |
| `rt_grand_scorched_retreat` | enable_tactic = tactic_delay; org_loss_when_moving = -0.10 |
| `rt_grand_endless_reserves` | land_reinforce_rate = 0.04; conscription_factor = 0.05 |
| `rt_grand_field_artillery_parks` | enable_tactic = tactic_overwhelming_fire; category_line_artillery: soft_attack = 0.10 |
| `rt_grand_massed_barrages` | enable_tactic = tactic_barrage; category_artillery: soft_attack = 0.10 |
| `rt_grand_militia_traditions` | enable_tactic = tactic_guerrilla_tactics; category_militia: defense = 0.10 |
| `rt_grand_peoples_host` | no_supply_grace = 24; army_org_factor = 0.05 |
| `rt_hextech_warfare` | enable_tactic = tactic_blitz; enable_tactic = tactic_unexpected_thrust; army_speed_factor = 0.05; category_all_armor: breakthrough = 0.10 |
| `rt_hextech_crystal_engines` | army_fuel_consumption_factor = -0.10; category_vehicle_infantry: maximum_speed = 0.05 |
| `rt_hextech_field_workshops` | category_all_armor: reliability = 0.05; category_support_battalions: max_organisation = 5 |
| `rt_hextech_spearhead` | enable_tactic = tactic_breakthrough; category_tanks: breakthrough = 0.10 |
| `rt_hextech_rapid_exploitation` | enable_tactic = tactic_masterful_blitz; org_loss_when_moving = -0.10 |
| `rt_hextech_deep_strike` | planning_speed = 0.10; category_all_armor: maximum_speed = 0.05 |
| `rt_hextech_firepower` | enable_tactic = tactic_overwhelming_fire; category_artillery: soft_attack = 0.10 |
| `rt_hextech_calibrated_ordnance` | enable_tactic = tactic_barrage; category_anti_tank: hard_attack = 0.10 |
| `rt_hextech_suppressive_volleys` | max_planning = 0.05; category_front_line: soft_attack = 0.05 |
| `rt_hextech_combined_engineering` | army_fuel_consumption_factor = -0.10; category_army: max_organisation = 5 |
| `rt_hextech_mechanized_assault` | category_vehicle_infantry: soft_attack = 0.10; category_vehicle_infantry: breakthrough = 0.10 |
| `rt_hextech_hexdrive_mobility` | army_speed_factor = 0.05; category_all_armor: max_organisation = 5 |
| `rt_hextech_sentinel_lines` | enable_tactic = tactic_elastic_defense; category_front_line: defense = 0.05 |
| `rt_hextech_warden_networks` | planning_speed = 0.10; recon_factor = 0.10 |
| `rt_arcane_cadres` | enable_tactic = tactic_overwhelming_fire; enable_tactic = tactic_barrage; category_support_battalions: soft_attack = 0.10; category_artillery: soft_attack = 0.05 |
| `rt_arcane_battlemage_training` | army_org_factor = 0.05; category_divisional_support_battalions: max_organisation = 5 |
| `rt_arcane_runic_wards` | attrition = -0.05; category_army: defense = 0.05 |
| `rt_arcane_spellfire_barrages` | enable_tactic = tactic_planned_attack; category_artillery: soft_attack = 0.10 |
| `rt_arcane_elemental_breaches` | category_front_line: breakthrough = 0.05 |
| `rt_arcane_mage_spearheads` | max_planning = 0.05; category_light_infantry: soft_attack = 0.05 |
| `rt_arcane_warding_circles` | enable_tactic = tactic_elastic_defense; category_front_line: defense = 0.05 |
| `rt_arcane_scrying_networks` | planning_speed = 0.10; recon_factor = 0.10 |
| `rt_arcane_healing_rites` | land_reinforce_rate = 0.02; experience_loss_factor = -0.10 |
| `rt_arcane_cabal_command` | army_morale_factor = 0.05; category_support_battalions: max_organisation = 10 |
| `rt_arcane_storm_callers` | enable_tactic = tactic_tactical_withdrawal; category_artillery: hard_attack = 0.10; category_artillery: soft_attack = 0.05 |
| `rt_arcane_cataclysm_rites` | category_army: soft_attack = 0.05 |
| `rt_arcane_spirit_pacts` | org_loss_when_moving = -0.10; category_light_infantry: defense = 0.05 |
| `rt_arcane_ascendant_magi` | army_morale_factor = 0.05; category_army: max_organisation = 5 |
| `rt_void_swarm` | enable_tactic = tactic_human_wave_tactics; enable_tactic = tactic_relentless_assault; supply_consumption_factor = -0.10; category_light_infantry: soft_attack = 0.05 |
| `rt_void_hive_instinct` | army_morale_factor = 0.05; attrition = -0.10 |
| `rt_void_endless_brood` | land_reinforce_rate = 0.03; training_time_factor = -0.10 |
| `rt_void_devouring_tide` | enable_tactic = tactic_infantry_charge; category_light_infantry: breakthrough = 0.10 |
| `rt_void_burrowing_assault` | org_loss_when_moving = -0.10; category_recon: soft_attack = 0.10 |
| `rt_void_feeding_frenzy` | category_front_line: soft_attack = 0.05 |
| `rt_void_living_bulwarks` | enable_tactic = tactic_elastic_defense; category_front_line: defense = 0.05 |
| `rt_void_carapace_hardening` | category_army: max_organisation = 5 |
| `rt_void_rift_entrenchment` | dig_in_speed_factor = 0.25; max_dig_in = 2 |
| `rt_void_hive_mind` | planning_speed = 0.15; experience_loss_factor = -0.10 |
| `rt_void_heralds_of_ruin` | Void Storm: enable_tactic = tactic_unexpected_thrust; recon_factor = 0.10; category_light_infantry: maximum_speed = 0.05 |
| `rt_void_unmaking` | category_army: breakthrough = 0.05 |
| `rt_void_terror_of_the_abyss` | Void Onslaught: army_morale_factor = 0.05; category_light_infantry: soft_attack = 0.05 |
| `rt_void_inexhaustible` | conscription_factor = 0.05; land_reinforce_rate = 0.02 |
