# Runeterra doctrine expansion effect inventory

Production values generated from the seven army-method roots and three specialization panels on 2 December 2026. A factor of `0.05` means 5%. These are static script values, not verified in-game or balance-approved. The original 70 nodes are listed in [the original inventory](Runeterra%20Doctrine%20Effect%20Inventory.md). The new research does not unlock robot, hybrid, Hextech, Chemtech or Shimmer battalions; it modifies the shown unit categories after the country gate and research are satisfied.

## Generic army methods

| Technology ID | Name | Actual effect |
| --- | --- | --- |
| `rt_irregular_warfare` | Irregular Warfare | `land_night_attack = 0.05; max_planning = -0.05` |
| `rt_irregular_local_scouts` | Local Scouts | `recon_factor = 0.05` |
| `rt_irregular_predatory_raids` | Predatory Raids | `category_light_infantry = { breakthrough = 0.05 }` |
| `rt_irregular_hit_and_withdraw` | Hit and Withdraw | `org_loss_when_moving = -0.10` |
| `rt_irregular_territorial_resistance` | Territorial Resistance | `category_militia = { defense = 0.10 }` |
| `rt_irregular_hidden_paths` | Hidden Paths | `no_supply_grace = 12` |
| `rt_irregular_scattered_cells` | Scattered Cells | `attrition = -0.05` |
| `rt_irregular_night_ambushes` | Night Ambushes | `enable_tactic = tactic_guerrilla_tactics; land_night_attack = 0.05` |
| `rt_irregular_shadow_screens` | Shadow Screens | `recon_factor = 0.10` |
| `rt_irregular_village_warnings` | Village Warnings | `land_reinforce_rate = 0.02` |
| `rt_irregular_people_of_the_land` | People of the Land | `category_militia = { max_organisation = 5 }` |
| `rt_warband_command` | Warband Command | `land_reinforce_rate = 0.02; max_planning = -0.05` |
| `rt_warband_captains_council` | Captains' Council | `planning_speed = 0.05` |
| `rt_warband_shared_banners` | Shared Banners | `category_front_line = { max_organisation = 5 }` |
| `rt_warband_warband_muster` | Warband Muster | `land_reinforce_rate = 0.02` |
| `rt_warband_free_captains` | Free Captains | `recon_factor = 0.10` |
| `rt_warband_rapid_redirect` | Rapid Redirect | `org_loss_when_moving = -0.10` |
| `rt_warband_oaths_of_command` | Oaths of Command | `army_morale_factor = 0.05` |
| `rt_warband_champion_vanguard` | Champion Vanguard | `category_front_line = { breakthrough = 0.05 }` |
| `rt_warband_decisive_challenge` | Decisive Challenge | `category_front_line = { soft_attack = 0.05 }` |
| `rt_warband_loose_formation` | Loose Formation | `category_light_infantry = { defense = 0.05 }` |
| `rt_warband_roving_reserve` | Roving Reserve | `land_reinforce_rate = 0.02` |
| `rt_mobile_maneuver` | Mobile Maneuver | `army_speed_factor = 0.05; supply_consumption_factor = 0.05` |
| `rt_mobile_march_discipline` | March Discipline | `org_loss_when_moving = -0.05` |
| `rt_mobile_forward_screens` | Forward Screens | `recon_factor = 0.10` |
| `rt_mobile_harrying_fires` | Harrying Fires | `category_cavalry = { soft_attack = 0.05 }` |
| `rt_mobile_shock_pursuit` | Shock Pursuit | `category_cavalry = { breakthrough = 0.05 }` |
| `rt_mobile_rolling_advance` | Rolling Advance | `army_speed_factor = 0.05` |
| `rt_mobile_tempo_command` | Tempo Command | `planning_speed = 0.05` |
| `rt_mobile_wide_envelopment` | Wide Envelopment | `category_front_line = { maximum_speed = 0.05 }` |
| `rt_mobile_cut_the_road` | Cut the Road | `recon_factor = 0.05` |
| `rt_mobile_rapid_exploitation` | Rapid Exploitation | `category_front_line = { breakthrough = 0.05 }` |
| `rt_mobile_relentless_pursuit` | Relentless Pursuit | `org_loss_when_moving = -0.05` |
| `rt_stronghold_warfare` | Stronghold Warfare | `max_dig_in = 2; army_speed_factor = -0.05` |
| `rt_stronghold_field_works` | Field Works | `dig_in_speed_factor = 0.20` |
| `rt_stronghold_layered_lines` | Layered Lines | `category_front_line = { defense = 0.05 }` |
| `rt_stronghold_covered_retreats` | Covered Retreats | `enable_tactic = tactic_elastic_defense` |
| `rt_stronghold_counterstroke` | Fortress Counterstroke | `category_front_line = { breakthrough = 0.05 }` |
| `rt_stronghold_reserve_gates` | Reserve Gates | `land_reinforce_rate = 0.02` |
| `rt_stronghold_stone_and_earth` | Stone and Earth | `max_dig_in = 1` |
| `rt_stronghold_guarded_passes` | Guarded Passes | `category_army = { defense = 0.05 }` |
| `rt_stronghold_watchtowers` | Watchtowers | `recon_factor = 0.05` |
| `rt_stronghold_reserve_bastions` | Reserve Bastions | `land_reinforce_rate = 0.02` |
| `rt_stronghold_last_line` | The Last Line | `category_front_line = { max_organisation = 5 }` |
| `rt_siege_warfare` | Siege Warfare | `max_planning = 0.05; supply_consumption_factor = 0.05` |
| `rt_siege_survey_the_walls` | Survey the Walls | `recon_factor = 0.05` |
| `rt_siege_sapper_teams` | Sapper Teams | `category_support_battalions = { breakthrough = 0.05 }` |
| `rt_siege_breach_signals` | Breach Signals | `planning_speed = 0.05` |
| `rt_siege_siege_batteries` | Siege Batteries | `category_artillery = { soft_attack = 0.05 }` |
| `rt_siege_measured_barrage` | Measured Barrage | `enable_tactic = tactic_barrage` |
| `rt_siege_investment_lines` | Investment Lines | `max_dig_in = 1` |
| `rt_siege_assault_parties` | Assault Parties | `category_front_line = { breakthrough = 0.05 }` |
| `rt_siege_hold_the_gap` | Hold the Gap | `category_front_line = { max_organisation = 5 }` |
| `rt_siege_encirclement_works` | Encirclement Works | `category_army = { defense = 0.05 }` |
| `rt_siege_long_investment` | Long Investment | `no_supply_grace = 12` |
| `rt_expedition_warfare` | Expeditionary Warfare | `no_supply_grace = 12; training_time_factor = 0.05` |
| `rt_expedition_route_survey` | Route Survey | `recon_factor = 0.05` |
| `rt_expedition_guarded_convoys` | Guarded Convoys | `supply_consumption_factor = -0.05` |
| `rt_expedition_relay_stations` | Relay Stations | `no_supply_grace = 12` |
| `rt_expedition_local_sustainment` | Local Sustainment | `attrition = -0.05` |
| `rt_expedition_field_repair` | Field Repair | `category_support_battalions = { reliability = 0.05 }` |
| `rt_expedition_distant_command` | Distant Command | `planning_speed = 0.05` |
| `rt_expedition_transport_columns` | Transport Columns | `army_speed_factor = 0.05` |
| `rt_expedition_march_reserves` | March Reserves | `org_loss_when_moving = -0.05` |
| `rt_expedition_forward_depots` | Forward Depots | `no_supply_grace = 12` |
| `rt_expedition_the_long_road` | The Long Road | `category_army = { max_organisation = 5 }` |
| `rt_integrated_host` | Integrated Host | `coordination_bonus = 0.05; training_time_factor = 0.05` |
| `rt_integrated_shared_staff` | Shared Staff | `planning_speed = 0.05` |
| `rt_integrated_combined_formations` | Combined Formations | `category_front_line = { breakthrough = 0.05 }` |
| `rt_integrated_attached_support` | Attached Support | `category_support_battalions = { max_organisation = 5 }` |
| `rt_integrated_support_network` | Support Network | `category_support_battalions = { defense = 0.05 }` |
| `rt_integrated_reliable_reserves` | Reliable Reserves | `land_reinforce_rate = 0.02` |
| `rt_integrated_common_signals` | Common Signals | `coordination_bonus = 0.05` |
| `rt_integrated_field_coordination` | Field Coordination | `category_front_line = { soft_attack = 0.05 }` |
| `rt_integrated_staff_exercises` | Staff Exercises | `experience_gain_army_factor = 0.05` |
| `rt_integrated_resilient_reserves` | Resilient Reserves | `category_support_battalions = { max_organisation = 5 }` |
| `rt_integrated_second_echelon` | Second Echelon | `land_reinforce_rate = 0.02` |

