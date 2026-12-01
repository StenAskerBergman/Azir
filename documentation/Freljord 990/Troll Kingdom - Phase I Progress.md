# Troll Kingdom — Phase I progress

28 November 2026 · The author approved the Phase H recommendations. **Implementation is staged, incomplete, not integrated and not natively verified.** The authoritative design is [the Phase H handoff](Troll%20Kingdom%20-%20Phase%20H%20Approval%20Handoff.md); the shared baseline is [the regional technical handoff](Regional%20Technical%20Handoff.md).

## Build and repository boundaries

The source target is `origin/freljord` at `03d9348d9424b77940c7a2553b56f2cab354ec91`. At inspection, `E:/Local Repo/Runeterra` was clean on `codex/runeterra-crash-investigation` at `0a0821db9d9d26ed5b6e2fcc1c90cd664aefddd3`. No checkout switch or worktree was made. FRT files are staged under [diagnostic overlay](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22002-f659-7902-8891-be87e0f92ffc/frt-overlay/Runeterra>), not in the target branch or active mod. No production gameplay, shared files, other country, launcher, art or save was changed.

## Staged content

- 39-focus `frt_focus`, retaining five generic shared roots and importing `FRELJORD_destiny_of_freljord` conditional on the coordinated shared patch. The earliest historical prologue and three mutually exclusive policy branches are represented. Event choices and English localization are in separate FRT files.
- Eighteen country events cover the chief choice, Sligu, four Yettu outcomes, recovery-related demands, domestic options and conditional legacy. Seventeen decision/mission entries cover pact repayment, binding/recovery, northern organization, trust, Sligu, stored food, rivalry, border, occupied-state preparation and legacy. One scripted effect invokes endpoint consequences.
- The northern pact share and the later chiefs' bargain use separate flags. This avoids paying one obligation accidentally clearing the other. The 90-day mission is event-driven and its fallback is tracked separately.
- The FRO support offer is intentionally absent pending the recipient-owned contract and a verified stockpile transfer; the Witch route has a domestic fallback and does not invent a transfer. The occupied-state decision is staged with a 30-day preparation, refund on loss or capitulation, and an ownership/control-gated 180-day state modifier using `enemy_army_speed_factor`. The installed modifier reference lists it as a state modifier, but its actual in-game effect, targeted-decision scoping, cancellation and refund have **not** been verified. A refund returns 50 basic infantry equipment; it does not preserve the exact equipment models or producers consumed.

## Shared integration

The author authorized coordination and the regional coordinator was informed. Coordinator has prepared [WIN/NTA/FRT Destiny diagnostic patch](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22009-dea9-7b83-882b-1c6b85590b90/freljord-shared/WIN-NTA-FRT-destiny-compatibility.patch>) for the shared gate and x=0/y=0 offset. Its FRT prerequisite is `FRT_settle_north`; the combined patch also references staged WIN and NTA IDs and has not been applied to this FRT-only overlay. The coordinator's coordinate scan found no same-cell overlap in the inspected source, not proof of in-game layout. Reconcile all three country patches with the exact base and test the combined package before integration.

The Frostguard owner documented accept/refuse, a rechecked proposed 100-equipment transfer and FRT's 90-day 50-equipment obligation. This remains a coordinated proposal with unverified starting stockpiles and engine transfer semantics. Refusal, absence and expiry must retain domestic fallback. No FRO response is staged here.

## Evidence and remaining checks

`python -B check_frt_overlay.py` checks braces, localization references, unique focus IDs and their FRT prerequisites, event IDs, decision/mission IDs and localization keys. A pinned-source search found no `frt_story` namespace or sampled FRT focus/decision collisions. A source check confirmed the selected generic focus icon and decision sprite in the installed game. These are narrow source checks only; they do not establish HOI4 parsing, focus behavior, UI, costs, AI, native start, save/reload or multiplayer. The validation script checks for an invalid `NOR` logical scope; those occurrences were corrected to `NOT = { OR = { ... } }`.

Outstanding: validate the target-state decision's engine behavior, refund, modifier and cancellation, and the fort's exact state/province/building eligibility; resolve and apply the coordinated shared patch to an appropriate diagnostic package; review FRO support with its owner and prove inventory transfer before enabling it; inspect all 12 Yettu/policy combinations and timing/cost paths; test localization, mission expiry, AI, focus selection, layout, startup, save/reload and two-player behavior. Obtain a safe target-branch integration route without disturbing the current checkout. Native playtest requires the project's designated route and applicable cross-chat permission.
