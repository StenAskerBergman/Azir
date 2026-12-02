# Missing icons and national spirits audit — 2026-12-01

Static scan of every file in `common/national_focus/` and `common/ideas/`. Sprites are resolved across vanilla (+DLC), Runeterra (3032467701), the Quarior patch (3297129305) and this mod. Ideas that also exist in vanilla, Runeterra or Quarior are excluded, so the idea sections cover only spirits this mod adds. Results come from source only, with no in-game check.

## 1. Focuses with completely missing icons (blank in-game)

All 37 DEM/MRE entries point at an unsuffixed name, but Runeterra's `interface/focus-DEM_customicons.gfx` defines each sprite with a numeric suffix. Renaming the `icon =` reference fixes them without new art.

| File | Focus | Icon referenced | Existing sprite to point at |
|---|---|---|---|
| DEM.txt | `DEM_request_aid_from_the_night_hunter` | `GFX_DEM_request_aid_from_the_night_hunter` (undefined) | `GFX_DEM_request_aid_from_the_night_hunter-537831` |
| DEM.txt | `DEM_establish_the_royal_guard` | `GFX_DEM_establish_the_royal_guard` (undefined) | `GFX_DEM_establish_the_royal_guard-262051` |
| DEM.txt | `DEM_address_the_mageseekers` | `GFX_DEM_address_the_mageseekers` (undefined) | `GFX_DEM_address_the_mageseekers-537868` |
| DEM.txt | `DEM_promote_mageseeker_eldred` | `GFX_DEM_promote_mageseeker_eldred` (undefined) | `GFX_DEM_promote_mageseeker_eldred-537864` |
| DEM.txt | `DEM_a_graymark_in_every_home` | `GFX_DEM_a_graymark_in_every_home` (undefined) | `GFX_DEM_a_graymark_in_every_home-262036` |
| DEM.txt | `DEM_investigate_luxanna_crownguard` | `GFX_DEM_investigate_luxanna_crownguard` (undefined) | `GFX_DEM_investigate_luxanna_crownguard-537833` |
| DEM.txt | `DEM_promote_the_illuminators` | `GFX_DEM_promote_the_illuminators` (undefined) | `GFX_DEM_promote_the_illuminators-537865` |
| DEM.txt | `DEM_invite_a_virtuoso` | `GFX_DEM_invite_a_virtuoso` (undefined) | `GFX_DEM_invite_a_virtuoso-537832` |
| DEM.txt | `DEM_crowded_dungeons` | `GFX_DEM_crowded_dungeons` (undefined) | `GFX_DEM_crowded_dungeons-59` |
| DEM.txt | `DEM_the_question_of_sylas` | `GFX_DEM_the_question_of_sylas` (undefined) | `GFX_DEM_the_question_of_sylas-537867` |
| DEM.txt | `DEM_fordemacia` | `GFX_DEM_fordemacia` (undefined) | `GFX_DEM_fordemacia-537835` |
| DEM.txt | `DEM_a_vengeful_prince` | `GFX_DEM_a_vengeful_prince` (undefined) | `GFX_DEM_a_vengeful_prince-262079` |
| DEM.txt | `DEM_demandthedragonshelp` | `GFX_DEM_demandthedragonshelp` (undefined) | `GFX_DEM_demandthedragonshelp-537839` |
| DEM.txt | `DEM_theprinceseliteguard` | `GFX_DEM_theprinceseliteguard` (undefined) | `GFX_DEM_theprinceseliteguard-262099` |
| DEM.txt | `DEM_promote_the_order` | `GFX_DEM_promote_the_order` (undefined) | `GFX_DEM_promote_the_order-262006` |
| DEM.txt | `DEM_the_ascendency_of_eldred` | `GFX_DEM_the_ascendency_of_eldred` (undefined) | `GFX_DEM_the_ascendency_of_eldred-537838` |
| DEM.txt | `DEM_elevate_wisteria` | `GFX_DEM_elevate_wisteria` (undefined) | `GFX_DEM_elevate_wisteria-537845` |
| DEM.txt | `DEM_seek_the_winged_protector` | `GFX_DEM_seek_the_winged_protector` (undefined) | `GFX_DEM_seek_the_winged_protector-537841` |
| DEM.txt | `DEM_true_demacian_monsters` | `GFX_DEM_true_demacian_monsters` (undefined) | `GFX_DEM_true_demacian_monsters-262043` |
| DEM.txt | `DEM_dominance_of_the_mageseekers` | `GFX_DEM_dominance_of_the_mageseekers` (undefined) | `GFX_DEM_dominance_of_the_mageseekers-262135` |
| DEM.txt | `DEM_downfall_of_the_mageseekers` | `GFX_DEM_downfall_of_the_mageseekers` (undefined) | `GFX_DEM_downfall_of_the_mageseekers-59` |
| DEM.txt | `DEM_reconcile_with_lux` | `GFX_DEM_reconcile_with_lux` (undefined) | `GFX_DEM_reconcile_with_lux-537847` |
| DEM.txt | `DEM_call_on_the_colossus` | `GFX_DEM_call_on_the_colossus` (undefined) | `GFX_DEM_call_on_the_colossus-537840` |
| DEM.txt | `DEM_a_new_demacia` | `GFX_DEM_a_new_demacia` (undefined) | `GFX_DEM_a_new_demacia-537848` |
| MRE.txt | `MRE_establish_an_operating_base` | `GFX_DEM_establish_an_operating_base` (undefined) | `GFX_DEM_establish_an_operating_base-262037` |
| MRE.txt | `MRE_seek_the_boon_of_the_veiled_lady` | `GFX_DEM_seek_the_boon_of_the_veiled_lady` (undefined) | `GFX_DEM_seek_the_boon_of_the_veiled_lady-537837` |
| MRE.txt | `MRE_feeding_off_our_fear` | `GFX_DEM_feeding_off_our_fear` (undefined) | `GFX_DEM_feeding_off_our_fear-262065` |
| MRE.txt | `MRE_bring_the_fight_to_garen` | `GFX_DEM_bring_the_fight_to_garen` (undefined) | `GFX_DEM_bring_the_fight_to_garen-537852` |
| MRE.txt | `MRE_an_old_friend` | `GFX_DEM_an_old_friend` (undefined) | `GFX_DEM_an_old_friend-537843` |
| MRE.txt | `MRE_confront_the_prince` | `GFX_DEM_confront_the_prince` (undefined) | `GFX_DEM_confront_the_prince-537842` |
| MRE.txt | `MRE_demilitarize_the_conflict` | `GFX_DEM_demilitarize_the_conflict` (undefined) | `GFX_DEM_demilitarize_the_conflict-262050` |
| MRE.txt | `MRE_cuttingoffthesnakeshead` | `GFX_DEM_cuttingoffthesnakeshead` (undefined) | `GFX_DEM_cuttingoffthesnakeshead-537851` |
| MRE.txt | `MRE_a_bloody_path` | `GFX_DEM_a_bloody_path` (undefined) | `GFX_DEM_a_bloody_path-537850` |
| MRE.txt | `MRE_breaking_tradition` | `GFX_DEM_breaking_tradition` (undefined) | `GFX_DEM_breaking_tradition-270` |
| MRE.txt | `MRE_invite_the_prosecuted_back` | `GFX_DEM_invite_the_prosecuted_back` (undefined) | `GFX_DEM_invite_the_prosecuted_back-262107` |
| MRE.txt | `MRE_total_victory` | `GFX_DEM_total_victory` (undefined) | `GFX_DEM_total_victory-537849` |
| MRE.txt | `MRE_a_new_demacia` | `GFX_DEM_a_new_demacia` (undefined) | `GFX_DEM_a_new_demacia-537848` |
| nazumah_focus.txt | `NAZ_crowning_of_the_hunter` | `GFX_focus_ETH_negusa` (undefined) | none: needs art or a different sprite |
| shurima_focus.txt | `SHU_ascended_god_warriors_council` | *(no `icon =` line)* | — |

## 2. Focuses using a generic or placeholder icon

Matches `GFX_goal_generic_*`, `GFX_focus_generic_*` and `GFX_goal_unknown`. Planner.md treats existing vanilla sprites as deliberate, so check with the author before replacing any of these. Entries marked **(blank)** point at a generic name that doesn't resolve either.

| File | Count |
|---|---|
| shurima_focus.txt | 58 |
| nazumah_focus.txt | 52 |
| targon_focus.txt | 49 |
| shakkal_focus.txt | 45 |
| AVA_freljord_focus.txt | 34 |
| WIN_freljord_focus.txt | 32 |
| FRO_freljord_focus.txt | 31 |
| NIO_politics.txt | 30 |
| URS_freljord_focus.txt | 28 |
| campaigns_shared.txt | 23 |
| DEM.txt | 22 |
| ION_constitution.txt | 19 |
| IXT_focus.txt | 19 |
| PIL_focus.txt | 17 |
| SHU_XER_shared.txt | 17 |
| ZAU_focus.txt | 17 |
| ION_coastal_watch.txt | 16 |
| raider_focus_shared.txt | 16 |
| void_focus.txt | 14 |
| ION_orders_groves.txt | 11 |
| HJO_provincial_990.txt | 10 |
| MRE.txt | 10 |
| ZHY_provincial_990.txt | 10 |
| xerath_focus.txt | 8 |
| ION_provincial_990.txt | 7 |
| SXN_provincial_990.txt | 7 |
| BHL_province_focus.txt | 6 |
| ION_coast.txt | 6 |
| ION_spirit_road.txt | 6 |
| ION_provincial_joint_focus.txt | 4 |
| aurma_focus.txt | 3 |
| **Total** | **627** |

### shurima_focus.txt

