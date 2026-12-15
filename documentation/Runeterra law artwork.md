# Runeterra law artwork

## Art versions · 12 December 2026

Keep the first edition as [Alpha](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Alpha>) and the first revision as [Beta](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Beta>). [Delta](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Delta>) is installed over Beta. Keep each version's original sheets, named exports, header strip, previews and hash manifest together. Keep the runtime sprite names stable. Only the live edition belongs in the game folders.

### Delta · 12 December 2026

[Faction contact sheet](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Delta/catalog.png>) · [Ideology art](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Delta/ideology.png>) · [Header and northern portraits](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Delta/panel.png>)

The War Council uses three winged helms over a campaign map. Economic Policies has a vertical arrow above coins. The combined religious badge follows the luminous disc and inset crescent between Diana and Leona in [Rise With Me](https://universe.leagueoflegends.com/en_US/story/rise-with-me/). Separate Solari, Lunari and Rakkor spirit pictures use the shield, moon and mountain. All other law badges keep the Beta version.

Each faction row has seven portraits, one emblem of authority and two pictures for ideas or spirits. These represent regional institutions and original ordinary people. Their invented faces and heraldry are campaign art. The sources for the northern distinctions include [Riot's Freljord overview](https://universe.leagueoflegends.com/en_US/region/freljord/) and [Lissandra's LoR card interactions](https://wiki.leagueoflegends.com/en-us/LoR%3A04FR005). The Frostguard priesthood, wardens and Watchers have separate symbols. New Frostguard generated names follow the existing Frostwarden and Rimeholt naming pattern. No champion portrait, political drift, recruitment gate or focus art was changed.

| Set | Countries or use |
|---|---|
| ION | ION, BHL, SXN, HJO, ZHY |
| NOX | NOX, DEL, WAR, NIO, BLZ, TRS, UZR. Existing locally recruited Shuriman auxiliary roles keep a Shuriman face. |
| SHU | SHU, NAZ, XER, RAI, SHK, GWS, GES, GSD, JKL, WRL, NAS, CRY, KAL, AUR |
| Separate northern pools | FRO, AVA, WIN, URS, SKA, TOK, VAR and TGC each have their own set. FRC is the second Frostguard set, for civil specialists. |
| Other individual pools | DEM, MRE, TAR, PLT, ZAU, BLG, IXT, SHI, ICA, VOI, MAR, CQI, HLD, STO, PLY, ARB, RIJ, NOC, KLS, BLH, TRB, KUM, MUD, HAR, BLI |
| Additional art | TRL is the troll art key, including Frostguard auxiliaries. BND is a reserve Bandle City set. Neither creates a country. |

The [adviser history](../history/general/generic_advisors.txt) routes the original five generation passes through [regional portraits](../common/scripted_effects/rt_faction_portraits.txt). The underlying template comes from Quarior 3297129305. Review it for changes on dependency updates. Unmapped countries retain the original fallback. Authored appointments, DLC gates and mod_country_done still take precedence. There are 59 country routes. Existing modern political trait titles and drift effects remain. Some faces recur across jobs in the same pool. The art inventory includes unused alternatives.

Run `python -B tools/validate_rt_faction_art.py` and the [law checks](<Runeterra National Laws - 990.md>). A fresh 990 FRO campaign should show the political specialists in Economic Policies, with the intelligence adviser subject to the existing DLC and agency conditions. Compare the five appointed War Council candidates and check the new frames at normal scale. Verify native results separately. An old campaign can retain the original generated characters.

The design question for each policy is who holds power and whose interests the decision serves. Use local institutions, objects and consequences to show that relationship. The OWB slot table is a structural reference. This art pass keeps the current Runeterra appointments and laws.

| Beta symbol | Meaning in the panel |
|---|---|
| Three helmets over a red map | War Council, frame 3 of 7. The three roles borrow from the [Trifarix](https://universe.leagueoflegends.com/en_US/story/champion/darius/). This shared symbol makes no claim that the Trifarix governs in 990. The other three trials are on sheet 3, row 4, columns 1–3. |
| Mask and roll / opened petricite cuff | Registering a mage and putting power in a mage's hands have different beneficiaries. The cuff draws on [Sylas](https://universe.leagueoflegends.com/en_US/story/champion/sylas/). |
| Frostguard headdress / hand under ice / bow over the hearth | Separate the keepers of the faith, the people under their custody and the households that depend on the harvest. |
| Sun Disc above a collar, breaking chains, or behind bars | Distinguish regulation, abolition and continued captivity under the same Shuriman authority. |
| [Jax's light](https://universe.leagueoflegends.com/en_US/story/champion/jax/) / [Kai’Sa's living shell](https://universe.leagueoflegends.com/en_US/story/champion/kaisa/) | Icathia's Purist and Hybrid routes give different answers to what can survive the Void. The associations are campaign interpretations. |
| Detour, bridge and cut root | An echo of [Ivern and the God-Willow](https://universe.leagueoflegends.com/en_US/story/champion/ivern/). The three road decisions show the fate of a local grove. |

These are original illustrations. Shared badges also appear outside their inspiration region. Their motifs do not imply a particular ruler, technology unlock or religious settlement.

## Binding inventory

12 December 2026 · Original generated regional badges, using the supplied panel as a style and sizing reference. [Bindings](../interface/rt_law_badges.gfx) · [Installed textures](../gfx/interface/ideas/rt_laws) · [Local production sheets and preview](<E:/Local Repo/Runeterra-diagnostics/rt-politics-five>)

Three transparent source sheets in row order, 16 + 16 + 12 = 44 illustrations. Sheet coordinates start at 1. Each design has a 60 × 68 law export or a 32 × 31 decision export where used. Both sizes share an illustration. The ledger distinguishes the six-book index from direct decisions. Counts describe bindings across routes, not simultaneous availability. The unchanged generic pictures remain intentional fallbacks. No focus or character art was replaced.

The installation scan resolved all 85 new sprite paths. The 42 large and 43 small exports share 41 designs. The index contains 204 decision entries including navigation and read-only outcomes. Check size, framing and game tooltips on a fresh game.

| Sheet · row · column | Badge | Idea consumers | Direct decisions | Index uses |
|---|---|---|---|---:|
| 1 · 1 · 1 | muster | limited_conscription, rt_nlaw_cry_claim, rt_nlaw_nio_rolls, rt_magic_registered_mages | rt_caravan_check_register | 5 |
| 1 · 1 · 2 | levy | rt_recruit_local_levies | — | 4 |
| 1 · 1 · 3 | pact | rt_subject_custom, rt_covenant_roads | — | 6 |
| 1 · 1 · 4 | channel | rt_nlaw_mre_asylum, rt_mage_status_custom, rt_mage_service_custom | — | 6 |
| 1 · 2 · 1 | officer | rt_order_city_guard, rt_officers_military_academy | — | 1 |
| 1 · 2 · 2 | banners | rt_recruit_integrated_levies, rt_training_drill | — | 3 |
| 1 · 2 · 3 | works | rt_contracts, rt_nlaw_zau_ventilation, rt_workshop_masters | — | 8 |
| 1 · 2 · 4 | caravan | export_focus, rt_contact_customary | — | 11 |
| 1 · 3 · 1 | harvest | rt_granaries, rt_nlaw_ava_harvest, rt_tenure_custom | — | 5 |
| 1 · 3 · 2 | citadel | rt_nlaw_enclave_refuge, rt_admin_centralized_state | XER_seize_the_slaver_estates | 0 |
| 1 · 3 · 3 | crown | rt_society_houses, rt_council_executive | — | 5 |
| 1 · 3 · 4 | scales | rt_nlaw_cry_compensation, rt_nlaw_mre_testimony, rt_courts_code, rt_standing_citizen | SHU_pass_slave_rights_act | 10 |
| 1 · 4 · 1 | freedom | rt_nlaw_hearth_kin, rt_bondage_free, rt_freedom_abolished | SHU_outlaw_lawless_slavery, XER_decree_abolition, SHU_enforce_emancipation | 12 |
| 1 · 4 · 2 | arcana | rt_nlaw_order_conclave, rt_magic_customary | — | 12 |
| 1 · 4 · 3 | eclipse | rt_faith_state_cult | — | 4 |
| 1 · 4 · 4 | grove | rt_nlaw_nio_groves, rt_wild_magic_groves, rt_covenant_guards | rt_grove_make_restitution | 5 |
| 2 · 1 · 1 | hood | rt_nlaw_fro_keepers | — | 4 |
| 2 · 1 · 2 | bear | rt_nlaw_urs_storm, rt_nlaw_urs_shrines | — | 1 |
| 2 · 1 · 3 | ice | rt_nlaw_fro_ice, rt_nlaw_thralls_custody | — | 1 |
| 2 · 1 · 4 | hearth | rt_nlaw_ava_hearth, rt_nlaw_win_share | — | 1 |
| 2 · 2 · 1 | sun | rt_freedom_service | SHU_establish_sun_service | 0 |
| 2 · 2 · 2 | bondage | rt_nlaw_hearth_season, rt_bondage_terms, rt_freedom_licensed | SHU_pass_slaver_rights_act | 0 |
| 2 · 2 · 3 | petition | rt_nlaw_order_petitions, rt_artifact_study, rt_freedom_rights | XER_enlist_the_freed | 4 |
| 2 · 2 · 4 | hybrid | rt_nlaw_hybrid_accord, rt_nlaw_hybrid_witness | — | 1 |
| 2 · 3 · 1 | lamp | rt_nlaw_purist_vow, rt_nlaw_purist_lamp | — | 5 |
| 2 · 3 · 2 | rift | rt_nlaw_void_tithe, rt_nlaw_void_chorus | — | 5 |
| 2 · 3 · 3 | wing | rt_stance_defence | — | 5 |
| 2 · 3 · 4 | banner | rt_paid_host, rt_nlaw_coast_billets | — | 6 |
| 2 · 4 · 1 | path | rt_nlaw_hybrid_guides | rt_grove_reroute | 1 |
| 2 · 4 · 2 | bridge | — | rt_grove_negotiate | 0 |
| 2 · 4 · 3 | breach | — | rt_grove_cross_boundary | 0 |
| 2 · 4 · 4 | compact | rt_courts_mediation, rt_subject_compact | rt_contingent_request | 1 |
| 3 · 1 · 1 | contracts | rt_nlaw_mud_charter, rt_bondage_custom, rt_treaty_witness | — | 2 |
| 3 · 1 · 2 | council | rt_nlaw_ava_voices, rt_council_custom | — | 36 |
| 3 · 1 · 3 | village | rt_admin_local_rule | — | 8 |
| 3 · 1 · 4 | standing | rt_standing_custom | SHU_pass_child_enslavement_bill | 0 |
| 3 · 2 · 1 | militia | volunteer_only, rt_reserves_drills | — | 4 |
| 3 · 2 · 2 | training | rt_training_local | — | 4 |
| 3 · 2 · 3 | ingots | rt_licensed_caravans, rt_wages_regular | — | 4 |
| 3 · 2 · 4 | market | civilian_economy | — | 5 |
| 3 · 3 · 1 | offering | rt_rites_custom, rt_faith_folk_worship | — | 5 |
| 3 · 3 · 2 | captain | rt_officers_local | — | 0 |
| 3 · 3 · 3 | prison | rt_nlaw_hearth_captives, rt_freedom_pens, rt_freedom_state | — | 4 |
| 3 · 3 · 4 | sceptre | rt_magic_sanctioned_orders, rt_mage_service_order | XER_appoint_ascendant_magistrates | 0 |
