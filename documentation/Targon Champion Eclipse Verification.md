# Targon champion Eclipse verification

Status: **not run**. Prepared 28 November 2026 for the current shared checkout; hashes below fingerprint the listed files only and do not freeze the full build or playset. The active launcher playset inspected for this work was Vanilla, so it does not load local Azir. Do not treat the launch preview as game evidence.

## Build and setup

- The intended saved League of Legends playset contains Runeterra, Quarior, local Azir, Generic, local Radio and Project Metropolis. Confirm the exact selected playset, versions and load order at test time; do not change another session’s playset or game.
- `pwsh -File tools/launch-hoi4.ps1 -Preview -Mode Fresh -Country TAR` reported `-start_tag=TAR`; it did not start the game.
- Prepare a fresh 990 Targon state after completing Remember Us and its witness sequence, before The Eclipse Decision. Confirm Diana, Rahvun, Aphelios and Alune are registered. Save a checkpoint before choosing a side. Exact preparation and focus timing must be observed, not assumed.

## Two orientations

1. From the checkpoint, choose **Take the field with Diana and the Lunari**. After the split, record player and rebel tags, their original tags, side flags and whether Diana, Aphelios, Alune and Rahvun each occur exactly once. Check that Diana is ruling and that the Diana and Aphelios guard decisions appear only where their conditions are met. Record any unavailable category or missing character rather than assuming a transfer worked.
2. From the same pre-split checkpoint, choose **Stand with Rahvun and the Solari**. Record the same tag, side and character facts on both countries. Confirm the Solari side cannot create a new Aphelios or Diana guard template. Inspect the rebel side using an approved test method: its Lunari side flag should permit the champion category independently of its original tag; the relevant decision still requires its own character, focus and ruler conditions. Record whether the category and eligible decisions appear without reloading.
3. Resolve each side’s war on a separate copy. Record the winning tag, victory flag, surviving character ownership and decision availability after the callback and after reload. Confirm an eligible Lunari winner with ruling Diana and the remembered focus can see her guard decision. Record a failure if the callback, focus copy or category prevents it.
4. On an eligible side, create each available template, supply its ordinary manpower and equipment, train one division and inspect idle, movement and battle animation at normal map scale. Verify the one-division cap and save/reload. An existing pre-split division after character departure is an **open design question**; observe it but do not treat persistence or removal as approved behavior.
5. Run multiplayer and visual checks separately on the same confirmed package when authorized. Record HOI4 version, build hashes, playset, timing, save, exact steps and diagnostics. A source or parser pass is not evidence of the displayed model or multiplayer synchronization.

## Source fingerprints

- `common/scripted_effects/TAR_eclipse.txt`: `7451f97781f26c4cba77227e8f9e67001c6117c0089fee04601cafb2a0d8105e`
- `common/decisions/TAR_aphelios_champion_units.txt`: `fcb5ca2e3deefd3eaad63b720f3928b4b7470a5fe33447896c9f85d7ceb79cc4`
- `common/decisions/TAR_diana_champion_units.txt`: `df1bed472b9c9d446345297e7eef48d8fb046afdfc8e349c0452ca9286ce1740`
- `common/on_actions/tar_on_actions.txt`: `d5a81df007985be2205aff24f3e0cee2bd712c8bbeb4b9d719abee1a8288ae85`
- `common/decisions/categories/TAR_champion_units.txt`: `163be5ca3534516badbf9fe6bc498064a9735297e683a9d699536cd665ce5284`
- `events/Targon_events.txt`: `5e7111007e2a30306a53e4464fc4698788dcdeea5ec02fc4e205e0657daf1a6f`

The installed game’s `events/LAR_Spain.txt` uses the block form `set_nationality` with `character` and `target_country`; its civil-war examples also put effects inside `start_civil_war`. These are syntax precedents, not proof of the Targon scopes.

The victory callback now requires at least one side to have original tag TAR, the Eclipse global flag, and opposing Eclipse side flags. This preserves a Targon and route-specific check while allowing a generated rebel original tag. Both winner orientations and the callback's scopes still require native verification.

The installed game's effect documentation also describes `load_focus_tree` with `copy_completed_from` and country-scoped `set_nationality` with `character` and `target_country`, matching the forms used in the split. This confirms supported syntax, not that completed focuses copy or characters transfer in the intended scopes. `python -B tools/check_champion_formation_links.py` now checks the category's post-start flag conditions alongside the Terbisia category; it does not execute either route.