- `SHU_economic_revival` — `GFX_goal_generic_construction`
- `SHU_public_order` — `GFX_goal_generic_stable_government`
- `SHU_question_of_nazumah` — `GFX_focus_generic_strike_at_democracy1`
- `SHU_storm_nerimazeth` — `GFX_goal_generic_major_war`
- `SHU_arm_the_defenders` — `GFX_goal_generic_small_arms`
- `SHU_rebuilding_our_harbours` — `GFX_goal_generic_construct_naval_dockyard`
- `SHU_rebuilding_our_fleet` — `GFX_focus_generic_refit_civilian_ships`
- `SHU_rebuild_armory` — `GFX_goal_generic_construct_mil_factory`
- `SHU_refilling_armory` — `GFX_goal_generic_construct_mil_factory`
- `SHU_hunters_for_hire` — `GFX_focus_generic_military_mission`
- `SHU_lectures_in_shakkal` — `GFX_focus_generic_military_mission`
- `SHU_shakkal_deal` — `GFX_goal_generic_neutrality_focus`
- `SHU_nomadic_library` — `GFX_focus_generic_military_mission`
- `SHU_shakkal_lecture` — `GFX_focus_generic_military_mission`
- `SHU_shuriman_recognition` — `GFX_goal_generic_political_pressure`
- `SHU_marai_marines` — `GFX_focus_generic_coastal_fort`
- `SHU_diplomacy_approach` — `GFX_goal_generic_improve_relations`
- `SHU_recover_our_sand` — `GFX_goal_generic_alliance`
- `SHU_marai_dockyards` — `GFX_focus_generic_annex_country`
- `SHU_the_neighbours` — `GFX_goal_generic_secret_weapon`
- `SHU_annex_targon` — `GFX_focus_generic_total_war`
- `SHU_rich_mountains_gold` — `GFX_goal_generic_production`
- `SHU_rich_mountains_dia` — `GFX_goal_generic_production2`
- `SHU_annex_ixtal` — `GFX_focus_generic_total_war`
- `SHU_annex_piltover` — `GFX_focus_generic_total_war`
- `SHU_annex_zaun` — `GFX_focus_generic_total_war`
- `SHU_open_metal_mines` — `GFX_goal_generic_production`
- `SHU_gold_refinement` — `GFX_goal_generic_production2`
- `SHU_gold_reserve` — `GFX_goal_generic_production2`
- `SHU_Restoring_Shuriman_Economy` — `GFX_goal_generic_production2`
- `SHU_open_gold_mines` — `GFX_goal_generic_production`
- `SHU_republican_future` — `GFX_goal_generic_political_pressure`
- `SHU_workers_rights` — `GFX_goal_generic_consumer_goods`
- `SHU_imperial_state` — `GFX_goal_generic_political_pressure`
- `SHU_replant_the_basin` — `GFX_goal_generic_construct_infrastructure`
- `SHU_diverse_farmland` — `GFX_focus_generic_industry_1`
- `SHU_shuriman_guilds` — `GFX_focus_generic_agricultural_subsidies`
- `SHU_war_guild` — `GFX_goal_generic_construct_mil_factory`
- `SHU_craft_guild` — `GFX_goal_generic_construct_civ_factory`
- `SHU_trade_guild` — `GFX_goal_generic_production2`
- `SHU_tribe_council` — `GFX_goal_generic_political_pressure`
- `SHU_tribe_law` — `GFX_goal_generic_political_pressure`
- `SHU_tribal_recognition` — `GFX_goal_generic_political_pressure`
- `SHU_tribal_respect` — `GFX_goal_generic_political_pressure`
- `SHU_work_unions` — `GFX_focus_generic_workers_and_farmers_rise`
- `SHU_imperial_efforts` — `GFX_goal_generic_political_pressure`
- `SHU_military_law` — `GFX_goal_generic_axis_build_infantry`
- `SHU_military_court` — `GFX_goal_generic_political_pressure`
- `SHU_annex_nazumah` — `GFX_focus_generic_total_war`
- `SHU_nazumah_alliance` — `GFX_goal_generic_improve_relations`
- `SHU_school_of_nasus` — `GFX_focus_generic_socialist_science`
- `SHU_officer_school` — `GFX_goal_generic_army_motorized`
- `SHU_library_of_nasus` — `GFX_focus_generic_socialist_science`
- `SHU_rebuild_library` — `GFX_goal_generic_scientific_exchange`
- `SHU_war_academy` — `GFX_goal_generic_military_research`
- `SHU_rebirth_legions` — `GFX_goal_generic_axis_build_infantry`
- `SHU_codify_imperial_restoration` — `GFX_goal_generic_stable_government`
- `SHU_ratify_provincial_compact` — `GFX_goal_generic_stable_government`

### nazumah_focus.txt

- `NAZ_the_steam_locomotive` — `GFX_goal_generic_construct_infrastructure`
- `NAZ_the_nazuman_regional_development_fund` — `GFX_focus_generic_concessions`
- `NAZ_exploit_national_resources` — `GFX_focus_generic_rubber`
- `NAZ_the_nazuman_industrial_fund` — `GFX_goal_generic_construct_civ_factory`
- `NAZ_use_the_natural_harbors` — `GFX_goal_generic_construct_naval_dockyard`
- `NAZ_the_capital_city_airport` — `GFX_goal_generic_air_fighter2`
- `NAZ_a_steamboat_fleet` — `GFX_focus_generic_destroyer`
- `NAZ_improved_irrigation_systems` — `GFX_goal_generic_construction2`
- `NAZ_the_nazuman_air_fleet` — `GFX_goal_generic_air_fighter`
- `NAZ_basic_armed_forces` — `GFX_goal_generic_small_arms`
- `NAZ_warrior_tradition` — `GFX_goal_generic_army_doctrines`
- `NAZ_universal_conscription` — `GFX_focus_generic_manpower`
- `NAZ_utilize_our_strengths` — `GFX_goal_generic_allies_build_infantry`
- `NAZ_reform_the_conscription` — `GFX_focus_generic_military_academy`
- `NAZ_eyes_on_the_imperialists` — `GFX_goal_generic_army_doctrines`
- `NAZ_encourage_local_arms_production` — `GFX_goal_generic_construct_mil_factory`
- `NAZ_metal_beasts` — `GFX_goal_generic_army_tanks`
- `NAZ_the_roars_of_thunder` — `GFX_goal_generic_army_artillery2`
- `NAZ_the_steel_lions` — `GFX_focus_generic_army_tanks2`
- `NAZ_warfare_from_afar` — `GFX_goal_generic_occupy_start_war`
- `NAZ_Friend_of_Shurima` — `GFX_goal_generic_improve_relations`
- `NAZ_Recognize_Azirs_Sovereignty` — `GFX_goal_generic_political_pressure`
- `NAZ_Common_Cause` — `GFX_goal_generic_political_pressure`
- `NAZ_Recognize_Sivirs_Sovereignty` — `GFX_goal_generic_political_pressure`
- `NAZ_Military_Cooperation` — `GFX_goal_generic_military_deal`
- `NAZ_Air_Force` — `GFX_focus_generic_aircraft_production`
- `NAZ_Navy_Cooperation` — `GFX_goal_generic_navy_doctrines_tactics`
- `NAZ_collective_farms` — `GFX_goal_generic_construct_civilian`
- `NAZ_Foe_of_Shurima` — `GFX_goal_generic_allies_build_infantry`
- `NAZ_Declare_Independence` — `GFX_goal_generic_propaganda`
- `NAZ_Fortify_the_Borders` — `GFX_goal_generic_fortify_city`
- `NAZ_Independent_Economy` — `GFX_focus_generic_mining_industry`
- `NAZ_National_Pride` — `GFX_goal_generic_national_unity`
- `NAZ_War_Preparations` — `GFX_focus_generic_tank_production`
- `NAZ_royal_subject` — `GFX_goal_generic_major_alliance`
- `NAZ_political_equals` — `GFX_goal_generic_neutrality_focus`
- `NAZ_the_capital_railroad` — `GFX_goal_generic_production`
- `NAZ_invite_foreign_settlers` — `GFX_goal_generic_construct_infrastructure`
- `NAZ_countryleader` — `GFX_focus_generic_monarchy_1`
- `NAZ_securing_the_future` — `GFX_goal_generic_forceful_treaty`
- `NAZ_construct_great_monuments` — `GFX_goal_generic_construction`
- `NAZ_the_nazuman_volunteer_force` — `GFX_focus_generic_little_entente`
- `NAZ_military_cooperation` — `GFX_goal_generic_military_deal`
- `NAZ_a_jagged_alliance` — `GFX_goal_generic_national_unity`
- `NAZ_observe_and_learn` — `GFX_goal_generic_secret_weapon`
- `NAZ_foreign_investors` — `GFX_goal_generic_intelligence_exchange`
- `NAZ_research_exchange_programs` — `GFX_goal_generic_scientific_exchange`
- `NAZ_foreign_trained_officials` — `GFX_focus_generic_military_mission`
- `NAZ_lay_claim_to_the_lowlands` — `GFX_goal_generic_major_war`
- `NAZ_push_for_the_highlands` — `GFX_goal_generic_major_war`
- `NAZ_rallying_the_nazuman_people` — `GFX_goal_generic_propaganda`
- `NAZ_Big_Game` — `GFX_goal_generic_major_war`

### targon_focus.txt