## Field specializations, signature arms and operational schools

| Technology ID | Name | Access gate | Actual effect |
| --- | --- | --- | --- |
| `rt_guard_selection` | Elite Guard | `Any country` | `special_forces_cap = 0.02` |
| `rt_guard_training` | Elite Training | `Any country` | `category_special_forces = { max_organisation = 5 }` |
| `rt_guard_gear` | Elite Gear | `Any country` | `category_special_forces = { defense = 0.05 }` |
| `rt_guard_weapons` | Elite Weapons | `Any country` | `category_special_forces = { soft_attack = 0.05 }` |
| `rt_guard_formation` | Elite Formation | `Any country` | `category_special_forces = { breakthrough = 0.05 }` |
| `rt_guard_tradition` | Elite Culture | `Any country` | `experience_loss_factor = -0.05` |
| `rt_mounted_scouts` | Mounted Scouts | `Any country` | `category_cavalry = { maximum_speed = 0.05 }` |
| `rt_mounted_maneuvers` | Mounted Maneuvers | `Any country` | `category_cavalry = { breakthrough = 0.05 }` |
| `rt_mounted_pursuit` | Mounted Pursuit | `Any country` | `category_cavalry = { soft_attack = 0.05 }` |
| `rt_hextech_deployment` | Hextech Deployment | `has_country_flag = rt_doctrine_show_hextech` | `category_support_battalions = { max_organisation = 5 }; supply_consumption_factor = 0.02` |
| `rt_hextech_precision` | Hextech Precision | `has_country_flag = rt_doctrine_show_hextech` | `category_support_battalions = { breakthrough = 0.05 }` |
| `rt_chemical_warfare` | Chemical Warfare | `has_country_flag = rt_doctrine_show_chemtech` | `category_artillery = { soft_attack = 0.05 }; supply_consumption_factor = 0.02` |
| `rt_chemical_containment` | Chemical Containment | `has_country_flag = rt_doctrine_show_chemtech` | `attrition = -0.05` |
| `rt_shimmer_assault` | Shimmer Technology | `has_country_flag = rt_doctrine_show_shimmer` | `category_light_infantry = { breakthrough = 0.05 }; supply_consumption_factor = 0.03` |
| `rt_shimmer_recovery` | Shimmer Recovery | `has_country_flag = rt_doctrine_show_shimmer` | `land_reinforce_rate = 0.01` |
| `rt_robotic_support` | Robotic Technology | `has_country_flag = rt_doctrine_show_robotics` | `category_support_battalions = { reliability = 0.05 }` |
| `rt_robotic_fieldwork` | Robotic Fieldwork | `has_country_flag = rt_doctrine_show_robotics` | `dig_in_speed_factor = 0.10` |
| `rt_void_hybridization` | Void Hybridization | `has_completed_focus = VOI_Resist_the_Void NOT = { has_country_flag = embraced_the_void }` | `category_special_forces = { breakthrough = 0.05 }; supply_consumption_factor = 0.03` |
| `rt_void_hybrid_control` | Hybrid Control | `has_completed_focus = VOI_Resist_the_Void NOT = { has_country_flag = embraced_the_void }` | `category_special_forces = { max_organisation = 5 }` |
| `rt_ops_prepared_campaigns` | Prepared Campaigns | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `max_planning = 0.05` |
| `rt_ops_campaign_staff` | Campaign Staff | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `planning_speed = 0.05` |
| `rt_ops_levy_assault` | Levy Assault | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `category_light_infantry = { breakthrough = 0.03 }` |
| `rt_ops_reserve_waves` | Reserve Waves | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `land_reinforce_rate = 0.02` |
| `rt_ops_mobile_campaigns` | Mobile Campaigns | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `army_speed_factor = 0.03` |
| `rt_ops_march_tempo` | March Tempo | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `org_loss_when_moving = -0.05` |
| `rt_ops_concentrated_fire` | Concentrated Fire | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `category_artillery = { soft_attack = 0.05 }; supply_consumption_factor = 0.02` |
| `rt_ops_fire_control` | Fire Control | `OR = { has_tech = rt_elite_army has_tech = rt_grand_army has_tech = rt_hextech_warfare has_tech = rt_void_swarm has_tech = rt_irregular_warfare has_tech = rt_warband_command has_tech = rt_mobile_maneuver has_tech = rt_stronghold_warfare has_tech = rt_siege_warfare has_tech = rt_expedition_warfare has_tech = rt_integrated_host }` | `category_artillery = { breakthrough = 0.03 }` |
