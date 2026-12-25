# Generic shared focus text review — 18 December 2026

## Approved Naval Effort correction

The author approved correcting the English description to match its current reward. `naval_effort_desc` now reads “Gain 25 naval experience and, where control and construction space permit, build three dockyards.” The source reward remains 25 navy experience and conditional three-dockyard construction. It supplies no light-ship research bonus. Only this description key is added to localisation/english/replace/azir_generic_focus_overrides_l_english.yml. The lowercase naval-root key differs from NAV_effort_desc and IXT_naval_air_effort_desc, whose existing values are preserved.

## Four wording choices approved and implemented

The author approved all four Runeterra-neutral rewrites on 18 December. They are implemented in the same English replacement file. Names, rewards and artwork retain their original definitions.

| Focus | Inherited setting issue | Approved description | Actual reward |
| --- | --- | --- | --- |
| doctrine_effort | Great War reference | Develop new methods for land warfare and give our officers the experience to put them into practice. | 25 army XP and one 50% land-doctrine cost reduction |
| doctrine_effort_2 | Interbellum reference | Refine our methods of land warfare through further study and practical experience. | 25 army XP and one 50% land-doctrine cost reduction |
| fighter_focus | Great War reference | Improve the design and employment of fighter aircraft so our forces can contest the skies. | Two 100% bonuses for light/heavy fighter categories |
| nuclear_effort | Earth reference | Advance nuclear research and accumulate knowledge for future breakthroughs. | 0.75 nuclear breakthrough progress and one-year nuclear ahead reduction |

The choice affects English background wording. Existing focus costs, rewards, layout and artwork retain their approved source. Modern vehicle, aircraft and research references elsewhere were checked against existing rewards and were not treated as automatic authority to redesign those systems. The full 48-pair comparison is linked below.

## Validator disposition

The original 98 findings comprise 91 inherited English keys and five approved wording corrections, the intentional DEM_fordemacia scripted transition, and one identical duplicate Civilization category entry. The duplicate spare line was removed from the creature file while the technology-level file retains the same category text. The unchanged repository validator now returns 92 findings, all with per-finding source evidence. DEM_fordemacia remains unavailable to ordinary selection and is completed by the existing civil-war setup with four retained event callers.

## Independent regression observations

The focused Ixtal/Marai/event repair checker passes. The doctrine suite currently stops in research-tab verification with rt_riders_folder present and fallout_vehicle_folder absent from its expected catalogue. The OWB page comparison, rerun with --preview pointing at the live checkout, reports a fallout_infantry_folder source/installed label-count mismatch. Both failures are in GUI/catalogue comparison before the changed category-description content is involved. They require the research UI owner's current design context. The existing validators were preserved. Demacia's original overlay checker retains its six known differences.

[All 98 findings](completion-audit/validator-98-evidence.md) · [48 focus/reward comparisons](completion-audit/validator-98-text-review.md) · [Regression output](completion-audit/validator-98-regressions.json).

## Research UI follow-up — 18 December 2026

The previously recorded panel and Infantry-label regression failures are repaired and their original commands pass. See [Research UI Regression Repairs](<Research UI Regression Repairs.md>) for the authored-layout expectations, two orphan-grid removals, corruption probes and pending native review.