- `TAR_our_past` — `GFX_goal_unknown`
- `TAR_our_origins` — `GFX_goal_generic_political_pressure`
- `TAR_our_leader` — `GFX_goal_generic_national_unity`
- `TAR_give_your_word` — `GFX_goal_generic_improve_relations`
- `TAR_purity` — `GFX_goal_generic_political_pressure`
- `TAR_remember_summit` — `GFX_goal_generic_national_unity`
- `TAR_enforce_solar_law` — `GFX_goal_generic_secret_weapon`
- `TAR_sunforger_program` — `GFX_goal_generic_construct_mil_factory`
- `TAR_rahvun` — `GFX_goal_generic_army_doctrines`
- `TAR_leonas_dawn` — `GFX_goal_generic_propaganda`
- `TAR_find_the_heretics` — `GFX_goal_generic_military_sphere`
- `TAR_divine_mandate` — `GFX_goal_generic_political_pressure`
- `TAR_reform` — `GFX_goal_generic_improve_relations`
- `TAR_free_the_prisoners` — `GFX_goal_generic_improve_relations`
- `TAR_honor_the_accord` — `GFX_goal_generic_sign`
- `TAR_rejectors` — `GFX_goal_generic_demand_territory`
- `TAR_remember_us` — `GFX_goal_generic_political_pressure`
- `TAR_into_the_shadows` — `GFX_goal_generic_secret_weapon`
- `TAR_help_our_allies` — `GFX_goal_generic_construct_infrastructure`
- `TAR_gather_lunari_outcast` — `GFX_goal_generic_allies_build_infantry`
- `TAR_endure_the_night` — `GFX_goal_generic_fortify_city`
- `TAR_shadow_uprising` — `GFX_goal_generic_major_war`
- `TAR_aphelios_silent_assault` — `GFX_goal_generic_special_forces`
- `TAR_aphelios_strike` — `GFX_goal_generic_army_artillery`
- `TAR_midnight_retribution` — `GFX_goal_generic_army_tanks`
- `TAR_pantheon_warning` — `GFX_goal_generic_improve_relations`
- `TAR_pantheon_threat` — `GFX_goal_generic_military_sphere`
- `TAR_split_summits` — `GFX_goal_generic_political_pressure`
- `TAR_rise_of_pantheon` — `GFX_goal_generic_national_unity`
- `TAR_warriors_spirit` — `GFX_goal_generic_allies_build_infantry`
- `TAR_disciplined_rakkor` — `GFX_goal_generic_army_doctrines`
- `TAR_path_of_mending` — `GFX_goal_generic_improve_relations`
- `TAR_healers_of_targon` — `GFX_goal_generic_consumer_goods`
- `TAR_tarics_shield` — `GFX_goal_generic_fortify_city`
- `TAR_sorakas_gift` — `GFX_goal_generic_consumer_goods`
- `TAR_celestial_alliance` — `GFX_goal_generic_sign`
- `TAR_balance_restored` — `GFX_goal_generic_national_unity`
- `TAR_eclipse_preparation` — `GFX_goal_generic_military_sphere`
- `TAR_eclipse_war` — `GFX_goal_generic_major_war`
- `TAR_eclipse_settled` — `GFX_goal_generic_national_unity`
- `TAR_victory_speech` — `GFX_goal_generic_propaganda`
- `TAR_integrate_opposition` — `GFX_goal_generic_national_unity`
- `TAR_purge_opposition` — `GFX_goal_generic_major_war`
- `TAR_reform_build_period` — `GFX_goal_generic_construct_civilian`
- `TAR_purist_postwar_mobilization` — `GFX_goal_generic_construct_mil_factory`
- `TAR_solari_doctrine` — `GFX_goal_generic_political_pressure`
- `TAR_beyond_the_passes` — `GFX_goal_generic_improve_relations`
- `TAR_crusade_of_light` — `GFX_goal_generic_major_war`
- `TAR_the_other_side_of_the_mountain` — `GFX_goal_generic_scientific_exchange`

### shakkal_focus.txt

- `SHK_new_leadership` — `GFX_goal_generic_political_pressure`
- `SHK_the_sadists` — `GFX_goal_generic_army_tanks`
- `SHK_the_eggheads` — `GFX_goal_generic_scientific_exchange`
- `SHK_the_grunts` — `GFX_goal_generic_army_doctrines`
- `SHK_the_boss` — `GFX_goal_generic_political_pressure`
- `SHK_preparing_for_total_war` — `GFX_goal_generic_propaganda`
- `SHK_draconian_recovery` — `GFX_goal_generic_production`
- `SHK_critical_thinking` — `GFX_goal_generic_scientific_exchange`
- `SHK_the_master_plan` — `GFX_goal_generic_position_armies`
- `SHK_gangland_diplomacy` — `GFX_goal_generic_improve_relations`
- `SHK_everyone_works` — `GFX_goal_generic_major_alliance`
- `SHK_dont_question_the_boss` — `GFX_goal_generic_political_pressure`
- `SHK_iron_grip` — `GFX_goal_generic_demand_territory`
- `SHK_reject_our_ways` — `GFX_goal_generic_more_territorial_claims`
- `SHK_reject_their_rules` — `GFX_goal_generic_more_territorial_claims`
- `SHK_constant_resistance` — `GFX_goal_generic_more_territorial_claims`
- `SHK_icathian_ties` — `GFX_goal_generic_more_territorial_claims`
- `SHK_ancestral_lineage` — `GFX_goal_generic_more_territorial_claims`
- `SHK_foreign_trade` — `GFX_goal_generic_more_territorial_claims`
- `SHK_icathian_heritage` — `GFX_goal_generic_more_territorial_claims`
- `SHK_embrace_new_ways` — `GFX_goal_generic_more_territorial_claims`
- `SHK_settle_down` — `GFX_goal_generic_more_territorial_claims`
- `SHK_return_to_traditions` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_lands` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_coast` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_sea` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_share` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_ancestors` — `GFX_goal_generic_more_territorial_claims`
- `SHK_kill_burn_destroy` — `GFX_goal_generic_more_territorial_claims`
- `SHK_protect_shield_guard` — `GFX_goal_generic_more_territorial_claims`
- `SHK_rebuild` — `GFX_goal_generic_more_territorial_claims`
- `SHK_resemble` — `GFX_goal_generic_more_territorial_claims`
- `SHK_recreate` — `GFX_goal_generic_more_territorial_claims`
- `SHK_shakkal_republic` — `GFX_goal_generic_more_territorial_claims`
- `SHK_greater_shakkal` — `GFX_goal_generic_more_territorial_claims`
- `SHK_icathia_alliance` — `GFX_goal_generic_more_territorial_claims`
- `SHK_icathia_reborn` — `GFX_goal_generic_more_territorial_claims`
- `SHK_desert_dream` — `GFX_goal_generic_more_territorial_claims`
- `SHK_sand_storm` — `GFX_goal_generic_more_territorial_claims`
- `SHK_greater_ambitious` — `GFX_goal_generic_more_territorial_claims`
- `SHK_greater_dreams` — `GFX_goal_generic_more_territorial_claims`
- `SHK_the_bell_tolls` — `GFX_goal_generic_more_territorial_claims`
- `SHK_graveyard_of_empires` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_legacy` — `GFX_goal_generic_more_territorial_claims`
- `SHK_our_destiny` — `GFX_goal_generic_more_territorial_claims`

### AVA_freljord_focus.txt

- `AVA_heir_of_avarosa` — `GFX_goal_generic_national_unity`
- `AVA_remember_the_ebrataal` — `GFX_goal_generic_national_unity`
- `AVA_one_tribe_one_people` — `GFX_goal_generic_national_unity`
- `AVA_the_rakelstake_summit` — `GFX_goal_generic_political_pressure`
- `AVA_mercy_at_rakelstake` — `GFX_goal_generic_political_pressure`
- `AVA_iron_justice` — `GFX_goal_generic_political_pressure`
- `AVA_adopt_not_conquer` — `GFX_goal_generic_political_pressure`
- `AVA_the_federated_clans` — `GFX_goal_generic_political_pressure`
- `AVA_the_warmothers_council` — `GFX_goal_generic_political_pressure`
- `AVA_the_law_of_the_hearth` — `GFX_goal_generic_political_pressure`
- `AVA_the_tribal_assembly` — `GFX_goal_generic_political_pressure`
- `AVA_southern_granaries` — `GFX_goal_generic_construct_infrastructure`
- `AVA_shelter_for_the_displaced` — `GFX_goal_generic_construct_infrastructure`
- `AVA_the_harvest_roads` — `GFX_goal_generic_construct_infrastructure`
- `AVA_a_seat_at_the_hearth` — `GFX_goal_generic_construct_infrastructure`
- `AVA_the_southern_trade` — `GFX_goal_generic_construct_infrastructure`
- `AVA_winter_reserves` — `GFX_goal_generic_construct_infrastructure`
- `AVA_the_bloodsworn_pact` — `GFX_goal_generic_army_doctrines`
- `AVA_defenders_of_the_weak` — `GFX_goal_generic_army_doctrines`
- `AVA_hearth_shield_militia` — `GFX_goal_generic_army_doctrines`
- `AVA_bloodsworn_vanguard` — `GFX_goal_generic_army_doctrines`
- `AVA_hold_the_passes` — `GFX_goal_generic_army_doctrines`
- `AVA_a_shield_for_the_north` — `GFX_goal_generic_army_doctrines`
- `AVA_songs_of_the_old_gods` — `GFX_goal_generic_special_forces`
- `AVA_cryophoenix_blessing` — `GFX_goal_generic_special_forces`
- `AVA_guard_the_caravans` — `GFX_goal_generic_special_forces`
- `AVA_a_song_in_the_snow` — `GFX_goal_generic_special_forces`
- `AVA_guardians_of_the_blue` — `GFX_goal_generic_special_forces`
- `AVA_the_forge_beneath_the_mountain` — `GFX_goal_generic_special_forces`
- `AVA_the_broken_oath` — `GFX_goal_generic_more_territorial_claims`
- `AVA_a_peace_worth_keeping` — `GFX_goal_generic_more_territorial_claims`
- `AVA_the_price_of_division` — `GFX_goal_generic_more_territorial_claims`
- `AVA_the_covenant_of_the_north` — `GFX_goal_generic_more_territorial_claims`
- `AVA_federation_of_the_north` — `GFX_goal_generic_more_territorial_claims`

### WIN_freljord_focus.txt

