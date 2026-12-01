# Freljord v2 handoff: implementation plan (1 December 2026)

Source: `E:/Downloads/Freljord_990_Complete_Production_Handoff_v2.md` (125 focuses, 39 chains, 113 options). No game files have been changed yet.

## Current state (verified)
- Trees exist, untracked: `common/national_focus/{AVA,WIN,FRO,URS}_freljord_focus.txt` (34/32/31/28 focuses plus the weight-5 empty fallback). The graph and forks match the handoff. Every reward is a placeholder: `add_political_power = 35` and `FRE_focus_content_pending_tt`.
- `focus_FRE_freljord_l_english.yml` titles are fine. Its descriptions are design notes; replace them with the handoff's **Description** lines.
- No Freljord events exist. Namespaces `ava_freljord`, `win_freljord`, `fro_freljord`, `urs_freljord`, `WIN_winter` and `URS_winter` are free.
- Recruited at start: AVA_ashe, AVA_tryndamere, AVA_braum (advisor), AVA_gragas (advisor), WIN_sejuani, WIN_olaf, WIN_udyr, FRO_lissandra, FRO_trundle (FRO corps commander), URS_volibear.
- Tags in the load order: AVA, WIN, FRO, URS, DEM, NOX, MRE and VOI. There is **no** Troll, Notai, ICC, Ornn or Aurora actor, so use the handoff's R/domestic fallbacks or a bounded `random_list` for an independent reply (Ornn).
- The historical-AI trigger is vanilla `is_historical_focus_on`, which is already used 103 times in this mod.
- Existing ideas: AVA_cryophoenix_vigil, AVA_heart_of_the_blue, FRO_prehistoric_fury, URS_fire_below_the_mountain. Decision category art: `GFX_freljord_{blue,red}[_black]_icon_category`.
- Encoding: script files are ASCII/UTF-8 without BOM; loc files are UTF-8 with BOM.

## Rules
- Fork focuses use `available = { has_country_flag = <route> }`, with the flag set by that chain's event option. A focuses and A options get `factor = 0` under `is_historical_focus_on = yes`.
- Leave out A options that have no approved focus or action: AVA E08 custody, E09 claim forge and E10 force; WIN E10 submission war; FRO E02 experiment and E08 retention; URS E02 impose and E09 enforce wild. Also leave out R options with no mechanic (FRO E04 leak).
- Cross-country offers set a pending flag and a hidden 21-day expiry check, so the requester can never deadlock.
- Agreed constants (from the WIN-URS and WIN-AVA interface docs):
  - The river offer is free.
  - Cauldron terms: WIN pays 25 PP and 100 infantry_equipment once the 60-day expedition starts. Success gives one 180-day −10% supply-consumption spirit; nothing is permanent.
  - Relief request: 25 PP. AVA spends 20 support_equipment.
  - Peace: 30 PP and a 180-day observation.
- Graph fix flagged by the handoff: make `FRO_the_common_enemy` and `FRO_the_frostguard_ascendant` mutually exclusive.
- Retitle three route-insensitive titles: `WIN_dead_of_winter` becomes winter-warfare training, `FRO_seize_the_heart_of_the_blue` becomes "Pursue the Heart of the Blue", and `AVA_adopt_not_conquer` keeps its name but gets a route-conditional reward.

## Which focus fires which chain
- **AVA:**
  - Chain events: remember_the_ebrataal→E01 (pledges), rakelstake_summit→E02, adopt_not_conquer→E03, a_seat_at_the_hearth→E04, bloodsworn_pact→E05, defenders_of_the_weak→E06, songs_of_the_old_gods→E07, a_song_in_the_snow→E08, forge_beneath_the_mountain→E09, broken_oath→E10 (peace offer to WIN `ava_freljord.50–.52`).
  - Other focus effects: southern_trade sends a DEM trade offer (.40–.43), hearth_shield_militia adds a division template, and hold_the_passes builds border bunkers.
