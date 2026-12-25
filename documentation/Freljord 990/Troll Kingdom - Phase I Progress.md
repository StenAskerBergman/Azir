# Troll Kingdom — Phase I progress

28 November 2026 · The author approved the Phase H recommendations. **Implementation is staged, incomplete, not integrated and not natively verified.** The authoritative design is [the Phase H handoff](Troll%20Kingdom%20-%20Phase%20H%20Approval%20Handoff.md); the shared baseline is [the regional technical handoff](Regional%20Technical%20Handoff.md).

## Build and repository boundaries

The source target is `origin/freljord` at `03d9348d9424b77940c7a2553b56f2cab354ec91`. At inspection, `E:/Local Repo/Runeterra` was clean on `codex/runeterra-crash-investigation` at `0a0821db9d9d26ed5b6e2fcc1c90cd664aefddd3`. No checkout switch or worktree was made. FRT files are staged under [diagnostic overlay](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22002-f659-7902-8891-be87e0f92ffc/frt-overlay/Runeterra>), not in the target branch or active mod. No production gameplay, shared files, other country, launcher, art or save was changed.

## Staged content

- 39-focus `frt_focus`, retaining five generic shared roots with the Destiny import disabled in the default overlay. The earliest historical prologue and three mutually exclusive policy branches are represented. Event choices and English localization are in separate FRT files.
- Eighteen country events cover the chief choice, Sligu, four Yettu outcomes, recovery-related demands, domestic options and conditional legacy. Seventeen decision/mission entries cover pact repayment, binding/recovery, northern organization, trust, Sligu, stored food, rivalry, border, occupied-state preparation and legacy. One scripted effect invokes endpoint consequences.
- The northern pact share and the later chiefs' bargain use separate flags. This avoids paying one obligation accidentally clearing the other. The 90-day mission is event-driven and its fallback is tracked separately.
- The FRO support offer is intentionally absent pending the recipient-owned contract and a verified stockpile transfer; the Witch route has a domestic fallback and does not invent a transfer. The occupied-state decision is staged with a 30-day preparation, refund on loss or capitulation, and an ownership/control-gated 180-day state modifier using `enemy_army_speed_factor`. The installed modifier reference lists it as a state modifier, but its actual in-game effect, targeted-decision scoping, cancellation and refund have **not** been verified. A refund returns 50 basic infantry equipment; it does not preserve the exact equipment models or producers consumed.

## Shared integration

The author authorized coordination and the regional coordinator was informed. Coordinator has prepared [WIN/NTA/FRT Destiny diagnostic patch](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22009-dea9-7b83-882b-1c6b85590b90/freljord-shared/WIN-NTA-FRT-destiny-compatibility.patch>) for the shared gate and x=0/y=0 offset. Its FRT prerequisite is `FRT_settle_north`; the combined patch also references staged WIN and NTA IDs and has not been applied to this FRT-only overlay. The coordinator's coordinate scan found no same-cell overlap in the inspected source, not proof of in-game layout. Reconcile all three country patches with the exact base and test the combined package before integration.

The Frostguard owner documented accept/refuse, a rechecked proposed 100-equipment transfer and FRT's 90-day 50-equipment obligation. This remains a coordinated proposal with unverified starting stockpiles and engine transfer semantics. Refusal, absence and expiry must retain domestic fallback. No FRO response is staged here.

## Evidence and remaining checks

`python -B check_frt_overlay.py` checks braces, localization references, unique focus IDs and their FRT prerequisites, event IDs, decision/mission IDs and localization keys. A pinned-source search found no `frt_story` namespace or sampled FRT focus/decision collisions. A source check confirmed the selected generic focus icon and decision sprite in the installed game. These are narrow source checks only; they do not establish HOI4 parsing, focus behavior, UI, costs, AI, native start, save/reload or multiplayer. The validation script checks for an invalid `NOR` logical scope; those occurrences were corrected to `NOT = { OR = { ... } }`.