- `WIN_seryldas_birthright` — `GFX_goal_generic_national_unity`
- `WIN_the_raid_that_made_us` — `GFX_goal_generic_national_unity`
- `WIN_no_one_starves_alone` — `GFX_goal_generic_national_unity`
- `WIN_winter_stores` — `GFX_goal_generic_consumer_goods`
- `WIN_the_wolfships` — `GFX_goal_generic_consumer_goods`
- `WIN_the_hunting_parties` — `GFX_goal_generic_consumer_goods`
- `WIN_the_failed_mammoth_hunt` — `GFX_goal_generic_consumer_goods`
- `WIN_a_death_knot` — `GFX_goal_generic_consumer_goods`
- `WIN_the_cauldron_expedition` — `GFX_goal_generic_consumer_goods`
- `WIN_feed_the_warband` — `GFX_goal_generic_consumer_goods`
- `WIN_glory_in_death` — `GFX_goal_generic_army_doctrines`
- `WIN_voices_of_the_wild` — `GFX_goal_generic_army_doctrines`
- `WIN_the_blooded_warriors` — `GFX_goal_generic_army_doctrines`
- `WIN_beasts_of_the_northern_host` — `GFX_goal_generic_army_doctrines`
- `WIN_dead_of_winter` — `GFX_goal_generic_army_doctrines`
- `WIN_blood_on_the_noxian_border` — `GFX_goal_generic_army_doctrines`
- `WIN_silence_for_the_damned` — `GFX_goal_generic_dangerous_deal`
- `WIN_the_price_of_the_bear` — `GFX_goal_generic_dangerous_deal`
- `WIN_the_old_gods_remember` — `GFX_goal_generic_dangerous_deal`
- `WIN_the_warmothers_choice` — `GFX_goal_generic_political_pressure`
- `WIN_the_raidbound_host` — `GFX_goal_generic_political_pressure`
- `WIN_the_spiritbound_host` — `GFX_goal_generic_political_pressure`
- `WIN_the_hard_won_peace` — `GFX_goal_generic_political_pressure`
- `WIN_the_law_of_strength` — `GFX_goal_generic_political_pressure`
- `WIN_balance_of_the_wild` — `GFX_goal_generic_political_pressure`
- `WIN_terms_not_submission` — `GFX_goal_generic_political_pressure`
- `WIN_the_winter_council` — `GFX_goal_generic_political_pressure`
- `WIN_a_stranger_in_chains` — `GFX_goal_generic_improve_relations`
- `WIN_pact_of_the_unshackled` — `GFX_goal_generic_improve_relations`
- `WIN_our_own_steel` — `GFX_goal_generic_improve_relations`
- `WIN_the_borders_we_choose` — `GFX_goal_generic_improve_relations`
- `WIN_survival_of_the_strongest` — `GFX_goal_generic_more_territorial_claims`

### FRO_freljord_focus.txt

- `FRO_veil_of_the_three_sisters` — `GFX_goal_generic_national_unity`
- `FRO_the_sisters_beneath_the_ice` — `GFX_goal_generic_national_unity`
- `FRO_the_frostguard_oath` — `GFX_goal_generic_national_unity`
- `FRO_the_eye_in_the_abyss` — `GFX_goal_generic_secret_weapon`
- `FRO_walk_the_dreaming_ice` — `GFX_goal_generic_secret_weapon`
- `FRO_the_price_of_the_seal` — `GFX_goal_generic_secret_weapon`
- `FRO_reinforce_the_true_ice` — `GFX_goal_generic_secret_weapon`
- `FRO_harvest_the_true_ice` — `GFX_goal_generic_secret_weapon`
- `FRO_keep_the_watchers_asleep` — `GFX_goal_generic_secret_weapon`
- `FRO_the_edge_of_oblivion` — `GFX_goal_generic_secret_weapon`
- `FRO_the_last_reserve` — `GFX_goal_generic_secret_weapon`
- `FRO_the_voice_of_the_frostpriests` — `GFX_goal_generic_propaganda`
- `FRO_the_veil_of_silence` — `GFX_goal_generic_propaganda`
- `FRO_the_burden_of_truth` — `GFX_goal_generic_propaganda`
- `FRO_keepers_of_the_ancient_law` — `GFX_goal_generic_propaganda`
- `FRO_the_cold_council` — `GFX_goal_generic_propaganda`
- `FRO_sentinels_of_the_citadel` — `GFX_goal_generic_army_doctrines`
- `FRO_the_iceborn_guard` — `GFX_goal_generic_army_doctrines`
- `FRO_the_watch_on_the_passes` — `GFX_goal_generic_army_doctrines`
- `FRO_the_troll_kings_bargain` — `GFX_goal_generic_army_doctrines`
- `FRO_the_price_of_troll_aid` — `GFX_goal_generic_army_doctrines`
- `FRO_the_northern_garrisons` — `GFX_goal_generic_army_doctrines`
- `FRO_the_notai_foundlings` — `GFX_goal_generic_special_forces`
- `FRO_a_song_beneath_the_ice` — `GFX_goal_generic_special_forces`
- `FRO_offer_the_child_sanctuary` — `GFX_goal_generic_special_forces`
- `FRO_seize_the_heart_of_the_blue` — `GFX_goal_generic_special_forces`
- `FRO_the_heart_revealed` — `GFX_goal_generic_special_forces`
- `FRO_the_child_of_ancient_ice` — `GFX_goal_generic_special_forces`
- `FRO_the_north_must_endure` — `GFX_goal_generic_more_territorial_claims`
- `FRO_the_common_enemy` — `GFX_goal_generic_more_territorial_claims`
- `FRO_the_frostguard_ascendant` — `GFX_goal_generic_more_territorial_claims`

### NIO_politics.txt

- `NIO_audit_the_settlements` — `GFX_goal_generic_political_pressure`
- `NIO_repair_crews` — `GFX_goal_generic_construction`
- `NIO_municipal_workshops` — `GFX_goal_generic_construct_civ_factory`
- `NIO_bulk_purchase` — `GFX_goal_generic_small_arms`
- `NIO_remuster_garrison` — `GFX_goal_generic_allies_build_infantry`
- `NIO_build_interior_stores` — `GFX_goal_generic_defence`
- `NIO_supply_officer_school` — `GFX_goal_generic_army_doctrines`
- `NIO_retain_imperial_charter` — `GFX_goal_generic_stable_government`
- `NIO_prove_the_commissariat` — `GFX_goal_generic_military_deal`
- `NIO_hold_the_existing_posts` — `GFX_goal_generic_fortify_city`
- `NIO_petition_for_renewed_campaign` — `GFX_goal_generic_major_war`
- `NIO_instate_military_directorate` — `GFX_goal_generic_position_armies`
- `NIO_separate_the_payroll` — `GFX_goal_generic_military_sphere`
- `NIO_garrison_courts` — `GFX_goal_generic_political_pressure`
- `NIO_admit_rose_patronage` — `GFX_goal_generic_secret_weapon`
- `NIO_write_the_closed_ledger` — `GFX_goal_generic_intelligence_exchange`
- `NIO_limit_the_countersignature` — `GFX_goal_generic_stable_government`
- `NIO_seat_settlement_council` — `GFX_goal_generic_national_unity`
- `NIO_guarantee_households` — `GFX_goal_generic_improve_relations`
- `NIO_propose_reunification` — `GFX_goal_generic_forceful_treaty`
- `NIO_propose_ionian_compact` — `GFX_goal_generic_alliance`
- `NIO_fund_local_administration` — `GFX_goal_generic_trade`
- `NIO_petition_for_independence` — `GFX_goal_generic_demand_territory`
- `NIO_keep_the_payroll_running` — `GFX_goal_generic_construction2`
- `NIO_assemble_expeditionary_command` — `GFX_goal_generic_army_doctrines`
- `NIO_ratify_separate_charter` — `GFX_goal_generic_stable_government`
- `NIO_coordinate_coastal_defence` — `GFX_goal_generic_defence`
- `NIO_settle_disputed_claims` — `GFX_goal_generic_improve_relations`
- `NIO_inspect_faelor_harbor` — `GFX_goal_generic_construct_naval_dockyard`
- `NIO_expand_convoy_patrols` — `GFX_goal_generic_navy_doctrines_tactics`

### URS_freljord_focus.txt

- `URS_thousand_pierced_oath` — `GFX_goal_generic_national_unity`
- `URS_ashes_of_hearth_home` — `GFX_goal_generic_national_unity`
- `URS_the_old_ways` — `GFX_goal_generic_national_unity`
- `URS_the_forgotten_shrines` — `GFX_goal_generic_allies_build_infantry`
- `URS_gather_the_ursine` — `GFX_goal_generic_allies_build_infantry`
- `URS_the_price_of_the_storm` — `GFX_goal_generic_allies_build_infantry`
- `URS_call_of_the_wild_storm` — `GFX_goal_generic_allies_build_infantry`
- `URS_the_hunt_and_the_horde` — `GFX_goal_generic_allies_build_infantry`
- `URS_the_claimed_wilderness` — `GFX_goal_generic_allies_build_infantry`
- `URS_the_thunder_host` — `GFX_goal_generic_allies_build_infantry`
- `URS_the_river_city_bargain` — `GFX_goal_generic_improve_relations`
- `URS_the_terms_of_the_bear` — `GFX_goal_generic_improve_relations`
- `URS_the_stolen_cauldron` — `GFX_goal_generic_improve_relations`
- `URS_the_ancient_debt` — `GFX_goal_generic_improve_relations`
- `URS_the_spirit_walkers_warning` — `GFX_goal_generic_dangerous_deal`
- `URS_the_witch_between_worlds` — `GFX_goal_generic_dangerous_deal`
- `URS_the_forgotten_name` — `GFX_goal_generic_dangerous_deal`
- `URS_what_the_bear_demands` — `GFX_goal_generic_political_pressure`
- `URS_stormbringer_ascendant` — `GFX_goal_generic_political_pressure`
- `URS_the_spirit_walkers_balance` — `GFX_goal_generic_political_pressure`
- `URS_cast_down_the_walls` — `GFX_goal_generic_political_pressure`
- `URS_the_wild_over_the_weak` — `GFX_goal_generic_political_pressure`
- `URS_stormbringer` — `GFX_goal_generic_political_pressure`
- `URS_the_sanctuaries_of_the_wild` — `GFX_goal_generic_political_pressure`
- `URS_the_forge_and_the_storm` — `GFX_goal_generic_political_pressure`
- `URS_the_pact_of_the_old_gods` — `GFX_goal_generic_political_pressure`
- `URS_the_mortal_frontier` — `GFX_goal_generic_more_territorial_claims`
- `URS_the_wild_north` — `GFX_goal_generic_more_territorial_claims`

