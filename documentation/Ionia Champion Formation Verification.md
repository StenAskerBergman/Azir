# Ionia champion formation verification

Status: **not run; request not sent**. Prepared 28 November 2026 for the shared local checkout. These are test instructions, not evidence that the routes or models work. Cross-chat permission is required before sending a request to the play tester.

## Build and launch

- Checkout HEAD at preparation: `ff5b149d9dcc69926afbb2af2aef58903e1433eb`, with uncommitted local scripts and ignored graphics. HEAD alone does not identify this build. Run `python -B tools/character_catalog_checkpoint.py --verify-last` immediately before the session and preserve the checkpoint timestamp and result.
- The selected launcher configuration at preparation contains Descriptive Icons, Vanilla and more Units, Automated Research, and Project Metropolis, not the Runeterra stack. The tester must select the intended Runeterra, Quarior and local Azir stack and record exact order, dependencies, game version and checksum; do not use the current configuration as a Runeterra test.
- Local `gfx/` model files are ignored by Git. The separate graphics-only archive `output/champion-and-existing-graphics-2026-11-28-pantheon-cape.zip` had SHA-256 `c93efd75b630728150565dcda76129d253a078f5a4481f54d5306d382266a069` at preparation. It contains graphics only, not this checkout's scripts or dependencies. Verify the manifest and active files; the archive's existence does not prove it was installed or loaded.
- `pwsh -File tools/launch-hoi4.ps1 -Preview -Mode Fresh -Country ION` reported `-start_tag=ION`. This is a launch preview only. Use a fresh 990 ION campaign or tester-prepared ION saves after the relevant decisions; record each save and preparation method. Never assume an old save has current template effects.

## Tests

1. At the fresh start, confirm Irelia is the active leader. Find **Organize Irelia's Guard**; verify the decision creates no free division, but unlocks the named template. Train one division normally, inspect idle, movement and combat animation, then try to queue or field a second. Record the actual cap and resource behavior. Save and reload before checking again.
2. For Karma, use the existing constitutional compact route and confirm her promotion before seeking **Organize Karma's Guard**. Verify it is unavailable while she is not ruling. Inspect her model in idle, move, combat and death, including the ornaments. Record if the event or route cannot be reached.
3. For Akali, Master Yi, Wukong, Yasuo and Kennen, confirm each model-bound decision is unavailable while that character has no unit-leader role, then follow the existing appointment and check it appears. Master Yi and Wukong require the Wuju-site terms; state 67 belongs to BHL in the modeled opening, so do not silently assume ION owns or controls it. Record how the condition was legitimately satisfied or why it cannot be reached.
4. For Riven, prepare the protection and constitution path. Compare the field-commission choice with the village-watch choice from the same saved point: the former grants her commander role and can expose **Organize Riven's Escorts**; the latter should not grant the role or expose that decision by itself.
5. For Xayah, establish the Hills agreement and her existing grove-commander commission. Inspect her body's and cape's idle, move, combat and death together: attachment position, relative scale, state changes and synchronization are unverified. Check both before and after save/reload.
6. For Kayn, use separately recorded saves for the scythe-retained and scythe-secured outcomes. With his field commission, **Organize Kayn's Scouts** is expected only under the retained outcome. The secured outcome currently has no model-bound alternative. Do not treat the diagnostic weaponless candidate as installed.
7. For each tested template, record whether the model is visible at map scale, whether equipment and manpower are required, whether one-division enforcement includes training queues, and what happens after role or country changes. Existing templates currently persist after departure; the author's decision on desired departure behavior remains open. Do not disband player units as an unapproved repair.

The formation scripts disable AI use. Check this separately only if the session can observe it; a single player decision does not prove AI behavior. One normal session with saved route checkpoints is the requested baseline. If the routes cannot be reached in that session, report the missing paths rather than marking them passed. Controlled debug setup, if used, is additional evidence and must be recorded separately from normal progression.

## Draft request

`PT REQUEST: local checkout HEAD ff5b149d9dcc plus uncommitted scripts and ignored graphics, checkpoint and playset to be revalidated — HOI4 version/checksum to be recorded — Ionia champion formation gates and model smoke checks — intended Runeterra/Quarior/local Azir stack, fresh ION 990 plus saved route checkpoints; follow the steps above and record decision visibility, template cap, normal training, idle/move/combat/death, Xayah cape attachment and reload separately — one scheduled session, with incomplete routes recorded — character catalog work.`

## Debug model diagnostics — 29 November 2026

The debug-only Azir Unit Tests category now also permits original ION and includes disposable-save spawns for Zed, Shen, Lee Sin, Rakan, Jhin and the Rhaast form. They bypass recruitment and story, do not appoint or transfer a character, and do not establish ordinary unit paths or Rhaast/Kayn form-switching. `tools/check_ionia_model_debug.py` checks source gates, entity names and localization; native spawning and playback remain unverified. For an authorized native smoke test, record the exact build, playset and debug mode; spawn each once in a fresh ION disposable save and inspect idle, movement, combat, death and reload separately. Coordinate any test request under the project cross-chat permission rule.