## Current request preparation — 28 November 2026

Prepared for the current shared checkout at Git HEAD `ff5b149d9dcc`, which also contains substantial uncommitted and ignored changes; HEAD alone is not a build identifier. After the neutral material-map repair Singed and Ezreal asset registrations, and the Neeko, Qiyana, Skarner, Milio, Darius, Akshan, Ashe, Poppy, Taric and Pantheon rig revisions, the converted asset manifest SHA-256 is `fbae5b9c5d7a7a1b4437df80eb9f1b4c480819da0dae551670cc1a2513433194`, and the graphics-only archive `output/champion-and-existing-graphics-2026-11-28-pantheon-cape.zip` has SHA-256 `c93efd75b630728150565dcda76129d253a078f5a4481f54d5306d382266a069`. The latter contains graphics, not scripts or dependencies. Recheck hashes and the checkpoint at execution because the shared checkout may change. The executable's file metadata reports only `1.0`; obtain the actual HOI4 version/checksum from the test session rather than treating that as the game version.

**Draft only; not sent:** `PT REQUEST: local checkout HEAD ff5b149d9dcc plus uncommitted changes, exact fingerprint to be revalidated — HOI4 version/checksum to be recorded — Targon Eclipse champion decision and model smoke check — Runeterra, Quarior and local Azir stack; fresh TAR 990, prepare and save before the split, exercise eligible Diana and Aphelios paths, confirm decision visibility and train/convert one model-bound division where possible; record idle/move/combat, cap and reload separately — one scheduled session with saved checkpoints; do not disturb an active session — character catalog work.` The detailed steps and expected results above apply. The tester must confirm the selected playset and exact build before starting. A diagnostic startup alone is not visual or gameplay verification.


### Leona assignment and guard observation - added 28 November 2026

In each Eclipse choice, record which country owns Leona and whether she retains her field-marshal role before and after the split, victory and reload. Check the Leona guard decision and any previously created guard template on both sides. The current decision requires Leona to be present and ruling; her definition also supplies a field-marshal role. `TAR_establish_eclipse_rebels` explicitly transfers Rahvun, Diana, Aphelios and Alune, but has no explicit Leona transfer. The source does not establish where the engine places her or which side the author intends in every route. Record the observed assignment without assuming it, and report any modelled formation that remains where she is absent. This is a draft test step, not a completed playtest.

## High-command adviser slot repair — 29 November 2026

Prepared observation, not sent: on the exact intended Targon playset and route, inspect the high-command adviser list after each character's existing registration and role gates are satisfied. Check Kayle, Leona, Diana, Rahvun, Taric and Aphelios separately, including Rahvun's Solari doctrine gate, their 150 PP costs and their existing traits. For Diana and Aphelios, record the appropriate civil-war side and availability separately. Compare a fresh game and, where relevant, the pre-change save. Capture the adviser list and a fresh error log, including whether the `military_high_command_cost_factor` token warning recurs. Do not infer animation or unit behavior from adviser availability. Native selection, costs, route and save behavior remain unverified.

Also inspect Cygnus in the political adviser list after his existing registration and conditions are met. Verify his 150 PP cost and intended intelligence traits, that he consumes a normal political adviser slot, and whether the previously logged `espionage_expert_cost_factor` warning recurs. The source slot was corrected from the undefined `espionage_expert` value; his civilian ledger, traits and commander role were left unchanged. Native role selection and gameplay effects remain unverified.

### Council gates and side assignment - 8 December 2026

Source change, not a playtest. The council decision and `TAR_can_begin_eclipse` no longer require Prepare for War alone. They use `TAR_eclipse_council_ready`, which accepts any of:
- Prepare for War;
- a Purist war demand;
- Crush the Heretics under Atreus's mandate;
- an uncured Reform pledge breach.

`TAR_establish_eclipse_rebels` now also transfers Leona to the Solari side and Cygnus to the Lunari side. Rahvun, Diana, Aphelios and Alune transfer as before. Kayle, Morgana, Taric, Soraka, Pantheon, Zoe, Bard and Aurelion Sol stay with TAR.

Adjourning withdraws the current causes but no longer prevents a later council. Midnight Retribution needs the Lunari side and is bypassed once the Eclipse is decided.

The AI still never convenes the council; this is recorded as unfinished AI behaviour.

Add to each orientation test:
- record which country owns Leona and Cygnus;
- check whether a transferred ruling Leona leaves either side without a leader;
- check that Diana is seated when the player keeps the Lunari side.