Outstanding: validate the target-state decision's engine behavior, refund, modifier and cancellation, and the fort's exact state/province/building eligibility; resolve and apply the coordinated shared patch to an appropriate diagnostic package; review FRO support with its owner and prove inventory transfer before enabling it; inspect all 12 Yettu/policy combinations and timing/cost paths; test localization, mission expiry, AI, focus selection, layout, startup, save/reload and two-player behavior. Obtain a safe target-branch integration route without disturbing the current checkout. Native playtest requires the project's designated route and applicable cross-chat permission.

## 15 December static verification

The FRT overlay passed the structural checker across 10 files, 39 focuses, 18 events, 17 decisions or missions and 229 localization keys. Targeted source assertions passed for the occupied-state decision. The target must be owned and controlled by FRT, be a non-core and have no active Secured Approach modifier. The decision requires Hold What We Take, 50 infantry equipment, no capitulation and no preparation already pending. The 30-day settlement rechecks eligibility. Cancellation or an invalid target at settlement clears the pending flag and refunds 50 basic infantry equipment once through the guarded callback. Successful settlement clears the flag and applies the 180-day movement modifier. The modifier disables and removes itself on loss of ownership or control. The refund may change equipment model or producer.

## #104 handoff for Destiny integration

- Use the pinned Freljord baseline above and reconcile the WIN, NTA and FRT country files with the coordinator's linked shared patch. Check the patch against the actual integration base and confirm all referenced tree and focus IDs are present. For the FRT integration copy, run `python -B build_frt_tree.py --with-destiny` from the directory above the overlay. Keep the default FRT overlay independent and package the opt-in tree together with the shared patch. Frostguard support stays disabled, with the Witch route using its domestic fallback.
- Verify that `frt_focus` imports the five existing generic roots and Destiny. The shared patch must apply the `FRT_settle_north` normal prerequisite and the (0, 0) offset only to the intended tree, preserving existing gate and bypass behavior. Recheck for duplicate IDs and layout overlap in the combined sources.
- On a fresh 990 FRT start in the combined diagnostic package, confirm tree assignment, ownership of 261, Frostguard faction membership, shared branch visibility and layout. Confirm that normal Destiny is blocked before Gather the Clans and still requires sovereignty, faction leadership or no faction, strictly more than 100,000 army manpower and no civil war afterward. Test the existing allied bypass separately. Check AVA, generic, WIN and NTA gates and positioning for regressions.
- In the same package, test the occupied approach with an eligible state and reject core, uncontrolled and unowned targets, insufficient equipment and a second concurrent preparation. Confirm one charge on activation, success at 30 days, measured enemy movement and expiry at 180 days. Test ownership loss, control loss, gaining a core and capitulation during preparation for a single refund and cleared pending flag. Test loss after settlement for modifier removal without a refund. Save and reload during preparation and after cancellation or completion to check for duplicate effects.
- Record the package revision, game version, DLC and checksum with separate startup, gameplay, reload and multiplayer results. Engine behavior remains unverified.

### #104 diagnostic package

Packaged pinned 03d9348d with the WIN, NTA and FRT overlays and the coordinator's shared patch. Enabled the FRT Destiny import only in the package. Source checks confirmed the patch only added lines to the shared file, preserving the existing gates and allied bypass. A relative-coordinate scan found no same-cell overlap between the three dedicated trees and the parsed generic and regional nodes. Native layout and progression remain pending. Frostguard support remains disabled.

Package and prepared playtest request: C:\Users\stena/.codex/visualizations/2026/11/28/01a22002-f659-7902-8891-be87e0f92ffc/104-diagnostic
Manifest SHA-256: D868EB50FE2AD1C36DF380482AB72C6CE39EF46978EA4425B102BDC46517BA5D

### #104 playtest receipt · 15 December 2026

