# Demacia Galio and Shyvana verification packet

Draft - 28 November 2026. No playtest has been run or requested from another chat. Revalidate the exact checkout, dependency versions, playset, graphics package, HOI4 version and checksum before testing. The local-only focus validator currently reports inherited and dependency-localization findings documented in the character catalog.

## Scope and route evidence

- `DEM_call_on_the_colossus` requires `DEM_reconcile_with_lux`, which requires `DEM_downfall_of_the_mageseekers`; its three listed prerequisites and influence conditions must be reached through normal play. The `DEM_mending_the_rift` reference in Downfall is a layout anchor, not a prerequisite. `demacia.25.a` can complete Mending the Rift directly. The local tree now places the unchanged layout parent before the child.
- `DEM_demandthedragonshelp` follows `DEM_a_hidden_interest` and requires surrender progress above 0.4 and `shyvanaActive` absent. The earlier `DEM_fordemacia` focus cannot be selected normally and has an existing bypass dependent on Sylas and an MRE war. `DEM_mending_the_rift` has the same bypass conditions; the two are mutually exclusive. Observe the actual resolution rather than assuming either path is reachable or blocked.
- `demacia.38.b` is the alternate Shyvana call and needs `dragonsHelp`; it follows an MRE-triggered event. The event now checks `shyvanaActive` before spawning a second Shyvana. Do not infer route order from source conditions alone.

## One-session test plan

1. Start fresh as DEM with the intended Runeterra/Quarior/local Azir stack. Save before each relevant branch or use prepared checkpoints. Record active playset, exact files/build and any load errors; preview previously produced `-start_tag=DEM`.
2. Exercise the Sylas conflict and peaceful-resolution paths. Record which of For Demacia and Mending the Rift completes or bypasses, whether mutual exclusion behaves coherently, and whether the actual Galio and Shyvana prerequisites remain available. Record focus positions separately from progression.
3. On the Galio route, complete the relevant focus with an eligible controlled owned state. Check one Galio division appears with the Stone Protector template and the animated model. Inspect idle, movement and combat, template training/conversion limit, save/reload and losses. If no eligible state is available, check the pending notice and Complete Galio's Call decision; restore control of an owned state, use the decision, and check exactly one division and no second equipment grant.
4. On the Shyvana route, exercise the focus and the event in both orders using separate saves. Check the Dragon division uses the dragon-form model, the second call does not create another division when already active, and the template cap works. Inspect idle, movement, combat, wings, scale and reload.
5. With no eligible state for either Shyvana call, check the pending notice and Complete Shyvana's Call decision. Regain a fully controlled owned state and check one arrival without a second equipment grant. Record what happens if state selection succeeds but unit creation fails, and test an older save separately; do not treat a flag as proof the unit appeared.
6. If a path is unavailable, a focus bypass is inconsistent, or either model fails, record the blocking state and logs rather than using debug commands to declare the route passed. Record normal-play, graphics, save/reload and multiplayer evidence separately. There is no current multiplayer validation.

## Draft tester request

`PT REQUEST: local Azir checkout with uncommitted Demacia focus, event, decision, localization and ignored graphics changes; revalidate current catalog checkpoint and exact build - HOI4 version/checksum to be recorded - Galio and Shyvana focus/event paths, model and pending-call behavior - intended Runeterra/Quarior/Azir playset; fresh DEM plus branch checkpoints; follow the numbered steps and record failure states and reload - one scheduled session - character catalog work.`

Draft only. Sending to an existing chat requires the author's explicit permission for that recipient and purpose in the current chat. The author does not need to operate the game for this packet.
