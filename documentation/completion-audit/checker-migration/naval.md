# Naval checker migration — 18 December 2026

The preserved original checker fails on the repaired concrete-effect representation because it searches only for parameter-block calls. This migration changes validation only. Approved gameplay sources remain untouched.

## Assertion mapping

| Original protection | Migrated protection |
| --- | --- |
| Three inputs have no Man the Guns gate | All three still checked, now whitespace-independent; unsupported dollar parameters also rejected |
| Startup date bounds and initialized flag occur | Exact date/NOT guard token sequence, exact global flag setter, exact startup action structure |
| Every country branch is an if | Exactly six branches; each has the required eligibility and grant blocks, with no skipped scalar actions |
| 29 basic Naval, BLG/NOX second tier, PLT/ZAU Electronics recipients | All original exact sets retained |
| Four common naval tech recipient sets, three NOX-only grants, ION detection | All seven exact sets retained |
| Named grant subsets | Exact whole map of 11 technology keys; extra, missing, duplicate, non-1 or re-scoped grants rejected |
| Nautics requires basic Naval | Same named dependency still required |
| CSV has sixteen rows | Sixteen rows and unique IDs and models |
| Three opening plans with exact recipients | Same three complete hull/recipient sets, plus no extra or duplicate calls and scalar yes required |
| Each CSV hull enabled by its technology | Same unlock assertion retained |
| Each technology parameter call matches HULL, ENGINE, BATTERY | Resolve exact scalar call to unique concrete effect; verify full payload against CSV hull, engine, battery and command slot |
| Opening calls match corresponding CSV plan | Same resolved effect used by opening and research paths; all nineteen calls resolved through sixteen definitions |
| No original once-flag/name/parent check | Added exact authored name, parent_version 0, per-hull NOT flag guard and setter, no extra variant effects/modules |

Immediate-assignment parsing includes scalar effects and rejects skipped/unknown syntax. Token comparison preserves quoted-name spaces while ignoring layout whitespace. The sixteen effect names must match the CSV model set exactly; duplicate or extra definitions fail. Names retain the authored Coastal escort, Fleet escort, Capital ship and Grand flagship sequence.

## Results

`python -B tools/check_990_naval_start.py` passes 29 basic Naval grants, two second tiers, two Electronics grants, three opening packages and sixteen resolved research plans. `git diff --check -- tools/check_990_naval_start.py` passes. Existing before source is retained in check_990_naval_start.py.before and its failing output in before-results.json.

[Independent probe runner](naval-probes.py) executes 22 in-memory mutations through the checker: wrong hull/engine/battery/command/name/parent; missing, extra, wrong-value or wrong-recipient grants; missing/extra opening plans; missing/broken/disabled research calls; broken once setter or guard; broken global setter; both date bounds; a DLC gate; and missing hull unlock. All 22 are rejected. [Probe details](naval-probes.json) retain each diagnostic; [run receipt](naval-results.json) records original/final checker hashes, results and unchanged gameplay hashes across test execution.

No production files were mutated by probes. Native functionality remains separately pending; checker migration does not establish a clean native run.
