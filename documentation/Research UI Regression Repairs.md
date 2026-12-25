# Research UI regression repairs — 18 December 2026

## Causes and repairs

The tab validator retained the imported fallout_vehicle_folder expectation. The current research integration uses rt_riders_folder instead, as recorded in Ground Riders 990 and the stage integration mapping. Updated the campaign expectation to that folder. Riders reuses the existing Beasts tab image; the checker now validates that exact binding and its existing 55-pixel visible frame extent. Other tab-frame and geometry checks remain in force.

The OWB comparison command compared live Infantry directly with the unadapted source page. Current Infantry has Town Guard, five tier headings and a True Ice grid. The live checkout path now invokes an authored-content check. It requires the complete ordered set of 13 Infantry label keys, all 16 Infantry grid slots, the five Riders grid roots, nonempty effective English text, defined active technology roots and resolved sprite/font resources. Four documented retired Infantry slots remain explicit inactive exceptions from CAMPAIGN_RETIRED. External OWB previews retain the existing strict source comparison.

Two additional empty GUI grids had no technology definition in the effective game/Workshop/Azir source set. Removed only robot_synth_tech_1_tree and warbike_unlock_tech_tree. The repair receipt records the original blocks and hashes. The shared GUI already contained unrelated work; all bytes outside these two blocks are preserved.

## Verification

- tools/validate_rt_research_tabs.py passes 40 buttons and panels, frame states, geometry, overlap and sprite checks.
- tools/check_owb_research_pages.py --preview . passes 18 folders, 221 defined grids, four documented retired slots, 203 English labels, 37 sprite and nine font bindings.
- tools/validate_rt_doctrine_expansion.py passes its tab check and ten research pages, eleven army roots, Void routing, ranged equipment and flight rewards.
- tools/check_rt_infantry_arms.py passes the single infantry family, 21 model grants, six unit checks, seven infantry bonuses and ten new icons.
- tools/check_focus_event_dependency_repairs.py passes the earlier Ixtal, canal, wound and Marai repairs.
- The general validator retains its 92 explained findings from the previous source review.

Five in-memory corruption probes confirm rejection of a missing Infantry heading, missing Riders panel, undefined active grid, invalid retired grid and the obsolete vehicle panel. These probes mutate strings and patched reads, leaving the shared GUI untouched.

[Regression output](completion-audit/research-ui-regression-results.json) · [Corruption probes](completion-audit/research-ui-mutation-checks.json) · [Exact GUI changes](completion-audit/research-ui-repair-receipt.json).

## Native review

A fresh NOX launcher preview verified the active Workshop Runeterra plus live Azir stack and returned -start_tag=NOX. Sent a bounded author-run request to the existing PTT, preserving its queued natural uprising check. No game was launched by this repair chat.

In Research, open Infantry and verify Town Guard plus the Basic, Intermediate, Advanced, Sophisticated and Unique headings and the existing True Ice branch. Open Riders and verify the existing mounted/logistics page and tab icon. Scroll both pages and save/reload. Check for duplicate panels, blank views, missing headings and clipped access. Native visual, reload and multiplayer evidence remain pending.

The PTT request was sent to 01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc, request turn 01a289ef-3348-7b82-8a25-6b13e98a75e9.