### campaigns_shared.txt

- `SHU_XER_WAR` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_ONE` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_TWO` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_KAL` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_CRY` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_TAR` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_NAS` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_NOX` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_DEM` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_ZAU` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_PIL` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_STO` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_AVA` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_WIN` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_URS` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_FRO` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_SHK` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_IXT` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_AUR` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_MAR` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_BLG` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_ION` — `GFX_goal_generic_territory_or_war`
- `XER_WAR_GSD` — `GFX_goal_generic_territory_or_war`

### DEM.txt

- `DEM_political_maneuvering` — `GFX_goal_generic_propaganda`
- `DEM_establish_an_antimage_alliance` — `GFX_goal_generic_alliance`
- `DEM_peace_keeper_of_western_valoran` — `GFX_goal_generic_major_alliance`
- `DEM_matters_of_the_high_council` — `GFX_focus_generic_home_defense`
- `DEM_supported_communities` — `GFX_focus_generic_military_academy`
- `DEM_turn_to_local_support` — `GFX_goal_generic_national_unity`
- `DEM_set_fire_to_the_countryside` — `GFX_goal_generic_major_war`
- `DEM_seize_open_stockpiles` — `GFX_goal_generic_more_territorial_claims`
- `DEM_war_measures` — `GFX_goal_generic_construct_military`
- `DEM_hand_over_the_reigns` — `GFX_goal_generic_cavalry`
- `DEM_weaponize_the_sigil` — `GFX_focus_generic_provoke_border_clashes`
- `DEM_utilize_our_influence` — `GFX_goal_generic_propaganda`
- `DEM_military_oversight` — `GFX_goal_generic_forceful_treaty`
- `DEM_total_annihilation` — `GFX_goal_generic_CAS`
- `DEM_take_back_control` — `GFX_focus_generic_monarchy_1`
- `DEM_strongarm_the_order_for_good` — `GFX_focus_generic_support_the_left_right`
- `DEM_banish_those_with_the_sigil` — `GFX_goal_generic_more_territorial_claims`
- `DEM_mending_the_rift` — `GFX_goal_generic_major_alliance`
- `DEM_enter_negotiations` — `GFX_focus_generic_treaty`
- `DEM_grant_concessions` — `GFX_focus_generic_concessions`
- `DEM_demacian_might_till_the_end` — `GFX_goal_generic_political_pressure`
- `DEM_strike_at_their_heart` — `GFX_focus_generic_strike_at_democracy1`

### ION_constitution.txt

- `ION_terms_of_union` — `GFX_goal_generic_political_pressure`
- `ION_ratify_provincial_compact` — `GFX_goal_generic_neutrality_focus`
- `ION_put_the_compact_to_work` — `GFX_goal_generic_neutrality_focus`
- `ION_compact_moots` — `GFX_goal_generic_neutrality_focus`
- `ION_ratify_joint_assembly` — `GFX_goal_generic_forceful_treaty`
- `ION_publish_the_ministers_acts` — `GFX_goal_generic_forceful_treaty`
- `ION_a_second_confidence_vote` — `GFX_goal_generic_forceful_treaty`
- `ION_ratify_national_mandate` — `GFX_goal_generic_political_pressure`
- `ION_a_regular_supply_command` — `GFX_goal_generic_political_pressure`
- `ION_the_return_of_the_rolls` — `GFX_goal_generic_political_pressure`
- `ION_ratify_vastayan_covenant` — `GFX_goal_generic_alliance`
- `ION_an_assembly_at_the_grove` — `GFX_goal_generic_alliance`
- `ION_a_covenant_among_peers` — `GFX_goal_generic_alliance`
- `ION_a_reconstruction_budget` — `GFX_goal_generic_construct_civ_factory`
- `ION_finance_the_guilds` — `GFX_goal_generic_construction`
- `ION_commission_national_yards` — `GFX_goal_generic_construct_mil_factory`
- `ION_exchange_school_instructors` — `GFX_goal_generic_army_doctrines`
- `ION_the_common_services` — `GFX_goal_generic_military_deal`
- `ION_after_the_emergency` — `GFX_goal_generic_national_unity`

### IXT_focus.txt

- `IXT_convene_yun_tal` — `GFX_goal_generic_political_pressure`
- `IXT_qualify_field_crews` — `GFX_goal_generic_construction`
- `IXT_elemental_engineering` — `GFX_goal_generic_construct_infrastructure`
- `IXT_supply_field_crews` — `GFX_goal_generic_construct_mil_factory`
- `IXT_terms_of_entry` — `GFX_goal_generic_trade`
- `IXT_consult_kumangra` — `GFX_goal_generic_improve_relations`
- `IXT_close_inner_routes` — `GFX_goal_generic_construct_infrastructure`
- `IXT_reassert_isolation` — `GFX_goal_generic_construct_infrastructure`
- `IXT_guard_the_cardinal_arcology` — `GFX_goal_generic_fortify_city`
- `IXT_hear_the_prefectures` — `GFX_goal_generic_improve_relations`
- `IXT_qiyana_challenge` — `GFX_goal_generic_political_pressure`
- `IXT_ratify_yun_tal_accord` — `GFX_goal_generic_improve_relations`
- `IXT_aid_the_prefectures` — `GFX_goal_generic_construct_infrastructure`
- `IXT_rally_the_wardens` — `GFX_goal_generic_allies_build_infantry`
- `IXT_hold_the_inner_passes` — `GFX_goal_generic_fortify_city`
- `IXT_muster_the_prefectures` — `GFX_goal_generic_allies_build_infantry`
- `IXT_supply_prefectural_columns` — `GFX_goal_generic_construct_mil_factory`
- `IXT_open_on_ixtals_terms` — `GFX_goal_generic_trade`
- `IXT_supply_frontier_escorts` — `GFX_goal_generic_construct_infrastructure`

### PIL_focus.txt

- `PIL_city` — `GFX_goal_generic_trade`
- `PIL_progress` — `GFX_goal_generic_trade`
- `PIL_hextech` — `GFX_goal_generic_production`
- `PIL_timetable` — `GFX_goal_generic_trade`
- `PIL_ledger` — `GFX_goal_generic_construct_naval_dockyard`
- `PIL_academy` — `GFX_goal_generic_construction2`
- `PIL_open_patents` — `GFX_goal_generic_production2`
- `PIL_ferros` — `GFX_goal_generic_production`
- `PIL_warrants` — `GFX_goal_generic_political_pressure`
- `PIL_charter_board` — `GFX_goal_generic_political_pressure`
- `PIL_survey` — `GFX_goal_generic_construct_infrastructure`
- `PIL_negotiators` — `GFX_goal_generic_trade`
- `PIL_bridge_works` — `GFX_goal_generic_construct_infrastructure`
- `PIL_detour` — `GFX_goal_generic_construct_naval_dockyard`
- `PIL_public_warrant_council` — `GFX_goal_generic_production2`
- `PIL_council_prerogative` — `GFX_goal_generic_production`
- `PIL_independent_inspectorate` — `GFX_goal_generic_political_pressure`

### SHU_XER_shared.txt

- `SHU_XER_ECO` — `GFX_goal_unknown`
- `SHU_XER_MIL` — `GFX_goal_generic_construct_mil_factory`
- `SHU_XER_MINE` — `GFX_goal_unknown`
- `SHU_XER_FOOD` — `GFX_goal_unknown`
- `SHU_XER_ANIM` — `GFX_goal_unknown`
- `SHU_XER_GROW` — `GFX_goal_unknown`
- `SHU_XER_CROP` — `GFX_goal_unknown`
- `SHU_XER_AGRI` — `GFX_goal_unknown`
- `SHU_XER_WATR` — `GFX_goal_unknown`
- `SHU_XER_ORE` — `GFX_goal_unknown`
- `SHU_safermines` — `GFX_focus_generic_mining_industry`
- `SHU_XER_HEXT` — `GFX_goal_unknown`
- `SHU_XER_HEXF` — `GFX_goal_unknown`
- `SHU_XER_TECH` — `GFX_goal_unknown`
- `SHU_XER_INFB` — `GFX_focus_generic_military_mission`
- `SHU_XER_HUB` — `GFX_goal_unknown`
- `SHU_XER_RADI` — `GFX_goal_unknown`

### ZAU_focus.txt

- `ZAU_last_drop` — `GFX_goal_generic_political_pressure`
- `ZAU_air` — `GFX_goal_generic_construct_infrastructure`
- `ZAU_lift` — `GFX_goal_generic_construct_infrastructure`
- `ZAU_foundries` — `GFX_goal_generic_production`
- `ZAU_ward_compact` — `GFX_goal_generic_political_pressure`
- `ZAU_markets` — `GFX_goal_generic_construction2`
- `ZAU_glasc` — `GFX_goal_generic_trade`
- `ZAU_consolidation` — `GFX_goal_generic_production`
- `ZAU_singed` — `GFX_goal_generic_construction2`
- `ZAU_audit` — `GFX_goal_generic_political_pressure`
- `ZAU_engineers` — `GFX_goal_generic_construct_infrastructure`
- `ZAU_glasc_directorate` — `GFX_goal_generic_political_pressure`
- `ZAU_bridge_works` — `GFX_goal_generic_construct_infrastructure`
- `ZAU_detour` — `GFX_goal_generic_construct_infrastructure`
- `ZAU_ward_services_charter` — `GFX_goal_generic_construction2`
- `ZAU_contract_directorate` — `GFX_goal_generic_trade`
- `ZAU_firelight_emergency_federation` — `GFX_goal_generic_political_pressure`

### ION_coastal_watch.txt

- `ION_convene_provincial_council` — `GFX_goal_generic_political_pressure`
- `ION_karma_provincial_charter` — `GFX_goal_generic_political_pressure`
- `ION_irelia_emergency_charter` — `GFX_goal_generic_defence`
- `ION_navori_unified_command` — `GFX_goal_generic_political_pressure`
- `ION_zed_order_compact` — `GFX_goal_generic_forceful_treaty`
- `ION_secure_local_muster_rolls` — `GFX_goal_generic_construct_civ_factory`
- `ION_prepare_defensive_callups` — `GFX_goal_generic_army_artillery2`
- `ION_authority_of_the_brotherhood` — `GFX_goal_generic_political_pressure`
- `ION_order_volunteer_terms` — `GFX_goal_generic_forceful_treaty`
- `ION_witnesses_of_placidium` — `GFX_goal_generic_political_pressure`
- `ION_hear_the_provinces` — `GFX_goal_generic_political_pressure`
- `ION_bahrl_open_the_ferry_halls` — `GFX_goal_generic_construct_civ_factory`
- `ION_reopen_the_market_roads` — `GFX_goal_generic_construction2`
- `ION_bahrl_relay_inland` — `GFX_goal_generic_construction`
- `ION_bahrl_hear_the_quartermasters` — `GFX_goal_generic_army_artillery2`
- `ION_bahrl_account_for_the_names` — `GFX_goal_generic_political_pressure`

### raider_focus_shared.txt

- `RAI_rise_of_the_shuriman_raiders` — `GFX_goal_generic_political_pressure`
- `RAI_desert_wanderers` — `GFX_goal_generic_special_forces`
- `RAI_lore_keepers` — `GFX_goal_generic_scientific_exchange`
- `RAI_cultural_exchange` — `GFX_goal_generic_trade`
- `RAI_blood_and_sand` — `GFX_goal_generic_army_doctrines`
- `RAI_horse_lords` — `GFX_goal_generic_cavalry`
- `RAI_dune_fighters` — `GFX_goal_generic_territory_or_war`
- `RAI_oasis_control` — `GFX_goal_generic_construct_infrastructure`
- `RAI_sand_scouts` — `GFX_goal_generic_intelligence_exchange`
- `RAI_survival_training` — `GFX_goal_generic_special_forces`
- `RAI_plunder_and_pillage` — `GFX_goal_generic_occupy_states_coastal`
- `RAI_ruthless_tactics` — `GFX_goal_generic_major_war`
- `RAI_loyal_to_the_clan` — `GFX_goal_generic_national_unity`
- `RAI_treaty_with_outlaws` — `GFX_goal_generic_improve_relations`
- `RAI_nomadic_coalition` — `GFX_goal_generic_major_alliance`
- `RAI_expansion_of_territory` — `GFX_goal_generic_more_territorial_claims`

### void_focus.txt

- `VOI_Voidborn_Soldiers` — `GFX_goal_generic_major_war`
- `VOI_Restoration_of_Icathia` — `GFX_focus_generic_improve_the_administration`
- `VOI_Expand_the_Horde` — `GFX_goal_generic_major_war`
- `VOI_Void_Invasion` — `GFX_goal_generic_attack_allies`
- `VOI_unseen_threats` — `GFX_focus_generic_provoke_border_clashes`
- `VOI_our_army` — `GFX_goal_generic_attack_allies`
- `VOI_our_war` — `GFX_focus_generic_total_war`
- `VOI_Uncover_Lost_Secrets` — `GFX_goal_generic_scientific_exchange`
- `VOI_Mageking_Restoration` — `GFX_goal_generic_national_unity`
- `VOI_obedience` — `GFX_goal_generic_political_pressure`
- `VOI_assertiveness` — `GFX_goal_generic_intelligence_exchange`
- `VOI_revive_the_grand_wizard_council` — `GFX_goal_generic_army_doctrines`
- `VOI_invite_settlers` — `GFX_goal_generic_construct_civilian`
- `VOI_expand_the_textile_industry` — `GFX_goal_generic_consumer_goods`

### ION_orders_groves.txt

- `ION_orders_groves_hear_the_orders` — `GFX_goal_generic_political_pressure`
- `ION_orders_groves_independent_wards` — `GFX_goal_generic_defence`
- `ION_orders_groves_shadow_terms` — `GFX_goal_generic_intelligence_exchange`
- `ION_orders_groves_golden_docket` — `GFX_goal_generic_intelligence_exchange`
- `ION_orders_groves_protect_the_witnesses` — `GFX_goal_generic_national_unity`
- `ION_orders_groves_unlit_council` — `GFX_goal_generic_intelligence_exchange`
- `ION_orders_groves_hear_the_groves` — `GFX_goal_generic_national_unity`
- `ION_orders_groves_first_quinlon` — `GFX_goal_generic_construction`
- `ION_orders_groves_second_quinlon` — `GFX_goal_generic_construction`
- `ION_orders_groves_wuju` — `GFX_goal_generic_construction2`
- `ION_orders_groves_faelor` — `GFX_goal_generic_intelligence_exchange`

### HJO_provincial_990.txt

- `HJO_province_houhjo_council` — `GFX_goal_generic_political_pressure`
- `HJO_province_defensive_charter` — `GFX_goal_generic_defence`
- `HJO_province_command_charter` — `GFX_goal_generic_forceful_treaty`
- `HJO_province_serpentleaf_healers` — `GFX_goal_generic_consumer_goods`
- `HJO_province_sudaro_ferries` — `GFX_goal_generic_construct_naval_dockyard`
- `HJO_province_remember_pallas` — `GFX_goal_generic_fortify_city`
- `HJO_province_rebuild_sudaro` — `GFX_goal_generic_construct_civ_factory`
- `HJO_province_ghetu_caravans` — `GFX_goal_generic_construct_infrastructure`
- `HJO_province_nistaram_hunters` — `GFX_goal_generic_construct_mil_factory`
- `HJO_province_houhjo_accord` — `GFX_goal_generic_national_unity`

### MRE.txt

- `MRE_maintain_permanent_tunnels` — `GFX_goal_generic_fortify_city`
- `MRE_request_help_frejord` — `GFX_goal_generic_military_deal`
- `MRE_wrestle_control_over_the_wildlife` — `GFX_goal_generic_wolf_pack`
- `MRE_breaking_the_system` — `GFX_focus_generic_support_the_left_right`
- `MRE_negotiating_the_means_to_an_end` — `GFX_focus_generic_diplomatic_treaty`
- `MRE_ensure_future_mage_rights` — `GFX_goal_generic_improve_relations`
- `MRE_create_a_friendly_mage_state` — `GFX_focus_generic_self_management`
- `MRE_freeze_the_fronts` — `GFX_focus_generic_provoke_border_clashes`
- `MRE_itsnotovertillitsover` — `GFX_focus_generic_strike_at_democracy2`
- `MRE_a_future_of_safety` — `GFX_goal_generic_neutrality_focus`

### ZHY_provincial_990.txt

- `ZHY_province_council_of_zhyun` — `GFX_goal_generic_political_pressure`
- `ZHY_province_defensive_charter` — `GFX_goal_generic_defence`
- `ZHY_province_command_charter` — `GFX_goal_generic_forceful_treaty`
- `ZHY_province_spirit_blossom` — `GFX_goal_generic_consumer_goods`
- `ZHY_province_raikkon_berry_trade` — `GFX_goal_generic_trade`
- `ZHY_province_tuula_wardens` — `GFX_goal_generic_fortify_city`
- `ZHY_province_xaolan_groves` — `GFX_goal_generic_construct_civ_factory`
- `ZHY_province_rebuild_kotha_nanthee` — `GFX_goal_generic_construction2`
- `ZHY_province_kashuri_armories` — `GFX_goal_generic_construct_mil_factory`
- `ZHY_province_council_restored` — `GFX_goal_generic_national_unity`

### xerath_focus.txt

- `XER_temporary_alliance` — `GFX_goal_generic_military_deal`
- `XER_power_pact` — `GFX_goal_generic_territory_or_war`
- `XER_Blood_Pact` — `GFX_goal_generic_territory_or_war`
- `XER_abolish_slavery` — `GFX_goal_generic_forceful_treaty`
- `XER_usurp_the_throne` — `GFX_goal_generic_demand_territory`
- `XER_regional_frontier_charters` — `GFX_goal_generic_military_deal`
- `XER_regional_disc_victory` — `GFX_goal_generic_demand_territory`
- `XER_regional_protectorate_victory` — `GFX_goal_generic_military_deal`

### ION_provincial_990.txt

- `ION_navori_river_assembly` — `GFX_goal_generic_political_pressure`
- `ION_navori_provincial_charter` — `GFX_goal_generic_defence`
- `ION_navori_command_charter` — `GFX_goal_generic_forceful_treaty`
- `ION_navori_azure_relief` — `GFX_goal_generic_construct_civ_factory`
- `ION_navori_resistance_armory` — `GFX_goal_generic_construct_mil_factory`
- `ION_navori_weh_le_routes` — `GFX_goal_generic_construction2`
- `ION_navori_public_budget` — `GFX_goal_generic_political_pressure`

### SXN_provincial_990.txt

- `SXN_province_provincial_moot` — `GFX_goal_generic_political_pressure`
- `SXN_province_provincial_charter` — `GFX_goal_generic_defence`
- `SXN_province_command_charter` — `GFX_goal_generic_forceful_treaty`
- `SXN_province_grain_moots` — `GFX_goal_generic_construct_civ_factory`
- `SXN_province_practice_yards` — `GFX_goal_generic_construct_mil_factory`
- `SXN_province_highland_relays` — `GFX_goal_generic_construction2`
- `SXN_province_settlement_review` — `GFX_goal_generic_political_pressure`

### BHL_province_focus.txt

- `BHL_province_council` — `GFX_goal_generic_political_pressure`
- `BHL_province_open_shelters` — `GFX_goal_generic_construct_civ_factory`
- `BHL_province_civilian_register` — `GFX_goal_generic_national_unity`
- `BHL_province_defensive_charter` — `GFX_goal_generic_defence`
- `BHL_province_command_charter` — `GFX_goal_generic_political_pressure`
- `BHL_province_keep_the_halls_open` — `GFX_goal_generic_national_unity`

### ION_coast.txt

- `ION_letters_across_the_frontier` — `GFX_goal_generic_improve_relations`
- `ION_the_peace_on_the_wharves` — `GFX_goal_generic_trade`
- `ION_prepare_the_coastal_campaign` — `GFX_goal_generic_position_armies`
- `ION_repair_the_returned_harbours` — `GFX_goal_generic_construct_naval_dockyard`
- `ION_local_coasting_licenses` — `GFX_goal_generic_build_navy`
- `ION_the_first_lands_at_sea` — `GFX_goal_generic_navy_cruiser`

### ION_spirit_road.txt

- `ION_spirit_road_open_the_waystations` — `GFX_goal_generic_political_pressure`
- `ION_spirit_road_listen_at_the_crossings` — `GFX_goal_generic_intelligence_exchange`
- `ION_spirit_road_keep_the_garden_open` — `GFX_goal_generic_scientific_exchange`
- `ION_spirit_road_reopen_the_pallas_path` — `GFX_goal_generic_defence`
- `ION_spirit_road_watch_the_twilight_gate` — `GFX_goal_generic_defence`
- `ION_spirit_road_the_long_witness` — `GFX_goal_generic_political_pressure`

### ION_provincial_joint_focus.txt

- `ION_provinces_joint_root` — `GFX_goal_generic_military_sphere`
- `ION_pj_connect_the_watchposts` — `GFX_goal_generic_defence`
- `ION_pj_open_the_provincial_roads` — `GFX_goal_generic_construct_infrastructure`
- `ION_pj_joint_field_exercises` — `GFX_goal_generic_army_doctrines`

### aurma_focus.txt

- `AUR_shifting_currents` — `GFX_focus_generic_refit_civilian_ships`
- `AUR_uncertain_waters` — `GFX_goal_unknown`
- `AUR_sea_of_thiefs` — `GFX_goal_unknown`

## 3. National spirits with a missing or broken picture

A picture shows as missing when neither `GFX_idea_<picture>` nor `<picture>` resolves to a sprite with a texture on disk. 'None' means there's no `picture =` line and no `GFX_idea_<name>` sprite.

| File | Spirit | picture = | Problem |
|---|---|---|---|
| 01_new_economic_laws.txt | `activated_sun_disc` | `None` | undefined |
| 01_new_economic_laws.txt | `deactivated_sun_disc` | `None` | undefined |
| 01_new_economic_laws.txt | `destroyed_sun_disc` | `None` | undefined |
| 01_new_economic_laws.txt | `forgotten_sun_disc` | `None` | undefined |
| 01_new_economic_laws.txt | `mountains_of_isolation` | `None` | undefined |
| 01_new_economic_laws.txt | `rakkor_hardship` | `None` | undefined |
| 01_new_economic_laws.txt | `restored_sun_disc` | `None` | undefined |
| 01_new_economic_laws.txt | `summit_harvest` | `None` | undefined |
| AFK_TAG_ideas.txt | `AFK_exemplaryidea_I` | `GFX_thisgfxiswrong` | undefined |
| AFK_TAG_ideas.txt | `AFK_explanatoryidea_I` | `GFX_thisgfxiswrong` | undefined |
| ION_spirit_road.txt | `ION_spirit_road_civilian_waystations` | `None` | undefined |
| ION_spirit_road.txt | `ION_spirit_road_crossing_watch` | `None` | undefined |
| ION_spirit_road.txt | `ION_spirit_road_pallas_watch` | `None` | undefined |
| ION_spirit_road.txt | `ION_spirit_road_temple_stewards` | `None` | undefined |
| ION_spirit_road.txt | `ION_spirit_road_warded_waystations` | `None` | undefined |
| PIL_ZAU_bridge.txt | `PIL_emergency_freight` | `None` | undefined |
| PIL_ZAU_bridge.txt | `PIL_fallback_freight_idea` | `None` | undefined |
| PIL_ZAU_bridge.txt | `PIL_freight_disruption` | `None` | undefined |
| PIL_ZAU_bridge.txt | `PIL_joint_freight` | `None` | undefined |
| PIL_ZAU_bridge.txt | `PIL_priority_freight` | `None` | undefined |
| PIL_ZAU_bridge.txt | `PIL_reserved_capacity` | `None` | undefined |
| PIL_ZAU_bridge.txt | `ZAU_emergency_freight` | `None` | undefined |
| PIL_ZAU_bridge.txt | `ZAU_fallback_freight_idea` | `None` | undefined |
| PIL_ZAU_bridge.txt | `ZAU_freight_disruption` | `None` | undefined |
| PIL_ZAU_bridge.txt | `ZAU_joint_freight` | `None` | undefined |
| PIL_ZAU_bridge.txt | `ZAU_priority_freight` | `None` | undefined |
| PIL_ZAU_bridge.txt | `ZAU_reserved_capacity` | `None` | undefined |
| PIL_ZAU_institutions.txt | `PIL_ZAU_glasc_supply_contract` | `None` | undefined |
| PIL_ZAU_institutions.txt | `PIL_clan_board_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `PIL_ferros_concession_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `PIL_open_patents_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `PIL_public_warrants_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `ZAU_glasc_credit_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `ZAU_glasc_receivership_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `ZAU_lift_repairs_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `ZAU_ward_clinics_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `ZAU_ward_compact_idea` | `None` | undefined |
| PIL_ZAU_institutions.txt | `ZAU_ward_workshops_idea` | `None` | undefined |
| SHU_labour_terms.txt | `SHU_captive_register` | `GFX_goal_generic_ruler` | undefined |
| SHU_labour_terms.txt | `SHU_crowns_own_estates_law` | `GFX_goal_generic_ruler` | undefined |
| SHU_labour_terms.txt | `SHU_intertown_writs` | `GFX_goal_generic_ruler` | undefined |
| SHU_labour_terms.txt | `SHU_redemption_tariff` | `GFX_goal_generic_ruler` | undefined |
| SHU_labour_terms.txt | `SHU_security_seals` | `GFX_goal_generic_ruler` | undefined |
| SHU_regional_ideas.txt | `SHU_crown_levy` | `None` | undefined |
| SHU_regional_ideas.txt | `SHU_custodianship` | `None` | undefined |
| SHU_regional_ideas.txt | `SHU_imperial_restoration` | `None` | undefined |
| SHU_regional_ideas.txt | `SHU_levy_transition` | `None` | undefined |
| SHU_regional_ideas.txt | `SHU_local_muster` | `None` | undefined |
| SHU_regional_ideas.txt | `SHU_muster_transition` | `None` | undefined |
| SHU_regional_ideas.txt | `SHU_provincial_compact` | `None` | undefined |
| SHU_slavery_laws.txt | `SHU_child_protection_law` | `GFX_goal_generic_ruler` | undefined |
| SHU_slavery_laws.txt | `SHU_emancipation_law` | `GFX_goal_generic_ruler` | undefined |
| SHU_slavery_laws.txt | `SHU_emancipation_transition` | `GFX_goal_generic_ruler` | undefined |
| SHU_slavery_laws.txt | `SHU_slave_rights_law` | `GFX_goal_generic_ruler` | undefined |
| SHU_slavery_laws.txt | `SHU_slaver_licensing_law` | `GFX_goal_generic_ruler` | undefined |
| SHU_slavery_laws.txt | `SHU_sun_service_programme` | `GFX_goal_generic_ruler` | undefined |
| SHU_witness_ideas.txt | `SHU_witness_failed_seal` | `GFX_goal_generic_ruler` | undefined |
| SHU_witness_ideas.txt | `SHU_witness_overruled_writ` | `GFX_goal_generic_ruler` | undefined |
| SHU_witness_ideas.txt | `SHU_witness_seal_pending` | `GFX_goal_generic_ruler` | undefined |
| SHU_witness_ideas.txt | `SHU_witness_writ_pending` | `GFX_goal_generic_ruler` | undefined |
| TAR_doctrines.txt | `TAR_lunari_law_spirit` | `None` | undefined |
| TAR_doctrines.txt | `TAR_rakkor_law_spirit` | `None` | undefined |
| TAR_doctrines.txt | `TAR_solari_law_spirit` | `None` | undefined |
| XER_regional.txt | `XER_arcane_readiness` | `None` | undefined |
| XER_regional.txt | `XER_command_succession` | `None` | undefined |
| XER_regional.txt | `XER_frontier_readiness` | `None` | undefined |
| XER_regional.txt | `XER_garrison_disruption` | `None` | undefined |
| XER_regional.txt | `XER_siege_disruption` | `None` | undefined |
| azir_renekton_madness.txt | `SHU_nasus_fractured` | `generic_stability_bonus` | undefined |
| azir_renekton_madness.txt | `XER_renekton_final_form_idea` | `generic_aggression` | undefined |
| freljord_ideas.txt | `AVA_cryophoenix_vigil` | `GFX_idea_AVA_anivia` | texture-missing:gfx/interface/ideas/idea_AVA_anivia.dds |
| freljord_ideas.txt | `AVA_heart_of_the_blue` | `GFX_idea_AVA_nunu_willump` | texture-missing:gfx/interface/ideas/idea_AVA_nunu_willump.dds |
| freljord_ideas.txt | `FRO_prehistoric_fury` | `GFX_idea_FRO_gnar` | texture-missing:gfx/interface/ideas/idea_FRO_gnar.dds |
| freljord_ideas.txt | `URS_fire_below_the_mountain` | `GFX_idea_URS_ornn` | texture-missing:gfx/interface/ideas/idea_URS_ornn.dds |
| nazumah_ideas.txt | `NAZ_improved_warrior_tradition_idea` | `GFX_goal_generic_ranger_training` | undefined |
| nazumah_ideas.txt | `NAZ_promote_industry` | `GFX_focus_generic_industry` | undefined |
| shakkal_ideas.txt | `SHK_critical_thinking` | `None` | undefined |
| shakkal_ideas.txt | `SHK_dont_question_the_boss` | `None` | undefined |
| shakkal_ideas.txt | `SHK_draconian_recovery` | `None` | undefined |
| shakkal_ideas.txt | `SHK_everyone_works` | `None` | undefined |
| shakkal_ideas.txt | `SHK_gangland_diplomacy` | `None` | undefined |
| shakkal_ideas.txt | `SHK_iron_grip` | `None` | undefined |
| shakkal_ideas.txt | `SHK_preparing_for_total_war` | `None` | undefined |
| shakkal_ideas.txt | `SHK_the_boss` | `None` | undefined |
| shakkal_ideas.txt | `SHK_the_eggheads` | `None` | undefined |
| shakkal_ideas.txt | `SHK_the_grunts` | `None` | undefined |
| shakkal_ideas.txt | `SHK_the_master_plan` | `None` | undefined |
| shakkal_ideas.txt | `SHK_the_sadists` | `None` | undefined |
| shurima_ideas.txt | `Offensive_War_Bonus` | `None` | undefined |
| shurima_ideas.txt | `Rebuilding_Ourselves` | `None` | undefined |
| shurima_ideas.txt | `SHU_infrastructure_bonus` | `generic_construction_bonus` | undefined |
| shurima_ideas.txt | `SHU_legitimate_ruler` | `GFX_goal_generic_ruler` | undefined |
| shurima_ideas.txt | `SHU_military_glory` | `generic_aggression` | undefined |
| shurima_ideas.txt | `Shurima_scattered` | `SHU_shurima_scattered-1240` | texture-missing:gfx/interface/ideas/shurima-ideas/SHU_shurima_scattered.dds |
| shurima_ideas.txt | `ascendant_supremacy` | `generic_aggression` | undefined |
| shurima_ideas.txt | `idea_no_more_hunger` | `GFX_idea_generic_agriculture` | undefined |
| shurima_ideas.txt | `shuriman_recognition` | `None` | undefined |
| shurima_ideas.txt | `tribal_council` | `None` | undefined |
| shurima_ideas.txt | `tribal_family` | `None` | undefined |
| shurima_ideas.txt | `tribal_recognition` | `None` | undefined |
| shurima_ideas.txt | `tribal_respect` | `None` | undefined |
| shurima_ideas.txt | `tribal_ties` | `None` | undefined |
| shurima_ideas.txt | `tribe_law` | `None` | undefined |
| targon_ideas.txt | `TAR_blessing_of_the_mountain` | `generic_resource_bonus` | undefined |
| targon_ideas.txt | `TAR_celestial_pilgrimage` | `generic_stability_bonus` | undefined |
| targon_ideas.txt | `TAR_celestial_unity` | `generic_stability_bonus` | undefined |
| targon_ideas.txt | `TAR_challange` | `generic_political_pressure` | undefined |
| targon_ideas.txt | `TAR_crusade_of_light` | `generic_major_war` | undefined |
| targon_ideas.txt | `TAR_daylights_crusade` | `generic_militarism` | undefined |
| targon_ideas.txt | `TAR_divine_mandate` | `generic_theocracy_drift_bonus` | undefined |
| targon_ideas.txt | `TAR_echo_of_oppression` | `generic_resistance_support` | undefined |
| targon_ideas.txt | `TAR_lunar_dominion` | `generic_political_pressure` | undefined |
| targon_ideas.txt | `TAR_lunari_compromise` | `generic_stability_bonus` | undefined |
| targon_ideas.txt | `TAR_lunari_dominance` | `GFX_idea_TAR_lunari_dominance` | undefined |
| targon_ideas.txt | `TAR_lunari_endurance` | `GFX_idea_TAR_lunari_endurance` | undefined |
| targon_ideas.txt | `TAR_lunari_reformation` | `GFX_idea_TAR_lunari_revolution` | undefined |
| targon_ideas.txt | `TAR_lunari_rejection` | `GFX_idea_TAR_lunari_dominance` | undefined |
| targon_ideas.txt | `TAR_lunari_revolution` | `GFX_idea_TAR_lunari_revolution` | undefined |
| targon_ideas.txt | `TAR_peaceful_path` | `generic_political_reform` | undefined |
| targon_ideas.txt | `TAR_peaceful_reforms` | `GFX_idea_peaceful_reforms` | undefined |
| targon_ideas.txt | `TAR_pilgrimage_tax` | `generic_economy_bonus` | undefined |
| targon_ideas.txt | `TAR_rakkor_tenacity` | `generic_aggression` | undefined |
| targon_ideas.txt | `TAR_reformer_ally` | `generic_political_reform` | undefined |
| targon_ideas.txt | `TAR_reformers` | `generic_political_reform` | undefined |
| targon_ideas.txt | `TAR_scorn_of_the_moon` | `generic_resistance_bonus` | undefined |
| targon_ideas.txt | `TAR_shadows_of_the_past` | `generic_resistance_support` | undefined |
| targon_ideas.txt | `TAR_solar_ascendancy` | `generic_religious_zeal` | undefined |
| targon_ideas.txt | `TAR_solar_sanctification` | `generic_construction_bonus` | undefined |
| targon_ideas.txt | `TAR_solari_compromise` | `generic_stability_bonus` | undefined |
| targon_ideas.txt | `TAR_solari_supremacy` | `GFX_idea_solari_supremacy` | undefined |
| targon_ideas.txt | `TAR_solari_supreme_commander` | `generic_aggression` | undefined |
| targon_ideas.txt | `TAR_summit_harvest_idea` | `generic_resources_bonus` | undefined |
| targon_ideas.txt | `TAR_tithes_of_faith` | `generic_tax_bonus` | undefined |
| targon_ideas.txt | `TAR_tolerance_policy` | `generic_stability_bonus` | undefined |
| targon_ideas.txt | `TAR_wrath_of_the_moon` | `generic_attack_bonus` | undefined |
| targon_ideas.txt | `TAR_zealous_crusader` | `generic_major_war` | undefined |
| targon_ideas.txt | `purist_policy` | `generic_religious_zeal` | undefined |
| void_ideas.txt | `Active_Void_Threats` | `Unknown_picture` | undefined |
| void_ideas.txt | `Barren_wasteland` | `None` | undefined |
| void_ideas.txt | `No_Void_Threats` | `Unknown_picture` | undefined |

### Borrowed or duplicate spirit icons

- `AUR_fisheries` ("Fishery", granted by focus `AUR_fisheries`) uses `GFX_AUR_Fish`, which is also the Aurma Fish Trade icon. A dedicated `GFX_AUR_Fisheries` sprite is already registered in `interface/_ideas.gfx:15` (gfx/interface/ideas/aurma-ideas/AurmaFisheries.dds) but isn't used.

## 4. Spirits referenced in script but defined nowhere

- `void_army`: `common/on_actions/voi_on_actions.txt:10` removes it. Its `add_ideas` in `void_focus.txt:85` is commented out and no definition exists.
- `VOI_banditry`: `common/decisions/VOI_dec.txt:471` requires `has_idea = VOI_banditry` in `visible`, so the northern-resistance decision can never show.

(The other mod-tag references, such as `SHU_imperial_engineers`, `PIL_academy_advisor` and `ZAU_*`, are advisor `idea_token`s and resolve correctly.)

## 5. Spirits that exist but do nothing (no modifier)

Planner.md calls these "empty spirits remain gameplay gaps". Some are deliberately flavour-only or used as flags, so check the intent before adding modifiers.

- **AFK_TAG_ideas.txt**: `AFK_exemplaryidea_I`
- **PIL_institutions.txt**: `PIL_public_licensing_policy`
- **ZAU_institutions.txt**: `ZAU_exclusive_purchasing`
- **aurma_ideas.txt**: `AUR_national_identity`
- **raider_ideas.txt**: `jungle_machine`
- **shurima_ideas.txt**: `Lawful_slavery`, `Lawless_slavery`, `Offensive_War_Bonus`, `Rebuilding_Ourselves`, `SHU_lunari_air_support`, `SHU_solari_air_support`, `SHU_targonian_air_support`, `Shuriman_guilt`, `Shuriman_hybris`, `Shuriman_shame`, `Shuriman_struggle`, `The_great_fall`, `armada_on_conquest`, `ascended_armada`, `aurman_arriving_idea`, `aurman_dockyards_idea`, `azir_accepted`, `azir_rejected`, `better_navy`, `central_management`, `diplomacy_approach`, `high_legitimcy`, `local_management`, `low_legitimcy`, `lunari_supporter`, `marai_dockyards_idea`, `medium_legitimcy`, `nazuman_dockyards`, `rakkor_supporter`, `recyclement`, `refurbishment`, `segregation`, `servitude`, `shuriman_armada`, `shuriman_recognition`, `sivir_accepted`, `sivir_rejected`, `solari_supporter`, `tribal_council`, `tribal_family`, `tribal_recognition`, `tribal_respect`, `tribal_ties`, `tribe_law`, `united_railway`, `unsure_rule`, `weaker_navy`
- **targon_ideas.txt**: `big_sun`, `shuriman_support_lunari`, `shuriman_support_solari`, `sun_servitude`
- **void_ideas.txt**: `Active_Void_Threats`, `Barren_wasteland`, `Icathian_agriculture`, `Icathian_wasteland`, `Kohir`, `No_Void_Threats`, `void_resistance`, `void_resistance2`, `void_resistance3`

## 6. Spirits planned in the docs but not yet built

- Lion Riders (Shurima): currently tied to a RAJ-only vanilla spirit. Planner records a proposal for a dedicated SHU spirit.
- Nazumah *Strengthen the Hunters*: adds a nonexistent template "Special Hunter Division". Only the irregulars idea applies.
- Nazumah Eastern Hunters: missing binding, recorded as a gameplay gap (Planner coverage note, Nazumah 62/76).
- Nazumah *Utilize Our Strengths*: the production and research ideas are unreachable for NAZ because they branch on vanilla warlord tags *(author decision)*.
- `_info/TODO`: "Expanded National Spirits and Events", plus *Fix Icathia / Xerath / Targon — Ideas*. These are listed as goals with no named spirits.
