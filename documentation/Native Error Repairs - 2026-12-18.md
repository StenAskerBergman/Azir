# Native error repairs — 18 December 2026

Validator follow-up: the author subsequently approved [migration of all four completion checks](<Completion Validator Repairs - 2026-12-18.md>). They now pass with 62 corruption probes; the older failures recorded below retain their original snapshot scope. Native behavior remains unverified.

## Session and scope

The new native session started at 23:11:38 on 18 December. system.log records active mods Runeterra and Runeterra - Azir at 23:12:48. game.log records history through 990.01.01.12 at 23:13:13 and single-player launch at 23:13:20. The engine revision is 0f3f565d9, matching installed Operation Postern 1.20.2.1 (cd8b). This supersedes the earlier 15 December log as the latest inspected native evidence. It began before this repair batch. No post-fix native pass is claimed.

The baseline is preserved intact in diagnostics/log-cleanup/2026-12-18-native/ with source paths, timestamps and SHA-256 metadata. Logs were read while this author-run session completed startup; the preserved snapshot, rather than a live file's subsequent size, determines report counts.

## Author decision

18 December: the author chose “Use the existing neutral silhouette as a fallback” for generated characters lacking approved country pools. Implemented separate default pools for both genders and the eleven effective ideology groups, with the three canonical unknown sprite registrations. Existing regional adviser art and BLG/PLT/ZAU/scientist pools are preserved. No new portrait artwork or named-character design was introduced.

## Source repairs

- [Portrait generation](completion-audit/native-portrait-macros.md): 180 unsupported argument calls replaced by concrete expansion-equivalent effects; neutral fallback and missing canonical sprite registrations restored.
- [Ionia and Winterspike](completion-audit/native-ionia-winterspike.md): 93 concrete variants replace 14 unsupported parameter templates without changing authored outcomes.
- [Naval plans](completion-audit/native-naval-macros.md): sixteen concrete plans and nineteen callers preserve existing hulls, modules, flags and grants.
- Marai: both paid options now use the installed has_political_power trigger and retain the inclusive 35 PP threshold, costs, free alternatives and timed output effects.
- Missing minigun_jet_particle and box_rocket_particle: imported their original OWB registrations and effects, including the original rocket texture, with the importer updated so a rebuild preserves them. Existing aircraft and artwork are unchanged.
- Registered max_strength_factor in the equipment-stat enum, matching the installed engine's entry and restrictions. No stat values changed.
- Restored the two native focus-cycle keyboard controls and the expected mini_map widget from the installed GUI without moving authored controls. Its existing base sprite registrations and textures remain inherited.

- [Startup guards](completion-audit/native-startup-guards.md): Belgian/Great Wall/Siam blocks require their actual country eligibility, Demacia requires an occupied MRE population, and resource initialization now enters a valid deterministic state scope. Existing payloads remain intact.
- [Kumangra voices](completion-audit/native-voice-entities.md): an exact same-path TFV bank override removes four historical Kumul voice definitions and category references. All other bank bytes and the custom Kumangra recordings remain unchanged. French infantry definitions remain intact because their effective duplicate registration is unproven.
- [Ionian Standing Army](completion-audit/native-ionian-standing-army.md): the two regiments now spawn in valid state scope, retaining their units and equipment ratios. The ordinary destination is state 85/province 5247; a capital fallback omits only the fixed province priority.
- Restored two missing unit-category texticon names as aliases of already installed infantry/mutant icon bindings. No new icon design or image edits.

## Verification

The complete baseline plus its four-message live append covers **17,845 lines, 6,769 timestamped messages and 31 classified families**, with zero unclassified messages. [Every signature disposition](completion-audit/native-error-dispositions.md) includes remaining proof; [every original message](completion-audit/native-error-baseline.json) preserves its line and family. Repeats and multiline ideology diagnostics are counted as messages, never as separate gameplay defects. The original snapshot has 5,527 failed portrait-generation messages (50 army, two navy, 5,475 political), plus fifteen missing leader-portrait warnings.

`python -B tools/check_native_error_repairs.py` passes source hashes, balanced changed scripts, the 93 Ionian/Winterspike bodies, all sixteen plans/nineteen callers, 180 adviser calls, fallback coverage, inclusive PP boundaries, original particle dependencies/importer parity, GUI/texticon presence, exact Standing Army payload/inverse proof and the TFV byte round-trip. [Targeted results](completion-audit/native-targeted-checks.json) and each linked receipt retain the evidence.

Five original suites pass: research tabs, live research pages, Infantry arms, doctrine expansion and Winterspike. The unchanged repository validator retains 92 explained findings. Three unchanged checkers fail because they still assert the replaced source form: `check_ionia_united_defense.py:30`, `check_990_naval_start.py:84`, `check_focus_event_dependency_repairs.py:77`. The faction-art checker separately fails on the unregistered ION_navori_fighting_pits.dds asset before its obsolete helper assumptions. [Original results](completion-audit/native-regression-results.json) report these failures, rather than relabeling them as passes. Source checks need an evidence-preserving migration in their own follow-up.

CRLF-aware touched-file whitespace checks pass. The raw default check flags retained CRLF on replaced naval call lines and the already present DEM equipment lines. Original file line endings, the DEM BOM and unrelated content are preserved. No existing validator was edited. The root source register and whole-graph documents retain their previous snapshots; [this batch manifest](completion-audit/native-source-manifest.json) supersedes affected file hashes/lines for this repair batch. A new exhaustive graph is not implied by the earlier counts.

## Remaining native proof

A fresh post-fix integrated campaign is required. The session that produced this baseline was already running before source edits, including the four later messages, and cannot validate them. Compare startup/history errors, inspect generic army and navy portraits and regional adviser art, exercise both Marai affordability boundaries, verify opening ship plans and regional deposits, complete the Ionian regiment reward, and save/reload. Ionia defense and Winterspike route tests remain separately detailed in their reports.

Texture collisions, French actor registration, shared-grid selection, real naval-grid behavior and runtime named-character recruitment retain precise native checks in the disposition report. Accepted art, disabled Twin Cities backdrops and original character roles remain unchanged. This batch does not claim a clean native log or multiplayer acceptance.

Existing validators retain their original code. Several assert the former unsupported argument representation and will report source-shape drift; those results are recorded separately from direct expansion and semantic proof.


## Native handoff

The checked Fresh SHU GameDebug preview passed for the two-mod main playset. Sent the bounded author-run request to PTT 01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc, request turn 01a28b42-189c-7e02-ace6-d4d762f5e195. It preserves the already queued natural uprising/research checks. No HOI4 interface was operated and no game was launched by this repair chat.

The baseline game.log also prints “Something went wrong with the Conflict Risk stuff” after RestoreDeviceObjects. It supplies no script path or corroborating error-log cause. Preserve it as a native subsystem observation for the fresh run; no source alteration is justified solely by that internal message.
