# Runeterra country checks

Static review of the local Azir checkout with Workshop Runeterra and Runeterra Radio. Each verified check earns one point. An empty box means the check is incomplete or could not be verified. Scores measure implementation in source. Gameplay, visuals, multiplayer, lore approval and release readiness require separate evidence. Existing author closures, including Aurma, stand.

The 78 entries cover 62 landed countries and 16 other registrations, including test and territory tags. KAL uses the populated Kalamanda history. Empty histories with the same tag were ignored. The six older catalogue entries at the end are excluded from totals.

| Score | Landed in 990 | Other tags |
|---|---|---|
| 5/5 | [AVA](#ava), [BHL](#bhl), [DEM](#dem), [FRO](#fro), [ION](#ion), [NAZ](#naz), [NOX](#nox), [PLT](#plt), [TAR](#tar), [VOI](#voi), [WIN](#win), [XER](#xer), [ZAU](#zau), [ZHY](#zhy) | — |
| 4/5 | [AUR](#aur), [DEL](#del), [NAS](#nas), [NIO](#nio), [SHK](#shk), [URS](#urs), [WAR](#war) | [MRE](#mre) |
| 3/5 | [BLZ](#blz), [CRY](#cry), [GES](#ges), [GWS](#gws), [HAR](#har), [HJO](#hjo), [IXT](#ixt), [JKL](#jkl), [MUD](#mud), [SHI](#shi), [SHU](#shu), [SXN](#sxn) | — |
| 2/5 | [ARB](#arb), [BLG](#blg), [BLH](#blh), [CQI](#cqi), [FRT](#frt), [HLD](#hld), [KLS](#kls), [KUM](#kum), [NOC](#noc), [NTA](#nta), [PLY](#ply), [RIJ](#rij), [SKA](#ska), [STO](#sto), [TGC](#tgc), [TOK](#tok), [VAR](#var) | — |
| 1/5 | [FOC](#foc), [KAL](#kal), [NBC](#nbc), [STP](#stp) | [RAI](#rai), [TRB](#trb), [WRL](#wrl) |
| 0/5 | [BKT](#bkt), [DAV](#dav), [ICC](#icc), [LFR](#lfr), [MGT](#mgt), [RSW](#rsw), [SWF](#swf), [VLR](#vlr) | [BLI](#bli), [EBT](#ebt), [GSD](#gsd), [ICA](#ica), [ICV](#icv), [MAR](#mar), [STT](#stt), [TRS](#trs), [TST](#tst), [UZR](#uzr), [XYZ](#xyz), [YET](#yet) |

### How to read the checks

- **Focuses** requires a country selector or a tailored shared tree. Counts include shared branches. The scan checked prerequisite paths, English titles, rewards, direct event IDs and idea definitions. The scripted Demacia transition counts. Counts for Ionia show each selector separately.
- **Ideas** requires a national spirit with a country grant, English name and gameplay effect. A shared regional spirit can qualify. Each passing row gives an example. Known gaps in the active set are flagged. Generic laws alone earn no point.
- **Characters** requires a named leader matching the ruling party and a recruited roster with definitions, roles or story uses, portrait links and resolved explicit traits. The row gives the first unresolved item. Implicit portrait fallbacks remain unverified.
- **Start** requires a deployed opening with research covering its equipment, explicit research slots, defined recruits and resolved starting ideas and laws. Defaults count. SHU and VOI intentionally start with zero slots. Counts show direct history recruits and spirits, plus research including startup grants. Equipment coverage measures access, not stockpile quantities.
- **Models** requires a scripted unit model or verified shared guard route with an entity, mesh and textures. Infantry variants alone lack a verified selection path. The asset manifest is stale, so the checks use live files.

See the [equipment register](<technology-990/990 country starting equipment.csv>), [character catalogue](<Runeterra Character Catalog - country coverage.csv>) and [detailed checklist](<Country and Faction Completion Checklist.md>). Source locations include [trees](../common/national_focus), [ideas](../common/ideas), [histories](../history/countries), [characters](../common/characters) and [entities](../gfx/entities).

# Landed in 990

## ARB

Arbormark · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Magistrater Arjen — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for ARB.
- [ ] **Models** — No country-specific scripted 3D override verified.

## AUR

Aurma · **4/5**

- [x] **Focuses** — `aurma_focus.txt` (51).
- [x] **Ideas** — `AUR_fisheries` in `aurma_ideas.txt`, granted by `aurma_focus.txt`.
- [x] **Characters** — 4 recruits, Mistress Arathmae — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 4 history recruits, 1 spirit, default laws. Equipment needs covered for AUR.
- [ ] **Models** — No country-specific scripted 3D override verified.

## AVA

Avarosa · **5/5**

- [x] **Focuses** — `AVA_freljord_focus.txt` (37).
- [x] **Ideas** — `AVA_northern_scouts` in `AVA_northern_scouts.txt`, granted by `AVA_freljord_focus.txt`.
- [x] **Characters** — 8 recruits, AVA_ashe — ruler, roles and portraits linked.
- [x] **Start** — 15 techs, 8 history recruits, 0 spirits, default laws. Equipment needs covered for AVA.
- [x] **Models** — Scripted 3D override AVA_ashe_champion_entity, 5 infantry variants.

## BHL

Bahrl · **5/5**

- [x] **Focuses** — `BHL_province_focus.txt` (77).
- [x] **Ideas** — `BHL_halls_1` in `BHL_990_council_spirits.txt`, granted by `BHL_province_focus.txt`.
- [x] **Characters** — 7 recruits. The provincial moot uses the neutral silhouette.
- [x] **Start** — 9 techs, 7 history recruits, 2 spirits, default laws. Equipment needs covered for BHL_provincial_990.
- [x] **Models** — Master Yi and Wukong recruited in BHL history, both shared Ionian guard models verified.

## BKT

Broken Tooth · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for BKT.
- [ ] **Models** — No country-specific scripted 3D override verified.

## BLG

Bilgewater · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — Three opening spirits verified. Six further spirits in `BLG_bilgewater.txt` lack verified grants.
- [ ] **Characters** — 8 recruits, Captain Fortune — BLG_rafen portrait unresolved.
- [x] **Start** — 14 techs, 8 history recruits, 3 spirits, default laws. Equipment needs covered for BLG.
- [x] **Models** — Scripted 3D override BLG_fortune_champion_entity, 31 infantry variants.

## BLH

Boleham · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Benjamin Falur — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for BLH.
- [ ] **Models** — No country-specific scripted 3D override verified.

## BLZ

Bel'zhun · **3/5**

- [x] **Focuses** — `BLZ_port_tree.txt` (96).
- [x] **Ideas** — `BLZ_two_sides_of_port` in `BLZ_port_baseline.txt`, granted by `BLZ - Bel'zhun.txt`.
- [x] **Characters** — 4 recruits, Dorrik — ruler, roles and portraits linked.
- [ ] **Start** — Research slots implicit. 4 techs, 4 history recruits, 1 spirit, default laws. Equipment needs covered for BLZ.
- [ ] **Models** — No country-specific scripted 3D override verified.

## CQI

Conquerer Isles · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Explorer Jack Stormer — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for CQI.
- [ ] **Models** — No country-specific scripted 3D override verified.

## CRY

Crystal Scar · **3/5**

- [x] **Focuses** — `CRY_focus.txt` (18).
- [x] **Ideas** — `CRY_crystal_trade_house` in `CRY_crystal_scar_ideas.txt`, granted by `CRY_focus.txt`.
- [ ] **Characters** — 5 recruits, CRY_ferros_council — CRY_ferros_council portrait unresolved.
- [x] **Start** — 14 techs, 5 history recruits, 1 spirit, default laws. Equipment needs covered for CRY.
- [ ] **Models** — No country-specific scripted 3D override verified.

## DAV

Da'arvong · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, DAV_theocracy_leader_1 — only a ruler verified.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for DAV.
- [ ] **Models** — No country-specific scripted 3D override verified.

## DEL

The Delverhold · **4/5**

- [x] **Focuses** — `DEL_accounts_tree.txt` (96).
- [x] **Ideas** — `DEL_exemption_roads` in `DEL_exemption_contract.txt`, granted by `DEL_accounts_tree.txt`.
- [x] **Characters** — 4 recruits, Alyssa Roshka Gloriana val-Lokan — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for DEL.
- [ ] **Models** — No country-specific scripted 3D override verified.

## DEM

Demacia · **5/5**

- [x] **Focuses** — `DEM.txt` (95).
- [x] **Ideas** — `petricite_kingdom` in `DEM.txt`, granted by `DEM - Demacia.txt`.
- [x] **Characters** — 34 recruits, jarvin3 — ruler, roles and portraits linked.
- [x] **Start** — 23 techs, 34 history recruits, 2 spirits, limited_conscription. Equipment needs covered for DEM.
- [x] **Models** — 9 distinct scripted 3D overrides including DEM_fiora_champion_entity, 16 infantry variants.

## FOC

Frost-Oath Clan · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 1 recruit, FOC_vrynna — ruler, roles and portraits linked.
- [ ] **Start** — Research slots implicit. 12 techs, 1 history recruits, 0 spirits, default laws. Equipment needs covered for FOC.
- [ ] **Models** — No country-specific scripted 3D override verified.

## FRO

Frostguard · **5/5**

- [x] **Focuses** — `FRO_freljord_focus.txt` (66).
- [x] **Ideas** — `FRO_true_ice_harvest` in `FRE_freljord_route_ideas.txt`, granted by `FRO_freljord_focus.txt`.
- [x] **Characters** — 13 recruits, FRO_lissandra — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 13 history recruits, 0 spirits, default laws. Equipment needs covered for FRO.
- [x] **Models** — Scripted 3D override FRO_lissandra_champion_entity, 2 infantry variants.

## FRT

Frost Troll · **2/5**

- [x] **Focuses** — `FRT_troll_kingdom.txt` (133).
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 1 recruit, FRT_trundle — ruler, roles and portraits linked.
- [ ] **Start** — Research slots implicit. 12 techs, 1 history recruits, 0 spirits, default laws. Equipment needs covered for FRT.
- [ ] **Models** — No country-specific scripted 3D override verified, 8 infantry variants.

## GES

Great Eastern Sai · **3/5**

- [x] **Focuses** — `rt_ges_raider_focus.txt` (15).
- [x] **Ideas** — `GES_eastern_waymarks_idea` in `rt_sai_raider_ideas.txt`, granted by `rt_ges_raider_focus.txt`.
- [x] **Characters** — 4 recruits, Safir — ruler, roles and portraits linked.
- [ ] **Start** — No direct opening deployment verified. 12 techs, 4 history recruits, 2 spirits, default laws.
- [ ] **Models** — No country-specific scripted 3D override verified.

## GWS

Great Western Sai · **3/5**

- [x] **Focuses** — `rt_gws_raider_focus.txt` (15).
- [x] **Ideas** — `GWS_western_passes_idea` in `rt_sai_raider_ideas.txt`, granted by `rt_gws_raider_focus.txt`.
- [x] **Characters** — 4 recruits, Nafir — ruler, roles and portraits linked.
- [ ] **Start** — No direct opening deployment verified. 12 techs, 4 history recruits, 2 spirits, default laws.
- [ ] **Models** — No country-specific scripted 3D override verified.

## HAR

Harelport · **3/5**

- [x] **Focuses** — `HAR_delta_focus.txt` (97).
- [x] **Ideas** — `HAR_delta_pilot_network` in `HAR_delta_ideas.txt`, granted by `HAR_delta_events.txt`.
- [x] **Characters** — 4 recruits, HAR_mateo_valdivia — ruler, roles and portraits linked.
- [ ] **Start** — Research slots implicit. 3 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for HAR.
- [ ] **Models** — No country-specific scripted 3D override verified.

## HJO

Hojosa · **3/5**

- [x] **Focuses** — `HJO_provincial_990.txt` (79).
- [x] **Ideas** — `HJO_councils_2` in `HJO_990_council_spirits.txt`, granted by `HJO_provincial_990.txt`.
- [ ] **Characters** — 5 recruits, HJO_provincial_moot — HJO_provincial_moot portrait unresolved.
- [x] **Start** — 10 techs, 5 history recruits, 1 spirit, default laws. Equipment needs covered for HJO_provincial_990.
- [ ] **Models** — Shared Ionian guard categories allow this tag, eligible appointment unverified.

## HLD

Holdrum · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Brannin of Sea — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for HLD.
- [ ] **Models** — No country-specific scripted 3D override verified.

## ICC

Ice Children · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for ICC.
- [ ] **Models** — No country-specific scripted 3D override verified.

## ION

Ionia · **5/5**

- [x] **Focuses** — `ION_council_990.txt` (59), `ION_navori_990.txt` (158).
- [x] **Ideas** — `ION_cooperative_workshops` in `ION_constitution.txt`, granted by `ION_council_990.txt`.
- [x] **Characters** — 18 recruits. The Placidium Council uses the neutral silhouette.
- [x] **Start** — 17 techs, 18 history recruits, 3 spirits, default laws. Equipment needs covered for ION_provincial_990.
- [x] **Models** — 10 distinct scripted 3D overrides including ION_akali_champion_entity, 16 infantry variants.

## IXT

Ixtal · **3/5**

- [x] **Focuses** — `IXT_focus.txt` (83).
- [x] **Ideas** — `IXT_warden_defence` in `IXT_yun_tal.txt`, granted by `IXT_focus.txt`.
- [ ] **Characters** — 24 recruits, IXT_skarner — IXT_ind_captain_of_industry portrait unresolved.
- [x] **Start** — 13 techs, 24 history recruits, 0 spirits, default laws. Equipment needs covered for IXT.
- [ ] **Models** — No country-specific scripted 3D override verified, 6 infantry variants.

## JKL

Jakkel · **3/5**

- [x] **Focuses** — `rt_jkl_raider_focus.txt` (15).
- [x] **Ideas** — `JKL_jungle_guides_idea` in `rt_sai_raider_ideas.txt`, granted by `rt_jkl_raider_focus.txt`.
- [x] **Characters** — 4 recruits, Ira — ruler, roles and portraits linked.
- [ ] **Start** — No direct opening deployment verified. 12 techs, 4 history recruits, 3 spirits, default laws.
- [ ] **Models** — No country-specific scripted 3D override verified.

## KAL

Kalamanda · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [x] **Ideas** — `SHU_encircled_trade_state` in `SHU_frontier_status_ideas.txt`, granted by `KAL - Kalamanda.txt`.
- [ ] **Characters** — 0 recruits, Prince — only a ruler verified.
- [ ] **Start** — No direct character recruits. 14 techs, 0 history recruits, 1 spirit, default laws. Equipment needs covered for KAL.
- [ ] **Models** — No country-specific scripted 3D override verified.

## KLS

Kalstead · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Reckoner Sartu — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for KLS.
- [ ] **Models** — No country-specific scripted 3D override verified.

## KUM

Kumangra · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Tonnika Cazworth — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for KUM.
- [ ] **Models** — No country-specific scripted 3D override verified.

## LFR

Lokfari · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for LFR.
- [ ] **Models** — No country-specific scripted 3D override verified.

## MGT

Mother-Garde Tribe · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, MGT_chiefdom_leader_1 — only a ruler verified.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for MGT.
- [ ] **Models** — No country-specific scripted 3D override verified.

## MUD

Mudtown · **3/5**

- [x] **Focuses** — `MUD_focus.txt` (30).
- [x] **Ideas** — `MUD_no_oversight` in `MUD_mudtown_ideas.txt`, granted by `MUD - Mudtown.txt`.
- [x] **Characters** — 4 recruits, MUD_empty_chair — ruler, roles and portraits linked.
- [ ] **Start** — Research slots implicit. 2 techs, 4 history recruits, 3 spirits, default laws. Equipment needs covered for MUD.
- [ ] **Models** — No country-specific scripted 3D override verified.

## NAS

Nashramae · **4/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [x] **Ideas** — `SHU_encircled_trade_state` in `SHU_frontier_status_ideas.txt`, granted by `NAS - Nashramae.txt`.
- [x] **Characters** — 4 recruits, Akshan — ruler, roles and portraits linked.
- [x] **Start** — 14 techs, 4 history recruits, 1 spirit, default laws. Equipment needs covered for NAS.
- [x] **Models** — Scripted 3D override NAS_akshan_champion_entity.

## NAZ

Nazumah · **5/5**

- [x] **Focuses** — `nazumah_focus.txt` (81). Requires Waking the Tiger.
- [x] **Ideas** — `NAZ_Exotic_materials` in `nazumah_ideas.txt`, granted by `NAZ - Nazumah.txt`.
- [x] **Characters** — 8 recruits, NAZ_ksante — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 8 history recruits, 2 spirits, default laws. Equipment needs covered for NAZ.
- [x] **Models** — Scripted 3D override NAZ_ksante_champion_entity.

## NBC

Northern Barbarian Clan · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 1 recruit, NBC_tryndamere — ruler, roles and portraits linked.
- [ ] **Start** — Research slots implicit. 12 techs, 1 history recruits, 0 spirits, default laws. Equipment needs covered for NBC.
- [ ] **Models** — No country-specific scripted 3D override verified, 4 infantry variants.

## NIO

Noxian Ionia · **4/5**

- [x] **Focuses** — `NIO_politics.txt` (68).
- [x] **Ideas** — `NIO_trifarian_garrison` in `ION_starting_spirits.txt`, granted by `NIO - Noxian Ionia.txt`.
- [x] **Characters** — 7 recruits, NIO_colonial_administration — ruler, roles and portraits linked.
- [x] **Start** — 9 techs, 7 history recruits, 3 spirits, default laws. Equipment needs covered for NIO.
- [ ] **Models** — No country-specific scripted 3D override verified.

## NOC

Nockmirch · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Lord Kriel — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for NOC.
- [ ] **Models** — No country-specific scripted 3D override verified.

## NOX

Noxus · **5/5**

- [x] **Focuses** — `NOX_noxus_focus.txt` (123).
- [x] **Ideas** — `NOX_baseline_charter_of_obligations` in `NOX_baseline_hearings.txt`, granted by `NOX_noxus_focus.txt`.
- [x] **Characters** — 29 recruits, swainn — ruler, roles and portraits linked.
- [x] **Start** — 23 techs, 29 history recruits, 4 spirits, default laws. Equipment needs covered for NOX.
- [x] **Models** — 4 distinct scripted 3D overrides including NOX_darius_champion_entity, 12 infantry variants.

## NTA

Notai · **2/5**

- [x] **Focuses** — `NTA_focus.txt` (121).
- [x] **Ideas** — `NTA_notai_musicians` in `azir_freljord_opening.txt`, granted by `NTA - Notai.txt`.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 2 spirits, default laws. Equipment needs covered for NTA.
- [ ] **Models** — No country-specific scripted 3D override verified.

## PLT

Piltover · **5/5**

- [x] **Focuses** — `TC_PLT.txt` (218).
- [x] **Ideas** — `TC_piltover_spirit_patrol` in `TC_piltover.txt`, granted by `TC_PLT.txt`.
- [x] **Characters** — 8 recruits, The Council — ruler, roles and portraits linked.
- [x] **Start** — 18 techs, 8 history recruits, 0 spirits, default laws. Equipment needs covered for PLT.
- [x] **Models** — 2 distinct scripted 3D overrides including PLT_bramble_crawler_entity, 12 infantry variants.

## PLY

Palclyff · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Piarre Yaeshiff — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for PLY.
- [ ] **Models** — No country-specific scripted 3D override verified.

## RIJ

Rijenland · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Juren the Bold — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for RIJ.
- [ ] **Models** — No country-specific scripted 3D override verified.

## RSW

Red Snow · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for RSW.
- [ ] **Models** — No country-specific scripted 3D override verified.

## SHI

Shadow Isles · **3/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 5 recruits, Thresh — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 5 history recruits, 0 spirits, default laws. Equipment needs covered for SHI.
- [x] **Models** — Scripted 3D override SHI_thresh_champion_entity, 2 infantry variants.

## SHK

Shakkal · **4/5**

- [x] **Focuses** — `shakkal_focus.txt` (81).
- [x] **Ideas** — `SHK_the_sadists` in `shakkal_ideas.txt`, granted by `shakkal_focus.txt`.
- [x] **Characters** — 14 recruits, Vuati — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 14 history recruits, 3 spirits, SHK_plunder_economy, limited_exports, limited_conscription. Equipment needs covered for SHK.
- [ ] **Models** — No country-specific scripted 3D override verified.

## SHU

Shurima · **3/5**

- [ ] **Focuses** — `shurima_focus.txt` has 187 focuses. Fifteen empty prerequisite blocks, including `SHU_question_of_nazumah`, leave progression unverified.
- [x] **Ideas** — `SHU_myth_in_the_sand` in `shurima_ideas.txt`, granted by `SHU - Shurima.txt`.
- [ ] **Characters** — 12 recruits, SHU_azir — SHU_azir trait unresolved Hawk.
- [x] **Start** — 16 techs, 12 history recruits, 4 spirits, SHU_trade_lawless, empty_desert. Equipment needs covered for SHU.
- [x] **Models** — 4 distinct scripted 3D overrides including SHU_azir_champion_entity, 10 infantry variants.

## SKA

Skaggorn · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Bjerg Hornbridge — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for SKA.
- [ ] **Models** — No country-specific scripted 3D override verified.

## STO

Stonewall · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Aj Ni Noorin — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for STO.
- [ ] **Models** — No country-specific scripted 3D override verified.

## STP

Stonepicks · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [x] **Ideas** — `STP_mountain_training` in `azir_freljord_opening.txt`, granted by `STP - Stonepicks.txt`.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 1 spirit, default laws. Equipment needs covered for STP.
- [ ] **Models** — No country-specific scripted 3D override verified.

## SWF

Snow Followers · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for SWF.
- [ ] **Models** — No country-specific scripted 3D override verified.

## SXN

Shon-Xan · **3/5**

- [x] **Focuses** — `SXN_provincial_990.txt` (86).
- [x] **Ideas** — `SXN_councils_schools_and_tribes` in `ION_starting_spirits.txt`, granted by `SXN - Shon-Xan.txt`.
- [ ] **Characters** — 5 recruits, SXN_provincial_moot — SXN_provincial_moot portrait unresolved.
- [x] **Start** — 9 techs, 5 history recruits, 3 spirits, default laws. Equipment needs covered for SXN_provincial_990.
- [ ] **Models** — Shared Ionian guard categories allow this tag, eligible appointment unverified.

## TAR

Targon · **5/5**

- [x] **Focuses** — `targon_focus.txt` (55).
- [x] **Ideas** — All 29 granted TAR spirits checked. Aphelios’s Strike grants **Wrath of the Moon** with an English name and description.
- [x] **Characters** — 13 recruits, TAR_leona — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 13 history recruits, 0 spirits, mountains_of_isolation. Equipment needs covered for TAR.
- [x] **Models** — 7 distinct scripted 3D overrides including TAR_aphelios_champion_entity, 9 infantry variants.

## TGC

The Gray Claw · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Tribesman Varj — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for TGC.
- [ ] **Models** — No country-specific scripted 3D override verified.

## TOK

Tokogol · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Sven Eurthen — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for TOK.
- [ ] **Models** — No country-specific scripted 3D override verified.

## URS

Ursine · **4/5**

- [x] **Focuses** — `URS_freljord_focus.txt` (29).
- [x] **Ideas** — `URS_storm_followers` in `FRE_freljord_route_ideas.txt`, granted by `URS_freljord_focus.txt`.
- [x] **Characters** — 6 recruits, URS_volibear — ruler, roles and portraits linked.
- [x] **Start** — 13 techs, 6 history recruits, 0 spirits, default laws. Equipment needs covered for URS.
- [ ] **Models** — No country-specific scripted 3D override verified.

## VAR

Varju · **2/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [x] **Characters** — 4 recruits, Village Elder Tor — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for VAR.
- [ ] **Models** — No country-specific scripted 3D override verified.

## VLR

Valhar · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No direct character recruits. Research slots implicit. 12 techs, 0 history recruits, 0 spirits, default laws. Equipment needs covered for VLR.
- [ ] **Models** — No country-specific scripted 3D override verified.

## VOI

Void · **5/5**

- [x] **Focuses** — `void_focus.txt` (52).
- [x] **Ideas** — `VOI_grand_wizard_council_idea` in `icathian_ideas.txt`, granted by `void_focus.txt`.
- [x] **Characters** — All 10 history registrations passed the roster check. All 68 trait references across the 14 [VOI definitions](../common/characters/VOI_characters.txt) resolve by role with English names. Both existing `prophetvoid` definitions have identical effects. Kai’Sa starts retired and Zilean transfers to ICA.
- [x] **Start** — 13 techs, 10 history recruits, 2 spirits, abandonment (Zilean transfers to ICA). Equipment needs covered for VOI.
- [x] **Models** — 12 distinct scripted 3D overrides including VOI_belveth_roster_entity, 32 infantry variants.

## WAR

Warmasons · **4/5**

- [x] **Focuses** — `WAR_survey_tree.txt` (96).
- [x] **Ideas** — `NOX_baseline_survey_contract` in `NOX_baseline_contracts.txt`, granted by `WAR_survey_tree.txt`.
- [x] **Characters** — 4 recruits, Tamara Colette — ruler, roles and portraits linked.
- [x] **Start** — 12 techs, 4 history recruits, 0 spirits, default laws. Equipment needs covered for WAR.
- [ ] **Models** — No country-specific scripted 3D override verified.

## WIN

Winter's Claw · **5/5**

- [x] **Focuses** — `WIN_freljord_focus.txt` (33).
- [x] **Ideas** — `WIN_blooded_warriors_idea` in `FRE_freljord_route_ideas.txt`, granted by `WIN_freljord_focus.txt`.
- [x] **Characters** — 8 recruits. Olaf has `ragnaroks_berserker` and `trait_reckless`.
- [x] **Start** — 15 techs, 8 history recruits, 0 spirits, default laws. Equipment needs covered for WIN.
- [x] **Models** — Scripted 3D override WIN_sejuani_champion_entity, 7 infantry variants.

## XER

Xerath · **5/5**

- [x] **Focuses** — `xerath_focus.txt` (35).
- [x] **Ideas** — `XER_renekton_final_form_idea` in `azir_renekton_madness.txt`, granted by `xerath_focus.txt`.
- [x] **Characters** — 2 recruits. Xerath retains `hedonist` and `dictator`. The undefined `Fascist_Populist` reference was removed.
- [x] **Start** — 14 techs, 2 history recruits, 1 spirit, default laws. Equipment needs covered for XER.
- [x] **Models** — 2 distinct scripted 3D overrides including XER_renekton_champion_entity, 2 infantry variants.

## ZAU

Zaun · **5/5**

- [x] **Focuses** — `TC_ZAU.txt` (216).
- [x] **Ideas** — `TC_diversion` in `TC_diplomacy.txt`, granted by `TC_ZAU.txt`.
- [x] **Characters** — 7 recruits, Vander — ruler, roles and portraits linked.
- [x] **Start** — 17 techs, 7 history recruits, 0 spirits, default laws. Equipment needs covered for ZAU.
- [x] **Models** — 2 distinct scripted 3D overrides including ZAU_bramble_crawler_entity, 10 infantry variants.

## ZHY

Zhyun · **5/5**

- [x] **Focuses** — `ZHY_provincial_990.txt` (86).
- [x] **Ideas** — `ZHY_shadow_of_the_golden_demon` in `ION_provinces_east_ideas.txt`, granted by `ZHY - Zhyun.txt`.
- [x] **Characters** — 6 recruits. The provincial moot uses the neutral silhouette.
- [x] **Start** — 9 techs, 6 history recruits, 1 spirit, default laws. Equipment needs covered for ZHY_provincial_990.
- [x] **Models** — Kennen recruited in ZHY history, ION_kennen_champion_entity verified for his guard.

# Other registered tags

## BLI

Blessed Isles · **0/5**

- [ ] **Focuses** — History explicitly loads `generic_focus`.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, neutrality — ruling leader unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## EBT

Ebrataal · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## GSD

Great Sai Desert · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, fascism — ruling leader unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## ICA

Icathia · **0/5**

- [ ] **Focuses** — History explicitly loads `generic_focus`.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — Zilean transfers from VOI and is promoted at startup. No further roster verified.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## ICV

Ice Veins · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## MAR

Marai · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, no party — ruling leader unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## MRE

Mage Rebellion · **4/5**

- [x] **Focuses** — `MRE.txt` (63).
- [x] **Ideas** — `freezeFrontsMRE` in `MRE.txt`, granted by `MRE.txt`.
- [x] **Characters** — 16 recruits, sylas — ruler, roles and portraits linked.
- [ ] **Start** — No landed 990 start.
- [x] **Models** — Scripted 3D override MRE_sylas_champion_entity.

## RAI

Raiders · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [x] **Ideas** — `Lawless_slavery` in `shurima_ideas.txt`, granted by `RAI - Raider.txt`.
- [ ] **Characters** — 0 recruits, Daeron — only a ruler verified.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## STT

Stone Tooth · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## TRB

Terbisia · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, mages — ruling leader unresolved.
- [ ] **Start** — No landed 990 start.
- [x] **Models** — Lux as ruler unlocks the shared DEM_lux_champion_entity via DEM_organize_lux_guard.

## TRS

Tereshni · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 3 recruits, Steward Ta'Fik — leader portrait unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## TST

Test · **0/5**

- [ ] **Focuses** — No active country tree verified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, no party — ruling leader unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## UZR

Urzeris · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 3 recruits, Zikka Taum'Vin — leader portrait unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## WRL

Warlord · **1/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [x] **Ideas** — `Lawless_slavery` in `shurima_ideas.txt`, granted by `WRL - Warlord.txt`.
- [ ] **Characters** — 0 recruits, Daeron — only a ruler verified.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## XYZ

Unclaimed Territories · **0/5**

- [ ] **Focuses** — No active country tree verified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, neutrality — ruling leader unresolved.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

## YET

Yeti · **0/5**

- [ ] **Focuses** — Only the generic fallback was identified.
- [ ] **Ideas** — No country spirit with a verified grant and effect found.
- [ ] **Characters** — 0 recruits, unnamed — unnamed leader.
- [ ] **Start** — No landed 990 start.
- [ ] **Models** — No country-specific scripted 3D override verified.

# Older catalogue entries

These names have no active Runeterra registration under the listed tag in this playset. All five checks remain uncredited.

## AGR

Agrivallis · **0/5**

- [ ] **Focuses**
- [ ] **Ideas**
- [ ] **Characters**
- [ ] **Start**
- [ ] **Models**

## ICE

Ice Veins uses ICV. ICE is Iceland · **0/5**

- [ ] **Focuses**
- [ ] **Ideas**
- [ ] **Characters**
- [ ] **Start**
- [ ] **Models**

## JGL

Jakkal has a history file. The registered Jakkel tag is JKL · **0/5**

- [ ] **Focuses**
- [ ] **Ideas**
- [ ] **Characters**
- [ ] **Start**
- [ ] **Models**

## MON

Montis. MON is Mongolia · **0/5**

- [ ] **Focuses**
- [ ] **Ideas**
- [ ] **Characters**
- [ ] **Start**
- [ ] **Models**

## MRS

Marisumbra · **0/5**

- [ ] **Focuses**
- [ ] **Ideas**
- [ ] **Characters**
- [ ] **Start**
- [ ] **Models**

## URT

Urtis · **0/5**

- [ ] **Focuses**
- [ ] **Ideas**
- [ ] **Characters**
- [ ] **Start**
- [ ] **Models**