[Runeterra Play Tester Thread](codex://threads/01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc) reported one successful launch into a fresh 990 FRT campaign on HOI4 1.20.2.0.25c1 (ebe8). The standalone diagnostic package manifest matched, the run used no DLC exclusions, and the regular playset was restored after loading. The campaign was left open for the author's manual checks.

Startup passed. Focus assignment and layout, Destiny gates and bypass, occupied-state preparation and refund, and save/reload behavior await manual evidence. Frostguard support remains disabled in the tested package. The domestic fallback remains a gameplay check.

### #104 gameplay follow-up · 15 December 2026

The [Play Tester Thread](codex://threads/01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc) confirmed the original standalone #104 session was still open as fresh 990 FRT on HOI4 1.20.2.0.25c1 (ebe8). Its review of available records found no manual gameplay results or FRT checkpoint saves. Startup is the only confirmed native result.

| Check | Status and next observation |
| --- | --- |
| Focus assignment and layout | Pending. Open National Focus and confirm the dedicated FRT tree, Destiny placement and five generic roots. |
| Destiny normal gate and allied bypass | Pending. Save before Gather the Clans. Check availability before and after it, then vary sovereignty, faction status, strictly more than 100,000 fielded manpower and civil war separately. Check the allied bypass independently. |
| Occupied approach and save/reload | Pending. Save with preparation underway and reload. Check one completion at 30 days and the 180-day effect. Reload the checkpoint for a separate invalidation case and verify one refund and cleanup across reload. |
| Frostguard support | Disabled in the #104 package. In-game verification of offer absence and domestic fallback remains pending. |

The author performs the manual in-game checks. The original session remains available for them. No gameplay or save/reload pass is recorded.

**Author decision · 15 December 2026.** Trundle brings Yeti Caves (state 260) into the Troll Kingdom during gameplay, after consolidating the northern trolls. The approved timing is a gameplay milestone. The qualifying consolidation outcomes and territory transfer rules remain to be designed with the regional owner. The frozen #104 build retains Frostguard ownership of state 260 and its existing FRO and YET cores. Frostguard support remains disabled.
See the [Yeti Caves integration proposal](<Yeti Caves Integration Proposal.md>) for the northern gates, Frostguard responses and settlement.
The approved Yeti Caves follow-on now has combined FRT/FRO staging and static checks. See the integration proposal for the paired overlay and pending native checks. Frozen #104 still matches its manifest.

### Live Azir cave integration

The approved paired cave events, decisions, triggers, effects and English localization are integrated in live Azir. The current FRT legacy event has two additional lines for integrated caves held and integrated caves lost. Both sides ship together, so the diagnostic startup flag was removed. The existing domestic campaign and occupied approach scripts remain in place. Static brace, event ID, English localization and whitespace checks passed. State 260 starts with FRO ownership and FRO/YET cores. Frostguard equipment support remains disabled under the latest direction. Shared Destiny remains with the regional coordinator.

PT REQUEST: current live local Azir plus Workshop Runeterra 3032467701, exact game version and local revision to record at test time — FRT Yeti Caves and occupied approach — Fresh FRT using tools/launch-hoi4.ps1. Reach Gather the Clans and settle the northern obligation for each outcome. Branch from a compatible checkpoint for FRO acceptance, guarded offer with 50 PP, guarded decline, refusal and one retry after 180 days, and expiry or state loss before acceptance. Confirm no stale response transfers land or charges PP. On valid transfer check ownership and control of 260, FRO/YET cores and faction. Save during Settle the Caves and reload. Test success after 30 days or invalidation with one 50-equipment refund. Read the King's Legacy with the caves held and after loss on separate branches. For Secure the Occupied Approach use an owned, controlled non-core state, check 30-day completion and 180-day effect, then reload a pending attempt and invalidate it to check one refund and cleanup. Confirm the Witch route's domestic fallback and that equipment support remains disabled — one fresh launch and compatible branch saves — Troll Kingdom implementation chat.

Launcher Preview confirmed Fresh FRT and the live Workshop Runeterra plus local Azir stack. Native evidence remains open for the two player-facing flows and the coordinator-owned Destiny integration. Persistent goal remains active.

Live source follow-up found no direct read of state 260 or province 4115 in the current Frostguard focus, event or decision scripts. This does not establish AI behavior after losing the port. The live Azir national focus directory contains neither a definition nor an import of the staged Destiny ID, so the standalone #104 gate cannot be counted as integrated here. The occupied approach and cave settlement still require the manual test receipt described above.
Static follow-up made the request and settlement explicitly repeatable at the decision-engine level. Existing flags still cap diplomacy at one retry and settlement at one success. Press Our Claim now rejects an existing FRT claim before spending political power.
