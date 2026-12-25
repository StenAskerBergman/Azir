# Freljord and Ionia in the main Azir opening

On 15 December 2026 the author requested the expanded northern map alongside the Ionian split and required the main mod for every future playtest. This supersedes instructions to launch separate regional snapshots. The [regional handoff](<Regional Technical Handoff.md>) records the historical source. The frozen #104 package used Runeterra revision `03d9348d9424b77940c7a2553b56f2cab354ec91` and regional overlays.

## Local raids, the Winter Peace and restraint · 19 December 2026

The author approved limited survival raids during genuine shortages and implementation of all three systems. See [the decision, balance settings, script paths and verification plan](<Winter raids and the Winter Peace.md>). This supersedes the former guaranteed raid, automatic restraint award and separate AVA and WIN peace timers.

## Campaign decisions · 18 December 2026

The author resolved both questions from the [development coordinator](codex://threads/01a22009-dea9-7b83-882b-1c6b85590b90) in the [integration and artwork review](codex://threads/01a28b17-3967-7f11-b79a-3f263ca3540f). This section supersedes the older open-work and unavailable-compact notes below. The [border decision](codex://threads/01a289a2-9bee-7752-bfa4-6a3e13370a1d) remains in force.

**Shared Destiny.** The author chose one shared focus with campaign prerequisites. Gather, Impose and their influence system remain excluded. Implementation choices in [the path trigger](../../common/scripted_triggers/FRE_destiny.txt) follow the countries’ own routes.

| Country | Required focus |
|---|---|
| Avarosa | AVA_federation_of_the_north |
| Winter’s Claw | WIN_survival_of_the_strongest |
| Frostguard | FRO_the_north_must_endure, where the three branches meet before the choice of strategy. Waiting for the conquest ending would require every other independent power to disappear first. |
| Ursine | URS_the_wild_north |
| Troll Kingdom | FRT_kings_legacy |
| Notai | NTA_road_ours, NTA_voice or NTA_alone |

[Destiny](../../common/national_focus/FRE_destiny.txt) sits below each campaign. Normal selection requires independence, faction leadership or no faction, over 100,000 army manpower and no civil war. Completion gives 50 political power and five stability points. After its own milestone a member may bypass through a northern faction leader that completed Destiny. Verify bypass without a second payout. [Unite Freljord](../../common/decisions/runeterra-formable_nation_decisions.txt) now requires Destiny for these six trees. Other trees keep their existing conditions. Check the AVA/WIN intermediate union and all 21 land checks still apply. The offer still allows refusal. Small countries may need substantial expansion to reach the army threshold independently.

**Notai and Red Snow.** The author allowed a reciprocal road agreement with Red Snow inside Avarosa’s faction. [The invitation](../../events/NTA_compact.txt) gives Red Snow 30 days. Acceptance grants reciprocal military access. Refusal, expiry, ineligibility or invalidation leave the domestic route available. No faction transfer occurs. Try an existing one-way grant, a wartime invalidation and a reply after expiry. Reload while pending and verify the outcome appears once. Inspect the epilogue after revoking access.

**Repairs and verification.** The two rejected Troll Kingdom NAND conditions now negate explicit conjunctions. Sejuani’s cavalry speed uses the installed sub-unit modifier. The troll commander uses fort terrain attack on the existing inactive Frostguard copy. Volibear’s unsupported countrywide +40% fort attack remains inactive and is documented in the trait. No substitute bonus was applied.

At 76802ff plus local changes the opening, leader restores and Notai compact source checks passed. The full validator still reports 92 issues outside these changes. Fresh NTA preview verified Workshop Runeterra and live Azir only. [PTT](codex://threads/01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc) received the request. Native layout, effective bonuses, AI, save continuity, diplomacy and multiplayer remain unverified.

[Art review](<Faction visual guide.md>) tracks proposals separately.

## Shared Stone Tooth cores · 19 December 2026

The author approved shared WIN and STT cores in Winter’s Bay (256) and Western Ridgeback (270). Both remain WIN-owned. Yadulsk (255) stays disputed under WIN ownership with a WIN claim and AVA and EBT cores. Preserve these distinctions on reimport. The opening validator checks both shared cores and the disputed state. WIN now has three starting cores including Ornnkaal (253). Both new cores count toward the AVA–WIN union and homeland defence. Native verification awaits a fresh WIN start.

## Approved Winter’s Claw borders · 18 December 2026

The author approved the four transfers shown in Freljord.png. This supersedes the #104 ownership and deployment snapshot below and the historical tables in Neighbors and Regional Technical Handoff. Preserve these overrides during any future import.

| State | Opening owner and core | WIN provinces moved out → new locations |
|---|---|---|
| 245 Lokfari Plains | LFR (existing core) | 3466 → 6511, 7055 → 6545 |
| 258 Valley of the Cursed | FRT | 2176 → 6182, 6333 → 6207 |
| 275 Cliffs of the Frostborn | NBC | 206 → 6238, 3979 → 6476 |
| 276 The Freljord’s Pass | FOC | 1181 → 6257, 2031 → 6284 |

No separate controller or new claims. The three former WIN-only cores now belong to their opening owners. WIN retains Ornnkaal (253, capital), Yadulsk (255), Winter’s Bay (256) and Western Ridgeback (270), four divisions each. Only location fields changed in the army. State industry and population follow the land.

Static checks on live Azir at 1237153 plus local changes passed with python -B tools/check_freljord_opening.py and python -B tools/check_freljord_leader_restores.py. Recheck after regeneration. All 17 landed northern tags retain their capitals, 73 deployments are on home soil and the 21-tag Union checks still include all recipients. Workshop 3032467701 province pixels with local definitions show one continuous WIN landmass bordering AVA, DAV, ICC, LFR, SWF and VLR. FOC remains a distant subject. Existing ICC military access is unchanged. No new transit rights. Neighbor-based raids follow the new borders. The one-time Winterspike expedition below supersedes the old NOX neighbor check.

Fresh WIN launcher preview verified local Azir plus Workshop Runeterra. Native check pending through PTT. Confirm the four transfers, capital, division counts, supply, access and raid targets in a fresh 990 start. Recheck ownership after one tick.

## Ambush the Winterspike Road · approved 18 December 2026

The author approved the one-time expedition for the four-state opening. Keep the existing WIN_blood_on_the_noxian_border identifier, position, art, cost and prerequisites. The Wolfships and Warfare in the Dead of Winter open the focus. Preserve the [focus](../../common/national_focus/WIN_freljord_focus.txt), [routes](../../common/scripted_triggers/WIN_winterspike.txt), [ambush](../../common/scripted_effects/WIN_winterspike.txt), [replies](../../events/WIN_winterspike.txt) and English strings when rebuilding from older handoffs. The repeatable local raid now uses the WIN_local expedition events described above.

[The Winterspike Road](https://universe.leagueoflegends.com/en_US/story/darius-color-story/) inspired an ambush on a marching column. The route and permission window are gameplay choices. The script models traffic from Noxian Lesser Ironspike (181) via Delverhold-held approaches, including an independent Delverhold at peace with NOX. It also recognizes direct imperial control. It does not require a particular division, change Delverhold's allegiance or take equipment from another player's stockpile.

At the opening FOC holds the pass (276). Notai 248 reaches 178 or 180 and 249 reaches 180. Existing WIN access, alliance or subject rights allow transit. Otherwise independent Notai may consent to one crossing within 14 days. Eligible AI accepts. No permanent access follows. Direct WIN positions on the frontier also work. An alliance, subject relationship, truce or non-aggression pact with NOX blocks the raid. War allows it.

The focus gives 20 army XP once. On success WIN receives 500 infantry_equipment_1 (enabled by its opening technology) and NOX receives the notification and a -25 opinion modifier. Refusal, expiry or an invalid route gives no additional reward. The pending flag clears before payout. No balance or stability change to the repeatable decision.

At 3a4b826 plus local changes the opening, Notai compact and [Winterspike simulations](../../tools/check_win_winterspike.py) passed. The full validator reported the same 92 unrelated issues before and after. Fresh WIN preview verified Workshop Runeterra and live Azir. PTT received the request for user-run verification of passage, payout and notification through day 15. Native progression, save/reload and multiplayer are unverified.

## Original 15 December integration snapshot

The combined opening has 62 landed countries. All 45 northern state owners match #104. The other 268 match the 12 December Bahrl opening save, including the five Ionian countries and Jakkel. Twenty states changed owner compared with that save. Four additional state overrides carry northern cores and claims. Existing province geography, state populations, buildings and resources are retained. The Ice Veins use ICV because ICE is already registered for Iceland. EBT, ICV, STT and YET start without owned states.

| Faction | Leader | Other members |
|---|---|---|
| Avarosan Coalition | AVA | STP, NBC, MGT, RSW |
| Northern Claw | WIN | URS, BKT, FOC |
| Guardian Pact | FRO | ICC, DAV, FRT |

The three histories create startup alliances through faction templates. Subject relationships follow the northern histories, including NBC under AVA and FOC under WIN with DLC-dependent autonomy. Trundle leads FRT, Tryndamere leads NBC and Vrynna leads FOC. The old FRO and AVA copies are not recruited. Their existing personal-service event checks therefore use the absence path at the opening. Allied membership grants no command over an allied leader. See [smaller tribes](Neighbors.md) for the campaign premises.

The 73 starting divisions retain their deployment provinces under the new owners. Unification now checks direct control of all 21 northern tags' cores. AVA and WIN must first unite their two heartlands. The Yeti Caves start under Frostguard, with a YET core. The proposed later transfer is separate.

## Scope of the merge

Azir keeps its existing AVA, FRO, WIN and URS trees, art and events. FRT uses the 39-focus domestic overlay with five generic shared roots. NTA uses the six-file, 27-focus domestic implementation. The other small tribes use the existing generic tree. The competing standalone AVA and WIN trees, experimental shared Destiny chain, daily influence system and disconnected external support offers are outside this opening merge. Do not use the historical standalone package to test missing integrations.

## Verification

Run `python -B tools/check_freljord_opening.py` from local Azir to check the state histories, opening armies, capitals, faction membership declarations, recruitments, northern unification and Ionian split. Run `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country NTA -Preview` before the coordinated manual test. The launcher checks local Azir, Workshop Runeterra and Quarior, with optional Runeterra Radio. The coordinator schedules all launches. A previous save can retain its original ownership.

At noon on 1 January 990, check Notai in 248 and 249 with the capital in 249. Confirm FRT in 261 under Trundle and FRO in 260. Inspect the factions and subjects above, then check Navori, Bahrl, Houhjo, Shon-Xan, Zhyun and Noxian Ionia on the same political map. Check that Notai opens with Songs on the Wind. Native startup, focus selection, artwork, diplomacy, save/reload and multiplayer remain unverified until separately recorded on this combined build.

## 15 December live shared integration checkpoint

The six campaign trees are present. The FRT receipt comparison found 10 of 10 paths present, with six different from the overlay. NTA has six of six paths present, with three different. Preserve the country-owned versions. Live NTA shelter dispatches to nta_shelter.1 and the compact still uses its unavailable fallback. FRT has separate files for the Yeti Caves. These are source observations.

The existing formable decision sends anschluss offers. The acceptance branch's tooltip previews the transfers. The actual transfer and annexation run in useful-events-quarior-anschluss.2. When a unified Freljord annexes NTA through that path, the recipient is cleaned up through the existing NTA_prepare_for_regional_annexation effect immediately before transfers. Refusal and unrelated annexations do not run the hook.

Open work: (1) Destiny campaign access and live prerequisites, (2) selector behavior in a fresh start, (3) diplomatic outcomes including the compact and coordinated country-owned handlers, and (4) native continuity, Union and multiplayer verification. Do not apply the historical standalone patch as-is. The live trees have different IDs, and importing the old political branches would also import influence and domination decisions previously excluded from the opening merge.

Static baseline after the change: 313 states, 62 landed tags, 73 northern deployments, five Ionian splinters and 21 unification checks. Fresh NTA preview verifies Workshop Runeterra plus local Azir.

### Validator source correction

The northern validator now reads the live Azir descriptor, top-level state histories and generic shared focuses. It previously imported files from the separate Workshop Quarior installation even though the checked playset disables it. The corrected validator passes on local files alone. This is a top-level state inventory, not evidence about native parsing of nested histories. A recursive diagnostic scan encounters duplicate state IDs in regional subdirectories, including Ixtal state 30. Native loader behavior for those directories is outside this check.

The validator now also pins the six dedicated selector definitions and their original/current tag conditions, the weight-5 guard for the four established campaigns, and the Notai cleanup call before actual annexation. These checks cover source wiring. Native focus selection and state persistence remain separate.

### Union fleet transfer

The accepting execution event runs the fleet transfer in the joining country's FROM scope. Its receiver now uses ROOT, the unifier, matching the destination of the surrounding asset transfers. The original invitation's tooltip, refusal, annexation and troop transfer are preserved. The validator checks the execution target. Native verification should give the consenting country a fleet and confirm that the unifier receives it after acceptance and reload.

### Live playtest request

PT REQUEST: current live Azir with Workshop Runeterra, including the regional annexation cleanup and fleet receiver fix — record actual HOI4 version, checksum, DLC and rules — fresh 990 NTA, then domestic fallback and Union continuity — use the checked live playset, with the separate Workshop patch disabled — one initial run and reloads from compatible checkpoints — Freljord Development Coordinator.

- At the fresh start check NTA owns 248/249, capital 249, FRT owns 261, FRO owns 260, and the five Ionian splinters coexist on the same map. Inspect the active focus tree for AVA, WIN, URS, FRO, FRT and NTA. Confirm the three starting factions and their subject relationships against the opening table.
- In the NTA opening decline the escort promise for the path checks. Save after A Road of Our Choosing. For independence, take Keep Our Own Counsel through The Road Remains Ours and have WIN decline non-aggression. For shelter, take Ask for Avarosan Shelter through Protection with a Voice and have AVA refuse, or decline the terms as NTA. For the compact, take Invite the Traveling Neighbors through No Hearth Stands Alone. Check Red Snow’s response and the 30-day deadline as described above. Use a human counterpart where a specific reply is required and record the actual reply.
- For each path, save at peace before The Caravan Roads → Remember the Road. Reload and check that the decision appears. Fire The Roads Behind Us, check its text matches the actual outcome, save again and reload. The decision must stay absent and the epilogue must not repeat.
- For Union use a separate compatible checkpoint with NTA alive, ships in its fleet, an active escort mission, and an eligible unifier. Refuse once to check that no transfer or mission cleanup occurs. Reload and accept. Confirm the unifier gets the fleet, the NTA escort mission closes without a breach or late epilogue, and the result persists on reload. Record missing prerequisites separately from gameplay failures.
- Save/reload outcomes and any two-player check must be reported separately. An older standalone result cannot establish these live outcomes.

### Native log triage

The 15 December 21:50:36 game log reached 990.01.01.12. The observed HOI4 process has no country argument and the available saves contain no NTA-prefixed checkpoint. This establishes history execution only. The error log reports unknown NAND triggers in events/FRT_troll_kingdom.txt at lines 515 and 535, and current source still contains both. The Troll owner should replace each NAND block with NOT around an explicit AND of the same two predicates, then verify both sides of each legacy description. This is a country-owned fix. No changes were made to that file during regional triage.

The same native log rejects three northern trait modifiers: cavalry_speed_factor in common/country_leader/freljord_leader_traits.txt:30, and fort_attack_factor in that file at line 46 and common/unit_leader/freljord_unit_traits.txt:101. The installed modifier list recognizes modifier_army_sub_unit_cavalry_speed_factor, and existing commander traits use a fort terrain attack block. The country-leader fort effect needs a scope-specific replacement check. These are owner-side trait corrections. The regional integration changed no character or trait files.

### Consent and refusal coverage

The live Yeti Caves package has a dedicated owner-side transfer effect for 260 and separate recipient/counteroffer events. Its native check belongs alongside, but separately from, Union: verify FRO retains 260 on refusal or expiry, both approved handover routes transfer it only after consent, and the guarded cost is charged once. Verify FRO/YET cores and faction membership across reload. The shared Union refusal news event also gives its initiator a 730-day annexation war goal and claims on the refusing country's cores. Include those existing consequences in the refusal test alongside the checks that no immediate annexation or cleanup occurs.

The northern validator now verifies that the Union's direct-control prerequisites, core grants and offer eligibility all use the same 21 tags, and that the actual offer dispatch uses the northern trigger. The five Ionian splinters remain part of the opening-map check and outside the Union's recipient set.

The validator checks five northern subject histories separately from faction membership. Broken Tooth answers to the Ursine while belonging to Winter's Claw's faction. Ice Children and Da'arvong answer to Frostguard, while FRT starts as a faction member with no subject order in its history. NBC and FOC use their respective DLC-dependent autonomy or puppet fallback. NTA has no subject order in its own history. Verify effective autonomy and faction membership on the same fresh map with DLC recorded.
