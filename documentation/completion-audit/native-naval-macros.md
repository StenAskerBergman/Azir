# Native naval parameter failures — 18 December 2026

## Repair

The 23:12 startup log reports PLAN, HULL, ENGINE and BATTERY as invalid effects at the standard-plan calls, followed by literal $HULL$, $ENGINE$ and $BATTERY$ failures in the scripted-effect definition. The template assumes parameter substitution that this installed HOI4 parser does not perform for scripted effects. Installed vanilla common/scripted_effects/00_scripted_effects.txt:13-16 demonstrates ordinary `effect_name = yes` invocation.

Replaced the single parameterized definition with sixteen concrete, named per-hull scripted effects in [rt_standard_ship_plan.txt](<../../common/scripted_effects/rt_standard_ship_plan.txt:3>). Converted sixteen research callbacks in [owb_tech_naval.txt](<../../common/technologies/owb_tech_naval.txt:92>) and three opening-plan calls in [rt_990_naval_and_electronics.txt](<../../common/on_actions/rt_990_naval_and_electronics.txt:94>) to ordinary scalar calls. Every plan retains its exact name, hull, engine, battery, command module, parent version and per-hull once flag. Opening eligibility, technology grants, tech rewards/dependencies, balance and dates are unchanged.

The sixteen accompanying unknown-hull-modifier reports immediately follow malformed parameter calls. The `enable_equipments` lists use the installed vanilla MTG_naval.txt syntax, and the hull IDs exist locally. No speculative modifier or hull change was made. Native revalidation is required to determine whether those reports were parser cascades.

## Verification

Targeted static proof passed all sixteen rows of documentation/technology-990/990 ship designs.csv against concrete hull/engine/battery combinations and once flags, exact names from all nineteen original call records, caller resolution, balanced script braces, no remaining parameter tokens and after hashes. [Receipt](native-naval-macro-receipt.json) retains before/after hashes and all nineteen original argument sets. Whitespace check passes with CRLF recognized (`git -c core.whitespace=cr-at-eol diff --check`); the original naval technology file uses CRLF.

Existing validators were preserved. `tools/check_990_naval_start.py` now fails because its representation-specific search requires the invalid parameter block named rt_create_standard_ship_plan; its roster/plan expectations were independently checked above. This is checker drift caused by the intentional syntax repair, not evidence that the ship identities changed. `tools/import_owb_ship_hulls.py --check` cannot run because common/resources/owb_production_resources.txt is absent in the current checkout (FileNotFoundError from tools/import_owb_support.py:60); no resource file was invented.

No native launch was performed. In a fresh NOX campaign, verify three automatic standard plans (Coastal escort I, Fleet escort I, Capital ship I), valid engine/battery slots and hull production eligibility. Research later hull tiers and verify one correctly named new plan per hull; reload and verify that the per-hull flags prevent duplicates. Fresh error logs must show disappearance of PLAN/HULL/ENGINE/BATTERY, literal-dollar module/object errors, and the sixteen unknown-hull-modifier reports before native closure. No author design decision was required.