- **WIN:**
  - Chain events: the_raid_that_made_us→E01, winter_stores→E02 (relief to AVA via `WIN_winter.10–.12`), glory_in_death→E03, voices_of_the_wild→E04 (Udyr stance decisions), silence_for_the_damned→E05 (`WIN_winter.30–.32`, URS counter .36), failed_mammoth_hunt→E06 (+ .61 recovery), cauldron_expedition→E07 (`WIN_winter.20–.25`, `URS_winter.1`), warmothers_choice→E08, a_stranger_in_chains→E09 (MRE), dead_of_winter→E10 (raid decision).
  - `price_of_the_bear` requires `WIN_river_resolved`.
- **FRO:**
  - Seal mechanic: variable `FRO_seal_integrity` starts at 60 and is clamped to 0–100. A crisis event fires below 25.
  - Chain events: sisters_beneath_the_ice→E01, eye_in_the_abyss→E02, price_of_the_seal→E03, voice_of_the_frostpriests→E04, sentinels→E05, troll_kings_bargain→E06 (Trundle is FRO's), notai_foundlings→E07, a_song_beneath_the_ice→E08, child_of_ancient_ice→E09, north_must_endure→E10 (notifies AVA, WIN and URS).
  - Decisions: dreamwalk, reinforce and harvest.
- **URS:**
  - Chain events: the_old_ways→E01, forgotten_shrines→E02, hunt_and_the_horde→E03, spirit_walkers_warning→E06, what_the_bear_demands→E07, forge_and_the_storm→E08 (Ornn random reply), mortal_frontier→E09.
  - E04 and E05 are the URS-side recipient events in the WIN_winter exchange. river_city_bargain and stolen_cauldron only read that state.
- **Pledges:** each pledge is a small idea, replaced by `<TAG>_promise_kept` when its qualifying focus completes:
  - AVA: law_of_the_hearth, winter_reserves, a_shield_for_the_north, tribal_assembly.
  - WIN: blooded_warriors, feed_the_warband, old_gods_remember, borders_we_choose.

## Files to create
- `events/{AVA,WIN,FRO,URS}_freljord_events.txt`
- `common/decisions/FRE_freljord_decisions.txt` and its category file
- `common/opinion_modifiers/FRE_freljord_opinion.txt`
- `common/scripted_effects/FRE_freljord_effects.txt`
- Ideas appended to `freljord_ideas.txt`
- `localisation/english/FRE_freljord_events_l_english.yml`

Then rewrite the focus rewards. A Python generator that keeps id, icon, x/y, cost, prerequisites and mutually_exclusive is the safest way.

Event pictures: vanilla `GFX_report_event_finnish_soldiers_snow`, `bad_harvest`, `generic_funeral`, `generic_sign_treaty1`, `generic_parliament`, `generic_rally`, `soviet_tanks_snow`.

Idea pictures: vanilla `generic_pp_unity_bonus`, `generic_morale_bonus`, `generic_agrarian_society`, `generic_fortify_the_borders`, `generic_research_bonus`, `citizen_militia_1`, `generic_supply_lines`, `generic_stockpile_preparation`, `raj_risk_of_famine`.

## Left outside this pass
- Custom focus icons and event banners (art briefs are in the handoff).
- `ai_strategy_plans`.
- Reconciling the 61-node approved WIN design with the 32-node tree here.
- In-game, save/reload and multiplayer testing.

## Status - implemented 1 December 2026
Implemented as planned; see the Planner.md entry "Freljord v2 handoff implemented". Two simplifications:
- The Cauldron "consider terms" step (`.33`) is merged into the URS reply, so URS lends directly via `WIN_winter.34`.
- Events rely on the engine's event timeout plus the 21-day hidden expiry, instead of a separate 30-day deadline.

Pre-edit copies of the focus files and focus loc are in the job temp folder only; they were untracked and are not in git.
