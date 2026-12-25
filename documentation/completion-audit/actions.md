# Individual checklist action reconciliation

Native repairs and the two separate verification follow-ups are recorded in [the repair report](<../Native Error Repairs - 2026-12-18.md>). Country/author closures and concurrent checklist updates are preserved.

## Source audit refresh — 18 December 2026

### Action 1

Re-ran `tools/check_freljord_opening.py` — PASS for 313 states, 62 landed tags, 73 northern deployments, five Ionian splinters, 21 unification checks, six dedicated selectors, five subject histories and Notai cleanup.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 2

Re-ran `tools/check_990_naval_start.py` — PASS for 29 basic Naval grants, two second tiers, two Electronics grants, three ship packages and 16 research plans.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 3

Re-ran `tools/check_shakkal_completion.py` — PASS for 81 focuses, seven balanced timed resource raids, 14 events, diplomacy and 89 runtime textures.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 4

Implemented both author-approved Marai response chains. Seizure calls `SHU_marai_dockyards.1` after five days, offering 35 PP negotiation or -10% national dockyard output for 90 days. Partnership calls `.2` after five days, offering 35 PP for +10% national dockyard output for 180 days or 15 extra naval XP for free. Both original focus rewards are byte-preserved outside their event IDs.

`SHU_marai_dockyards.1` has 2 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/shurima_focus.txt:1312](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:1312>) · [events/SHU_marai_dockyard_events.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_marai_dockyard_events.txt:4>)

### Action 5

Repaired three shared operation/special-project event dependencies. The warning calls `runeterra-operations-events.1` as a country event; destruction and reconstruction call `runeterra-adjacency_rules-events_news.1` and `.2` as news events. Unique definitions, namespaces, canonical text keys and unchanged timing/effects pass targeted source checks. See Focus and Event Dependency Repairs.md.

`runeterra-operations-events.1` has 2 indexed source occurrences (index capped at eight); `runeterra-adjacency_rules-events_news.1` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/runeterra-operations_decisions.txt:159](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/runeterra-operations_decisions.txt:159>) · [events/runeterra-operations_events.txt:5](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/runeterra-operations_events.txt:5>) · [common/decisions/runeterra-operations_decisions.txt:200](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/runeterra-operations_decisions.txt:200>) · [events/runeterra-adjacency_rules_NewsEvents.txt:5](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/runeterra-adjacency_rules_NewsEvents.txt:5>)

### Action 6

Resolved all four structural script candidates in `common/focus_inlay_windows/ast_right_vs_left_campaign_empty_inlay_window.txt` and `common/ideas/SOV.txt`, `persia.txt`, `switzerland.txt`. Each inherited vanilla file lacked only its terminal outer-root brace. Appended that brace with every original byte preserved. No observed runtime failure or gameplay redesign is claimed. See [structural repair evidence](<../Structural%20Script%20Candidate%20Repairs.md>).

Four inherited terminal-root omissions closed; all original bytes preserved. No player-facing defect demonstrated.

Source repair and static verification complete; native evidence remains separately scoped.

Sources: [common/focus_inlay_windows/ast_right_vs_left_campaign_empty_inlay_window.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/focus_inlay_windows/ast_right_vs_left_campaign_empty_inlay_window.txt:1>) · [common/ideas/SOV.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/SOV.txt:1>) · [common/ideas/persia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/persia.txt:1>) · [common/ideas/switzerland.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/switzerland.txt:1>)

### Action 7

Review all reference candidates in the linked annex against base-game/DLC definitions, archive assets and actual runtime consumers before promoting candidates to confirmed defects.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 8

For every country in the register, complete semantic review of entry, dated ownership, selected tree, character roles, starting technology, OOB, rewards, policies, AI and cross-country consequences. Preserve existing country-specific author decisions below.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 9

For every effective script, review gates, effect scope, setter/consumer relationships, cancellation, expiry, ownership changes and persistent-state cleanup. The script register and machine-readable calls provide source entry points.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 10

Reconcile each historical checklist receipt with the exact current source hash before claiming it verifies the integrated candidate. Historical native passes remain valid for their recorded build.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 11

Reconciled all original 98 validator findings with current effective source. Ninety-one inherited English keys resolve, five author-approved descriptions are supplied by English overrides, DEM_fordemacia retains its scripted transition exception, and one identical Civilization key was deduplicated. The unchanged validator now reports 92 explained findings. See completion-audit/validator-98-evidence.md.

All 98 findings and the five approved English replacements are verified in validator-98-evidence.json and validator-98-text-review.json

Source implementation verified; native display remains separate evidence

### Action 12

Latest native-error attribution, 18 December: reconciled all 6,769 timestamped messages in the preserved startup log and its four-message append across 31 families. Repaired portrait generation/default coverage with approved neutral silhouettes, Ionia/Winterspike/naval calls, Marai affordability, missing aircraft particles/texticons, an enum, native focus navigation, startup eligibility/scope, Kumangra voice collisions and Ionian regiment state scope. Targeted source proof passes; remaining native/model/rendering cases are itemized, with no clean-run claim. See [native repair report](<../Native%20Error%20Repairs%20-%202026-12-18.md>).

All 31 native families attributed. Confirmed source defects repaired; native-only evidence and retained warnings remain explicit.

Source repairs and targeted proof complete; fresh native evidence tracked in a separate open action.

Sources: [documentation/Native Error Repairs - 2026-12-18.md:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/documentation/Native Error Repairs - 2026-12-18.md:1>) · [documentation/completion-audit/native-error-dispositions.md:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/documentation/completion-audit/native-error-dispositions.md:1>) · [documentation/completion-audit/native-source-manifest.json:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/documentation/completion-audit/native-source-manifest.json:1>)

### Action 13

Verify the 18 December native repair batch in a fresh integrated campaign. Confirm generic army/navy/political fallback without displacing regional art, clean repaired parser groups, opening ship plans/resources, both Marai PP boundaries, Ionian regiment spawning, voice playback and focus navigation, then save/reload. Attribute the retained texture/actor/shared-grid/recruitment cases using the [signature dispositions](<../completion-audit/native-error-dispositions.md>); AI and multiplayer remain separately required.

Remaining proof is stated explicitly in this action.

Open native evidence

Sources: [documentation/Native Error Repairs - 2026-12-18.md:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/documentation/Native Error Repairs - 2026-12-18.md:1>)

### Action 14

Migrated the four completion checks to the current production contracts without removing their semantic coverage. Ionia already passed at task entry and retains concurrent fixes plus stronger helper/war guards. Naval resolves 19 calls to 16 exact plans; dependency checks require the valid inclusive 35 PP guard; faction-art validates effective bindings, all 39 original sets and later authored assets/routes. All four commands pass and 62 independent in-memory corruptions are rejected. No gameplay or artwork changed. See [validator repair evidence](<../Completion Validator Repairs - 2026-12-18.md>).

All four selected checker entry points pass; original semantic protections retained and strengthened. Sixty-two independent corruption cases are rejected.

Validation-tool migration complete. Native runtime acceptance and separately recorded general-validator/source-receipt conditions remain open.

Sources: [documentation/Completion Validator Repairs - 2026-12-18.md:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/documentation/Completion Validator Repairs - 2026-12-18.md:1>) · [tools/check_ionia_united_defense.py:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/tools/check_ionia_united_defense.py:1>) · [tools/check_990_naval_start.py:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/tools/check_990_naval_start.py:1>) · [tools/check_focus_event_dependency_repairs.py:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/tools/check_focus_event_dependency_repairs.py:1>) · [tools/validate_rt_faction_art.py:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/tools/validate_rt_faction_art.py:1>)

### Action 15

Close the playable milestone with a reproducible manifest, intended country openings, reachable research, production/training, representative routes, save/reload and two-player acceptance.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 16

Close full-vision scope only after every country and shared system has an author-approved disposition and its required source and native evidence.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 17

Reviewed all six Demacia checker differences independently. Five change only template coordinates for the active 5x3 line and 5x1 support grids, preserving unit types and non-coordinate reward bytes. `DEM_a_new_demacia` changes only layout coordinates and its former cross-tree anchor, preserving prerequisites, eligibility and rewards. The original validator remains unchanged and still reports six differences. See `completion-audit/demacia-drift.json`.

Focus `DEM_a_new_demacia` exists in effective source; `DEM_a_new_demacia` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:3198](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:3198>) · [common/bookmarks/990.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:22>) · [common/bookmarks/990.txt:240](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:240>)

### Action 18

Integrated catalogue check passed on 18 December. ICV is the unlanded Ice Veins tag with a core on state 272. Sett starts in NIO and Kennen in ZHY. Their ION records cover later access. See the Ionia Development Ledger and the character country progress report. All 84 coverage entries and 188 regional records passed the registration and cross-link checks. On 18 December the 26 missing local IDs were reconciled across eight countries. All 98 local definitions in the checker now have exact catalogue IDs. The 26 include 19 opening recruits, three election alternatives and four definitions without a local recruitment call. Native behavior remains unverified.

Current author/country record is the evidence authority; unrelated to the native repair batch.

Preserved current concurrent checklist status

### Action 19

Corrected the audit parser to include `joint_focus`. `ION_pj_joint_field_exercises` is defined at `common/national_focus/ION_provincial_990.txt:827`; both regional route prerequisites resolve. The earlier undefined-ID finding is withdrawn.

Focus `ION_pj_joint_field_exercises` exists in effective source; `joint_focus` has 3 indexed source occurrences (index capped at eight); `ION_pj_joint_field_exercises` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/ION_provincial_990.txt:827](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:827>) · [common/national_focus/ION_provincial_990.txt:779](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:779>) · [common/national_focus/ION_provincial_990.txt:797](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:797>) · [common/national_focus/ION_provincial_990.txt:828](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:828>) · [common/national_focus/ION_provincial_990.txt:2460](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:2460>)

### Action 20

Refreshed the repaired whole graph across 35 trees and 1,682 focus/shared/joint definitions. All global prerequisites resolve. A propositional check of 2,165 expanded node/tree cases finds zero structurally unsatisfiable routes after applying the IXT-specific branch exclusion. Dynamic availability, bypasses and joint membership retain separate native evidence requirements.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 21

Implemented the author-approved Ixtal aviation connection. `IXT_naval_air_effort` retains the existing bonus, location, artwork, cost and English wording and requires `aviation_effort_2`. The shared `NAV_effort` hides only for IXT; other countries retain their original naval prerequisite. Targeted source isolation and the expanded graph pass.

Focus `IXT_naval_air_effort` exists in effective source; Focus `aviation_effort_2` exists in effective source; Focus `NAV_effort` exists in effective source; `IXT_naval_air_effort` has 1 indexed source occurrences (index capped at eight); `aviation_effort_2` has 8 indexed source occurrences (index capped at eight); `NAV_effort` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/IXT_focus.txt:546](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:546>) · [common/national_focus/generic-shared_focus.txt:410](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:410>) · [common/national_focus/generic-shared_focus.txt:565](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:565>) · [common/national_focus/IXT_focus.txt:547](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:547>) · [common/national_focus/IXT_focus.txt:549](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:549>) · [common/national_focus/IXT_focus.txt:552](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:552>) · [common/national_focus/generic-shared_focus.txt:566](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:566>)

### Action 22

Reconciled all 379 baseline rows with stable keys and current source. Dispositions are 326 opening-guard blocks, 29 conditional activations, 21 without literal retained entry, two author-approved callback removals and one restored generic uprising. The current unresolved event-definition population is 376. See completion-audit/event-379-dispositions.md.

Current evidence is recorded in event-379-dispositions.json, occupation-uprising-repair.json and border-callback-removal.json

Current status follows the verified source repair or the explicitly retained activation-proof requirement

### Action 23

Author decision, 18 December — keep border clashes dormant and remove only the obsolete china.14/china.16 callbacks. Removed exactly those two lines from on_border_war_lost, preserving every other on-action byte, the dormant entry flag and all other border-war effects. See completion-audit/border-callback-removal.json.

Current evidence is recorded in event-379-dispositions.json, occupation-uprising-repair.json and border-callback-removal.json

Current status follows the verified source repair or the explicitly retained activation-proof requirement

Sources: [common/decisions/000_runeterra-border_conflicts.txt:9](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/000_runeterra-border_conflicts.txt:9>) · [common/decisions/000_runeterra-border_conflicts.txt:31](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/000_runeterra-border_conflicts.txt:31>) · [common/decisions/000_runeterra-border_conflicts.txt:181](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/000_runeterra-border_conflicts.txt:181>) · [common/decisions/000_runeterra-border_conflicts.txt:275](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/000_runeterra-border_conflicts.txt:275>) · [common/on_actions/00_on_actions.txt:195](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/00_on_actions.txt:195>)

### Action 24

Author decision, 18 December — connect Ixtal's existing naval-air bonus to its aviation progression and preserve the rest of the tree. Implemented and statically checked.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 25

Author decision, 18 December — approved separate Marai seizure and partnership choices with the exact PP, national-output, duration and naval-XP effects recorded in SHU Opening and Regional Decisions.md. Implemented; native outcome checks remain open.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 26

Repaired `generic.18` from `country_event` to `unit_leader_event` so both existing army-leader wound callbacks resolve to the proper event type. All other event bytes, the 90-day wound behavior and notification text are preserved.

`generic.18` has 3 indexed source occurrences (index capped at eight); `country_event` has 8 indexed source occurrences (index capped at eight); `unit_leader_event` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/on_actions/00_on_actions.txt:609](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/00_on_actions.txt:609>) · [common/on_actions/00_on_actions.txt:630](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/00_on_actions.txt:630>) · [common/bop/ITA.txt:63](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bop/ITA.txt:63>) · [common/bop/ITA.txt:94](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bop/ITA.txt:94>) · [common/on_actions/00_on_actions.txt:588](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/00_on_actions.txt:588>)

### Action 27

User-run IXT check — in a fresh IXT campaign, complete the aviation progression through `aviation_effort_2`, then NAV Effort (`IXT_naval_air_effort`). Confirm a single node at the existing position, its naval-bomber research bonus, and save/reload persistence. Inspect a country with the original generic naval/air branches to confirm its naval prerequisite remains.

Focus `aviation_effort_2` exists in effective source; Focus `IXT_naval_air_effort` exists in effective source; `aviation_effort_2` has 8 indexed source occurrences (index capped at eight); `IXT_naval_air_effort` has 1 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/national_focus/generic-shared_focus.txt:410](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:410>) · [common/national_focus/IXT_focus.txt:546](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:546>) · [common/national_focus/IXT_focus.txt:549](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:549>) · [common/national_focus/IXT_focus.txt:552](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:552>) · [common/national_focus/IXT_focus.txt:547](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/IXT_focus.txt:547>)

### Action 28

User-run canal event check — with the existing war/control/factory gates met, start canal sabotage, check the one-day warning, then the destruction news six hours after completion. Rebuild under its existing 365-day decision and check the reconstruction news six hours later. Verify flags, canal availability and save/reload.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 29

User-run wound notification check — when an army leader is wounded through the existing win/loss hooks, confirm the owner receives generic.18 with the correct leader context and the existing 90-day wound trait. Verify reload behavior.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 30

Restored the exact installed `occupied_countries.2` uprising handler in `events/azir_occupation_uprising.txt`, including its original effects. Its retained generic resistance_90 hook fires after one hour. The inherited remove_from_allowed_party helper remains available. No other occupation events were imported.

`occupied_countries.2` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [events/azir_occupation_uprising.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/azir_occupation_uprising.txt:1>) · [common/resistance_compliance_modifiers/resistance_modifiers.txt:126](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/resistance_compliance_modifiers/resistance_modifiers.txt:126>) · [events/azir_occupation_uprising.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/azir_occupation_uprising.txt:4>)

### Action 31

Completed the final 50-call source trace across 30 itemized groups and 7,963 retained/replaced source files. Forty-seven cases have no established ordinary campaign entry; three require future Siam leader or Swiss councilor activation. Symbol aliases, parameter values, dynamic key templates, grants, AI gates, alternate hooks and replacement scope are recorded in completion-audit/event-final-50.md.

Exact activation evidence and group disposition are recorded in event-final-50.json

Source review complete; future activation and native evidence retain their stated requirements

### Action 32

Native occupation check — under the approved main playset, raise resistance to 90% in occupied non-core territory. Confirm the one-hour uprising handler transfers the intended states, creates the existing resistance template/units, establishes the original war and survives reload. Check scopes and logs separately from source validation.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 33

Revisit the three conditional future-character event calls only if the specified Siam civil-war leaders or Swiss councilor roles are activated in an approved campaign. Preserve dormant WWII callbacks pending that evidence. PTT has queued the natural 90% resistance uprising check for the next suitable campaign.

Exact activation evidence and group disposition are recorded in event-final-50.json

Source review complete; future activation and native evidence retain their stated requirements

### Action 34

Removed the identical civilization_tech_category spare entry from the creature localization file. The technology-level file retains the same Civilization text and all other source bytes are preserved.

Per-finding provenance and current validation results are recorded in validator-98-evidence.json; wording choices and unrelated GUI checks are recorded separately

Current checkbox follows its source repair, documented exception or explicit pending author/runtime evidence

### Action 35

Implemented the approved naval_effort_desc English override describing 25 naval XP and conditional construction of three dockyards. Verified one local replace key, valid BOM/header, and distinct NAV_effort_desc/IXT_naval_air_effort_desc bindings. Mechanics retain their source.

Per-finding provenance and current validation results are recorded in validator-98-evidence.json; wording choices and unrelated GUI checks are recorded separately

Current checkbox follows its source repair, documented exception or explicit pending author/runtime evidence

### Action 36

Author approved and implemented the four Runeterra-neutral descriptions for doctrine_effort, doctrine_effort_2, fighter_focus and nuclear_effort on 18 December. Their Great War/interbellum/Earth references are removed through English overrides tied to existing rewards. Names, rewards and artwork are preserved. See Generic Shared Focus Text Review.md.

All 98 findings and the five approved English replacements are verified in validator-98-evidence.json and validator-98-text-review.json

Source implementation verified; native display remains separate evidence

### Action 37

Repaired research-panel and Infantry-label regression checks for the current authored layout. The tab validator expects Riders in place of imported transport and verifies its existing icon frame. The live page checker verifies all 13 Infantry headings, 16 Infantry grids, 18 campaign folders, 221 defined grids, four documented retired slots and 203 English labels. Removed two orphan grids with no effective technology definitions. Both original commands, the doctrine suite and Infantry arms checker pass. Native visual review was requested through PTT. See Research UI Regression Repairs.md.

Both original regression commands and the dependent doctrine/Infantry suites pass; exact GUI byte isolation and corruption probes are recorded in research-ui regression artifacts

Source checks complete; PTT author-run visual review requested

### Action 38

Source repair and static verification, 3 December: moved all 203 generic high-command appointments from `common/on_actions/azir_generic_high_command.txt` into the matching current country histories and removed the startup `recruit_character` calls. The original 48-scope roster and all character IDs/roles are preserved; the four former JGL IDs follow the documented JGL-to-JKL tag migration. Twenty-five existing active country histories received append-only appointment blocks; 22 lower-layer Quarior histories were copied into Azir overrides with their existing history preserved; JKL's current local 990 history was extended. A focused scan confirms 48 scopes, 203 unique recruits, one history assignment per recruit, matching character `allowed` tags and no remaining high-command startup calls. Native availability and route behavior remain unverified.

`recruit_character` has 8 indexed source occurrences (index capped at eight); `allowed` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/ZAU_focus.txt:205](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ZAU_focus.txt:205>) · [common/scripted_effects/azir_kaisa_hiring.txt:93](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/azir_kaisa_hiring.txt:93>) · [common/abilities/CHI_abilities.txt:11](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:11>) · [common/abilities/CHI_abilities.txt:63](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:63>)

### Action 39

PT-051 queued 3 December for three fresh debug starts in sequence: SHU (existing local history, five officers), DEM (Quarior-history override, five officers), and JKL (four officers; local source cross-check confirms these are the prior JGL appointments renamed once and defined with high_command roles). A focused current-source check confirms all 14 SHU/DEM/JKL appointments are unique and each resolves to a high_command definition; native availability remains pending. Previews resolve to the correct tags on Azir f534a4b plus working changes, HOI4 1.20.1.0.0fd1, and the five-mod Runeterra → Quarior → Azir → Generic → Radio playset with no DLC exclusions. PTT will record startup/single-player entry and targeted recruit_character warnings; advisor availability and JKL-only identity are separate in-game checks. No launch yet.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

## Release-wide checks

### Action 40

Rechecked 3 December against the Azir, Runeterra and Quarior 990 bookmark sources: the active source union contains 19 explicit country entries, all represented in this checklist. Seventeen additional country headings are outside that explicit bookmark list and are retained for their authored regional, released, civil-war, formable, or faction roles; a checklist heading alone does not assert bookmark selection or playable status.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 41

Rechecked faction source coverage on 3 December: all nine local templates have callers across the Azir, Quarior and Runeterra layers, with three defined goals, localized names/goal keys and registered logo sprites; no exact legacy `create_faction` call exists in the authored Azir or Quarior formation sources. The lowest-layer Runeterra Demacia file still has two legacy calls under `DEM_establish_a_strategic_alliance` and `DEM_establish_an_antimage_alliance`; Quarior and Azir define those same focus IDs with template-based formation, but effective native resolution is unverified. This audit does not establish runtime formation behavior, AI responses or multiplayer safety.

Focus `DEM_establish_a_strategic_alliance` exists in effective source; Focus `DEM_establish_an_antimage_alliance` exists in effective source; `DEM_establish_a_strategic_alliance` has 3 indexed source occurrences (index capped at eight); `DEM_establish_an_antimage_alliance` has 4 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:174](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:174>) · [common/national_focus/DEM.txt:82](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:82>) · [common/national_focus/DEM.txt:105](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:105>) · [common/national_focus/DEM.txt:152](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:152>) · [common/national_focus/DEM.txt:83](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:83>) · [common/national_focus/DEM.txt:147](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:147>)

### Action 42

Rechecked 3 December: this checklist contains 36 unique country-tag headings, each present in the 83-entry country coverage catalog, plus all nine Runeterra faction sections. The current `python -B tools/check_character_country_coverage.py` run reports zero uncovered mod-specific registrations across 83 catalog entries and zero uncovered literal state-owner clauses across 806 clauses; this does not cover dynamic/vanilla-derived tags or prove playability.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 43

Rechecked faction-logo runtime files on 2 December: `NOX`, `MAGE`, `DEM_1`, `DEM_2`, `ION`, `PIR`, `SHU` and `VOI` each have one 200 × 100 full logo and one 32 × 32 miniature under `gfx/interface/factions/faction_logos/`. All 16 files exist with valid DDS headers and are Git-ignored; packaging, distribution rights and native rendering remain open.

`NOX` has 8 indexed source occurrences (index capped at eight); `ION` has 8 indexed source occurrences (index capped at eight); `SHU` has 8 indexed source occurrences (index capped at eight); `VOI` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/ai_strategy/default.txt:717](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/default.txt:717>) · [common/bookmarks/990.txt:25](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:25>) · [common/ai_strategy/default.txt:764](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/default.txt:764>) · [common/bookmarks/990.txt:71](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:71>) · [common/ai_strategy/default.txt:721](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/default.txt:721>) · [common/bookmarks/990.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:7>) · [common/bookmarks/990.txt:122](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:122>) · [common/bookmarks/990.txt:299](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:299>)

### Action 44

Frontend log repair, 3 December: PT-042 reported missing `new_content` children in the `country_entry` and `country_entry_mini` windows. Added the matching vanilla `iconType` definitions to `interface/frontendgamesetupview.gui`, using the registered `GFX_unplayed_content_notification` sprite and vanilla positions (110,180) and (42,0). Source structure and sprite registration are statically checked; clean native log confirmation is pending the current user-owned HOI4 session ending.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 45

Revalidated approved source choices on 3 December: 11/11 focused assertions pass. SHU checks cover the Azir/Sivir First Petition choices, seal/writ handoff and cleanup, the Slave Question caller, and removal of the undefined legacy mission reference. SHK checks cover the guarded `on_war_relation_added` rally for either `ROOT` or `FROM`, the **Our Lands** rewards and homeland modifiers, and outlawing gates at both market stages. IXT checks cover 12 `command_cap_increase` entries using tier macros 10/20/30 and removal of obsolete doctrine-track gates. This is source evidence only; native route, timer, modifier and campaign behavior remain open.

`on_war_relation_added` has 8 indexed source occurrences (index capped at eight); `ROOT` has 8 indexed source occurrences (index capped at eight); `FROM` has 8 indexed source occurrences (index capped at eight); `command_cap_increase` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/on_actions/05_lar_on_actions.txt:436](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/05_lar_on_actions.txt:436>) · [common/on_actions/06_bftb_on_actions.txt:1328](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/06_bftb_on_actions.txt:1328>) · [common/achievements.txt:328](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:328>) · [common/achievements.txt:332](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:332>) · [common/abilities/CHI_abilities.txt:39](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:39>) · [common/abilities/CHI_abilities.txt:75](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:75>) · [common/country_leader/00_traits.txt:2553](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/00_traits.txt:2553>) · [common/country_leader/00_traits.txt:4619](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/00_traits.txt:4619>)

### Action 46

Rechecked 2 December: all 17 non-vanilla tags across the three project country-tag files have country checklists (17/17), including all 12 entries in `shurima_countries.txt`; all nine Runeterra faction-template IDs have corresponding faction sections. RAI, MAR, NAS and WRL were added after source evidence showed their distinct landed/reserve status.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/country_tags/shurima_countries.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/shurima_countries.txt:1>)

### Action 47

Focus-tree inventory rechecked 2 December across the local Azir and installed Runeterra national-focus folders: 34 active blocks, all with IDs; every explicit `tag`/`original_tag` selector has a country checklist heading. The installed Quarior copy has no `common/national_focus` folder. This is source inventory, not native tree-selection proof.

`tag` has 8 indexed source occurrences (index capped at eight); `original_tag` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/achievements.txt:50](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:50>) · [common/achievements.txt:140](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:140>) · [common/achievements.txt:327](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:327>) · [common/achievements.txt:331](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:331>)

### Action 48

Confirm the release set and dependencies; keep paused drafts and development-only material out.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 49

Rechecked 3 December: the active `Azir.mod` now matches the in-mod `descriptor.mod` on name, version `1.4`, supported version `1.20.*`, and its declared Runeterra and Quarior dependencies. Both declared dependencies are enabled in the current `dlc_load.json`. The installed launcher metadata reports HOI4 `1.20.1`, within the declared supported range, but no native campaign launch was performed. The active set also includes Runeterra - Generic and Runeterra Radio; this check does not decide whether they are required release dependencies or whether all development-only drafts are excluded, so the broader release-set item remains open.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 50

Rechecked 3 December: the enabled Generic mod declares a dependency on `Runeterra - Radio` (Workshop `3429397991`), but `dlc_load.json` enables the local `Runeterra Radio` mod (remote ID `3280967241`); the exact required Workshop descriptor is installed but disabled. A content inventory found 18 local versus 126 Workshop files, with three shared paths and all three different. Treat the radio choice and load order as a release-set decision; the two packages are not verified substitutes.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 51

Reconcile the current local changes and ignored runtime art into a reviewable package. A read-only inventory rechecked 3 December records 140 modified files, 21 deletions, 847 untracked files, zero staged files, and 9,925 Git-ignored files under `gfx/`; see [the current worktree and runtime art inventory](<../Current%20Worktree%20and%20Runtime%20Art%20Inventory.md>). The inventory is not a curated package: the ignored set includes sources and diagnostics, and release selection, ownership/provenance, dependency choice, and package inclusion remain unresolved.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 52

Source repair, 3 December: `common/decisions/categories/RT_faction_formation.txt` now uses `is_subject = no` and `has_war = no` for the BLG pirate alliance and Anti-Void Coalition gates, replacing the invalid `is_independent` and `is_at_war` triggers while preserving both decision effects and existing `has_war_with = VOI` condition. Focused source assertions pass; native availability/visibility confirmation remains open.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/categories/RT_faction_formation.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/RT_faction_formation.txt:1>)

### Action 53

Source repair and native confirmation, 3 December: moved the three faction decision definitions out of `common/decisions/categories/RT_faction_formation.txt` into `common/decisions/RT_faction_formation.txt`, matching the game's category/decision folder layout and preserving each gate, cost, effect and AI weight. Focused source checks pass; PT-046 reports zero faction-category and targeted focus-parser errors in both package arms.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/categories/RT_faction_formation.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/RT_faction_formation.txt:1>) · [common/decisions/RT_faction_formation.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:1>)

### Action 54

Source repair and native confirmation, 3 December: removed the undefined `frostguard_ice_forge_tech` assignment from `history/countries/FRO - Frostguard.txt`. It had no definition in the active five-mod stack, base-game technologies, or installed Freljord companion; all remaining history tech IDs resolve in the source scan. PT-045 logged three FRO `set_technology` errors; PT-046 logged two, matching the same shared line-8 errors seen in other countries. The portrait-path edits in this shared dirty file are preserved.

`set_technology` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/FRO - Frostguard.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/FRO - Frostguard.txt:1>) · [common/decisions/FRE_freljord_decisions.txt:181](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/FRE_freljord_decisions.txt:181>) · [common/decisions/PIL_tikras.txt:21](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/PIL_tikras.txt:21>)

### Action 55

Native parser check, PT-046, 3 December: both package arms used the current Azir working files and the five-mod stack. `RT_faction_formation.txt`, `SHU_XER_shared.txt`, `ION_constitution.txt`, faction-category triggers and the 13 remapped AI-doctrine `has_completed_track`/`has_completed_subdoctrine` gates each have zero targeted parser errors. Dependency history-tech and Workshop-doctrine errors are tracked separately below.

`has_completed_track` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/RT_faction_formation.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:1>) · [common/decisions/categories/RT_faction_formation.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/RT_faction_formation.txt:1>) · [common/national_focus/SHU_XER_shared.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:1>) · [common/decisions/ION_constitution.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/ION_constitution.txt:1>) · [common/decisions/categories/ION_constitution.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/ION_constitution.txt:1>) · [common/ideas/ION_constitution.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/ION_constitution.txt:1>) · [common/achievements.txt:214](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:214>) · [common/achievements.txt:215](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:215>)

### Action 56

PT-046 history-tech attribution follow-up, 3 December: all 13 technology IDs in the shared country-history `set_technology` block resolve to definitions in the installed HOI4 1.20.1 base files. The error log reports only the containing history line and does not identify which IDs failed. No missing-ID source repair is supported by this evidence; isolate the engine/load-context cause before changing the assignments. This confirms definitions only, not successful history execution.

`set_technology` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/FRE_freljord_decisions.txt:181](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/FRE_freljord_decisions.txt:181>) · [common/decisions/PIL_tikras.txt:21](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/PIL_tikras.txt:21>)

### Action 57

UI source cleanup, 3 December: PT-052's startup log reported 13 missing goal textures. Cross-layer reference checks found no consumers for the 11 generic goal sprites or the four obsolete planning-sprite registrations, so their 37 orphan `SpriteType` blocks were removed from the Azir interface files. No live focus icon, asset, or binding was changed. All three edited `.gfx` files pass balanced-brace checks, all 15 removed IDs have no remaining active-layer references, and `git diff --check` passes. PT-052 predates this edit; confirm the warnings disappear on a later native startup.

`SpriteType` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/countries/_Documentation.txt:77](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/countries/_Documentation.txt:77>) · [common/countries/_Documentation.txt:83](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/countries/_Documentation.txt:83>)

### Action 58

Local validator triage, 3 December: the current repository validator reports 260 findings: 259 missing-localization reports across DEM/MRE focus files and one `DEM_fordemacia` missing-reward warning. All 259 unique keys resolve in the installed Runeterra or Quarior English localization; neither dependency descriptor replaces `localisation`. `DEM_fordemacia` is intentionally unavailable to normal selection (`always = no`) and its bypass/transition is completed by Quarior `DEM_MRE_civil_war_setup`, called by the Demacia/MRE event route. No Azir source correction is supported by these findings; the broader native error review remains open below.

Focus `DEM_fordemacia` exists in effective source; Focus `DEM_fordemacia` exists in effective source; `DEM_fordemacia` has 8 indexed source occurrences (index capped at eight); `DEM_fordemacia` has 8 indexed source occurrences (index capped at eight); `DEM_MRE_civil_war_setup` has 5 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:882](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:882>) · [common/bookmarks/990.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:22>) · [common/bookmarks/990.txt:240](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:240>) · [common/scripted_effects/runeterra-DEM_scripted_effects.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/runeterra-DEM_scripted_effects.txt:2>) · [events/Demacia.txt:874](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Demacia.txt:874>)

### Action 59

Authored faction bundle static audit, 3 December: 82 focused checks pass across all 10 local faction templates, 27 custom goal definitions and 30 template-to-goal references. Every template has a unique ID, a current local formation caller, a name key in Azir/Runeterra/Quarior English localization, a registered icon with an existing DDS header, and resolved goal IDs; all referenced goals have localized top-level title and description keys. This verifies source references and assets, not runtime faction creation, AI or membership outcomes.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 60

Complete the broader English new-990 error review. PT-043 reached single-player as SHU at 990.01.01.12 and loaded `IXT_accord_restored.txt` and `SHU_witness_events.txt`; PT-044 reached IXT with no `Unknown modifier: command_cap` or `IXT_traits.txt` errors. PT-046 compared two fresh SHU starts on HOI4 1.20.1.0.0fd1 and Azir `f534a4b` working files. The Workshop Runeterra package reached single-player with 450 doctrine-trigger error lines; local Runeterra `03d9348` reached single-player with zero. Both arms had zero targeted faction/focus parser errors and zero undefined GUI entries for the seven research tabs. `set_technology: Invalid tech` appeared 92 times in the Workshop arm and 108 in the local arm: all 92 common messages appear in both, while the local package adds two each in eight country histories (DAV, EBT, FRT, ICC, NBC, RSW, STP and SWF); Xerath has two shared messages at line 15. A 3 December source sweep confirms that each of those eight local Runeterra histories grants the same 13 unique technology IDs and all 13 have definitions in local Runeterra or base-game technology sources. The log still does not identify which two IDs HOI4 rejects in each history, so no safe remapping is evidenced. The same PT-046 comparison shows zero duplicate-character-ID errors in the Workshop arm but 54 errors across 27 IDs in the local-Runeterra arm; all 27 appear in both Azir's Noxus/Freljord character files and local Runeterra, 20 normalized definitions match exactly and seven differ. This is a local-checkout compatibility issue, not evidence that the Azir entries are safe to remove from the Workshop playset. Preserve those definitions pending the release-dependency/ownership decision and lore review of the differing entries. See `E:\Local Repo\Runeterra-diagnostics\PT-046`. The comparison isolates the Workshop doctrine errors to the stale package but does not choose the release dependency. PT-041's equipment comparison and the unrecorded modded checksum also remain in scope. Continue the broader art/interface/script review and attribute each finding to its owning layer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

Sources: [common/decisions/IXT_accord_restored.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/IXT_accord_restored.txt:1>) · [common/decisions/categories/IXT_accord_restored.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/IXT_accord_restored.txt:1>) · [common/scripted_effects/IXT_accord_restored.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/IXT_accord_restored.txt:1>) · [events/SHU_witness_events.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:1>) · [common/country_leader/IXT_traits.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/IXT_traits.txt:1>)

### Action 61

Author decision and source repair, 3 December: the author chose to preserve the staged force-concentration bonus ladder and remap its gates to current Runeterra doctrine technologies. `common/ai_strategy/doctrines.txt` now uses `has_tech` checks for the Hextech, Arcane, Elite, Grand Army and Void progressions and current operational specialization gates; the concentration values and stage increments are unchanged. The Superior Firepower concentrated-fire AI gate accepts either the shared operational specialization or Arcane's reachable `rt_arcane_spellfire_barrages`, since Arcane is excluded from the operational specialization branch. Source review also remapped `DOCTRINE_GB_aifc_armored_operations` from unrelated Arcane `rt_arcane_mage_spearheads` to `rt_elite_integrated_command`, a successor in the Elite/Combined Arms progression; the +10 value and ladder remain unchanged. Static checks found all referenced `rt_*` tech IDs defined, all mappings reachable from their intended doctrine root, balanced braces, and no remaining legacy track/subdoctrine gates in the override. `tools/validate_rt_doctrine_expansion.py` also passes for ten research pages, eleven army roots, Void routing and associated rewards. PT-046 fresh startup confirmed zero targeted parser errors for the initial remap. The later `rt_elite_integrated_command` gate has static definition/path verification only; fresh native parser confirmation, AI bonus activation and research-stage behavior remain unverified.

`has_tech` has 8 indexed source occurrences (index capped at eight); `rt_arcane_spellfire_barrages` has 8 indexed source occurrences (index capped at eight); `DOCTRINE_GB_aifc_armored_operations` has 1 indexed source occurrences (index capped at eight); `rt_arcane_mage_spearheads` has 6 indexed source occurrences (index capped at eight); `rt_elite_integrated_command` has 4 indexed source occurrences (index capped at eight); `rt_elite_integrated_command` has 4 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/ai_strategy/doctrines.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:1>) · [common/achievements.txt:71](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:71>) · [common/achievements.txt:201](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:201>) · [common/ai_strategy/doctrines.txt:157](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:157>) · [common/ai_strategy/doctrines.txt:212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:212>) · [common/ai_strategy/doctrines.txt:297](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:297>) · [common/ai_strategy/doctrines.txt:200](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:200>) · [common/ideas/army_spirits.txt:912](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/army_spirits.txt:912>) · [common/achievements.txt:202](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:202>) · [common/ai_strategy/doctrines.txt:299](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:299>)

### Action 62

Rechecked 3 December: `tools/launch-hoi4.ps1 -Preview -Mode Fresh -Country TAG` returned the matching `-start_tag=TAG` for all 36 country tags represented below. These are command previews only; no game launched and they do not prove tag loading, state assignment, tree selection or gameplay.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 63

Rechecked 3 December: a structural brace scan across all 114 local interface `.gui`/`.gfx` files found no unmatched braces. This does not establish engine parsing or native interface behavior.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 64

Rechecked 3 December: a comment- and string-aware structural scan of the 290 currently changed `.txt` files under `common/`, `events/` and `history/` found no unbalanced braces or unclosed quoted strings. This catches only block-structure errors; it does not establish HOI4 parsing or gameplay.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 65

Rechecked major-country flags on 2 December across Azir, Quarior, Runeterra and base-game loose files: all 36 country tags represented by per-country checklists have the default, medium and small `.tga` flags (108 files), with expected 82 × 52, 41 × 26 and 10 × 7 headers. Ideology-specific flags, effective load order, package inclusion and native rendering still need verification.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 66

Rechecked 3 December: `tools/check_champion_asset_packages.py --check` validated 283 champion packages and 2,883 files with zero source-reference failures; the converted-asset manifest matches current files and hashes. `tools/check_minor_country_leader_dds.py` confirms all 22 repaired portrait DDS files still match their decoded sources and recovery archives. These checks do not verify runtime inclusion or native rendering.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 67

Rechecked 3 December: `tools/check_champion_binary_assets.py` parsed 100 converted and 12 existing packages plus 54 existing animation clips with zero binary-structure failures. It reports near-parallel shading frames in NAZ_K'Sante, XER_Xerath and TAR_Soraka meshes; inspect their in-game lighting before treating the warnings as visible defects.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 68

Play each major country's opening and at least one defining route, including its event/decision follow-through.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 69

Save and reload at a pending event/mission and an active system for each route that uses timers or persistent flags.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 70

Check AI behavior where route selection, faction formation or responses are delegated to AI.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 71

Run a two-player test on the same package and dependency versions; record stalls and out-of-sync incidents.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 72

PT-046 comparison complete, 3 December: Workshop Runeterra `3032467701` versus local Runeterra `03d9348`, with HOI4 `1.20.1.0.0fd1`, the same Azir `f534a4b` working files, Quarior, Generic, Radio and 34 active DLCs. Both fresh SHU campaigns reached single-player. Targeted parser errors and all seven undefined research GUI types were zero in both arms; doctrine-trigger error lines were 450 Workshop / 0 local; invalid-tech messages were 92 / 108, broken down by file and line in `E:\Local Repo\Runeterra-diagnostics\PT-046\A-workshop\invalid-tech-by-file-line.txt` and `E:\Local Repo\Runeterra-diagnostics\PT-046\B-local\invalid-tech-by-file-line.txt`. The 92 shared messages include two Xerath entries at line 15; local Runeterra adds two each for DAV, EBT, FRT, ICC, NBC, RSW, STP and SWF. The logs omit tech IDs. The 08:34 PT-045 GUI errors predate the current `countrytechtreeview.gui` source modified at 09:00 and did not recur. PTT closed both runs and restored the Workshop descriptor byte-for-byte; Research-tab rendering, save loading, gameplay and multiplayer/checksum remain separate checks.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [interface/countrytechtreeview.gui:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/interface/countrytechtreeview.gui:1>)

### Action 73

Confirm runtime art is included and appropriate for distribution; Git does not track all `gfx/` assets.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 74

Keep publication as a separate author decision.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 75

PT-039/PT-040 preflight, 3 December: both HOI4 1.20.1.0 runs on the five-mod Runeterra/Azir/Quarior/Generic/Radio playset crashed with `C0000005` at the same address and stack offsets before the main menu. PT-039 used XER fresh start; PT-040 used menu mode without `start_tag`. PT-041 isolated the fault: the same playset reached menu with only `rt_ranged_arms.txt` disabled in a temporary Azir copy, while its log confirms `rt_mythic_relics.txt` loaded. PTT changed the live `can_be_produced` condition in `common/units/equipment/rt_ranged_arms.txt` from a scripted-trigger call to the equivalent inline `OR` (BLG, PLT, ZAU, or powder-armory access). A focused source comparison confirms the inline predicates exactly match `rt_has_powder_armories`. PT-042 on the full five-mod stack loaded the ranged-equipment file and reached XER single-player at 1 January 990. The fault is isolated to that equipment condition's scripted-trigger call in this load context; route gameplay and the four queued XER/SHU route outcomes remain open. Crash bundles are preserved at `E:\Local Repo\Runeterra-diagnostics\PT-039` through `PT-042`.

`can_be_produced` has 8 indexed source occurrences (index capped at eight); `OR` has 8 indexed source occurrences (index capped at eight); `rt_has_powder_armories` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/units/equipment/rt_ranged_arms.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/units/equipment/rt_ranged_arms.txt:1>) · [common/units/equipment/IXT_elemental_engineers.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/units/equipment/IXT_elemental_engineers.txt:7>) · [common/units/equipment/IXT_elemental_engineers.txt:24](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/units/equipment/IXT_elemental_engineers.txt:24>) · [common/abilities/CHI_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:15>) · [common/abilities/JAP_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/JAP_abilities.txt:15>) · [common/scripted_triggers/rt_ranged_arms.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_triggers/rt_ranged_arms.txt:1>) · [common/technologies/rt_ranged_arms.txt:27](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/technologies/rt_ranged_arms.txt:27>)

### Action 76

Rechecked 2 December after adding the approved JKL source record: country-coverage check reports 83 catalogued tags and 825 literal state-owner clauses with zero uncovered entries. Conditional effects, active load order, dynamic countries and vanilla-derived tags remain outside this check. The 18 December character coverage recheck passed. Broader revalidation remains separate from this historical receipt.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 77

Rechecked 3 December against the live source: all nine local faction templates have three distinct goal slots; the 27 slots reference 24 unique goal definitions, all defined and referenced. Every template has an uncommented caller in the active script layers. Goal and faction-name localization keys and icon registrations resolve; `FACTION_NAME` in `count_in_collection` is a script field, not a display key. The current asset scan found all eight faction logo sprites plus full and miniature DDS files with valid 200 × 100 and 32 × 32 headers. Formation behavior, eligibility, invitation, native rendering and multiplayer remain unverified.

`FACTION_NAME` has 8 indexed source occurrences (index capped at eight); `count_in_collection` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/factions/goals/faction_goals_long_term.txt:307](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/goals/faction_goals_long_term.txt:307>) · [common/factions/goals/faction_goals_long_term.txt:539](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/goals/faction_goals_long_term.txt:539>) · [common/factions/goals/faction_goals_long_term.txt:155](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/goals/faction_goals_long_term.txt:155>) · [common/factions/goals/faction_goals_long_term.txt:205](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/goals/faction_goals_long_term.txt:205>)

### Action 78

Rechecked 3 December across local Azir and Quarior template callers: the focus and decision creation routes set the country-level `can_create_factions` rule before creating their templates. The Ionian acceptance event directly invokes its charter-specific template, while Noxus creates its Federation during startup and adds BLZ directly. The installed effect reference documents `create_faction_from_template` as a direct country-scope effect and `set_rule` as a separate country-level rule; the Ionian callback adds no broader permission. The enabled lower Runeterra Demacia copies still contain legacy `create_faction` calls, and their effective resolution remains a native check.

`can_create_factions` has 8 indexed source occurrences (index capped at eight); `create_faction_from_template` has 8 indexed source occurrences (index capped at eight); `set_rule` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/RT_faction_formation.txt:12](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:12>) · [common/decisions/RT_faction_formation.txt:30](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:30>) · [common/decisions/RT_faction_formation.txt:13](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:13>) · [common/decisions/RT_faction_formation.txt:31](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:31>) · [common/characters/BRA.txt:850](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/BRA.txt:850>) · [common/characters/SWE.txt:1658](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/SWE.txt:1658>)

### Action 79

Rechecked 3 December in both active Azir and lower-layer Quarior `events/Generic.txt`: `generic.5` has four acceptance options, each requiring both countries to allow faction joining and the applicant to be unaffiliated; its rejection option remains available to unaffiliated applicants. The Demacia and Shurima focus invite routes call this event. This confirms source gates and caller links, not effective event selection, recipient eligibility, AI choice or native membership; their user-run acceptance checks remain open.

`generic.5` has 7 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [events/Generic.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Generic.txt:1>) · [common/national_focus/DEM.txt:131](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:131>) · [common/national_focus/DEM.txt:212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:212>)

### Action 80

Checked 3 December: all 11 local file targets linked from this checklist resolve. This verifies reference paths only; external links and the claims in linked documents were not revalidated in this check.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 81

Re-ran the scoped country/faction source suite on 3 December: country and character coverage (83 tags, 806 current owner clauses), five legacy ruler gates, 42 champion decision/model links, Targon adviser slots, doctrine expansion, Shuriman training templates, 68-focus Demacia and Mage Rebellion overlays, Freljord leader restores, trait references, Icathia restoration guards and Kai'Sa recruitment links all passed. A current scoped rerun also passed `tools/validate_rt_doctrine_expansion.py` (ten research pages, eleven army roots, Void routing, ranged equipment and flight rewards), `tools/check_character_country_coverage.py` (83 tags, 806 owner clauses, 188 regional records), `tools/check_shuriman_champion_training.py`, `tools/check_demacia_focus_overlay.py` (68 focuses) and `tools/check_mre_focus_overlay.py`. These checks cover source structure only; effective loading, gameplay, AI, rendering and multiplayer remain open. The 18 December character coverage recheck passed. Broader revalidation remains separate from this historical receipt.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 82

Reconciled the current general-validator output against the declared English layers on 3 December: all 259 reported missing Demacia/Mage Rebellion focus keys exist in the Azir, installed Runeterra or installed Quarior localization trees. The validator scans local English only, so these are inherited-key false positives; the remaining `DEM_fordemacia` no-reward warning is handled by the Runeterra scripted completion effect. No focus localization gap was found; native display remains unverified.

Focus `DEM_fordemacia` exists in effective source; `DEM_fordemacia` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:882](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:882>) · [common/bookmarks/990.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:22>) · [common/bookmarks/990.txt:240](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:240>)

### Action 83

Rechecked 3 December against the current checkout and installed dependencies: 1,128 unique local focus/shared-focus definitions contain 1,589 prerequisite/exclusion references; all 1,589 IDs resolve across current Azir, Quarior, Runeterra or base-game focus sources. The previous 1,583-reference total was stale. This source graph check does not establish effective load order, tree selection, availability conditions or engine progression. Current graph refresh includes joint focuses and resolves every global prerequisite across 1,681 definitions; the earlier two Ionian reports were parser omissions.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 84

Rechecked explicit tree inclusion across Azir, Runeterra, Quarior and base-game national-focus sources on 2 December after the Sai Raider and Shakkal repairs: 43 of 173 local shared-focus IDs now have an explicit selector reference; the other 130 have none in the inspected layers. This includes all 12 approved GES/GWS/JKL focuses and all 16 Shakkal RAI focuses. Definitions and valid prerequisite chains alone do not make a focus playable. Planner.md says paused/disconnected content must not be imported automatically. Country-specific scope decisions are recorded below.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 85

Resolve each shared-focus release-scope decision in its country section below. Do not infer intended campaign scope from definitions or localization.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 86

Rechecked 3 December against the installed game's core focus prerequisite headers and vanilla tree sources: one prerequisite group lists alternatives, while separate nonempty groups are cumulative. A scan found 895 vanilla examples where a group lists mutually exclusive routes as alternatives. In 955 active local focus definitions and 123 explicit mutual-exclusion pairs, four blocked Shakkal gates were repaired below, and 23 focus-only nested `OR` groups were normalized to the supported one-of syntax without changing their alternatives. No unsatisfiable prerequisite-group combinations or nested `OR` prerequisite groups remain. The earlier Targon/Frostguard/Xerath “conflicts” were false positives; their single groups already expressed alternatives. This source scan does not evaluate `available` conditions or engine behavior.

`OR` has 8 indexed source occurrences (index capped at eight); `OR` has 8 indexed source occurrences (index capped at eight); `available` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/abilities/CHI_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:15>) · [common/abilities/JAP_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/JAP_abilities.txt:15>) · [common/characters/AFG.txt:297](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:297>) · [common/characters/AFG.txt:726](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:726>)

### Action 87

Rechecked 2 December: doctrine expansion validator covers ten research pages, eleven army roots, Void routing, ranged equipment and creature-flight focus rewards; research presentation, AI selection and effects remain unverified in-game.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 88

Rechecked 2 December: character-gate check reports five legacy ruler gates plus unified Swain with zero source mismatches; active ruler selection and availability remain unverified.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 89

Rechecked 3 December with `tools/check_character_country_coverage.py`: 83 catalogued country tags and 806 current literal state-owner clauses have zero uncovered entries; all 148 Runeterra/Quarior and 70 local character-definition leads match catalog IDs; 188 regional records have zero broken pointers or unlinked exact-name matches. Fifteen leads have no country link (eight are within the closed Bandle scope); these source associations do not establish 990 assignment, effective layer or recruitment. Current rerun — ICV registration is missing from the catalog, 26 of 98 local definition leads are unlinked, and Ionia Kennen has an unlinked exact-name lead. These are catalog/source association gaps requiring identity review.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 90

Rechecked the unmatched-history report on 3 December: `tools/report_unmatched_character_recruits.py --check` passes and preserves 22 reviewed lower-layer leads across FRO, NAZ, TAR, URS and WIN. The matching local Azir history targets (`FRO_lissandra`, `FRO_trundle`, the three local NAZ recruits, `TAR_Alune`, `TAR_aurelionSol`, `URS_volibear`, and the three WIN recruits) each have an Azir character definition. This establishes local same-copy ID links only; it does not prove which history files win in the merged stack or resolve the lower-layer/add-on alias and identity questions.

`FRO_lissandra` has 8 indexed source occurrences (index capped at eight); `FRO_trundle` has 6 indexed source occurrences (index capped at eight); `TAR_Alune` has 7 indexed source occurrences (index capped at eight); `TAR_aurelionSol` has 3 indexed source occurrences (index capped at eight); `URS_volibear` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/characters/freljord_characters.txt:132](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/freljord_characters.txt:132>) · [common/characters/freljord_characters.txt:133](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/freljord_characters.txt:133>) · [common/characters/freljord_characters.txt:144](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/freljord_characters.txt:144>) · [common/characters/freljord_characters.txt:145](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/freljord_characters.txt:145>) · [common/characters/TAR_characters.txt:306](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/TAR_characters.txt:306>) · [common/characters/TAR_characters.txt:317](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/TAR_characters.txt:317>) · [common/characters/TAR_characters.txt:193](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/TAR_characters.txt:193>) · [common/characters/TAR_characters.txt:209](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/TAR_characters.txt:209>) · [common/characters/freljord_characters.txt:160](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/freljord_characters.txt:160>) · [common/characters/freljord_characters.txt:161](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/freljord_characters.txt:161>)

### Action 91

Added English title and description keys for reachable `generic.17`/`.18` commander sickness and wound notifications after tracing the installed Quarior patch's combat on-action callers and 30-/90-day traits. The keys were absent from the checked Azir, Quarior, Runeterra and base-game English localization roots; native notification display remains unverified.

`generic.17` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/on_actions/00_on_actions.txt:588](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/00_on_actions.txt:588>) · [events/Generic.txt:1736](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Generic.txt:1736>)

### Action 92

Re-scanned 70 Azir-local event files against English localization in Azir, installed Quarior/Runeterra, and base game: among 3,679 referenced title/description/option keys, the only player-facing English gaps in these files are the 18 keys on `shuriman_rnews.40`/`.42`. Those triggered-only news events still have no source caller and remain subject to the author decision below. The other eight missing references are on four hidden base-game news triggers, one explicitly AI-only political option, and the hidden stability selector; no English text was added for them.

`shuriman_rnews.40` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [events/SHU_NewsEvents.txt:164](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:164>)

### Action 93

Audited 566 local decision definitions against the same English layers: the four missing display-name keys all belong to the explanatory/example decisions in `common/decisions/AFK_TAG_dec.txt`. Their tutorial comments describe them as reusable samples; `AFK__cat` is gated to `original_tag = AFK`, and no AFK country registration/history was found in the checked local, Quarior, Runeterra or base-game layers. Both AFK template files have worktree hashes different from the index while carrying Git's assume-unchanged flag, so they were preserved for release-owner review rather than edited. This does not show a missing label in any registered 990 country.

`AFK__cat` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/AFK_TAG_dec.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/AFK_TAG_dec.txt:1>) · [common/decisions/AFK_TAG_dec.txt:9](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/AFK_TAG_dec.txt:9>) · [common/decisions/categories/AFK_TAG_decision_cat.txt:6](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/AFK_TAG_decision_cat.txt:6>)

### Action 94

Extended decision-name checks across 911 definitions in the enabled Azir, Runeterra, Quarior and Generic script roots. The only additional missing label was the repeated `MRErequest_night_hunter` decision in Runeterra/Quarior; added its existing Night Hunter wording under the active key and description ID. The post-repair scan leaves only the four AFK sample decisions recorded above. The effect and availability remain as authored; native display and progression are unverified.

`MRErequest_night_hunter` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/MRE.txt:477](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/MRE.txt:477>)

### Action 95

Rechecked all explicit decision name and description references across those 911 definitions against the enabled English layers; no missing explicit name/description localization remains. The four AFK sample decisions above remain without labels, but no registered country uses their category; release review remains open.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 96

Swept 432 enabled mod script files across decisions, focus trees and events for custom effect tooltips, custom tooltips and custom cost text: all 878 references resolve to a nonempty English key in the active localization layers or base game. This does not verify how each tooltip renders in game. Current whole-source scan covers 2,021 custom text references and reports nine candidates. Two are display-name fallbacks, two use generated tech-effect syntax, and five belong to inherited country content; triage is recorded in whole-graph-triage.md.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 97

Added the three missing English keys for the enabled Runeterra Generic event `runeterra-generic-operations-events.1`. The installed Quarior canal decision queues it after one day to a randomly selected country that owns one of the checked canal states or is its overlord; existing Runeterra wording uses the same event/story under its former namespace. The source now has a matching title, description and response. Native display and event scope remain unverified.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 98

Follow-up across all 116 event files in the enabled Azir, Runeterra, Quarior and Generic script roots found the Generic event above as the only additional reachable player-facing English key gap; Runeterra Radio has no `events/` directory. Remaining untranslated references in these roots belong to the pending Shuriman events, hidden/AI-only entries, Quarior's test/debug events and explicitly unused WTT border-escalation placeholder. This source audit does not establish native event rendering.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 99

Rechecked 2 December: champion-formation audit checked 39 files, 42 decision IDs and 42 model references with zero link failures; it also checked ten shared model-bound decisions and country-specific formation gates. Conditions, gameplay, animation and runtime remain unverified.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 100

Rechecked 2 December: trait-reference checks cover Nazumah, Xerath and Mage Rebellion; native trait behavior remains unverified.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 101

Re-ran the country, character and faction static suite on 2 December: 83/83 coverage entries, 825 literal state-owner clauses, five legacy ruler gates, 42 champion decision/model links, restoration/recruitment checks, DEM/MRE overlays, Targon adviser slots, Freljord leader restores, 22 DDS portrait comparisons and doctrine expansion all passed their scoped checks. These are source checks only; tree selection, effect execution, art rendering, AI and multiplayer remain open.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 102

Re-ran the core static subset on 3 December: 83 catalogued country tags and 806 current literal state-owner clauses had zero uncovered entries; five legacy ruler gates and 42 champion decision/model links had zero source mismatches; the 68-focus Demacia overlay, Mage Rebellion overlay, seven Targon adviser slots and Freljord leader-restore checks passed. These checks do not verify runtime selection, behavior, art rendering or multiplayer. The 18 December character coverage recheck passed. Broader revalidation remains separate from this historical receipt.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 103

Re-ran the extended country/faction static subset on 3 December: the current `check_character_country_coverage.py` run reports 83 entries and 806 owner clauses with zero uncovered, 188 regional records with zero broken/unlinked records, and 148 Runeterra/Quarior plus 70 local custom-character definitions with no uncatalogued IDs. Demacia/MRE overlays, seven Targon adviser slots, Freljord leader restores, Icathia restoration guards, Kai'Sa recruitment links, 283 champion packages/2,883 files, 22 DDS portraits and 100 converted + 12 existing champion packages with 54 clips all pass their scoped checks. The binary audit reports six near-parallel shading-frame warnings on NAZ_K'Sante, XER_Xerath and TAR_Soraka, without a structural failure; visual impact needs native inspection. The repository validator remains at 260 findings (259 dependency-only localization references plus the intentional `DEM_fordemacia` transition focus without a reward). Static checks do not establish native behavior, rendering, AI or multiplayer. The 18 December character coverage recheck passed. Broader revalidation remains separate from this historical receipt.

Focus `DEM_fordemacia` exists in effective source; `DEM_fordemacia` has 8 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/national_focus/DEM.txt:882](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:882>) · [common/bookmarks/990.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:22>) · [common/bookmarks/990.txt:240](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:240>)

### Action 104

Reviewed and retained Aurora, Gnar, Brand, Kindred, Ryze, Shaco and Tahm Kench as regional leads with no 990 country assignment; the catalog's individual source notes do not establish a start-country role. Eight unassigned Bandle City leads remain in the closed Bandle scope. Do not infer appointments from regional origin or asset presence.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 105

Rechecked 3 December: the remaining dependency wording differences also match their source outcomes. `DEM_prepare_the_prince` sets `preparedPrince`, which gates the more favorable option in `demacia.31`; the three king-death event paths dispatch that event after 100 days. `DEM_mending_the_rift` lowers Mageseeker influence and applies 50 compliance / −50 resistance across `global.rebelStates`. `MRE_we_stand_united` gives MRE `mageseekersLoom` only if Demacia lacks `freeEffectsMageseeker`; its modifiers are −25% political-power gain, −10% research speed and +5% consumer goods. These are source traces; event outcomes and national-spirit timing remain untested in game.

Focus `DEM_prepare_the_prince` exists in effective source; Focus `DEM_mending_the_rift` exists in effective source; Focus `MRE_we_stand_united` exists in effective source; `DEM_prepare_the_prince` has 1 indexed source occurrences (index capped at eight); `preparedPrince` has 3 indexed source occurrences (index capped at eight); `demacia.31` has 4 indexed source occurrences (index capped at eight); `DEM_mending_the_rift` has 8 indexed source occurrences (index capped at eight); `global.rebelStates` has 8 indexed source occurrences (index capped at eight); `MRE_we_stand_united` has 3 indexed source occurrences (index capped at eight); `mageseekersLoom` has 5 indexed source occurrences (index capped at eight); `freeEffectsMageseeker` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:339](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:339>) · [common/national_focus/DEM.txt:2329](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:2329>) · [common/national_focus/MRE.txt:1373](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1373>) · [common/national_focus/DEM.txt:340](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:340>) · [common/national_focus/DEM.txt:352](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:352>) · [events/Demacia.txt:481](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Demacia.txt:481>) · [events/Demacia.txt:470](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Demacia.txt:470>) · [events/Demacia.txt:830](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Demacia.txt:830>) · [common/decisions/DEM.txt:90](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/DEM.txt:90>) · [common/decisions/DEM.txt:185](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/DEM.txt:185>) · [common/national_focus/DEM.txt:71](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:71>) · [common/national_focus/DEM.txt:276](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:276>) · [common/national_focus/DEM.txt:3212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:3212>) · [common/national_focus/MRE.txt:1374](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1374>) · [common/ideas/MRE.txt:3](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/MRE.txt:3>) · [common/ideas/MRE.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/MRE.txt:4>) · [common/characters/DEM.txt:102](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/DEM.txt:102>) · [common/decisions/DEM.txt:191](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/DEM.txt:191>)

## Shurima and its campaigns

### Action 106

Main focus tree and extensive political, military, diplomatic and economic content exist.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 107

Rechecked 3 December: `SHU_we_remember_shurima` queues `shurima.565` to Shurima after one day; that event is gated to `original_tag = SHU`, exposes all four starting-package choices, and continues to `SHU_opening.1`. The separate `shurima.55` closer-ties event sends `shurima.56` to NAZ, whose event gate is also NAZ. This resolves the old source concern about a Nazumah-only event being sent to Shurima; native delivery and choice effects still need playtesting.

Focus `SHU_we_remember_shurima` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_we_remember_shurima` has 3 indexed source occurrences (index capped at eight); `shurima.565` has 2 indexed source occurrences (index capped at eight); `SHU_opening.1` has 2 indexed source occurrences (index capped at eight); `shurima.55` has 2 indexed source occurrences (index capped at eight); `shurima.56` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/shurima_focus.txt:4538](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4538>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/national_focus/shurima_focus.txt:4539](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4539>) · [common/national_focus/shurima_focus.txt:4560](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4560>) · [common/scripted_effects/SHU_opening_folio.txt:11](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_opening_folio.txt:11>) · [events/Shurima_events.txt:658](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:658>) · [common/scripted_effects/SHU_opening_folio.txt:35](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_opening_folio.txt:35>) · [events/SHU_opening_events.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_opening_events.txt:4>) · [common/national_focus/shurima_focus.txt:4686](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4686>) · [events/Shurima_events.txt:459](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:459>) · [events/Shurima_events.txt:474](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:474>) · [events/Shurima_events.txt:485](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:485>)

### Action 108

Xer'Sai investigation routes through Rift Rapture to three timed threats; Open Void Gate remains the later escalation.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 109

Play the Xer'Sai route without mustering Rek'Sai; check delivery, cleanup, save/reload and recurrence after 40 days.

SHU has 9 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 110

Author decision (2 December 2026), reconfirmed 3 December: fold both speeches into the Slave Question/slave-law route, selected by the ruling character. Source trace confirms `SHU_question_of_slavery` opens `shu_witness.1`; its seal option requires Azir as ruling leader and its writ option requires Sivir. The matching rights-law decision sends the hearing, with a later Sivir transfer option when an upheld seal case changes rulers. That transfer preserves `SHU_witness_seal` and records `SHU_witness_upheld`; it does not rewrite the originating promise as Sivir's writ. The governor-hearing decision still resolves the original undertaking, while the former follow-up-focus reward is no longer part of the route. This matches the authored requirement to preserve the original undertaking through succession. The source-binding audit also confirms pledge persistence, localized event keys and removal of the standalone decisions/undefined mission reference. Re-ran six focused source assertions on 3 December (6/6 passed) for the current route: focus dispatch, ruler-specific petition options, law-to-hearing dispatch, hearing and breach outcomes, English event keys, and absence of callers to the removed focus rewards. These checks cover source wiring, not the removed follow-up-focus rewards. Lore check (3 December; canon vs 990 premise): Riot's [Arisen](https://universe.leagueoflegends.com/en_US/story/azir-color-story/) shows Azir reliving Shurima's destruction and swearing Xerath will answer for it. [Bloodline](https://universe.leagueoflegends.com/en_US/story/rg-shurima-story/) says Azir's final act freed Xerath but the gift came too late, and shows Sivir rejecting Nasus's dynastic claim before demanding that he protect Shurima's people. [Water](https://universe.leagueoflegends.com/en_US/story/sivir-color-story/) portrays Sivir as self-reliant, regretful about mercenary violence, and determined that her return from death mean something. These stories support the distinct imperial-accountability and community-protection angles, but do not establish a court or council structure. The court guarantee follows the author's 990 premise that Azir decreed emancipation before Ascension but lacked institutions; the council writ and hearing system are mod alternate history. Native timing, text display and outcomes remain unverified.

Focus `SHU_question_of_slavery` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_question_of_slavery` has 6 indexed source occurrences (index capped at eight); `shu_witness.1` has 3 indexed source occurrences (index capped at eight); `SHU_witness_seal` has 8 indexed source occurrences (index capped at eight); `SHU_witness_upheld` has 4 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/shurima_focus.txt:265](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:265>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/decisions/SHU_witness_decisions.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_witness_decisions.txt:8>) · [common/decisions/categories/SHU_slavery_laws.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/SHU_slavery_laws.txt:8>) · [common/decisions/SHU_witness_decisions.txt:11](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_witness_decisions.txt:11>) · [common/national_focus/shurima_focus.txt:298](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:298>) · [events/SHU_witness_events.txt:17](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:17>) · [events/SHU_witness_events.txt:51](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:51>) · [events/SHU_witness_events.txt:62](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:62>) · [events/SHU_witness_events.txt:70](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:70>)

### Action 111

Rechecked current slavery-law source on 3 December: the five Shuriman law decisions progress from child protection through the Slave Rights or Slaver Rights branch, Sun Service and emancipation; all 14 audited decision IDs and their 14 national-spirit definitions have English names/descriptions. The rights decision invokes the pending witness hearing. The former follow-up-focus rewards were removed from the current route; the event resolves the chosen ruler-specific outcome directly. This confirms source wiring only; law costs, timers, AI choices, save/reload and outcomes still need the user-run route check below.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 112

Rechecked the witness outcome path on 3 December: the no-pledge evidence option removes the governor but sets neither promise flag, so it takes the unpledged hearing outcome; no follow-up focus reward remains in the current route. Keeping the governor after a deferred petition shelves the case without applying a broken-promise penalty; only delaying Azir's seal or reversing Sivir's writ applies the corresponding 90-day idea and queues the empty-district report. This matches the recorded distinction between a ruling without a pledge and breaking one; native timing and outcomes remain unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 113

Shurima focus-art compatibility: the We Remember Shurima shine sprite now disables legacy lazy loading, and exact duplicate imperial-court/slavery sprite declarations were removed with texture bindings retained. Targeted ID, animation-reference and brace checks pass; native shine rendering remains unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 114

Source art trace found `GFX_focus_SHU_IXT_deal` and `GFX_focus_SHU_TAR_deal` each defined in both SHU and TAR icon files. The corresponding base DDS files are byte-identical at 88 × 100, but the shine declarations differ: SHU defines two animation tracks and TAR defines one. Native sprite resolution and shine rendering remain unverified; preserve both until the intended shine is reviewed.

SHU has 9 opening owner assignments and 1 tree selector candidates; `GFX_focus_SHU_IXT_deal` has 1 indexed source occurrences (index capped at eight); `GFX_focus_SHU_TAR_deal` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/national_focus/shurima_focus.txt:1797](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:1797>) · [common/national_focus/shurima_focus.txt:1534](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:1534>)

### Action 115

Rechecked Shurima focus-icon inventory on 3 December: 188 focuses parsed, with zero unresolved IDs, missing textures or unknown icons. `SHU_imperial_depositions` borrows the Imperial Courts icon and `SHU_recognise_travellers` borrows the Question of Slavery icon; no broken texture reference was found.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 116

Focus-art review: decide whether those two related-focus icons are acceptable or should be presented as one-at-a-time replacement candidates. Preserve the existing bindings until any candidate is shown at native size with its focus reward and possible player misreading, then explicitly approved.

SHU has 9 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 117

Imperial Courts now follows either mutually exclusive ruler-selection focus, Azir or Sivir; its shared courts reward remains available on both leader routes. Static prerequisite check passes; native availability is unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 118

Research institutions now converge from the chosen Nasus School, Shuriman University or Officer School; the second stage and Great Library restoration likewise accept one mutually exclusive route. This follows the authored “chosen school or library” text. Costs, availability and rewards remain as authored; native progression is unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 119

Enlist Kassadin now follows either mutually exclusive Nazumah demand focus; the existing Kassadin-presence gate, bypass and recruitment reward remain in place. [Riot's biography](https://universe.leagueoflegends.com/en_US/story/champion/kassadin/) grounds him as a Shuriman guide pursuing the Void prophet; this remains a mod-authored recruitment route, not a canonical allegiance. Static prerequisite and lore checks pass; native transfer is unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 120

Repaired the Shuriman Nazumah branch gates: annexation/submission and alliance/submission routes are alternatives, and In the Hawk's Eyes requires Kassadin, Marai training and either political outcome. Corrected Nazumah's Pride's tooltip to match its recognition-only reward; the separate diplomatic event determines sovereignty and allegiance. Native route results remain unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 121

Targon and Ixtal resource-development focuses now accept either annexation or the separate puppet/alliance policy. Their mineral rewards remain scoped to controlled, owned states; native eligibility is unverified.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 122

Rechecked the Shuriman training-template source after the current checkout edits on 3 December: it resolves three Shuriman templates and Nazumah's ten-infantry template; the modeled base requirements are 5,300 manpower/500 infantry/12 artillery for Shurima and 10,000 manpower/1,000 infantry for Nazumah. This does not verify actual production or stockpiles.

SHU has 9 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 123

Author decision: should the dormant Shuriman news events `shuriman_rnews.40` (“Suez Canal Blown”) and `.42` (“Suez Canal Rebuilt”) exist in the 990 campaign? Exact-ID searches across Azir, Quarior, Runeterra and base-game scripts found no caller, and all 18 English title/description/option keys are absent. The events combine Suez Canal framing with the `destroy_sun_disc` / `restore_sun_disc` flags; if retained, clarify the intended story before adding text or a caller. No source behavior changed.

SHU has 9 opening owner assignments and 1 tree selector candidates; `shuriman_rnews.40` has 1 indexed source occurrences (index capped at eight); `destroy_sun_disc` has 8 indexed source occurrences (index capped at eight); `restore_sun_disc` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [events/SHU_NewsEvents.txt:164](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:164>) · [events/SHU_NewsEvents.txt:170](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:170>) · [events/SHU_NewsEvents.txt:181](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:181>) · [events/SHU_NewsEvents.txt:329](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:329>) · [events/SHU_NewsEvents.txt:331](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:331>)

### Action 124

Shurima petition route source validation, 3 December: nine focused assertions pass across the `SHU_question_of_slavery` focus, ruler-specific First Petition, both bills, the Slave Rights Act handoff, the one-time hearing, both pending-spirit cleanup paths, Sivir's transfer option and the event/title/choice/tooltip localization keys. This verifies the scripted route contract only; in-game choice visibility, progression, save/reload and outcomes remain open.

Focus `SHU_question_of_slavery` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_question_of_slavery` has 6 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/shurima_focus.txt:265](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:265>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/decisions/SHU_witness_decisions.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_witness_decisions.txt:8>) · [common/decisions/categories/SHU_slavery_laws.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/SHU_slavery_laws.txt:8>)

### Action 125

User-run Azir/Sivir route check: neither campaign has launched. A fresh 990 SHU single-player start on the five-mod Runeterra → Quarior → Azir → Generic → Radio stack loaded the witness decisions/events; the latest targeted parser check reported no route errors. In separate fresh Azir and Sivir campaigns, complete `SHU_question_of_slavery`, choose the imperial seal or council writ at the First Petition, pass Child Enslavement Bill and Slave Rights Act, then resolve `shu_witness.2` and verify the matching judgment, pledge cleanup and outcome flags. If Sivir rules after Azir's seal pledge, also verify the council-transfer option. The author removed **Imperial Depositions** and **Recognise Travellers**; their absence is expected. Save/reload once with a petition or hearing pending and verify the route resumes and resolves once. If time permits, check the Slaver Rights Act detour and final emancipation. Live modded checksum is unrecorded.

Focus `SHU_question_of_slavery` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_question_of_slavery` has 6 indexed source occurrences (index capped at eight); `shu_witness.2` has 5 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/shurima_focus.txt:265](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:265>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/decisions/SHU_witness_decisions.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_witness_decisions.txt:8>) · [common/decisions/categories/SHU_slavery_laws.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/SHU_slavery_laws.txt:8>) · [common/decisions/SHU_slavery_laws.txt:52](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_slavery_laws.txt:52>) · [events/SHU_witness_events.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:22>)

### Action 126

Author decision: the former follow-up focuses were removed, but event definitions `shu_witness.3` and `.4` and their English localization remain without any caller in the local or active-mod sources. Both are triggered-only, fire once, and grant only +1% stability; their text describes a second household deposition and a traveler hearing. Decide whether to remove these dormant events and keys or retain them for a future route.

SHU has 9 opening owner assignments and 1 tree selector candidates; `shu_witness.3` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [events/SHU_witness_events.txt:119](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_witness_events.txt:119>)

### Action 127

Rechecked 3 December: the assassination scope chain is connected in source. `xerath_focus.txt` calls `xerath.4` from XER; the assassination option sets `xer_assassination_attempt` on SHU; SHU's tag/flag-gated aftermath clears it and applies the current selected outcome. `shuriman_rnews.9` is directly triggered one day later and has no global-flag gate. When SHU no longer has Azir but still has Sivir and Nasus, the custody flag and secure-disc gate make `SHU_custody_eligible` true; the weekly `on_weekly` call to `SHU_update_regional_doctrine` sends one `SHU_regional.3` offer. Accepting promotes Sivir, starts custodianship and a 120-day deadline; handover or timeout calls `SHU_end_custody`, which resolves the crisis and promotes Nasus if he is present while Sivir rules. The legitimacy spirit also exists. `xer_usurpation_initiated` and the direct-assault/sabotage/rebellion flags have no consumers in the inspected layers; their future use is not inferred here. This corrects the stale scope premise in [the proposal](<../AssassinationScopeProposal.md>); no production scope change was needed. Event timing, character retirement, unity and native outcomes remain open.

SHU has 9 opening owner assignments and 1 tree selector candidates; `xerath.4` has 2 indexed source occurrences (index capped at eight); `xer_assassination_attempt` has 3 indexed source occurrences (index capped at eight); `shuriman_rnews.9` has 2 indexed source occurrences (index capped at eight); `SHU_custody_eligible` has 5 indexed source occurrences (index capped at eight); `on_weekly` has 8 indexed source occurrences (index capped at eight); `SHU_update_regional_doctrine` has 8 indexed source occurrences (index capped at eight); `SHU_regional.3` has 2 indexed source occurrences (index capped at eight); `SHU_end_custody` has 3 indexed source occurrences (index capped at eight); `xer_usurpation_initiated` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/national_focus/xerath_focus.txt:892](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:892>) · [events/Xerath_events.txt:102](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Xerath_events.txt:102>) · [events/Shurima_events.txt:21](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:21>) · [events/Shurima_events.txt:31](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:31>) · [events/SHU_NewsEvents.txt:44](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_NewsEvents.txt:44>) · [events/Xerath_events.txt:167](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Xerath_events.txt:167>) · [common/scripted_effects/SHU_regional_effects.txt:64](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_regional_effects.txt:64>) · [common/scripted_triggers/SHU_regional_triggers.txt:30](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_triggers/SHU_regional_triggers.txt:30>) · [common/on_actions/01_runeterra-on_actions.txt:144](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/01_runeterra-on_actions.txt:144>) · [common/on_actions/04_mtg_on_actions.txt:516](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/04_mtg_on_actions.txt:516>) · [common/decisions/SHU_dec.txt:241](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_dec.txt:241>) · [common/decisions/SHU_dec.txt:281](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_dec.txt:281>) · [common/scripted_effects/SHU_regional_effects.txt:66](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_regional_effects.txt:66>) · [events/SHU_regional_events.txt:45](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/SHU_regional_events.txt:45>) · [common/decisions/SHU_dec.txt:397](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_dec.txt:397>) · [common/scripted_effects/SHU_regional_effects.txt:70](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_regional_effects.txt:70>) · [events/Xerath_events.txt:114](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Xerath_events.txt:114>)

### Action 128

Static prerequisite repair remains in the `SHU_XER_INFA` definition, but the explicit tree-inclusion audit finds no `SHU_XER_shared` focus imported by Shurima or Xerath; Shurima's former include is commented out and the Xerath tree has no shared-focus imports. Therefore Roads Across the Dunes and its repaired infrastructure reward are not currently reachable. This corrects the earlier reachability claim.

Focus `SHU_XER_INFA` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_XER_INFA` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/SHU_XER_shared.txt:169](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:169>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/national_focus/SHU_XER_shared.txt:170](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:170>) · [common/national_focus/SHU_XER_shared.txt:1016](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:1016>)

### Action 129

Source repair, 3 December: flattened the unsupported nested `OR` in `SHU_XER_INFA`'s prerequisite to two direct focus alternatives, preserving its intended gate and reward without importing the disconnected library. Focused structure assertions pass. PT-045 loaded before this correction and logged a parser cascade at this block; a fresh parser run is required.

Focus `SHU_XER_INFA` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `OR` has 8 indexed source occurrences (index capped at eight); `SHU_XER_INFA` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/SHU_XER_shared.txt:169](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:169>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/abilities/CHI_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:15>) · [common/abilities/JAP_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/JAP_abilities.txt:15>) · [common/national_focus/SHU_XER_shared.txt:170](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:170>) · [common/national_focus/SHU_XER_shared.txt:1016](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:1016>)

### Action 130

Author decision: should the Shurima/Xerath shared libraries (`SHU_XER_shared.txt` and `campaigns_shared.txt`, including Roads Across the Dunes and the authored war/economy/military focuses) be restored to either tree, and which focus set belongs to which route? Neither current tree imports these libraries. Planner.md bars automatic import of disconnected content.

SHU has 9 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 131

Rechecked 3 December: `SHU_increase_unity` and `SHU_decrease_unity` move among the five fragmentation spirits one tier at a time. After `SHU_shurima_reclaimed`, event `shurima.6` lowers a tier after a two-month mean time to happen while any core is not controlled by SHU; `shurima.7` raises a tier after a 20-day mean time to happen while all cores are controlled. Initial reclamation event `shurima.14` sets United once every core is owned and controlled. The Shuriman Guilds focus fires `shurima.101` one day after completion; that event sets the global start flag and base idea, and `shurima.102` has a 365-day mean time to happen, raising industrial construction speed through 5%, 10%, 20%, 30% and 40% before the max-level flag stops further upgrades. These are current probabilistic source timings, not an approved future unity policy or exact guild cadence.

SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_increase_unity` has 6 indexed source occurrences (index capped at eight); `SHU_decrease_unity` has 2 indexed source occurrences (index capped at eight); `SHU_shurima_reclaimed` has 7 indexed source occurrences (index capped at eight); `shurima.6` has 1 indexed source occurrences (index capped at eight); `shurima.7` has 1 indexed source occurrences (index capped at eight); `shurima.14` has 1 indexed source occurrences (index capped at eight); `shurima.101` has 2 indexed source occurrences (index capped at eight); `shurima.102` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/national_focus/shurima_focus.txt:5428](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:5428>) · [common/scripted_effects/SHU_scripted_effects.txt:12](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_scripted_effects.txt:12>) · [common/scripted_effects/SHU_scripted_effects.txt:49](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_scripted_effects.txt:49>) · [events/Shurima_events.txt:334](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:334>) · [common/scripted_effects/SHU_scripted_effects.txt:38](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/SHU_scripted_effects.txt:38>) · [events/Shurima_events.txt:251](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:251>) · [events/Shurima_events.txt:314](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:314>) · [events/Shurima_events.txt:342](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:342>) · [events/Shurima_events.txt:265](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:265>) · [common/national_focus/shurima_focus.txt:4443](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4443>) · [events/Shurima_events.txt:551](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:551>) · [events/Shurima_events.txt:578](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Shurima_events.txt:578>)

### Action 132

Author decision: settle unity loss/recovery conditions, player-selected versus hidden outcomes, and guild cadence before changing their behavior. Planner.md records these mechanics as unchanged pending direction; the current-source timings are inventoried above.

SHU has 9 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 133

Rechecked 3 December after the approved speech redesign: `SHU_question_of_slavery` opens `shu_witness.1`; current-leader gates give Azir the imperial-seal pledge and Sivir the council-writ pledge, with corresponding leader-specific text. Each pledge persists into the governor-hearing route and gates the matching Azir court or Sivir council outcomes; the two former follow-up focuses were removed at the author's request. The target `SHU_military_plot_nationalists` is absent from all five enabled mod layers; focused source assertions confirm the current dispatch, pledge flags, category gate and English keys. This verifies source wiring only; route progression and native outcomes remain in the user-run check below.

Focus `SHU_question_of_slavery` exists in effective source; SHU has 9 opening owner assignments and 1 tree selector candidates; `SHU_question_of_slavery` has 6 indexed source occurrences (index capped at eight); `shu_witness.1` has 3 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/shurima_focus.txt:265](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:265>) · [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>) · [common/decisions/SHU_witness_decisions.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_witness_decisions.txt:8>) · [common/decisions/categories/SHU_slavery_laws.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/SHU_slavery_laws.txt:8>) · [common/decisions/SHU_witness_decisions.txt:11](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_witness_decisions.txt:11>) · [common/national_focus/shurima_focus.txt:298](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:298>)

### Action 134

Check opening and representative restoration, diplomacy, slavery/frontier and late-game routes in game.

SHU has 9 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 135

Check the shared Shurima/Xerath campaign handoff, event outcomes and multiplayer behavior.

SHU has 9 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/SHU - Shurima.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHU - Shurima.txt:1>)

### Action 136

Dedicated Xerath focus tree exists. Shared Shurima/Xerath campaign definitions also exist, but no current tree imports them; they are not playable pending the author scope decision recorded under Shurima.

XER has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>)

### Action 137

Source trace confirms Xerath's active event completes the defined `XER_xerath_conquest` focus; the differently cased `unlock_national_focus` reference remains commented out. Native event progression is tracked below.

Focus `XER_xerath_conquest` exists in effective source; XER has 8 opening owner assignments and 1 tree selector candidates; `XER_xerath_conquest` has 8 indexed source occurrences (index capped at eight); `unlock_national_focus` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/xerath_focus.txt:85](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:85>) · [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/decisions/categories/azir_sun_disc.txt:6](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/azir_sun_disc.txt:6>) · [common/national_focus/xerath_focus.txt:86](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:86>) · [common/on_actions/03_wtt_on_actions.txt:395](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/03_wtt_on_actions.txt:395>) · [common/on_actions/03_wtt_on_actions.txt:409](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/03_wtt_on_actions.txt:409>)

### Action 138

Rechecked 2 December: `common/national_focus/xerath_notes.txt` was an active ID-less `focus_tree` wrapper around comment-only draft notes. The wrapper is now commented out; all draft text is preserved, and no active tree block is emitted from that file.

XER has 8 opening owner assignments and 1 tree selector candidates; `focus_tree` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/xerath_notes.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_notes.txt:1>) · [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/national_focus/AVA_freljord_focus.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/AVA_freljord_focus.txt:4>) · [common/national_focus/BHL_province_focus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/BHL_province_focus.txt:1>)

### Action 139

Sprite audit found the XER icon file redeclares shared `GFX_focus_generic_mining_industry` and `GFX_focus_generic_self_management` IDs. Their local XER-path textures are byte-identical to the installed base-game files (88 × 100), so this path duplication has no pixel difference. The XER-file `GFX_focus_FIN_jaeger_movement` override also points to a local XER-path texture byte-identical to the installed Finnish base-game icon (35,328 bytes; SHA-256 `9FE11993712E9FC9672B67CA521CB595B8157666399DFA3FFF0BF33BF6DE5AF7`). Effective sprite load order and native rendering remain unverified.

XER has 8 opening owner assignments and 1 tree selector candidates; `GFX_focus_generic_mining_industry` has 3 indexed source occurrences (index capped at eight); `GFX_focus_generic_self_management` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/national_focus/MUD_focus.txt:45](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MUD_focus.txt:45>) · [common/national_focus/SHU_XER_shared.txt:662](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SHU_XER_shared.txt:662>) · [common/national_focus/CRY_focus.txt:283](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/CRY_focus.txt:283>) · [common/national_focus/MRE.txt:1212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1212>)

### Action 140

3 December source repair: `XER_abolish_slavery` now checks `XER_slavery_abolished`, matching the decision route's guard so completing either route prevents taking the other for its extra stability reward. The focus's +10% stability and shared effect guard are preserved; six focused source assertions passed (6/6).

Focus `XER_abolish_slavery` exists in effective source; XER has 8 opening owner assignments and 1 tree selector candidates; `XER_abolish_slavery` has 1 indexed source occurrences (index capped at eight); `XER_slavery_abolished` has 7 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/xerath_focus.txt:786](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:786>) · [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/national_focus/xerath_focus.txt:787](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:787>) · [common/decisions/SHU_lawless_slavery.txt:62](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:62>) · [common/ideas/rt_national_laws_shurima.txt:88](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/rt_national_laws_shurima.txt:88>)

### Action 141

Rechecked 3 December: Xerath's abolition focus and `XER_decree_abolition` decision call the same guarded effect, remove `Lawless_slavery`/`SHU_slaver_state`, and add `XER_slavery_power_vacuum` once. Estate seizure and enlisting the freed each set a completion flag; Ascendant Magistrates requires both before clearing the vacuum spirit. All decision/spirit IDs and English localization were included in the focused source rerun on 3 December (10/10 assertions): the focus and decision both block after the brutal route, the decision is hidden after abolition or law removal, both paths call the same idempotent effect, the focus keeps its +10 percentage-point stability reward, both recovery flags gate magistrates, and localization resolves. Native effects, cost/timing and route selection remain unverified.

XER has 8 opening owner assignments and 1 tree selector candidates; `XER_decree_abolition` has 1 indexed source occurrences (index capped at eight); `Lawless_slavery` has 8 indexed source occurrences (index capped at eight); `SHU_slaver_state` has 8 indexed source occurrences (index capped at eight); `XER_slavery_power_vacuum` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/decisions/SHU_lawless_slavery.txt:53](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:53>) · [common/bookmarks/990.txt:37](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:37>) · [common/bookmarks/990.txt:57](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:57>) · [common/bookmarks/990.txt:184](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:184>) · [common/bookmarks/990.txt:361](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:361>) · [common/decisions/SHU_lawless_slavery.txt:88](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:88>) · [common/decisions/SHU_lawless_slavery.txt:89](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:89>)

### Action 142

Source trace: `XER_foreign_interference`, `XER_colonial_pact`, `XER_noxian_coalition`, `XER_colonial_investments` and `XER_noxian_suppression` are local focus effects/flags; none changes NOX diplomacy, forms a Noxian faction link, or calls a Noxian response event. `XER_colonial_pact` lists the mutually exclusive Xerath and Renekton conquest routes in one prerequisite group, so either route satisfies that group. The progress review supplies the broad premise (temporary alliance, leverage, eventual betrayal) but not player-facing gates, timing or outcomes.

Focus `XER_foreign_interference` exists in effective source; Focus `XER_colonial_pact` exists in effective source; Focus `XER_noxian_coalition` exists in effective source; Focus `XER_colonial_investments` exists in effective source; Focus `XER_noxian_suppression` exists in effective source; Focus `XER_colonial_pact` exists in effective source; XER has 8 opening owner assignments and 1 tree selector candidates; `XER_foreign_interference` has 5 indexed source occurrences (index capped at eight); `XER_colonial_pact` has 3 indexed source occurrences (index capped at eight); `XER_noxian_coalition` has 5 indexed source occurrences (index capped at eight); `XER_colonial_investments` has 4 indexed source occurrences (index capped at eight); `XER_noxian_suppression` has 2 indexed source occurrences (index capped at eight); `XER_colonial_pact` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/xerath_focus.txt:300](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:300>) · [common/national_focus/xerath_focus.txt:415](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:415>) · [common/national_focus/xerath_focus.txt:370](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:370>) · [common/national_focus/xerath_focus.txt:393](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:393>) · [common/national_focus/xerath_focus.txt:635](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:635>) · [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/national_focus/xerath_focus.txt:301](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:301>) · [common/national_focus/xerath_focus.txt:326](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:326>) · [common/national_focus/xerath_focus.txt:378](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:378>) · [common/national_focus/xerath_focus.txt:416](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:416>) · [common/national_focus/xerath_focus.txt:371](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:371>) · [common/national_focus/xerath_focus.txt:383](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:383>) · [common/national_focus/xerath_focus.txt:394](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:394>) · [common/national_focus/xerath_focus.txt:815](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:815>) · [common/national_focus/xerath_focus.txt:636](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:636>) · [common/national_focus/xerath_focus.txt:852](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:852>)

### Action 143

Author decision: approve the concrete Xerath–Noxus alliance/betrayal route and its outcomes before connecting these focus placeholders across countries.

XER has 8 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>)

### Action 144

Play the opening, power/leadership choices, conquest route and shared Shurima interactions.

XER has 8 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>)

### Action 145

User-run PTT XER checks PT-047 (focus abolition) and PT-048 (decree abolition) queued 3 December; neither campaign has launched. PTT confirmed local Azir `f534a4b` working files, HOI4 `1.20.1.0.0fd1`, and the five-mod order Runeterra → Quarior → Azir → Generic → Radio with no DLC exclusions; live modded checksum is unrecorded. Fresh-start debug preview rechecked on 3 December returns `-debug -start_tag=XER`; PT-042 reached single-player on the same playset. The session is closed; route outcomes remain unreported. Complete **Loyal Henchmen → Abolish Slavery** and check whether **Decree of Abolition** stays unavailable after save/reload; test the focus abolition route and the decision route in separate campaigns when each is available. Confirm that either path removes `Lawless_slavery` once, exposes the estate/enlistment recovery decisions, and permits Ascendant Magistrates only after both are completed. In each campaign, confirm the other abolition route is unavailable after the first path succeeds, including no second +10% stability reward. Check the `XER_brutal_slavery` branch gate, AI behavior, save/reload during the power-vacuum stage and `error.log`. Launch command after closing the game: `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country XER -GameDebug`.

Focus `XER_brutal_slavery` exists in effective source; XER has 8 opening owner assignments and 1 tree selector candidates; `Lawless_slavery` has 8 indexed source occurrences (index capped at eight); `XER_brutal_slavery` has 7 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/national_focus/xerath_focus.txt:500](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:500>) · [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>) · [common/bookmarks/990.txt:37](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:37>) · [common/bookmarks/990.txt:57](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:57>) · [common/decisions/SHU_lawless_slavery.txt:66](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:66>) · [common/national_focus/xerath_focus.txt:277](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/xerath_focus.txt:277>)

### Action 146

Check save/reload, AI route behavior and multiplayer scopes.

XER has 8 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/XER - Arcanum.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/XER - Arcanum.txt:1>)

### Action 147

Dedicated 81-focus tree, localization and custom icon references are present.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 148

Source audit confirms Regional Development Fund only calls undefined Ethiopia decision tooltips and grants no actual decisions or rewards.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 149

Author decision: should this become a Nazumah state-selection system for construction/infrastructure, or should the focus grant a different regional-development reward?

NAZ has 7 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 150

Rechecked 3 December: Improved Irrigation Systems applies the installed `ETH_state_development_dynamic_modifier` to every state Nazumah owns when the focus completes after setting its +0.15 production-speed/slot variables; the active modifier reads both variables. Its harbor and airport focuses are mutually exclusive alternatives under `OR`. DLC availability, later-acquired-state behavior, and runtime effect remain unverified; the separate Regional Development Fund reward is still an author decision.

NAZ has 7 opening owner assignments and 1 tree selector candidates; `ETH_state_development_dynamic_modifier` has 2 indexed source occurrences (index capped at eight); `OR` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/dynamic_modifiers/bba_dynamic_modifiers.txt:256](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/dynamic_modifiers/bba_dynamic_modifiers.txt:256>) · [common/national_focus/nazumah_focus.txt:355](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:355>) · [common/abilities/CHI_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:15>) · [common/abilities/JAP_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/JAP_abilities.txt:15>)

### Action 151

Repaired State-Funded Projects so it requires Improved Irrigation Systems plus either the Steamboat Fleet or Air Fleet route. The previous prerequisites required both mutually exclusive route branches, making this focus and The Grand University of Capital unreachable. Native route progression remains unverified.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 152

Strengthen the Hunters now targets the existing `Nazumah Hunters` OOB template instead of undefined `Special Hunter Division`.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 153

Rechecked 2 December across Azir, Runeterra, Quarior and base-game common sources: Warfare from Afar is the sole `Eastern Hunters` template caller, and no division template with that name is defined.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 154

Author decision: `NAZ_warfare_from_afar` currently targets undefined `Eastern Hunters`, adding two line-artillery battalions and support artillery; it does not spawn a division. The only defined local template is `Nazumah Hunters` (10 infantry), used by all eight starting divisions and later upgraded with irregular infantry by `NAZ_strengthen_the_hunters`. Choose whether Warfare from Afar changes that core hunter template, or defines a separate recruitable artillery template that leaves the hunters unchanged. No source change until this player-facing result is decided.

Focus `NAZ_warfare_from_afar` exists in effective source; Focus `NAZ_strengthen_the_hunters` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_warfare_from_afar` has 1 indexed source occurrences (index capped at eight); `NAZ_strengthen_the_hunters` has 6 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/nazumah_focus.txt:816](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:816>) · [common/national_focus/nazumah_focus.txt:539](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:539>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:817](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:817>) · [common/national_focus/nazumah_focus.txt:487](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:487>) · [common/national_focus/nazumah_focus.txt:540](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:540>)

### Action 155

Author decision: choose the actual Runeterra territory sets for Nazumah's Lowlands, Shakkal and Highlands claims. Rechecked 3 December against all 120 files in `E:\Local Repo\Runeterra\Runeterra\map\strategicregions` (IDs 1–120): `NAZ_lay_claim_to_the_lowlands` uses missing region 273, `NAZ_secure_the_shakkal` uses missing region 274, and `NAZ_push_for_the_highlands` uses region 17 (Ixaocan). Current state histories instead place NAZ's seven owned/core states in Southern River (123, 133) and Lower Targonian Range (116, 119–121), with state 122 in South Shuriman Coast. Neighboring SHK territory is 124, 125 and 127 in Lesser Shuriman Range, 126 in South Shuriman Coast, and 128 in Desolate Plains. These map regions give concrete candidates but do not establish which the focus names intend. Decide claim states and independent wargoal recipients before replacing the filters; retain current prerequisites and subject/peace behavior unless separately changed.

Focus `NAZ_lay_claim_to_the_lowlands` exists in effective source; Focus `NAZ_secure_the_shakkal` exists in effective source; Focus `NAZ_push_for_the_highlands` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_lay_claim_to_the_lowlands` has 2 indexed source occurrences (index capped at eight); `NAZ_secure_the_shakkal` has 2 indexed source occurrences (index capped at eight); `NAZ_push_for_the_highlands` has 3 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/nazumah_focus.txt:2036](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2036>) · [common/national_focus/nazumah_focus.txt:2126](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2126>) · [common/national_focus/nazumah_focus.txt:2082](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2082>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:2037](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2037>) · [common/national_focus/nazumah_focus.txt:2238](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2238>) · [common/national_focus/nazumah_focus.txt:2127](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2127>) · [common/national_focus/nazumah_focus.txt:2237](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2237>) · [common/national_focus/nazumah_focus.txt:2083](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2083>) · [common/national_focus/nazumah_focus.txt:2236](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2236>)

### Action 156

Author decision: `NAZ_crowning_of_the_hunter` gates on any uncontrolled `ETH` core and then transfers controlled `ETH` cores to Nazumah. The active Runeterra and Quarior descriptors both replace `history/states`, excluding the vanilla Ethiopian state history; no `ETH` cores are defined in the replacing Runeterra/Quarior/local state layers. Thus the current availability condition passes without a matching state and the completion reward has no target. Choose whether to remove the obsolete Ethiopia conversion path or identify the specific intended restoration states; do not guess which states should receive `ETH` cores or Nazumah cores. See the [Nazumah focus and crown evidence](<../NazumahDevelopmentProposal.md#territorial-claim-and-crown-contract>).

Focus `NAZ_crowning_of_the_hunter` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_crowning_of_the_hunter` has 5 indexed source occurrences (index capped at eight); `ETH` has 8 indexed source occurrences (index capped at eight); `ETH` has 8 indexed source occurrences (index capped at eight); `ETH` has 8 indexed source occurrences (index capped at eight); `ETH` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/nazumah_focus.txt:2232](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2232>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/bookmarks/990.txt:51](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:51>) · [common/bookmarks/990.txt:269](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:269>) · [common/achievements.txt:4046](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:4046>) · [common/achievements.txt:4063](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:4063>)

### Action 157

Author decision: choose whether `NAZ_proclaim_Kingdom_of_Nazumah` should create a distinct Nazumah kingdom, remain an alternate-history Shuriman imperial claim, or stay a non-forming aspiration; also settle its By Blood Alone gate. Current source follows `NAZ_crowning_of_the_hunter`, is independent-only, and only unlocks the vanilla `form_the_empire_of_shurima` decision tooltip—it does not form Nazumah. The [Nazumah proposal](<../NazumahDevelopmentProposal.md#territorial-claim-and-crown-contract>) records the route differences; do not add a ruler, faction, state transfer or cosmetic outcome until the author chooses the player-facing result.

Focus `NAZ_proclaim_Kingdom_of_Nazumah` exists in effective source; Focus `NAZ_crowning_of_the_hunter` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_proclaim_Kingdom_of_Nazumah` has 1 indexed source occurrences (index capped at eight); `NAZ_crowning_of_the_hunter` has 5 indexed source occurrences (index capped at eight); `form_the_empire_of_shurima` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/nazumah_focus.txt:2271](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2271>) · [common/national_focus/nazumah_focus.txt:2232](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2232>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:2272](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2272>) · [common/bookmarks/990.txt:51](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:51>) · [common/bookmarks/990.txt:269](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:269>) · [common/national_focus/nazumah_focus.txt:2288](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2288>)

### Action 158

Static trace confirms the intended recruitment gate: mutually exclusive Hunters and Universal Conscription are alternatives listed in the same prerequisite group for Utilize Our Strengths. Its NAZ original-tag branch grants the combat idea; inherited non-NAZ reward branches remain intact. Native route progression and reward execution remain unverified.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 159

Rechecked 3 December: `NAZ_the_steam_locomotive` grants `train_equipment_1` x10 with `producer = NAZ`, and unlocks `basic_train` only when Nazumah lacks it. This confirms the current source binding; whether the equipment appears under Nazumah with the intended producer remains a user-run stockpile check.

Focus `NAZ_the_steam_locomotive` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_the_steam_locomotive` has 3 indexed source occurrences (index capped at eight); `train_equipment_1` has 8 indexed source occurrences (index capped at eight); `basic_train` has 6 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/nazumah_focus.txt:88](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:88>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:89](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:89>) · [common/national_focus/nazumah_focus.txt:135](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:135>) · [common/national_focus/nazumah_focus.txt:109](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:109>) · [common/on_actions/DEM_on_actions.txt:623](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/DEM_on_actions.txt:623>) · [common/national_focus/nazumah_focus.txt:101](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:101>) · [common/national_focus/nazumah_focus.txt:104](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:104>)

### Action 160

User-run NAZ opening/equipment check (fresh-start preview rechecked 3 December: `-start_tag=NAZ`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country NAZ`. Confirm the starting divisions use `Nazumah Hunters`; complete The Steam Locomotive and check that Nazumah receives 10 `train_equipment_1` produced by NAZ and that `basic_train` is unlocked only when absent. Save/reload once and inspect the stockpile and `error.log`. Defer Warfare from Afar until its template design is decided and implemented.

NAZ has 7 opening owner assignments and 1 tree selector candidates; `train_equipment_1` has 8 indexed source occurrences (index capped at eight); `basic_train` has 6 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:109](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:109>) · [common/on_actions/DEM_on_actions.txt:623](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/DEM_on_actions.txt:623>) · [common/national_focus/nazumah_focus.txt:101](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:101>) · [common/national_focus/nazumah_focus.txt:104](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:104>)

### Action 161

Decide the intended rewards for Air Force, Navy Cooperation and Military Cooperation.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 162

Static trace confirms both ruler-recognition focuses lack checks for the current SHU ruler and set `azirs_reign_recognized`; Invite Foreign Settlers consumes that flag while NAZ is a subject.

NAZ has 7 opening owner assignments and 1 tree selector candidates; `azirs_reign_recognized` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:983](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:983>) · [common/national_focus/nazumah_focus.txt:1042](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1042>)

### Action 163

Author decision: should Sivir recognition require Sivir to rule SHU, should the shared recognition flag intentionally represent either claim, or should the subject/settler gate change? Existing Nazumah review leaves this behavior pending; no source behavior changed.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 164

Static trace confirms Big Game has an empty `available` gate and generic preparation rewards; Nazumah events `.100` and `.101` additionally require `resisted_the_void`, which this checkout produces only in Icathia/Void routes.

NAZ has 7 opening owner assignments and 1 tree selector candidates; `available` has 8 indexed source occurrences (index capped at eight); `resisted_the_void` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/characters/AFG.txt:297](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:297>) · [common/characters/AFG.txt:726](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:726>) · [common/characters/VOI_characters.txt:83](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/VOI_characters.txt:83>) · [common/characters/VOI_characters.txt:185](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/VOI_characters.txt:185>)

### Action 165

Legacy hunt events `nazumah.200`–`.202` consume Azir/Nasus/Renekton hunt flags with no producer or caller in the checked source; Big Game starts neither that chain nor the proposed K'Sante hunt.

NAZ has 7 opening owner assignments and 1 tree selector candidates; `nazumah.200` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [events/Nazumah_events.txt:96](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Nazumah_events.txt:96>)

### Action 166

Author decision: approve or reject the separate Great Hunt proposal before connecting Big Game to it; otherwise specify its intended gate and reward. Do not borrow the Icathian resistance flag for Nazumah.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 167

Static trace: Nazumah starts with two research slots; both `NAZ_the_grand_university_of_capital` and the subject-gated `NAZ_the_capital_school_of_technology` grant one additional slot. Runtime progression remains unverified.

Focus `NAZ_the_grand_university_of_capital` exists in effective source; Focus `NAZ_the_capital_school_of_technology` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_the_grand_university_of_capital` has 1 indexed source occurrences (index capped at eight); `NAZ_the_capital_school_of_technology` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/nazumah_focus.txt:412](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:412>) · [common/national_focus/nazumah_focus.txt:2193](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2193>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:413](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:413>) · [common/national_focus/nazumah_focus.txt:2194](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:2194>)

### Action 168

Static trace: the case-distinct `NAZ_Military_Cooperation` and `NAZ_military_cooperation` focus IDs each have a matching localization key and distinct source rewards; the in-game tree presentation remains unverified.

Focus `NAZ_Military_Cooperation` exists in effective source; Focus `NAZ_military_cooperation` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_Military_Cooperation` has 1 indexed source occurrences (index capped at eight); `NAZ_military_cooperation` has 4 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/nazumah_focus.txt:1103](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1103>) · [common/national_focus/nazumah_focus.txt:1814](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1814>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:1104](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1104>) · [common/national_focus/nazumah_focus.txt:1815](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1815>) · [common/national_focus/nazumah_focus.txt:1881](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1881>)

### Action 169

Author decision: `NAZ_securing_the_future` grants 75 political power and reciprocal +25 opinion with neighbors for 24 months. Its two current native-size icons both depict a handshake; `GFX_goal_generic_forceful_treaty` adds a coercive treaty framing that may overstate the actual goodwill reward. Recommend retaining `GFX_focus_BRA_reach_out_to_military_dem` and removing the duplicate second binding only after approval. Preview: `C:\Users\stena\.codex\visualizations\2026\12\03\NAZ-securing-the-future-icons.png`.

Focus `NAZ_securing_the_future` exists in effective source; NAZ has 7 opening owner assignments and 1 tree selector candidates; `NAZ_securing_the_future` has 6 indexed source occurrences (index capped at eight); `GFX_goal_generic_forceful_treaty` has 8 indexed source occurrences (index capped at eight); `GFX_focus_BRA_reach_out_to_military_dem` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/nazumah_focus.txt:1673](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1673>) · [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>) · [common/national_focus/nazumah_focus.txt:1627](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1627>) · [common/national_focus/nazumah_focus.txt:1674](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1674>) · [common/national_focus/DEM.txt:1998](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:1998>) · [common/national_focus/HJO_provincial_990.txt:50](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/HJO_provincial_990.txt:50>) · [common/national_focus/nazumah_focus.txt:1676](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/nazumah_focus.txt:1676>)

### Action 170

Check the case-distinct Military Cooperation focuses and the `Securing the Future` icon in game.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 171

Repositioned Common Cause below the Foe of Shurima column without changing its prerequisites or effects; the commented-out Ethiopian availability block in Exploit National Resources remains unused and open for review.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 172

Confirm whether the tree should require Waking the Tiger.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 173

Play the independence, subject, diplomacy and territorial routes after the target decisions are settled.

NAZ has 7 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NAZ - Nazumah.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAZ - Nazumah.txt:1>)

### Action 174

Dedicated focus content and historical wording passes exist.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 175

Historical source check, 3 December: all 51 Aurma focus IDs were unique, local prerequisites resolved, all 102 title/description keys and all 18 idea rewards resolved, and `events/Aurma_events.txt` had no event definitions or focus event callers. The author closed AUR as complete on 4 December; no further work is assigned.

AUR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [events/Aurma_events.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Aurma_events.txt:1>) · [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>)

### Action 176

Repaired two dead branch gates: Overclass Society now accepts either mutually exclusive trade policy, and Open Water Tyrant accepts either mutually exclusive sea-policy route. Focus rewards, names, costs and layout are unchanged; native availability remains unverified.

AUR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>)

### Action 177

Source trace: `AUR_pirate_question` is annotated “Causes Event” but currently awards only political power and naval experience; `events/Aurma_events.txt` defines no events. Country history lists four Mistress Arathmae ideology entries and Qaalinn, with no focus-linked choice between them.

Focus `AUR_pirate_question` exists in effective source; AUR has 1 opening owner assignments and 1 tree selector candidates; `AUR_pirate_question` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/aurma_focus.txt:264](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/aurma_focus.txt:264>) · [events/Aurma_events.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Aurma_events.txt:1>) · [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>) · [common/national_focus/aurma_focus.txt:265](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/aurma_focus.txt:265>) · [common/national_focus/aurma_focus.txt:366](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/aurma_focus.txt:366>)

### Action 178

Rechecked the Clan Medarda icon binding: both the `AUR_clan_medarda` focus and national spirit consume `GFX_AUR_clan_medarda`, which is defined twice in `interface/focus-AUR_customicons_137.gfx`; its shine ID is also defined twice. The textures differ (85 × 95 vs. 85 × 100; distinct SHA-256 hashes). The focus grants the `AUR_clan_medarda` spirit (+0.20 trade opinion and +0.03 stability). Git history places both variants in the same 2024 source commit and does not establish the intended version; their visual reading has not been reviewed at native size.

Focus `AUR_clan_medarda` exists in effective source; Focus `AUR_clan_medarda` exists in effective source; AUR has 1 opening owner assignments and 1 tree selector candidates; `AUR_clan_medarda` has 4 indexed source occurrences (index capped at eight); `GFX_AUR_clan_medarda` has 2 indexed source occurrences (index capped at eight); `AUR_clan_medarda` has 4 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/aurma_focus.txt:168](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/aurma_focus.txt:168>) · [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>) · [common/ideas/aurma_ideas.txt:108](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/aurma_ideas.txt:108>) · [common/national_focus/aurma_focus.txt:169](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/aurma_focus.txt:169>) · [common/ideas/aurma_ideas.txt:110](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/aurma_ideas.txt:110>) · [common/national_focus/aurma_focus.txt:170](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/aurma_focus.txt:170>)

### Action 179

Author closure, 4 December: the author marks AUR complete for this scope. The prior art-choice row is closed; no new native-size comparison or binding change is claimed here.

AUR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>)

### Action 180

Author closure, 4 December: the author marks AUR complete for this scope. The prior pirate-policy event-design question is closed; no branch was added here.

AUR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>)

### Action 181

Author closure, 4 December: the author marks AUR complete for this scope. The prior fresh-start route check is closed by author direction; no new native result is claimed here.

AUR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>)

### Action 182

Author closure, 4 December: the author marks AUR complete for this scope. The prior autonomy/reward/save-reload check is closed by author direction; no new native result is claimed here.

AUR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AUR - Aurma.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AUR - Aurma.txt:1>)

### Action 183

Dedicated focus content and historical wording passes exist.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 184

Rechecked 2 December: Shakkal's starting OOB and slaver/raider ideas connect to its flesh-markets category; organizing, three captive hauls, the 90-day raid throttle and final-market transition all resolve to defined ideas, opinion modifiers and English keys. The generic non-Xerath outlaw decision removes `Lawless_slavery` and applies the timed unrest spirit to holders with that idea; Shakkal's actual start availability is checked separately below. A source sweep found no active numeric state IDs or claim/core/wargoal effects in the authored SHK focus tree; its territorial branch currently sets `SHK_reclaimed_our_lands` and rewards political/military resources only. Local states 124–128 are owned by SHK, while Dormun (137) is XER-owned; core declarations differ by state. This confirms source references and history ownership only, not the intended geographic meaning or in-game map. Outcomes, AI behavior and territorial route remain open.

SHK has 8 opening owner assignments and 1 tree selector candidates; `Lawless_slavery` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/bookmarks/990.txt:37](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:37>) · [common/bookmarks/990.txt:57](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:57>)

### Action 185

Rechecked 3 December: all four repaired gates retain their intended alternative groups—Our Lands (2), Desert Dream (2), Sand Storm (3), and Graveyard of Empires (2 alternatives plus a separate required The Bell Tolls focus). The focused parser covers 45 SHK focuses; zero of the four gate assertions fail. SHK focus availability remains unverified in-game.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 186

Rechecked 3 December: Shakkal's shared-focus selector imports all 16 existing RAI definitions; the selector and definition sets match, and all 13 unique RAI prerequisite references resolve. No focus definitions, rewards, art or local prerequisites changed. Native tree selection remains unverified.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 187

Updated 3 December after the author decision: `True_Enemy` has one local idea definition, the existing `SHK_the_bell_tolls` availability gate, and an `on_war_relation_added` producer that grants it to SHK on either side of a war while preventing duplicate grants. Native activation remains unverified.

Focus `SHK_the_bell_tolls` exists in effective source; SHK has 8 opening owner assignments and 1 tree selector candidates; `True_Enemy` has 6 indexed source occurrences (index capped at eight); `SHK_the_bell_tolls` has 2 indexed source occurrences (index capped at eight); `on_war_relation_added` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/shakkal_focus.txt:686](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:686>) · [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/ideas/shakkal_ideas.txt:213](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/shakkal_ideas.txt:213>) · [common/national_focus/shakkal_focus.txt:693](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:693>) · [common/national_focus/shakkal_focus.txt:687](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:687>) · [common/national_focus/shakkal_focus.txt:709](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:709>) · [common/on_actions/05_lar_on_actions.txt:436](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/05_lar_on_actions.txt:436>) · [common/on_actions/06_bftb_on_actions.txt:1328](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/06_bftb_on_actions.txt:1328>)

### Action 188

Rechecked 3 December: SHK starts with the slaver and raider ideas required by **Organise the Slave Pens** and **Send Out the Slave Catchers**. Three paid hauls unlock **Open the Great Flesh Market**, which replaces the profiteer spirit, removes the raider spirit, adds industry and threat, and worsens neighbor opinion. Its decision, spirit, opinion-modifier and localization references resolve in the local source. This static trace does not verify AI choice, timer behavior or runtime effects.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 189

Source interaction audit, 3 December: SHK's 990 history starts `SHU_slaver_state` but not `Lawless_slavery`; the only local automatic grant in `SHU_labour_trade` is explicitly scoped to SHU, and the active local source sweep found no other `Lawless_slavery` producer for SHK. Therefore the generic outlaw decision is not available in the current SHK start as written. The market-route overlap was a false positive; this check establishes local source behavior, not external runtime effects.

SHK has 8 opening owner assignments and 1 tree selector candidates; `SHU_slaver_state` has 8 indexed source occurrences (index capped at eight); `Lawless_slavery` has 8 indexed source occurrences (index capped at eight); `Lawless_slavery` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/bookmarks/990.txt:184](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:184>) · [common/bookmarks/990.txt:361](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:361>) · [common/bookmarks/990.txt:37](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:37>) · [common/bookmarks/990.txt:57](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:57>)

### Action 190

Author decision, 3 December: retain the general rally route; any war involving Shakkal activates `True_Enemy`, without requiring a named enemy or restricting it to defensive wars. This decision controls access to **The Bell Tolls** and **Graveyard of Empires**.

SHK has 8 opening owner assignments and 1 tree selector candidates; `True_Enemy` has 6 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/ideas/shakkal_ideas.txt:213](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/shakkal_ideas.txt:213>) · [common/national_focus/shakkal_focus.txt:693](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:693>)

### Action 191

Source repair, 3 December: `common/on_actions/shu_on_actions.txt` now grants `True_Enemy` once when SHK appears on either side of `on_war_relation_added`. The existing focus availability and rewards remain intact. Focused source assertions pass; actual attacker/defender activation, focus visibility and save/reload remain user-run checks.

SHK has 8 opening owner assignments and 1 tree selector candidates; `True_Enemy` has 6 indexed source occurrences (index capped at eight); `on_war_relation_added` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/on_actions/shu_on_actions.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/shu_on_actions.txt:1>) · [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/ideas/shakkal_ideas.txt:213](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/shakkal_ideas.txt:213>) · [common/national_focus/shakkal_focus.txt:693](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:693>) · [common/on_actions/05_lar_on_actions.txt:436](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/05_lar_on_actions.txt:436>) · [common/on_actions/06_bftb_on_actions.txt:1328](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/06_bftb_on_actions.txt:1328>)

### Action 192

Localization repair, 3 December: corrected the grammar in `True_Enemy_desc`; the idea key and its existing narrative meaning are preserved.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 193

Author decision, 3 December: hide `SHU_outlaw_lawless_slavery` after Shakkal begins its specialized market route. The decision now hides and disables itself while SHK has either `SHK_slave_profiteers` or `SHK_abhorrent_slave_empire`, protecting this route if `Lawless_slavery` is supplied later. This does not change SHK's current starting availability; native visibility remains open.

SHK has 8 opening owner assignments and 1 tree selector candidates; `SHU_outlaw_lawless_slavery` has 1 indexed source occurrences (index capped at eight); `SHK_slave_profiteers` has 8 indexed source occurrences (index capped at eight); `SHK_abhorrent_slave_empire` has 8 indexed source occurrences (index capped at eight); `Lawless_slavery` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/decisions/SHU_lawless_slavery.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:7>) · [common/decisions/SHU_lawless_slavery.txt:18](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:18>) · [common/decisions/SHU_lawless_slavery.txt:29](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:29>) · [common/decisions/SHU_lawless_slavery.txt:19](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:19>) · [common/decisions/SHU_lawless_slavery.txt:30](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:30>) · [common/bookmarks/990.txt:37](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:37>) · [common/bookmarks/990.txt:57](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:57>)

### Action 194

Source repair, 3 December: added the SHK market-spirit exclusion to both `visible` and `available` for `SHU_outlaw_lawless_slavery`; retained the generic decision's other scopes, stability gate, costs and effects. A current nine-assertion recheck confirms the attacker/defender `True_Enemy` grants and duplicate guards, both market-decision exclusions, and the original **Our Lands** manpower and war-support rewards. Native visibility and war activation remain open.

SHK has 8 opening owner assignments and 1 tree selector candidates; `visible` has 8 indexed source occurrences (index capped at eight); `available` has 8 indexed source occurrences (index capped at eight); `SHU_outlaw_lawless_slavery` has 1 indexed source occurrences (index capped at eight); `True_Enemy` has 6 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/characters/AFG.txt:316](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:316>) · [common/characters/AFG.txt:584](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:584>) · [common/characters/AFG.txt:297](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:297>) · [common/characters/AFG.txt:726](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/AFG.txt:726>) · [common/decisions/SHU_lawless_slavery.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHU_lawless_slavery.txt:7>) · [common/ideas/shakkal_ideas.txt:213](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/shakkal_ideas.txt:213>) · [common/national_focus/shakkal_focus.txt:693](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:693>)

### Action 195

User-run SHK check (fresh-start preview rechecked 3 December: `-start_tag=SHK`): launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country SHK`, verify all 16 RAI focuses appear, complete `RAI_rise_of_the_shuriman_raiders` → `RAI_desert_wanderers` → `RAI_blood_and_sand` → `RAI_oasis_control`, and save/reload once with the branch active. Complete **Our Lands** and confirm the permanent **The Ground Holds Us** spirit shows +10% terrain-trait XP, +5% core defense and +5% resistance target in Shakkali states occupied by the enemy; verify its 3,000 manpower and +5% war-support rewards remain. Also test the slave-pens decision, three captive-haul cycles, the final market, neighbor penalties, AI and `error.log`; check leadership, settlement and territorial routes. Verify any war involving SHK grants `True_Enemy` whether SHK attacks or defends, and that **The Bell Tolls** and **Graveyard of Empires** then unlock without a named-enemy condition.

Focus `RAI_rise_of_the_shuriman_raiders` exists in effective source; Focus `RAI_desert_wanderers` exists in effective source; Focus `RAI_blood_and_sand` exists in effective source; Focus `RAI_oasis_control` exists in effective source; SHK has 8 opening owner assignments and 1 tree selector candidates; `RAI_rise_of_the_shuriman_raiders` has 8 indexed source occurrences (index capped at eight); `RAI_desert_wanderers` has 3 indexed source occurrences (index capped at eight); `RAI_blood_and_sand` has 3 indexed source occurrences (index capped at eight); `RAI_oasis_control` has 3 indexed source occurrences (index capped at eight); `True_Enemy` has 6 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/national_focus/raider_focus_shared.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:2>) · [common/national_focus/raider_focus_shared.txt:13](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:13>) · [common/national_focus/raider_focus_shared.txt:52](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:52>) · [common/national_focus/raider_focus_shared.txt:91](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:91>) · [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/decisions/SHK_campaign.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHK_campaign.txt:7>) · [common/decisions/SHK_campaign.txt:23](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/SHK_campaign.txt:23>) · [common/national_focus/raider_focus_shared.txt:14](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:14>) · [common/national_focus/raider_focus_shared.txt:58](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:58>) · [common/national_focus/raider_focus_shared.txt:53](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:53>) · [common/national_focus/raider_focus_shared.txt:97](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:97>) · [common/national_focus/raider_focus_shared.txt:92](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:92>) · [common/national_focus/raider_focus_shared.txt:136](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/raider_focus_shared.txt:136>) · [common/ideas/shakkal_ideas.txt:213](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/shakkal_ideas.txt:213>) · [common/national_focus/shakkal_focus.txt:693](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:693>)

### Action 196

Author decision and source repair, 3 December: following the author's direction, **Our Lands** keeps its existing 3,000 manpower and +5% war support, adds the permanent `SHK_homeland_watch` spirit, and removes the unused `SHK_reclaimed_our_lands` flag without transferring territory. The spirit grants +10% terrain-trait XP, +5% defense in core states, and +5% resistance target in Shakkal's states occupied by the enemy. These modest effects follow the active map's hill-and-plains core terrain and the author's defense/resistance intent. A focused source/localization recheck passed 8/8 assertions for the focus rewards, modifier values and English keys; PT-046 startup log queries found no idea or localization parse error for the spirit. Verify its tooltip, core defense and occupation resistance in a native campaign.

SHK has 8 opening owner assignments and 1 tree selector candidates; `SHK_homeland_watch` has 2 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>) · [common/ideas/shakkal_ideas.txt:202](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/shakkal_ideas.txt:202>) · [common/national_focus/shakkal_focus.txt:391](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shakkal_focus.txt:391>)

### Action 197

Shakkal completion batch, 3 December: 20 new country focuses (81 combined), reference-driven portraits and icons, economic laws and camp policies, seven accounted material raids, actual compact diplomacy and nineteen archived obsolete state drafts. The effective dependency-stack check resolves nine affected state IDs uniquely. See [the complete implementation and native checks](<../Shakkal - Completion and Native Checks.md>) and the runtime art manifest. Source/texture checks pass; native, save/reload and multiplayer acceptance remain open.

SHK has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SHK - Shakkal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SHK - Shakkal.txt:1>)

### Action 198

Dedicated raider tree imports the shared camp branch and adds the authored GES waymark branch.

GES has 3 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/GES - EasternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GES - EasternSai.txt:1>)

### Action 199

Rechecked 2 December after selector repair: `RT_GES_raider_focus` imports all 12 shared focuses plus its three GES focuses. The focused graph check found 21 unique focus IDs and no unresolved internal focus references. Titles, descriptions and reward ideas resolve; native tree selection and progression remain unverified.

GES has 3 opening owner assignments and 1 tree selector candidates; `RT_GES_raider_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/GES - EasternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GES - EasternSai.txt:1>) · [common/national_focus/rt_ges_raider_focus.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/rt_ges_raider_focus.txt:2>)

### Action 200

Resolve the starting OOB design; current country history has no OOB assignment and no exact GES OOB was found in the inspected layers. Army composition and size remain an author decision.

GES has 3 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/GES - EasternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GES - EasternSai.txt:1>)

### Action 201

Confirm tree selection, shared-focus expansion and opening route in a new 990 campaign.

JKL has 1 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 202

Play the shared water/well/raid route and GES waymarks/lookouts/camp assembly; inspect one knowledge/repair branch, then check AI, save/reload and multiplayer.

GES has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/GES - EasternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GES - EasternSai.txt:1>)

### Action 203

Dedicated raider tree imports the shared camp branch and adds the authored GWS waymark branch.

GWS has 2 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/GWS - WesternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GWS - WesternSai.txt:1>)

### Action 204

Rechecked 2 December after selector repair: `RT_GWS_raider_focus` imports all 12 shared focuses plus its three GWS focuses. The focused graph check found 21 unique focus IDs and no unresolved internal focus references. Titles, descriptions and reward ideas resolve; native tree selection and progression remain unverified.

GWS has 2 opening owner assignments and 1 tree selector candidates; `RT_GWS_raider_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/GWS - WesternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GWS - WesternSai.txt:1>) · [common/national_focus/rt_gws_raider_focus.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/rt_gws_raider_focus.txt:2>)

### Action 205

Resolve the starting OOB design; current country history has no OOB assignment and no exact GWS OOB was found in the inspected layers. Army composition and size remain an author decision.

GWS has 2 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/GWS - WesternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GWS - WesternSai.txt:1>)

### Action 206

Confirm tree selection, shared-focus expansion and opening route in a new 990 campaign.

JKL has 1 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 207

Play the shared water/well/raid route and GWS western passes/range watch/camp assembly; inspect one knowledge/repair branch, then check AI, save/reload and multiplayer.

GWS has 2 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/GWS - WesternSai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GWS - WesternSai.txt:1>)

### Action 208

Approved JGL→JKL migration carried through the local tag registration and country definition, country/state history (including a shadow for inherited JGL history), color, character/recruit gates, raider tree, English/French names and war names, inherited formation checks/name pool/raider trigger, Ira portrait path and all three flag sizes. The focused scan found no remaining `JGL` source references in the local active text files.

JKL has 1 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 209

Rechecked 2 December: focused migration assertions pass for the tag/history/owner/core, country definition, tree imports, localization, portrait and three flags; all non-vanilla local tag mappings resolve to a country definition in Azir or the inspected Runeterra source layer. The installed base-game tag files contain no JKL collision, and the upstream JGL registration is in the same country-tag file path replaced locally; `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country JKL -Preview` emits `-start_tag=JKL`. The current source coverage audit found and now records JKL as an 83rd catalogued entry. Preview only; no game was launched.

JKL has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 210

Run `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country JKL` in the active merged playset. Verify it registers only JKL; a fresh 990 start assigns state 108 and its core to Jakkel, with Ira, portrait and flags visible. Check war name, formation trigger, name pool, save/reload and multiplayer behavior in game.

JKL has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 211

Dedicated raider tree imports the shared camp branch and adds the authored JKL guide branch.

JKL has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 212

Rechecked 2 December after selector repair: `RT_JKL_raider_focus` imports all 12 shared focuses plus its three JKL focuses. The focused graph check found 21 unique focus IDs and no unresolved internal focus references. Titles, descriptions and reward ideas resolve; native tree selection and progression remain unverified.

JKL has 1 opening owner assignments and 1 tree selector candidates; `RT_JKL_raider_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>) · [common/national_focus/rt_jkl_raider_focus.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/rt_jkl_raider_focus.txt:2>)

### Action 213

Resolve the starting OOB design; current country history has no OOB assignment and no exact JKL OOB was found in the inspected layers. Army composition and size remain an author decision.

JKL has 1 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 214

Confirm tree selection, shared-focus expansion and opening route in a new 990 campaign.

JKL has 1 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 215

Play the shared water/well/raid route and JKL jungle guides/boundary watch/camp accord; inspect one knowledge/repair branch, then check AI, save/reload and multiplayer.

JKL has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/JKL - Jakkel.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/JKL - Jakkel.txt:1>)

### Action 216

Current source evidence classifies GSD as a registered reserve, not an opening 990 country: no owned state, leader/recruit or OOB is established in the inspected scenario.

GSD has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/GSD - GreatSaiDesert.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GSD - GreatSaiDesert.txt:1>)

### Action 217

Decide whether and when to establish GSD ownership, starting forces and a playable campaign before adding focus content.

GSD has 0 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/GSD - GreatSaiDesert.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GSD - GreatSaiDesert.txt:1>)

### Action 218

`SAI` is not registered as a current country tag and has no country history; its remaining calls are comments. It is not a separate active country checklist item.

GSD has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/GSD - GreatSaiDesert.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/GSD - GreatSaiDesert.txt:1>)

### Action 219

`RAI` is a separately registered country with a 990 history, capital 139, a five-division `RAI` OOB and Daeron as leader. RAI and WRL histories both assign the same nominal capital (state 139); current state 139 is owned by XER.

RAI has 0 opening owner assignments and 0 tree selector candidates; `RAI` has 8 indexed source occurrences (index capped at eight); `RAI` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/RAI - Raider.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/RAI - Raider.txt:1>) · [common/countries/colors.txt:225](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/countries/colors.txt:225>) · [common/country_tags/shurima_countries.txt:3](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/shurima_countries.txt:3>)

### Action 220

No state is actively owned by RAI in the inspected local 990 state histories. RAI has cores in states 126, 127 and 312; the 124/125 core lines are comments. The authored 16-focus `RAI_*` branch is selected by Shakkal’s tree, and the selector repair is recorded under SHK; it does not establish a separate RAI tree or land.

RAI has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/RAI - Raider.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/RAI - Raider.txt:1>)

### Action 221

Static branch audit, 3 December: all 16 `RAI_*` focus definitions are selected exactly once in Shakkal's tree; every prerequisite resolves and is graph-reachable; all 15 idea rewards and 32 English focus keys resolve. This verifies source wiring only, not standalone RAI playability or native focus visibility.

RAI has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/RAI - Raider.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/RAI - Raider.txt:1>)

### Action 222

Author decision: keep RAI as a non-starting/formable shell, or define its independent 990 territory, role and relationship to WRL before assigning land or changing its starting OOB/tree.

RAI has 0 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/RAI - Raider.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/RAI - Raider.txt:1>)

### Action 223

If RAI is intended as a playable start, run a fresh 990 campaign after the land/role decision; verify Daeron, OOB, focus tree and save/reload.

RAI has 0 opening owner assignments and 0 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/RAI - Raider.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/RAI - Raider.txt:1>)

### Action 224

`MAR` is registered. Its inherited 990 country history sets capital 120 only; no MAR-owned state, starting OOB or MAR country leader appears in the inspected layers. Active state histories grant MAR cores in 119, 120, 122, 126, 127 and 158.

MAR has 0 opening owner assignments and 0 tree selector candidates; `MAR` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/MAR - Marai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MAR - Marai.txt:1>) · [common/countries/colors.txt:220](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/countries/colors.txt:220>) · [common/country_tags/shurima_countries.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/shurima_countries.txt:8>)

### Action 225

Rechecked 3 December against the active five-mod stack from `dlc_load.json` (Runeterra, Quarior, Azir, Generic and Radio): Shurima’s `SHU_marai_dockyards` focus targets MAR for annexation and separately builds a dockyard in an owned coastal state. Both it and `SHU_marai_dockyards_company` call `SHU_marai_resistance_event` after five days. A focused sweep found exactly those two Azir calls and no definition in any active mod layer or base-game `events/`. Earlier author notes explicitly say to preserve the callers and not invent the resistance outcome; native logs have not established the engine's response. No MAR-specific focus tree or army file was found in the local/Runeterra layers. The Shuriman Moonstone route is separate; do not infer a playable Marai campaign from its character links.

Focus `SHU_marai_dockyards` exists in effective source; Focus `SHU_marai_dockyards_company` exists in effective source; MAR has 0 opening owner assignments and 0 tree selector candidates; `SHU_marai_dockyards` has 4 indexed source occurrences (index capped at eight); `SHU_marai_dockyards_company` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/shurima_focus.txt:1280](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:1280>) · [common/national_focus/shurima_focus.txt:4737](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4737>) · [history/countries/MAR - Marai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MAR - Marai.txt:1>) · [common/characters/SHU_characters.txt:251](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/SHU_characters.txt:251>) · [common/characters/SHU_characters.txt:261](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/SHU_characters.txt:261>) · [common/national_focus/shurima_focus.txt:4738](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/shurima_focus.txt:4738>)

### Action 226

Author approved the exact Marai mechanics on 18 December and implementation is statically checked. Both paid options require at least 35 PP; free options remain available. Country-scoped timed ideas use verified `industrial_capacity_dockyard` modifiers. No territorial or named-character effects were added.

MAR has 0 opening owner assignments and 0 tree selector candidates; `industrial_capacity_dockyard` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/MAR - Marai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MAR - Marai.txt:1>) · [common/country_leader/00_traits.txt:280](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/00_traits.txt:280>) · [common/country_leader/00_traits.txt:1178](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/00_traits.txt:1178>)

### Action 227

Author decision: keep MAR as an unlanded/core-only actor, or specify starting territory, force, leadership and the intended result of the Shuriman dockyards focus before activating a Marai start.

MAR has 0 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/MAR - Marai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MAR - Marai.txt:1>)

### Action 228

User-run Marai checks — on separate branch saves complete Seize the Marai Coast and Marai Shipbuilding Company. Verify their original rewards and five-day events; test all four choices, affordability below and at 35 PP, national output changes, 90/180-day expiry and pending/active save reloads. Preserve and check the existing Moonstone prerequisites.

MAR has 0 opening owner assignments and 0 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/MAR - Marai.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MAR - Marai.txt:1>)

### Action 229

NAS is a landed 990 country: state 107 is owned/core, capital 107; its history names Akshan as ruler and assigns the three-division NAS OOB. Four NAS high-command characters are gated to the tag and recruited by the startup on-action.

NAS has 1 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAS - Nashramae.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAS - Nashramae.txt:1>)

### Action 230

The Akshan’s Guard decision defines a locked, one-division-cap three-infantry template; its tooltip/localization is present and AI use is disabled. No NAS-specific focus tree file was found in the inspected load order; the Xerath `XER_WAR_NAS` focus is in the disconnected shared campaign library covered by SHU/XER scope.

Focus `XER_WAR_NAS` exists in effective source; NAS has 1 opening owner assignments and 0 tree selector candidates; `XER_WAR_NAS` has 4 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/campaigns_shared.txt:379](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/campaigns_shared.txt:379>) · [history/countries/NAS - Nashramae.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAS - Nashramae.txt:1>) · [common/national_focus/campaigns_shared.txt:380](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/campaigns_shared.txt:380>) · [common/national_focus/campaigns_shared.txt:504](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/campaigns_shared.txt:504>)

### Action 231

Rechecked 2 December: `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country NAS -Preview` emits `-start_tag=NAS`; preview only, no game launched.

NAS has 1 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NAS - Nashramae.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAS - Nashramae.txt:1>)

### Action 232

Fresh-start as NAS and verify state 107, Akshan, the three starting divisions, generated high command, focus tree and Akshan’s Guard decision/template; then save/reload and check `error.log`.

NAS has 1 opening owner assignments and 0 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NAS - Nashramae.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAS - Nashramae.txt:1>)

### Action 233

Confirm whether the generic tree is the intended release campaign for Nashramae or whether a dedicated tree is part of approved scope.

NAS has 1 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NAS - Nashramae.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NAS - Nashramae.txt:1>)

### Action 234

WRL is registered and has a country history with capital 139, a three-division WRL OOB and Daeron as leader. The active state history assigns state 139 to XER; no state is actively owned by WRL and no active WRL core appears in the inspected local 990 state files (the other WRL core references are comments).

WRL has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/WRL - Warlord.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WRL - Warlord.txt:1>)

### Action 235

RAI and WRL therefore share the same nominal capital and Daeron identity while neither owns land in the current state histories. Keep their two tags and existing records intact pending the author’s decision.

WRL has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/WRL - Warlord.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WRL - Warlord.txt:1>)

### Action 236

Author decision: define whether WRL is an intended independent 990 start, its starting territory, and how its relationship to RAI should differ before changing ownership or OOB deployment.

WRL has 0 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WRL - Warlord.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WRL - Warlord.txt:1>)

### Action 237

Verify the intended Warlord start, leader, units and tree in a fresh 990 game after the map/role decision.

WRL has 0 opening owner assignments and 0 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/WRL - Warlord.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WRL - Warlord.txt:1>)

## Ixtal and the southern jungle

### Action 238

Rechecked 3 December: `IXT_focus.txt` defines 27 local focus nodes and includes six shared-focus selectors; all six selectors resolve uniquely. The three shared libraries define 26 unique nodes total, 20 of which are not selected by IXT's current tree. This distinguishes implemented content from disconnected definitions; whether those 20 belong in the 990 release remains the author decision below.

IXT has 22 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 239

Author decision: confirm whether those disconnected development, politics and foreign-contact libraries belong in IXT's release campaign, and identify the intended subset/route placement before importing them. Keep current documented IXT campaign outcomes intact.

IXT has 22 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 240

Rechecked 3 December: PT-043 logged `Unknown modifier: command_cap` in the four elemental high-command trait families. After the author chose rising bonuses, replaced all 12 entries with the installed game's `command_cap_increase` modifier and set tiers I/II/III to 10/20/30. Static source checks pass, and PT-044's fresh log confirms no `command_cap` or `IXT_traits.txt` errors. Command-power effects, upgrade steps and save/reload remain open in the native run.

IXT has 22 opening owner assignments and 1 tree selector candidates; `command_cap_increase` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>) · [common/country_leader/00_traits.txt:2553](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/00_traits.txt:2553>) · [common/country_leader/00_traits.txt:4619](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_leader/00_traits.txt:4619>)

### Action 241

Rechecked 3 December: the foreign-contacts focus authorizes one Ixtal invitation while both states are independent and at peace. Repaired the Shuriman event by removing invalid `default = yes`, setting acceptance AI weight to 0 and refusal to 1 to configure refusal as the timeout choice while a player can still accept. Acceptance applies the bilateral +20 opinion modifier and sets Ixtal's acceptance flag; all three response events and English keys resolve. Native timeout delivery, load order and two-player behavior remain unverified.

IXT has 22 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 242

Doctrine source trace, rechecked 3 December with `python -B tools/validate_rt_doctrine_expansion.py`: IXT startup grants Arcane Magic access and the Ixtali Axiomata display flag; Arcane Cadres is the gated root and its AI weighting favors IXT. After replacing the old powder-equipment crash-prone trigger call with an equivalent inline production gate, updated the validator to compare the normalized inline gate with the shared trigger definition. The validator now passes and reports ten research pages, eleven army roots, Void routing, ranged equipment and creature-flight focus rewards validated. UI visibility, research execution and AI progression remain native checks.

IXT has 22 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 243

Rechecked 3 December against current IXT source: corrected four council-hearing event IDs in `IXT_accord_restored.txt` to the declared `IXT_council_hearing` namespace and updated all callers plus the narrative atlas; kept the existing `IXT_yun_tal.6` split-hearing event intact. A scan across Azir, Runeterra, Quarior and Generic finds exactly one definition for each of the five hearing event IDs. Removed the invalid Shuriman timeout `default` effect and weighted refusal above acceptance. Focused reference/localization assertions and touched-file whitespace checks pass. PT-042's pre-fix log confirms all four malformed IDs and the invalid default effect; today's repairs postdate that launch, so the clean parser result still needs a native rerun. Timer cleanup, effective load order and multiplayer also remain open. The repository validator reports 260 unrelated DEM/MRE findings. The three separate development, politics and foreign-contact shared-focus libraries remain absent from the active tree's `shared_focus` imports; their inclusion and route placement still require the author decision above.

IXT has 22 opening owner assignments and 1 tree selector candidates; `IXT_council_hearing` has 1 indexed source occurrences (index capped at eight); `IXT_yun_tal.6` has 2 indexed source occurrences (index capped at eight); `default` has 8 indexed source occurrences (index capped at eight); `shared_focus` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>) · [events/IXT_accord_restored.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/IXT_accord_restored.txt:1>) · [common/scripted_effects/IXT_accord_restored.txt:94](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/IXT_accord_restored.txt:94>) · [events/IXT_yun_tal.txt:44](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/IXT_yun_tal.txt:44>) · [common/autonomous_states/puppet.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/autonomous_states/puppet.txt:4>) · [common/autonomous_states/reichsprotectorate.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/autonomous_states/reichsprotectorate.txt:4>) · [common/national_focus/BHL_province_focus.txt:10](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/BHL_province_focus.txt:10>) · [common/national_focus/BHL_province_focus.txt:11](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/BHL_province_focus.txt:11>)

### Action 244

Rechecked 2 December: the combined Ixtal diagnostic package validates six reflected model comparisons and Qiyana's split-ring candidate against the current source, including the cougar tangent repair. Package: [Ixtal combined comparison ZIP](<../../output/ixt-combined-comparison-after-cougar-tangent-2026-11-29.zip>), SHA-256 `6a82ef8dd67b1c83d877a33e3bc200cbb22146b8385abc2964067ca414b8373a`. Visual rendering remains a user-run check; the prepared request has not been sent or run.

IXT has 22 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 245

User-run IXT system check (fresh-start preview rechecked 3 December: `-start_tag=IXT`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country IXT`. Check the political settlement, Yun Tal system, paranoia migration and foreign contacts in game.

IXT has 22 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 246

User-run IXT high-command check (PT-044 is open as IXT after passing startup): appoint Quauhtli Stonebinder under Military High Command, then in **Decisions → Yun Tal Elemental Command** take **Advance Earth Axiom Doctrine (Expert)** and **Elevate Earth Master to Grand Stoneweaver** (or the matching Stoneworks trials if unlocked). Confirm maximum command power rises **+10 → +20 → +30**; save/reload at Tier II and verify the Earth Axiom Master trait, +20 bonus and other bonuses persist before continuing to Tier III. PT-044 uses the same five-mod stack with 34 active DLCs; its fresh log has no former `command_cap` parser error. The manual trait/effect check is still pending.

IXT has 22 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 247

Verify timer/state cleanup, character availability, save/reload and AI choices.

IXT has 22 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 248

User-run IXT land-doctrine check (fresh-start preview rechecked 3 December: `-start_tag=IXT`): on the land-doctrine tab, confirm the shared Arcane Magic branch is visible/selectable. Research **Organized Magic** (`rt_arcane_cadres`) and verify Overwhelming Fire and Barrage tactics unlock, support battalions gain 10% soft attack, artillery gains 5% soft attack, and Battle-Mage Training opens. Check that Ixtal's Axiomata flag changes AI emphasis without hiding unrelated human research choices; save/reload and confirm the doctrine and modifiers persist. Source trace confirms startup grants Ixtal Arcane access/Axiomata flag and its AI favors the Arcane root; native UI/research behavior remains unverified.

IXT has 22 opening owner assignments and 1 tree selector candidates; `rt_arcane_cadres` has 8 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>) · [common/ai_strategy/doctrines.txt:133](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:133>) · [common/ai_strategy/doctrines.txt:188](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/doctrines.txt:188>)

### Action 249

Play a two-player route that exchanges an agreement or event with a neighboring country.

IXT has 22 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/IXT - Ixtal.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/IXT - Ixtal.txt:1>)

### Action 250

Dedicated provincial focus content exists in the current checkout.

BHL has 3 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/BHL - Bahrl.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BHL - Bahrl.txt:1>)

### Action 251

Static 990 trace: BHL owns its capital state 66, the assigned local `BHL_provincial_990` OOB has three divisions placed in BHL-owned states, and `BHL_province_focus` is the only inspected tag-specific tree (weight 60). Its opening council focus gate resolves to the owned/controlled capital. Native selection, equipment and focus availability remain unverified.

BHL has 3 opening owner assignments and 1 tree selector candidates; `BHL_provincial_990` has 1 indexed source occurrences (index capped at eight); `BHL_province_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/BHL - Bahrl.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BHL - Bahrl.txt:1>) · [history/countries/BHL - Bahrl.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BHL - Bahrl.txt:2>) · [common/national_focus/BHL_province_focus.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/BHL_province_focus.txt:2>)

### Action 252

Keep the Halls Open now accepts either mutually exclusive province charter. Council/register gates, completion rewards, and interruption behavior remain unchanged; native availability is unverified.

BHL has 3 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/BHL - Bahrl.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BHL - Bahrl.txt:1>)

### Action 253

User-run BHL start check (fresh-start preview rechecked 3 December: `-start_tag=BHL`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country BHL`. Confirm BHL selects its own tree; check state 66 ownership, all three starting divisions, council focus availability and equipment in the 990 start.

BHL has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/BHL - Bahrl.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BHL - Bahrl.txt:1>)

### Action 254

Play its provincial route and cross-country receivers; verify save/reload and multiplayer scopes.

BHL has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/BHL - Bahrl.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BHL - Bahrl.txt:1>)

### Action 255

Dedicated Harelport and HAR–MUD delta focus/event content exists in the current checkout.

HAR has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/HAR - Harar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harar.txt:1>) · [history/countries/HAR - Harelport.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harelport.txt:1>)

### Action 256

Static 990 trace: HAR's capital is its HAR-owned state 38; country history explicitly loads `HAR_delta_focus`; the assigned Quarior `HAR` OOB resolves with one division placed in an HAR-owned state. The tree's opening expedition gate resolves to owned, controlled, cored state 38. Native selection, equipment and focus availability remain unverified.

HAR has 1 opening owner assignments and 1 tree selector candidates; `HAR_delta_focus` has 3 indexed source occurrences (index capped at eight); `HAR` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/HAR - Harar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harar.txt:1>) · [history/countries/HAR - Harelport.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harelport.txt:1>) · [common/decisions/categories/MUD_HAR_delta_categories.txt:9](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/MUD_HAR_delta_categories.txt:9>) · [common/national_focus/HAR_delta_focus.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/HAR_delta_focus.txt:2>) · [common/characters/azir_generic_high_command.txt:3700](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/azir_generic_high_command.txt:3700>) · [common/characters/azir_generic_high_command.txt:3719](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/azir_generic_high_command.txt:3719>)

### Action 257

Rechecked 3 December against the current local sources: the HAR delta, Mudtown Nipooti and Mudtown city chains have 25 local event definitions and 39 `country_event` call sites across `events/` and `common/`; all 39 targets resolve and each definition has a caller. All 86 referenced English title, description and option keys exist. The earlier totals of 56 call sites and 88 keys did not match the current sources. Source tracing confirms the Ixtal permission request returns its outcome to Harelport, while the Piltover/Bilgewater offers target the requested country and route replies back to Mudtown via `FROM`. Native delivery, timing and effects remain unverified.

HAR has 1 opening owner assignments and 1 tree selector candidates; `country_event` has 8 indexed source occurrences (index capped at eight); `FROM` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/HAR - Harar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harar.txt:1>) · [history/countries/HAR - Harelport.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harelport.txt:1>) · [common/bop/ITA.txt:63](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bop/ITA.txt:63>) · [common/bop/ITA.txt:94](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bop/ITA.txt:94>) · [common/abilities/CHI_abilities.txt:39](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:39>) · [common/abilities/CHI_abilities.txt:75](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:75>)

### Action 258

User-run HAR start check (fresh-start preview rechecked 3 December: `-start_tag=HAR`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country HAR`. Confirm HAR selects its own tree; check state ownership, starting army, focus availability and delta event receivers.

HAR has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/HAR - Harar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harar.txt:1>) · [history/countries/HAR - Harelport.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harelport.txt:1>)

### Action 259

Play the delta route with Mudtown, including control/ownership changes, timers, save/reload and multiplayer callbacks.

HAR has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/HAR - Harar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harar.txt:1>) · [history/countries/HAR - Harelport.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HAR - Harelport.txt:1>)

### Action 260

Dedicated Mudtown focus and Nipooti plus HAR–MUD delta content exists in the current checkout.

MUD has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/MUD - Mudtown.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MUD - Mudtown.txt:1>)

### Action 261

Static 990 trace: MUD's capital is its MUD-owned state 23; country history explicitly loads `MUD_focus`; the assigned Quarior `MUD` OOB resolves with one division placed in an MUD-owned state. Its opening focus has no additional availability gate. Native selection, equipment and focus availability remain unverified.

MUD has 1 opening owner assignments and 1 tree selector candidates; `MUD_focus` has 6 indexed source occurrences (index capped at eight); `MUD` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/MUD - Mudtown.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MUD - Mudtown.txt:1>) · [common/decisions/MUD_nirpooti_decisions.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/MUD_nirpooti_decisions.txt:7>) · [common/decisions/MUD_nirpooti_decisions.txt:23](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/MUD_nirpooti_decisions.txt:23>) · [common/bookmarks/990.txt:195](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:195>) · [common/bookmarks/990.txt:372](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:372>)

### Action 262

User-run MUD start check (fresh-start preview rechecked 3 December: `-start_tag=MUD`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country MUD`. Confirm MUD selects its own tree; check state ownership, starting army and focus availability in the 990 start.

MUD has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/MUD - Mudtown.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MUD - Mudtown.txt:1>)

### Action 263

Play Nipooti and delta routes; verify character roles, timers, occupation interruptions, save/reload and multiplayer callbacks.

MUD has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/MUD - Mudtown.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MUD - Mudtown.txt:1>)

### Action 264

Dedicated provincial focus file and country history exist; the history assigns HJO's provincial OOB and recruits the provincial moot.

HJO has 3 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/HJO - Houhjo.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HJO - Houhjo.txt:1>)

### Action 265

Added HJO to the country coverage catalog using its registered tag, opening history and literal state-owner sources. The coverage check now finds no uncovered mod-specific tags or literal state owners.

HJO has 3 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/HJO - Houhjo.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HJO - Houhjo.txt:1>)

### Action 266

Static 990 trace: capital state 59 is HJO-owned; the assigned local OOB has two divisions placed in HJO-owned states; `HJO_province_focus` is the only inspected tag-specific tree (weight 80). Its opening council focus gate resolves to state 59's owner/controller. Native selection, equipment and focus availability remain unverified.

HJO has 3 opening owner assignments and 1 tree selector candidates; `HJO_province_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/HJO - Houhjo.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HJO - Houhjo.txt:1>) · [common/national_focus/HJO_provincial_990.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/HJO_provincial_990.txt:2>)

### Action 267

User-run HJO start check (fresh-start preview rechecked 3 December: `-start_tag=HJO`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country HJO`. Confirm HJO selects its own tree; check state 59 ownership, both starting divisions and council focus availability.

HJO has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/HJO - Houhjo.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HJO - Houhjo.txt:1>)

### Action 268

Play representative local and Ionian provincial routes; verify leader/council availability, save/reload and multiplayer scopes.

HJO has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/HJO - Houhjo.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/HJO - Houhjo.txt:1>)

### Action 269

Dedicated provincial focus file and country history exist; the history assigns ZHY's provincial OOB and recruits its moot plus Kennen.

ZHY has 5 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ZHY - Zhyun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZHY - Zhyun.txt:1>)

### Action 270

Added ZHY to the country coverage catalog using its registered tag, opening history and literal state-owner sources. The coverage check now finds no uncovered mod-specific tags or literal state owners.

ZHY has 5 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ZHY - Zhyun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZHY - Zhyun.txt:1>)

### Action 271

Static 990 trace: capital state 60 is ZHY-owned; the assigned local OOB has three divisions placed in ZHY-owned states; `ZHY_province_focus` is the only inspected tag-specific tree (weight 80). Its opening council focus gate resolves to state 60's owner/controller. Native selection, equipment and focus availability remain unverified.

ZHY has 5 opening owner assignments and 1 tree selector candidates; `ZHY_province_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ZHY - Zhyun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZHY - Zhyun.txt:1>) · [common/national_focus/ZHY_provincial_990.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ZHY_provincial_990.txt:2>)

### Action 272

User-run ZHY start check (fresh-start preview rechecked 3 December: `-start_tag=ZHY`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country ZHY`. Confirm ZHY selects its own tree; check state 60 ownership, all three starting divisions, Kennen's availability and council focus access.

ZHY has 5 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ZHY - Zhyun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZHY - Zhyun.txt:1>)

### Action 273

Play representative local and Ionian provincial routes; verify Kennen availability/transfer, save/reload and multiplayer scopes.

ZHY has 5 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ZHY - Zhyun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZHY - Zhyun.txt:1>)

### Action 274

Dedicated provincial focus file exists in the current checkout.

SXN has 2 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SXN - Shon-Xan.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SXN - Shon-Xan.txt:1>)

### Action 275

Static 990 trace: capital state 79 is SXN-owned; the assigned local OOB has three divisions placed in SXN-owned states; `SXN_province_focus` is the only inspected tag-specific tree (weight 80). Its opening moot focus gate resolves to state 79's owner/controller. Native selection, equipment and focus availability remain unverified.

SXN has 2 opening owner assignments and 1 tree selector candidates; `SXN_province_focus` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/SXN - Shon-Xan.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SXN - Shon-Xan.txt:1>) · [common/national_focus/SXN_provincial_990.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/SXN_provincial_990.txt:2>)

### Action 276

User-run SXN start check (fresh-start preview rechecked 3 December: `-start_tag=SXN`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country SXN`. Confirm SXN selects its own tree; check state 79 ownership, all three starting divisions, focus availability and event receivers.

SXN has 2 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/SXN - Shon-Xan.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SXN - Shon-Xan.txt:1>)

### Action 277

Play representative local and Ionian provincial routes; verify save/reload and multiplayer scopes.

SXN has 2 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/SXN - Shon-Xan.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/SXN - Shon-Xan.txt:1>)

## Targon

### Action 278

Unified 62-focus tree is implemented with its five routes and prologue/settlement layer.

TAR has 11 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 279

Static graph, prerequisites, exclusions, event/idea/character references and English localization were checked.

TAR has 11 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 280

Rechecked 3 December against the live [Targon unified-tree inventory](<../Targon%20Unified%20Tree%20-%20Inventory.md>): the eight route gates list the approved warning/threat, settlement or restoration alternatives in a single prerequisite group, which means any one route satisfies the group. A focused parse found 62 active focus definitions and all 18 prerequisite references resolve. Either Pantheon choice starts the shared 30-day handover, whose completion/refusal flags match the Rakkor Sovereignty/Split Summits gates. No Targon source repair was needed; native focus progression remains unverified.

TAR has 11 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 281

Rechecked 3 December: the warrant, Rakkor handover and relief-corridor missions have distinct completion and timeout outcomes. Warrant timeout routes an unresolved case into the Eclipse-cause record; Rakkor handover and the relief corridor each have an explicit reopen decision. The targeted warrant inquiry clears its underway flag and records surrender/arrest plus closure; timeout records a failed-arrest cause only if no inquiry is underway. Handover acceptance records consent and clears refusal/ultimatum; timeout records refusal and preserves the ultimatum cause when applicable. Relief completion protects the corridor; timeout marks it lapsed and resets delivery count. Eclipse setup records 0.65 Lunari, 0.35 Solari, or 0.50 Rakkor rebel shares before starting the civil war. Traced through `TAR_unified_missions.txt`, `TAR_00_unified_triggers.txt`, `TAR_unified_events.txt`, `Targon_events.txt` and `TAR_eclipse.txt`; native timing, choice availability and outcomes remain unverified.

TAR has 11 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 282

A fresh casing audit found zero mismatches against canonical Targon character IDs across 17 local script files containing Targon references.

TAR has 11 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 283

Static adviser-slot check finds six Targon high-command advisers and Cygnus's political adviser; native availability remains unverified.

TAR has 11 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 284

Rechecked 3 December: four Targon sprite IDs remain undefined across the local mod, installed Workshop mods and base-game interface: `GFX_report_event_Lunari_Uprising` (pictures for `targon.101` and `targon.102`), `GFX_event_TAR_leona_speech` (`targon.100`), `GFX_decision_rakkor_tenacity` (`TAR_activate_rakkor_tenacity`), and `GFX_decision_celestial_pilgrimage` (`TAR_activate_celestial_pilgrimage`). The unrelated `Undone/Mount_Targon_The_Rakkor_01.webp` is not an approved replacement. No live binding changed.

TAR has 11 opening owner assignments and 1 tree selector candidates; `targon.101` has 2 indexed source occurrences (index capped at eight); `targon.102` has 1 indexed source occurrences (index capped at eight); `GFX_event_TAR_leona_speech` has 1 indexed source occurrences (index capped at eight); `targon.100` has 1 indexed source occurrences (index capped at eight); `TAR_activate_rakkor_tenacity` has 1 indexed source occurrences (index capped at eight); `TAR_activate_celestial_pilgrimage` has 2 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>) · [common/national_focus/targon_focus.txt:1140](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/targon_focus.txt:1140>) · [events/Targon_events.txt:396](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Targon_events.txt:396>) · [events/Targon_events.txt:379](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Targon_events.txt:379>) · [events/Targon_events.txt:418](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Targon_events.txt:418>) · [events/Targon_events.txt:415](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Targon_events.txt:415>) · [common/decisions/TAR_dec.txt:525](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/TAR_dec.txt:525>) · [common/decisions/TAR_dec.txt:541](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/TAR_dec.txt:541>) · [common/national_focus/targon_focus.txt:1568](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/targon_focus.txt:1568>)

### Action 285

Author art direction: select replacement event art and decision icons, one candidate at a time, with the current consumer and native-size comparison before changing live bindings.

TAR has 11 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 286

User-run Targon gate check (fresh-start preview verified 3 December: `-start_tag=TAR`): launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country TAR`. Play one Pantheon Warning refusal route and one Pantheon Threat acceptance route; verify Split Summits opens after refusal and Rakkor Sovereignty after acceptance without requiring both mutually exclusive focuses. After settlement, check the approved Integration/Purge/Lunari/Rakkor alternatives independently unlock Workshops, Solari recovery/charter, Moonlit Compact, Oath of the Ranges and The Other Side when their separate availability conditions are met. Save/reload with the handover mission or eclipse settlement pending; inspect `error.log`. This is a user-run native check; no game was launched here.

TAR has 11 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 287

Play each Targon route and check all three missions, timers, event choices, eclipse causes and closing report.

TAR has 11 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

### Action 288

Check AI route selection, save/reload, multiplayer and required art at native size.

TAR has 11 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/TAR - Targon.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/TAR - Targon.txt:1>)

## Freljord

### Action 289

Shared Council repair dependency: the pinned Freljord branch has a confirmed static defect in `FRELJORD_three_sister_council`: both truce selectors list `ROOT`, `WIN`, and `FRO`, omitting AVA when WIN or FRO hosts; event `.1` invites only WIN/FRO; failure events `.0`/`.3` target legacy `AVA_three_sister_council`. This content is absent from active Azir/Runeterra/Quarior sources. The [regional handoff](<../Freljord%20990/Regional%20Technical%20Handoff.md#existing-shared-mechanics-and-defects>) and [WIN proposal](<../Freljord%20990/Winter%20Claw%20proposed%20focus%20tree.md#h-decisions-and-dependencies-for-author-review>) reserve this as a coordinated regional repair and explicitly prohibit this task from patching it. Resolve through the region owner if the companion branch is retained; then test all three hosts, missing participants, rejection, simultaneous calls and save/reload.

`ROOT` has 8 indexed source occurrences (index capped at eight); `WIN` has 8 indexed source occurrences (index capped at eight); `FRO` has 8 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/achievements.txt:328](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:328>) · [common/achievements.txt:332](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:332>) · [common/ai_strategy/default.txt:723](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/default.txt:723>) · [common/bookmarks/990.txt:168](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:168>) · [common/ai_strategy/default.txt:724](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/default.txt:724>) · [common/bookmarks/990.txt:132](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:132>)

### Action 290

Focus and v2 handoff event/decision routes are implemented.

AVA has 6 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AVA - Avarosa.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AVA - Avarosa.txt:1>)

### Action 291

Repaired three dead focus gates: Adopt, Not Conquer, The Law of the Hearth, and The Covenant of the North now accept either side of their mutually exclusive route choices. Rewards, choices, and downstream gates remain intact; native availability is unverified.

AVA has 6 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/AVA - Avarosa.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AVA - Avarosa.txt:1>)

### Action 292

Azir-local Avarosa source audit, 3 December: `common/national_focus/AVA_freljord_focus.txt` defines 34 unique focuses and selects `original_tag = AVA` at weight 10; all 44 prerequisite references resolve. All 23 uniquely defined event IDs resolve from focus/event callers; 18 referenced ideas, the hearth decision category and both unlocked decisions resolve. All 68 focus title/description keys and 81 event title/description/option keys exist in English. This confirms local reference integrity only; engine tree assignment and route outcomes remain open.

AVA has 6 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/AVA_freljord_focus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/AVA_freljord_focus.txt:1>) · [history/countries/AVA - Avarosa.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AVA - Avarosa.txt:1>)

### Action 293

Companion source readiness, rechecked 3 December: three distinct sources are in play. Azir has a 34-focus `AVA_freljord_focus` selected with `original_tag = AVA` at weight 10. The optional installed Workshop Freljord package `3475789614` has a 20-focus `ava_focus` selected with `tag = AVA` at weight 10; it defines both Snow Followers gate focuses and calls event `.1` from its focus tree. The separate working repo is on branch `freljord` and has a modified 83-focus `ava_focus` with the same tag/weight; its Snow Followers event tests absent `AVA_gather_the_tribes`/`AVA_imposing_order` IDs and has no caller from that branch's focus tree. The dirty branch also has untracked `common/ideas/AVA_story.txt` and `events/AVA_story.txt`. Azir does not depend on the Freljord mod; Quarior replaces focus, country/state history and event directories. PT-046 B-local logged 30 invalid `has_completed_focus` lines across 13 Avarosa IDs: 25 in lower-layer decisions, three in the decision category, one in a modifier and one in a scripted trigger. The active Azir and Quarior focus sources contain none of those IDs. Eleven exist in the separate local Runeterra focus source, which Quarior's `replace_path = common/national_focus` excludes from effective load; the optional Freljord package defines only `AVA_imposing_order` among the 13. This confirms a package/tree alignment gap, not an Azir-local trigger typo. If the optional companion is enabled, same-weight tree selection and effective package precedence need a combined-load test. The installed companion registers `gfx/characters/AVA/portrait_AVA_ashe_small.dds` but lacks that file; Azir's Git-ignored runtime folder has a 65 × 67 DDS at that path. Reconcile package ownership/scope and review the complete source inventory before any code or art repair.

AVA has 6 opening owner assignments and 2 tree selector candidates; `AVA_freljord_focus` has 1 indexed source occurrences (index capped at eight); `has_completed_focus` has 8 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [history/countries/AVA - Avarosa.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AVA - Avarosa.txt:1>) · [common/national_focus/AVA_freljord_focus.txt:5](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/AVA_freljord_focus.txt:5>) · [common/characters/DEM.txt:74](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/DEM.txt:74>) · [common/characters/DEM.txt:101](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/DEM.txt:101>)

### Action 294

Add/approve custom focus icons and event banners where generic art remains.

WIN has 8 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 295

Play Avarosan routes and the Demacian trade exchange; check save/reload and multiplayer callbacks.

AVA has 6 opening owner assignments and 2 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/AVA - Avarosa.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/AVA - Avarosa.txt:1>)

### Action 296

Focus and v2 handoff route content is implemented; seal integrity and recovery/crisis thresholds are scripted.

FRO has 8 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/FRO - Frostguard.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/FRO - Frostguard.txt:1>)

### Action 297

Rechecked 3 December using installed vanilla prerequisite semantics: `FRO_keepers_of_the_ancient_law` and `FRO_the_heart_revealed` each list their mutually exclusive route focuses in a single prerequisite group, so either route satisfies the gate. The earlier reachability warning was a syntax misread. The separate [Phase H handoff](<../Freljord%20990/Frostguard%20Focus%20Tree%20Approval%20Handoff.md>) remains an unapproved proposal; no content from it was imported.

Focus `FRO_keepers_of_the_ancient_law` exists in effective source; Focus `FRO_the_heart_revealed` exists in effective source; FRO has 8 opening owner assignments and 2 tree selector candidates; `FRO_keepers_of_the_ancient_law` has 2 indexed source occurrences (index capped at eight); `FRO_the_heart_revealed` has 2 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/FRO_freljord_focus.txt:954](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/FRO_freljord_focus.txt:954>) · [common/national_focus/FRO_freljord_focus.txt:1206](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/FRO_freljord_focus.txt:1206>) · [history/countries/FRO - Frostguard.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/FRO - Frostguard.txt:1>) · [common/national_focus/FRO_freljord_focus.txt:955](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/FRO_freljord_focus.txt:955>) · [common/national_focus/FRO_freljord_focus.txt:982](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/FRO_freljord_focus.txt:982>) · [common/national_focus/FRO_freljord_focus.txt:1207](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/FRO_freljord_focus.txt:1207>) · [common/national_focus/FRO_freljord_focus.txt:1235](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/FRO_freljord_focus.txt:1235>)

### Action 298

Add/approve custom focus icons and event banners where generic art remains.

WIN has 8 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 299

User-run Frostguard gate check (fresh-start preview verified 3 December: `-start_tag=FRO`): launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country FRO`. After Voice of the Frostpriests, verify either Veil of Silence or Burden of Truth unlocks Keepers of the Ancient Law; in the Nunu pursuit branch, verify either child outcome unlocks The Heart Revealed. Then play the common-defense route and check seal thresholds, crisis recovery, save/reload, AI and multiplayer. No native game was launched here.

FRO has 8 opening owner assignments and 2 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/FRO - Frostguard.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/FRO - Frostguard.txt:1>)

### Action 300

Focus and v2 handoff route content is implemented, including Northern Claw-related exchange chains.

URS has 6 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/URS - Ursine.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/URS - Ursine.txt:1>)

### Action 301

Add/approve custom focus icons and event banners where generic art remains.

WIN has 8 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 302

Play the WIN–URS bargain, expedition and 180-day loan; verify callbacks, expiry and multiplayer.

URS has 6 opening owner assignments and 2 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/URS - Ursine.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/URS - Ursine.txt:1>)

### Action 303

Focus and v2 handoff route content is implemented, including cross-country exchanges.

WIN has 8 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 304

Add/approve custom focus icons and event banners where generic art remains.

WIN has 8 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 305

Author decision: reconcile the current 32-focus WIN tree (part of the four-country, 125-focus v2 implementation) with the separate 61-focus WIN design before changing its graph or AI route weights. The [v2 implementation plan](<../Freljord%20990/v2%20Handoff%20Implementation%20Plan.md>) explicitly left AI plans out; the [Phase H handoff](<../Freljord%20990/Winter%20Claw%20-%20Phase%20H%20Approval%20Handoff.md>) specifies AI weights and behaviors for the unreconciled tree.

WIN has 8 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 306

After the tree decision, map the approved historical/nonhistorical weights and decision behavior to the selected route IDs, add the WIN strategy plan, and verify 1.20 syntax and runtime selection.

WIN has 8 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 307

Play relief/peace, Sylas pact and Ursine bargain routes; check timers, save/reload and two-player callbacks.

WIN has 8 opening owner assignments and 2 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/WIN - Winter's Claw.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/WIN - Winter's Claw.txt:1>)

### Action 308

Rechecked 3 December against the installed HOI4 1.20 effects reference and companion source: the reference explicitly marks `create_faction` deprecated in favor of `create_faction_from_template`. Four active calls remain in the optional Freljord Workshop companion: Avarosa, Winter's Claw and Frostguard startup histories, plus the Three Sisters Defense Pact event. Azir's descriptor does not depend on that companion, so migration remains gated on the package-scope decision below; this is not evidence that the effect fails to run.

`create_faction_from_template` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/RT_faction_formation.txt:13](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:13>) · [common/decisions/RT_faction_formation.txt:31](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:31>)

### Action 309

3 December asset inventory: Azir's descriptor depends on Runeterra and Quarior, not the separate Freljord companion. Eleven Freljord art paths referenced by local character/idea sources are absent from the Azir → Quarior → Runeterra → base loose-file stack and a hidden, no-ignore search of local repository/Workshop files: `gfx/interface/ideas/idea_AVA_anivia.dds`, `idea_AVA_braum.dds`, `idea_AVA_gragas.dds`, `idea_AVA_nunu_willump.dds`, `idea_FRO_gnar.dds`, `idea_URS_ornn.dds`, `idea_WIN_udyr.dds`; `gfx/leaders/AVA/portrait_AVA_tryndamere.dds`, `gfx/leaders/FRO/portrait_FRO_trundle.dds`, `gfx/leaders/WIN/portrait_WIN_olaf.dds`, `gfx/leaders/WIN/portrait_WIN_udyr.dds`. Their art remains unresolved when the optional companion is not loaded; native fallback and final packaging remain unverified.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 310

Static restore check confirms the local FRT Trundle and NBC Tryndamere definitions match inspected companion roles, starting-history recruits and portrait files; combined-load behavior and native display remain unverified.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 311

Author decision recorded 15 December — expanded Freljord is integrated into local Azir alongside split Ionia. Use Workshop Runeterra plus local Azir and optional Radio. See Planner.md lines 5–7.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 312

Verify integrated Freljord tree selection, startup factions and the Three Sisters Defense Pact in the current local Azir build. The separate Quarior patch stays disabled.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 313

Review integrated faction members, templates, rules, goals, localization, icons and formation paths against current effective source, then verify formation and membership in game.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 314

Companion history creates the faction at startup with AVA, STP, NBC, MGT and RSW.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 315

Verify all five countries exist in the combined load order and join the same faction.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 316

Replace the deprecated faction creation effect if this companion route is retained; check its icon, rules, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 317

Companion history creates the faction at startup with WIN, URS, BKT and FOC.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 318

Verify all four countries exist in the combined load order and join the same faction.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 319

Replace the deprecated faction creation effect if this companion route is retained; check its icon, rules, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 320

Companion history creates the faction at startup with FRO, ICC, DAV and FRT.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 321

Verify all four countries exist in the combined load order and join the same faction.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 322

Replace the deprecated faction creation effect if this companion route is retained; check its icon, rules, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 323

Companion event/on-action source conditionally creates this faction when a signatory is attacked by an outsider and Avarosa accepts the defense call; its localized faction name resolves.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 324

Play the defensive-call route, including an existing Avarosan faction and signatories in other factions; verify event eligibility, pact membership, refusal consequences, war entry, save/reload and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 325

Replace deprecated faction creation if the companion route is retained; verify faction rules, icon and AI behavior.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Source or scope review remains outstanding

### Action 326

The companion mod localizes `faction_name_URS_1`, but the current source search found no creation caller. Decide whether this is an intended fourth faction or an unused name key before implementing it.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

## Demacia, Noxus and the Mage Rebellion

### Action 327

Rechecked 2 December across local, Runeterra, Quarior and base-game focus sources: the shared library defines 27 focuses, but the DEM and MRE trees each link only `DEM_a_demacian_military`, `DEM_growth_of_the_old_city` and `MRE_forallmages`. The other 24, including `DEM_secure_rijenland` and `DEM_tried_and_tested`, have no tree reference.

Focus `DEM_a_demacian_military` exists in effective source; Focus `DEM_growth_of_the_old_city` exists in effective source; Focus `MRE_forallmages` exists in effective source; Focus `DEM_secure_rijenland` exists in effective source; Focus `DEM_tried_and_tested` exists in effective source; `DEM_a_demacian_military` has 8 indexed source occurrences (index capped at eight); `DEM_growth_of_the_old_city` has 8 indexed source occurrences (index capped at eight); `MRE_forallmages` has 8 indexed source occurrences (index capped at eight); `DEM_secure_rijenland` has 3 indexed source occurrences (index capped at eight); `DEM_tried_and_tested` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM_MRE_shared_focus_tree.txt:468](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:468>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:4>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:1063](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:1063>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:851](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:851>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:889](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:889>) · [common/national_focus/DEM.txt:6](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:6>) · [common/national_focus/DEM.txt:36](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:36>) · [common/national_focus/DEM.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:7>) · [common/national_focus/DEM.txt:26](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:26>) · [common/national_focus/DEM.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:8>) · [common/national_focus/DEM.txt:910](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:910>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:852](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:852>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:894](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:894>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:890](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:890>)

### Action 328

Author decision: assign the disconnected focuses to the DEM tree, the MRE tree, both or neither, and settle their route placement before importing them. `DEM_secure_rijenland` also requires mutually exclusive choices from both preparation tiers; repair its gate only if its inclusion is approved. Planner.md directs that disconnected focuses not be imported automatically.

Focus `DEM_secure_rijenland` exists in effective source; `DEM_secure_rijenland` has 3 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/DEM_MRE_shared_focus_tree.txt:851](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:851>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:852](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:852>) · [common/national_focus/DEM_MRE_shared_focus_tree.txt:894](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM_MRE_shared_focus_tree.txt:894>)

### Action 329

The Demacian League and Silver Veil Concord use local templates, separate icon bindings and faction goals.

DEM has 25 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>)

### Action 330

Re-ran the current Demacia overlay checker on 3 December: 68 focuses compare against the installed Quarior source, allowing the exact `DEM_peace_keeper_of_western_valoran` alternative-prerequisite form and documented tooltip differences; zero overlay/localization failures. The checker now expects the supported flat alternatives in one group instead of the earlier nested `OR` wrapper. Effective load order and native focus resolution remain unverified. Current rerun — six inherited focus differences now fail the checker. Review them against author-approved changes before updating the checker or source. See current-checks.json.

Focus `DEM_peace_keeper_of_western_valoran` exists in effective source; DEM has 25 opening owner assignments and 1 tree selector candidates; `DEM_peace_keeper_of_western_valoran` has 1 indexed source occurrences (index capped at eight); `OR` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/national_focus/DEM.txt:142](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:142>) · [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>) · [common/national_focus/DEM.txt:143](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:143>) · [common/abilities/CHI_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:15>) · [common/abilities/JAP_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/JAP_abilities.txt:15>)

### Action 331

Peace Keeper of Western Valoran now follows either mutually exclusive alliance route; its guarantee targets and invitation behavior are unchanged. Author decisions on membership remain open.

DEM has 25 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>)

### Action 332

Source trace rechecked 3 December: `DEM_fordemacia` is gated by `always = no` and has no completion reward, but the four local Demacia civil-war setup paths call `DEM_MRE_civil_war_setup`, whose Quarior definition completes this focus as a zero-reward transition. The focus's bypass rules and downstream war/recovery focuses remain intact. Four focused assertions pass; native completion, bypass behavior, effective scripted-effect loading and descendant availability remain unverified.

Focus `DEM_fordemacia` exists in effective source; DEM has 25 opening owner assignments and 1 tree selector candidates; `DEM_fordemacia` has 8 indexed source occurrences (index capped at eight); `DEM_MRE_civil_war_setup` has 5 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:882](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:882>) · [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>) · [common/bookmarks/990.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:22>) · [common/bookmarks/990.txt:240](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:240>) · [common/scripted_effects/runeterra-DEM_scripted_effects.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/runeterra-DEM_scripted_effects.txt:2>) · [events/Demacia.txt:874](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Demacia.txt:874>)

### Action 333

User-run DEM/MRE transition check (fresh-start preview rechecked 3 December: `-start_tag=DEM`): launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country DEM`. Follow a conflict outcome that calls `DEM_MRE_civil_war_setup`; confirm the focus completes after setup despite `always = no`, then check the next eligible Demacian conflict focus and save/reload with the route active. Exercise a separate Sylas/MRE bypass outcome if the campaign permits; inspect `error.log`. No game was launched here.

DEM has 25 opening owner assignments and 1 tree selector candidates; `DEM_MRE_civil_war_setup` has 5 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>) · [common/scripted_effects/runeterra-DEM_scripted_effects.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/runeterra-DEM_scripted_effects.txt:2>) · [events/Demacia.txt:874](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/Demacia.txt:874>)

### Action 334

Decide which eligible countries should be invited to each alliance; current focus routes invite only PLY or ARB.

DEM has 25 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>)

### Action 335

Verified the Silver Veil manifest's localized name/description keys and both Demacian faction names in the active Quarior localization layer.

DEM has 25 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>)

### Action 336

Source repair, 3 December: PT-046's merged-playset log reported that the Concord's `joining_rule_non_mages` and `dismissal_rule_ideology_mages` defaults matched no rule group. Their rule definitions exist in Runeterra, but the corresponding ideology groups omitted them. Azir now declares those two groups with all existing choices retained plus the mage-specific rules; it also removes its duplicate `joining_rule_same_ideology` default from the Demacian League while retaining that lower-layer default. Ten focused source assertions pass. A fresh native run must still confirm rule-group resolution and how many duplicate-default warnings remain from the lower layers.

DEM has 25 opening owner assignments and 1 tree selector candidates; `joining_rule_non_mages` has 3 indexed source occurrences (index capped at eight); `dismissal_rule_ideology_mages` has 3 indexed source occurrences (index capped at eight); `joining_rule_same_ideology` has 7 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>) · [common/factions/rules/groups/runeterra_demacia_rule_groups.txt:14](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/rules/groups/runeterra_demacia_rule_groups.txt:14>) · [common/factions/rules/joining_rules.txt:92](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/rules/joining_rules.txt:92>) · [common/factions/rules/dismissal_rules.txt:90](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/rules/dismissal_rules.txt:90>) · [common/factions/rules/groups/runeterra_demacia_rule_groups.txt:25](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/rules/groups/runeterra_demacia_rule_groups.txt:25>) · [common/factions/rules/groups/rule_groups.txt:23](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/rules/groups/rule_groups.txt:23>) · [common/factions/rules/groups/runeterra_demacia_rule_groups.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/rules/groups/runeterra_demacia_rule_groups.txt:8>)

### Action 337

In the merged Runeterra + Quarior + Azir playset, play both alliance routes and `generic.5` acceptance; verify the created faction uses the authored template name, logo, rules and goals despite the lower-layer Runeterra focus copies retaining legacy `create_faction` calls. Check Concord dismissal behavior and whether the missing-rule-group warnings are gone; inspect any remaining duplicate-default warning, then save/reload once with each faction active.

DEM has 25 opening owner assignments and 1 tree selector candidates; `generic.5` has 7 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>) · [common/national_focus/DEM.txt:131](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:131>) · [common/national_focus/DEM.txt:212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:212>)

### Action 338

Verify faction creation, invite timing, AI responses and multiplayer.

DEM has 25 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/DEM - Demacia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/DEM - Demacia.txt:1>)

### Action 339

Template-backed Noxian Federation, startup formation, BLZ membership, localization, goals and icon registrations exist. Focused 3 December static check passes 10/10 for startup/template wiring, authored membership rules, all three uniquely defined and localized goals, name localization, main/mini sprite registrations and both registered DDS headers; runtime faction display remains open.

NOX has 41 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 340

Author decision, asked 3 December 2026: choose Noxian Federation membership. Current source adds only BLZ at startup; DEL, TRS, UZR and WAR already begin as Noxian subjects, and NIO becomes a subject later. Recommended: admit the four current subjects at startup and add NIO only after it becomes a subject. Alternatives: keep BLZ as the only member, or add only BLZ plus subject NIO later. No membership change until this player-facing scope is chosen.

NOX has 41 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 341

Add interaction paths for newly conquered/puppeted countries, member departure or faction breakup if those are part of the design.

NOX has 41 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 342

If the cross-country route is approved, define Noxus's response path; current NOX source has no matching Xerath alliance/betrayal event or focus route.

NOX has 41 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 343

Source presence rechecked 18 December — `common/national_focus/NOX_noxus_focus.txt` provides a dedicated NOX tree with an `original_tag = NOX` selector. Planner records its 8 December implementation.

NOX has 41 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/NOX_noxus_focus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/NOX_noxus_focus.txt:1>) · [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 344

Verify the NOX selector, focus progression, Trifarix milestones, rewards and AI in a fresh integrated 990 campaign.

NOX has 41 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 345

Check the new-990 faction screen, membership, icon, rules and `error.log`.

NOX has 41 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/NOX - Noxus.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NOX - Noxus.txt:1>)

### Action 346

MRE can form its own alliance after the friendly mage-government route.

MRE has 0 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>)

### Action 347

Re-ran 3 December: `python -B tools/check_mre_focus_overlay.py` confirms the local Mage Rebellion tree matches the installed Quarior `MRE.txt` except the intentional Wisteria feedback target `DEM_wisteria_unavailable_tt`; native focus and event availability remain unverified.

MRE has 0 opening owner assignments and 1 tree selector candidates; `DEM_wisteria_unavailable_tt` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>) · [common/national_focus/DEM.txt:1601](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:1601>) · [common/national_focus/MRE.txt:1072](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1072>)

### Action 348

Rechecked 3 December: the friendly-mage setup flag is a gate, not the country-creation effect by itself. It unlocks MRE's Mage Alliance category; if the flag persists through `MRE_we_stand_united` while DEM exists, that focus runs the TRB transfer branch for states 226/228, equipment, characters, and the DEM puppet relationship. TRB is registered by the active Runeterra layer and has a Quarior country history. This source chain explains the dependency description's later Terbisa outcome; it does not prove that the engine creates/transfers TRB successfully or that the faction UI works.

Focus `MRE_we_stand_united` exists in effective source; MRE has 0 opening owner assignments and 1 tree selector candidates; `MRE_we_stand_united` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/MRE.txt:1373](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1373>) · [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>) · [common/national_focus/DEM.txt:3212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:3212>) · [common/national_focus/MRE.txt:1374](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1374>)

### Action 349

Rechecked 3 December: `MRE_bring_the_fight_to_garen` and `MRE_confront_the_prince` bypass when Garen/Jarvan are held by another country or are resigned in Demacia, but their gates do not cover a character with no holder. Completing the focuses dispatches `magerebellion.18`/`.19`; the inherited Runeterra and Quarior event definitions contain the confrontation choices without a presence check. The Garen kill option sets the `garenDead` global flag and removes three MRE ideas, while both Jarvan options dispatch a Demacian response. See [the character-catalog finding](<../Runeterra%20Character%20Catalog.md#ixtal-comparison-animation-links-and-absent-confrontations--29-november-2026>). Native behavior has not been tested.

Focus `MRE_bring_the_fight_to_garen` exists in effective source; Focus `MRE_confront_the_prince` exists in effective source; MRE has 0 opening owner assignments and 1 tree selector candidates; `MRE_bring_the_fight_to_garen` has 7 indexed source occurrences (index capped at eight); `MRE_confront_the_prince` has 5 indexed source occurrences (index capped at eight); `magerebellion.18` has 2 indexed source occurrences (index capped at eight); `garenDead` has 6 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/MRE.txt:824](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:824>) · [common/national_focus/MRE.txt:1079](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1079>) · [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>) · [common/national_focus/MRE.txt:825](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:825>) · [common/national_focus/MRE.txt:883](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:883>) · [common/national_focus/MRE.txt:1080](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1080>) · [common/national_focus/MRE.txt:1138](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:1138>) · [common/national_focus/MRE.txt:870](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/MRE.txt:870>) · [events/MageRebellion.txt:66](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/MageRebellion.txt:66>) · [common/characters/DEM.txt:495](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/DEM.txt:495>) · [common/decisions/DEM_champion_units.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/DEM_champion_units.txt:8>)

### Action 350

Author decision: when Garen or Jarvan has no holder, should the confrontation focus bypass into the following route, present a different outcome, or remain available only when the character is present? Keep the current events and focus rewards until that player-facing result is decided.

MRE has 0 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>)

### Action 351

After shared-focus scope is approved, play the assigned Rijenland route and verify its prerequisite choices and RIJ puppet war goal.

MRE has 0 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>)

### Action 352

User-run MRE route check (fresh-start preview rechecked 3 December: `-start_tag=MRE`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country MRE`. Play the friendly-government route and faction formation; check invite acceptance and faction goals.

MRE has 0 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>)

### Action 353

Check the Demacian Concord interaction and mage-government dismissal behavior.

MRE has 0 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>)

### Action 354

Verify AI, save/reload and multiplayer.

MRE has 0 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/MRE - Mage Rebellion.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/MRE - Mage Rebellion.txt:1>)

## Ionia

### Action 355

Ionia regional focus and provincial political content exists.

ION has 19 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 356

Fresh Navori split-start source trace, rechecked 3 December: the ION country history sets `ION_navori_province`; startup loads `ION_navori_focus` for that flag and loads `ION_council_focus` only when the flag is absent. The Navori tree defines seven unique focuses with eight resolving prerequisite references and all 14 English title/description keys. It shares `ION_provinces_joint_root`. This verifies the scripted branch and source links; native tree selection remains open below.

Focus `ION_provinces_joint_root` exists in effective source; ION has 19 opening owner assignments and 2 tree selector candidates; `ION_navori_province` has 8 indexed source occurrences (index capped at eight); `ION_navori_focus` has 3 indexed source occurrences (index capped at eight); `ION_council_focus` has 3 indexed source occurrences (index capped at eight); `ION_provinces_joint_root` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/ION_provincial_990.txt:761](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:761>) · [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>) · [common/decisions/categories/ION_story_990.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/ION_story_990.txt:7>) · [common/national_focus/ION_provincial_990.txt:9](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:9>) · [common/national_focus/ION_provincial_990.txt:6](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:6>) · [common/on_actions/ION_coastal_watch.txt:9](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/ION_coastal_watch.txt:9>) · [common/national_focus/ION_provincial_990.txt:1997](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1997>) · [common/on_actions/ION_coastal_watch.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/ION_coastal_watch.txt:22>) · [common/national_focus/BHL_province_focus.txt:10](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/BHL_province_focus.txt:10>) · [common/national_focus/HJO_provincial_990.txt:10](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/HJO_provincial_990.txt:10>)

### Action 357

Explicit tree-inclusion trace: the legacy `ION_council_focus` imports only the entry focuses `ION_orders_groves_hear_the_orders`, `ION_orders_groves_hear_the_groves` and `ION_spirit_road_open_the_waystations` from those shared libraries; their authored downstream focuses are not individually imported. The constitution library has no explicit import in the checked ION tree. This inventory concerns the legacy council tree, not the fresh Navori split start. It verifies selectors only, not whether all authored designs are intended to ship.

Focus `ION_orders_groves_hear_the_orders` exists in effective source; Focus `ION_orders_groves_hear_the_groves` exists in effective source; Focus `ION_spirit_road_open_the_waystations` exists in effective source; ION has 19 opening owner assignments and 2 tree selector candidates; `ION_council_focus` has 3 indexed source occurrences (index capped at eight); `ION_orders_groves_hear_the_orders` has 4 indexed source occurrences (index capped at eight); `ION_orders_groves_hear_the_groves` has 4 indexed source occurrences (index capped at eight); `ION_spirit_road_open_the_waystations` has 5 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/ION_provincial_990.txt:1792](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1792>) · [common/national_focus/ION_provincial_990.txt:1905](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1905>) · [common/national_focus/ION_provincial_990.txt:1224](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1224>) · [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>) · [common/national_focus/ION_provincial_990.txt:1997](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1997>) · [common/on_actions/ION_coastal_watch.txt:22](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/ION_coastal_watch.txt:22>) · [common/national_focus/ION_provincial_990.txt:1793](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1793>) · [common/national_focus/ION_provincial_990.txt:1815](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1815>) · [common/national_focus/ION_provincial_990.txt:1906](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1906>) · [common/national_focus/ION_provincial_990.txt:1928](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1928>) · [common/decisions/ION_temple_appointments.txt:110](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/ION_temple_appointments.txt:110>) · [common/decisions/categories/ION_spirit_road.txt:3](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/ION_spirit_road.txt:3>)

### Action 358

Author decision: confirm the intended release subset and route placement for the disconnected constitution, Orders of the Grove and Spirit Road focuses. Preserve the approved provincial split, existing opening roots and Wuju ownership decision.

ION has 19 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 359

Exchange School Instructors now follows either mutually exclusive guild-finance or national-yards route. Its experience and one-use infantry-weapons research bonus remain intact; native progression is unverified.

ION has 19 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 360

Source repair, 3 December: restored the two direct alternative focus prerequisites in `ION_exchange_school_instructors`; the nested `OR` wrapper had made the disconnected constitution library fail parsing at its reward and AI fields. Focused brace and prerequisite assertions pass. The focus remains unimported, so this repairs source syntax without changing the open release-subset decision. Fresh native parser confirmation is still required.

Focus `ION_exchange_school_instructors` exists in effective source; ION has 19 opening owner assignments and 2 tree selector candidates; `ION_exchange_school_instructors` has 3 indexed source occurrences (index capped at eight); `OR` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/ION_provincial_990.txt:1750](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1750>) · [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>) · [common/national_focus/ION_provincial_990.txt:1751](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1751>) · [common/national_focus/ION_provincial_990.txt:1759](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ION_provincial_990.txt:1759>) · [common/abilities/CHI_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:15>) · [common/abilities/JAP_abilities.txt:15](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/JAP_abilities.txt:15>)

### Action 361

Source trace confirms the Wuju restoration option is gated to original-tag ION and requires ION to own/control state 67; the 990 state history assigns Wuju to BHL. The Navori tree can still reach the focus event, but its Wuju-specific restoration option is unavailable at the fresh split. No parallel Wuju-school restoration focus exists in Bahrl's tree.

ION has 19 opening owner assignments and 2 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 362

Static source trace: provincial invitations enforce matching charter, sovereignty, peace and valid faction-leader/member conditions, then form the charter-specific compact or admit the province and resolve the shared-root callback. Champion Accord requests, recalls, union transfers, foreign-annex refuge and wartime returns all connect to the shared `set_nationality` effects; static source-anchor audit passed. Event timing, annex visibility, AI choices and save/reload behavior remain unverified in-game.

ION has 19 opening owner assignments and 2 tree selector candidates; `set_nationality` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>) · [common/decisions/useful-events-quarior_decisions.txt:27](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/useful-events-quarior_decisions.txt:27>) · [common/national_focus/DEM.txt:1569](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:1569>)

### Action 363

Rechecked 3 December: Ionia's provincial-joint, champion-accord and Bahrl event chains contain 23 local event definitions and 58 `country_event` calls; every call resolves and each definition has a caller. All 69 referenced English title, description and option keys exist. This verifies event and localization links only; transfer timing, outcomes, AI and save/reload remain unverified.

ION has 19 opening owner assignments and 2 tree selector candidates; `country_event` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>) · [common/bop/ITA.txt:63](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bop/ITA.txt:63>) · [common/bop/ITA.txt:94](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bop/ITA.txt:94>)

### Action 364

Author decision: should this remain a later ION recovery route after Wuju changes hands, or should the new Bahrl owner have a local school-restoration route? Preserve the current gate until the intended 990 player experience is settled.

ION has 19 opening owner assignments and 2 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 365

Check ION tree selection, country flags, leader/character availability, focus unlocks and event destinations in game.

ION has 19 opening owner assignments and 2 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 366

Play one inter-province champion transfer in both directions; save/reload while pending.

NIO has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NIO - Noxian Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NIO - Noxian Ionia.txt:1>)

### Action 367

Check faction behavior when NIO becomes a Noxian subject.

ION has 19 opening owner assignments and 2 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 368

Verify AI and multiplayer event scopes.

ION has 19 opening owner assignments and 2 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ION - Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ION - Ionia.txt:1>)

### Action 369

NIO political tree and country history exist.

NIO has 3 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/NIO - Noxian Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NIO - Noxian Ionia.txt:1>)

### Action 370

Source repair, 3 December: PT-046 reported `recruit_character` in `common/on_actions/NIO_startup.txt`. The 990 country history already recruits `NIO_kalan`; the character's advisor hire remains gated on NIO owning and controlling Fae'lor (state 69). Removed the redundant startup recruitment while preserving Noxian subject initialization and the advisor's state gate. Focused source assertions pass; native availability confirmation remains part of the fresh NIO run below.

NIO has 3 opening owner assignments and 1 tree selector candidates; `recruit_character` has 8 indexed source occurrences (index capped at eight); `NIO_kalan` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/on_actions/NIO_startup.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/on_actions/NIO_startup.txt:1>) · [history/countries/NIO - Noxian Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NIO - Noxian Ionia.txt:1>) · [common/national_focus/ZAU_focus.txt:205](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ZAU_focus.txt:205>) · [common/scripted_effects/azir_kaisa_hiring.txt:93](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/azir_kaisa_hiring.txt:93>) · [common/characters/NIO_characters.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/NIO_characters.txt:2>) · [common/characters/NIO_characters.txt:7](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/NIO_characters.txt:7>)

### Action 371

User-run NIO start check (fresh-start preview rechecked 3 December: `-start_tag=NIO`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country NIO`. Check NIO tree selection, country flags, leader/character availability, focus unlocks and event destinations.

NIO has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NIO - Noxian Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NIO - Noxian Ionia.txt:1>)

### Action 372

Play one inter-province champion transfer in both directions; save/reload while pending.

NIO has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NIO - Noxian Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NIO - Noxian Ionia.txt:1>)

### Action 373

Check Noxian-subject and faction membership behavior, AI and multiplayer scopes.

NIO has 3 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/NIO - Noxian Ionia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/NIO - Noxian Ionia.txt:1>)

## Bilgewater, Piltover and Zaun

### Action 374

Local faction formation for the Free Captains is implemented for an independent, at-peace Bilgewater.

BLG has 10 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>)

### Action 375

Static trace: the decision creates the local PIR template with its three goals, localized faction name, registered main/miniature sprites and present DDS files. Starting history recruits Rafen, Graves and Twisted Fate, creates four legacy Captain Fortune country-leader roles by ideology, and does not recruit Gangplank or Illaoi. A 3 December search across local, Runeterra and Quarior common/event/history sources found no other recruitment caller for either character and no grant for `BLG_blessing_of_nagakabouros`; its idea comment and localization describe an unimplemented Buhru consultation. The Noxian startup effect adds BLZ to the Federation, but the Free Captains decision requires BLG to be unaffiliated and at peace; no BLG-specific scripted faction-exit path was found. The user-run route must first test the normal leave-faction action and whether the decision then appears. No BLG-specific outbound invite script was found; native membership remains unverified. The action is named Free Captains while the faction name key says Pirate Alliance, so keep both until the intended display is confirmed.

BLG has 10 opening owner assignments and 0 tree selector candidates; `BLG_blessing_of_nagakabouros` has 1 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>) · [common/ideas/BLG_bilgewater.txt:92](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/BLG_bilgewater.txt:92>)

### Action 376

Author decision: settle how Illaoi's role is divided between Bilgewater and the requested separate Buhru campaign. The current definition is a BLG advisor, but no local, Runeterra or Quarior source recruits her or calls `BLG_blessing_of_nagakabouros`; do not change her nationality or add a BLG consultation consequence before the Buhru scope is settled.

BLG has 10 opening owner assignments and 0 tree selector candidates; `BLG_blessing_of_nagakabouros` has 1 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>) · [common/ideas/BLG_bilgewater.txt:92](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/BLG_bilgewater.txt:92>)

### Action 377

Author decision: should the faction itself display “Free Captains” or “Pirate Alliance”? The category/action use the former and the current faction-name key uses the latter; preserve the current name until intent is confirmed.

BLG has 10 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>)

### Action 378

User-run BLG faction check (fresh-start preview rechecked 3 December: `-start_tag=BLG`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country BLG`. Confirm BLG starts in the Noxian Federation; test whether the normal diplomacy action can leave it while eligible, then confirm **Convene the Free Captains** appears only while BLG is unaffiliated and at peace. Form the faction and test an invitation, icon, goals, displayed name and war/peace gates. If BLG cannot leave through the normal route, record that route as blocked for author review; do not change the startup membership or add an exit effect speculatively.

BLG has 10 opening owner assignments and 0 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>)

### Action 379

Check Bilgewater characters, focus/decision availability and state ownership in the new 990 start.

BLG has 10 opening owner assignments and 0 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>)

### Action 380

Verify AI and multiplayer.

BLG has 10 opening owner assignments and 0 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>)

### Action 381

Launcher preview on 2 December with `-Mode Fresh -Country BLG` returns `-start_tag=BLG`; this is a preview, not a game launch.

BLG has 10 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/BLG - Bilgewater.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/BLG - Bilgewater.txt:1>)

### Action 382

Reconciled the 2 December playable-country request with the current source and the [990 campaign draft](<../Bilgewater%20and%20Buhru%20Campaign%20-%20990.md>): a distinct independent start is recommended in the draft, with the map border, opening and government left to the 990 adaptation. The current load order has no independent Buhru tag, country history, OOB or focus tree. BLG owns and cores states 11–20; its history creates four legacy Captain Fortune country-leader roles by ideology and recruits Rafen, Graves and Twisted Fate. Illaoi is defined as a BLG advisor, not recruited at start. The `BHU` tag in `common/country_tags/00_countries.txt` is already registered to Bhutan, so it is not available as a Buhru tag. The draft's state 12 is only a map candidate, not an approved transfer.

`BHU` has 8 indexed source occurrences (index capped at eight)

Author decision or approval remains required under the recorded action

Sources: [common/country_tags/00_countries.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/00_countries.txt:1>) · [common/country_tags/00_countries.txt:34](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/00_countries.txt:34>) · [common/decisions/categories/00_decision_categories.txt:280](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/categories/00_decision_categories.txt:280>)

### Action 383

Author decision: approve or revise the draft's separate selectable Buhru start, its tag, homeland footprint and opening-history divergence before changing registration, ownership, cores, OOB or the shared BLG/Buhru opening. The source draft keeps state 12 provisional and requires preserving port, supply, strait, unit-spawn and population balance. Existing proposals are in [the events and decisions draft](<../Bilgewater%20and%20Buhru%20-%20Events%20and%20Decisions.md>) and [the source and art ledger](<../Bilgewater%20and%20Buhru%20-%20Source%20and%20Art%20Ledger.md>); neither constitutes implementation approval.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 384

After the country boundary is approved, implement its registration, start history/OOB, Illaoi and local roles, focus/decision routes and consenting cross-country incidents; statically verify map links, callers, recipient scopes, localization, AI and fallback behavior.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 385

User-run verification after implementation: fresh 990 Buhru and Bilgewater starts, each opening choice, refusal/acceptance of aid, the shared Harrowing incident, save/reload and two-player response/timeout behavior. Confirm each country keeps its own choices and one shared resolution.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 386

Piltover focus and the Piltover–Zaun crossing/agreement systems are implemented; a detailed playtest checklist exists.

PLT has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 387

PT-052 startup, 3 December: fresh PLT reached 990.01.01.12 on the regular five-mod Runeterra stack. Startup had no `Undefined GUI_TYPE` or `countrytechtreeview` errors. Its log recorded 92 history `set_technology: Invalid tech` entries and 13 missing-texture warnings; the latter identified the orphan sprite registrations removed above. Both findings remain pending a new native startup after the cleanup.

PLT has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 388

Hextech Drake Field Trials now accepts either mutually exclusive Academy licensing route (Open Patents or Ferros Concession) after the shipping ledger; the Ixtal/peace/technology gates and route reward are unchanged. Static reachability passes; native availability remains unverified.

PLT has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 389

Rechecked 3 December: `PIL_hextech_drake_field_trials` calls its defined route-grant effect, which sets the Hextech route/doctrine flags, grants the flight technology and prepares the drake roost. Repository validation reports no PIL findings; in-game focus availability and reward timing remain unverified.

Focus `PIL_hextech_drake_field_trials` exists in effective source; PLT has 4 opening owner assignments and 1 tree selector candidates; `PIL_hextech_drake_field_trials` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/PIL_focus.txt:310](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/PIL_focus.txt:310>) · [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>) · [common/bookmarks/990.txt:207](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:207>) · [common/bookmarks/990.txt:384](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:384>)

### Action 390

Rechecked 3 December: the crossing/bridge event graph has eight definitions, 18 calls and 26 English keys with no unresolved links. Six source assertions confirm mutual concession gates, both focus/state-owner requirements for reopening, removal of temporary reservations, the opposing concession gate for betrayal, both-coercive disruption, and attacker/victim 120-day priority plus 20-PP/90-day response. The reopened freight trigger also requires both cities present and at peace, with state 52 owned/controlled by PLT and state 50 by ZAU; weekly country updates add or remove each city's matching freight spirit. Runtime timing and multiplayer outcomes remain open.

PLT has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 391

Rechecked the Piltover regional agreements on 3 December against the current integrated source: `dlc_load.json` enables Runeterra → Quarior → Azir → Generic → Radio; Azir declares Runeterra and Quarior dependencies, and Quarior replaces `history/states`. Lower Landing (55) is owned/coreed by ZAU in Quarior; Western Coast (118) is owned/coreed by CRY in the current Azir override, matching the live site/control triggers. The Ixtal survey and Crystal Scar registry are gated by their live site/control and peace triggers; their 45-day study decisions cancel when those conditions fail and award the one-use 30% technology bonus only if the agreement is still live on completion. Counterpart withdrawal clears the agreement and active study. These routes have no persistent service spirit; native interruption, reload and recipient behavior remain open.

PLT has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 392

3 December source repair after PT-046: the four generic Piltover/Zaun institution advisors are now recruited in the current PLT/ZAU history overrides. Removed their four runtime `recruit_character` calls from the policy decisions. Their existing scripted visibility/availability gates still require the matching policy and route conditions; repeal/wind-down still removes their advisor-role ideas. Static assertions confirm one history appointment per advisor, no remaining runtime recruitment for these four IDs, and the decision rewards and gates remain intact. Renata's separate focus recruitment/promotion remains untouched because moving her to the opening roster could expose her leadership role before the narrative focus; that one engine warning remains for native verification.

PLT has 4 opening owner assignments and 1 tree selector candidates; `recruit_character` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>) · [common/national_focus/ZAU_focus.txt:205](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ZAU_focus.txt:205>) · [common/scripted_effects/azir_kaisa_hiring.txt:93](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/azir_kaisa_hiring.txt:93>)

### Action 393

User-run PLT route check (fresh-start preview rechecked 3 December: `-start_tag=PLT`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country PLT`. Follow `documentation/PIL and ZAU Crossing Crisis.md` and the Zaun checklist, including all declaration pairs and agreement cases. Complete the shipping ledger, choose Open Patents or Ferros Concession, verify Hextech Drake Field Trials appears and grants its route, and enact Public Licensing/Ferros Concession in separate campaigns. Confirm each matching advisor stays hidden before enactment, becomes visible/available after its live policy gate, and leaves office when that policy is repealed.

PLT has 4 opening owner assignments and 1 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 394

Verify mission cancellation, timers, ownership/control checks, save/reload and AI responses.

PLT has 4 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 395

Play the agreements with a second player and check both sides' outcomes.

PLT has 4 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/PLT - Piltover.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/PLT - Piltover.txt:1>)

### Action 396

Ward Compact, Glasc Directorate and Firelight Emergency Federation systems have detailed user-run test steps.

ZAU has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>)

### Action 397

Rechecked 3 December: `ZAU_chemtech_drake_field_trials` calls its defined route-grant effect, which sets the Chemtech route/doctrine flags, grants the flight technology and prepares the drake roost. Repository validation reports no ZAU findings; in-game focus availability and reward timing remain unverified.

Focus `ZAU_chemtech_drake_field_trials` exists in effective source; ZAU has 4 opening owner assignments and 1 tree selector candidates; `ZAU_chemtech_drake_field_trials` has 3 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/ZAU_focus.txt:316](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ZAU_focus.txt:316>) · [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>) · [common/bookmarks/990.txt:214](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:214>) · [common/bookmarks/990.txt:391](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/bookmarks/990.txt:391>)

### Action 398

Static Kai'Sa check confirms her portrait/event-sprite references, DDS headers, startup and guarded recruitment across three callers; event execution, exclusivity, role restoration and rendering remain unverified.

ZAU has 4 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>)

### Action 399

Re-ran 11 focused source assertions on 3 December across the regional-agreement lifecycle and installed vanilla idea cancellation reference: both Ixtal and Crystal Scar filtration spirits already declare `cancel` conditions using their complete `*_filters_live` triggers, and the daily updater restores a missing spirit when the fulfilled agreement becomes live again. Contract-backed credit refresh uses the same live-filter triggers. Explicit withdrawal clears the agreement and spirit. Static source checks pass; native cancellation timing, interruption/recovery, save/reload and multiplayer behavior remain open.

ZAU has 4 opening owner assignments and 1 tree selector candidates; `cancel` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>) · [common/factions/goals/faction_goals_long_term.txt:603](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/goals/faction_goals_long_term.txt:603>) · [common/factions/goals/faction_goals_medium_term.txt:41](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/goals/faction_goals_medium_term.txt:41>)

### Action 400

User-run ZAU route check (fresh-start preview rechecked 3 December: `-start_tag=ZAU`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country ZAU`. Complete each route in `documentation/ZAU 990 Playtest Checklist.md`, including the Chemtech Drake Field Trials focus and its flags, flight technology and roost reward. Confirm the Ward Engineer Delegation is hidden until Local Purchasing is enacted, then leaves office when that policy is renegotiated. On the Glasc route, confirm Renata becomes country leader only after her focus; confirm the Glasc Purchasing Office is hidden until Exclusive Purchasing is enacted, then leaves office during wind-down.

ZAU has 4 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>)

### Action 401

Exercise the regional-offer matrix: expiry/resend, parallel offers, withdrawal, occupation/ownership changes, war, AI and save/reload.

ZAU has 4 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>)

### Action 402

Confirm the expected focus, spirit, advisor, balance-of-power, mission and equipment effects in game.

ZAU has 4 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>)

### Action 403

Run cooperative and betrayal branches with a second player.

ZAU has 4 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/ZAU - Zaun.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ZAU - Zaun.txt:1>)

## Crystal Scar

### Action 404

Dedicated focus tree and local industrial/economic content exist.

CRY has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/CRY - CrystalScar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/CRY - CrystalScar.txt:1>)

### Action 405

Author direction is resolved and the 18-focus Ferros-mining-colony tree is implemented. Rechecked 3 December: focus IDs, prerequisites/exclusions, positions, localization, all 17 icon registrations and their local or installed-game DDS textures resolve; state 118 and harbor province 8868 exist; the repository validator reports no CRY findings. The mine, trade and colony rewards have source definitions; see [the CRY direction and implementation record](<../CRY%20Focus%20Tree%20Direction.md>). Native progression and reward execution remain unverified below.

CRY has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/CRY - CrystalScar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/CRY - CrystalScar.txt:1>)

### Action 406

Static CRY-PLT-ZAU interaction trace, 3 December: focused assertions pass 12/12. The two offers use separate pending/agreement flags and do not cross-gate each other. Both require state 118 to remain owned and controlled by CRY; Zaun also requires state 55 secure for ZAU and peace. Piltover expires pending/custody flags at 30 days and clears them on response; Zaun expires its pending flag at 30 days, keeps the reply popup open to day 31, then clears its callback state, with a 35-day resend cooldown. Zaun delivery waits for freight, runs for 90 days, and clears on site loss or wind-down; completed filters cancel when their live conditions fail and return when restored. The existing [cross-city offer matrix](<../ZAU%20990%20Playtest%20Checklist.md>) covers the separate runtime cases.

CRY has 1 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/CRY - CrystalScar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/CRY - CrystalScar.txt:1>)

### Action 407

User-run CRY-PLT-ZAU interaction check: follow the **Independent offers from both cities**, **Late reply and resend**, **Control and peace validation**, and **Save and reload** rows in the [Zaun 990 checklist](<../ZAU%20990%20Playtest%20Checklist.md>). As CRY, accept one city offer and refuse the other, then reverse; repeat with both popups unanswered through expiry. Check control/war changes before response and during delivery, then save/reload pending and active cases. Confirm each sender agreement, shipment and service effects resolve independently.

CRY has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/CRY - CrystalScar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/CRY - CrystalScar.txt:1>)

### Action 408

User-run CRY route check (fresh-start preview rechecked 3 December: `-start_tag=CRY`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country CRY`. Play the Ferros Charter opening and Mine, Trade and Colony branches; test Loyal to the City versus Merchant Autonomy, the three-stage trade-house spirit, Free Port/autonomy, and the factory, infrastructure and harbor rewards in state 118/province 8868. Verify focus availability, state ownership, save/reload, AI and multiplayer.

CRY has 1 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/CRY - CrystalScar.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/CRY - CrystalScar.txt:1>)

## The Void and Icathia

### Action 409

Void tree, faction-related formation logic and the Open University Zilean availability gate exist.

VOI has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 410

Active Void focus idea grants resolve to local definitions (`void_ideas.txt`, `icathian_ideas.txt`, `shurima_ideas.txt`) or vanilla mobilization ideas; the previously flagged `VOI_grand_wizard_council_idea` is defined in `icathian_ideas.txt`.

VOI has 8 opening owner assignments and 1 tree selector candidates; `VOI_grand_wizard_council_idea` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>) · [common/ideas/icathian_ideas.txt:49](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ideas/icathian_ideas.txt:49>) · [common/national_focus/void_focus.txt:1450](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/void_focus.txt:1450>)

### Action 411

Revive the Grand Wizard Council now follows either mutually exclusive containment policy after the existing Resistance gate. The council idea and its postwar protection role resolve; native availability and revolt behavior remain unverified.

VOI has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 412

Rechecked 3 December with `tools/check_icathia_restoration_characters.py`: the university, restoration and muster branches test for living/recruited Zilean in source; native route execution remains unverified.

VOI has 8 opening owner assignments and 1 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 413

Rechecked 3 December with `tools/check_kaisa_recruitment.py`: Kai'Sa startup, guarded recipient recruitment and three caller paths resolve; portrait/event sprite source links and DDS headers pass. PT-046 separately logged the dynamic `recruit_character` at `common/scripted_effects/azir_kaisa_hiring.txt:93`, with the engine warning that it is for game/history startup. The source check does not prove that a live accepted offer adds her to the receiving country's character pool.

VOI has 8 opening owner assignments and 1 tree selector candidates; `recruit_character` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>) · [common/national_focus/ZAU_focus.txt:205](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/ZAU_focus.txt:205>) · [common/scripted_effects/azir_kaisa_hiring.txt:93](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/azir_kaisa_hiring.txt:93>)

### Action 414

User-run Kai'Sa offer check: reach the human Resistance foreign-offer chain, accept the first Shurima offer, and verify Kai'Sa enters Shurima's character pool as an assignable field commander, the intended 125 PP cost is applied, no other country retains a duplicate shared identity, and the offer chain closes. Confirm from a fresh campaign; event execution and role transfer remain unverified.

VOI has 8 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 415

User-run VOI route check (fresh-start preview rechecked 3 December: `-start_tag=VOI`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country VOI`. Play the university gate with Zilean both defined/recruited and unavailable; verify focus reward in normal progression.

VOI has 8 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 416

Play the Icathian Restoration/Mortal Recovery route in the VOI tree with ICA existing and absent; check ownership/cores, Zilean alive/dead, recovery rewards, save/reload and route interaction.

VOI has 8 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 417

Verify the Anti-Void Coalition formation and defensive-only rules with independent countries already at war with VOI.

VOI has 8 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 418

Check the renamed event/decision IDs in a native run, including old-save implications and multiplayer.

VOI has 8 opening owner assignments and 1 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 419

Check Open Void Gate escalation and the Xer'Sai encounter integration with Shurima.

VOI has 8 opening owner assignments and 1 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/VOI - Void.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/VOI - Void.txt:1>)

### Action 420

Correct tag/source trace: Quarior registers `ICA` for Icathia and its country history loads `generic_focus`; `ICC` is Ice Children in the optional Freljord add-on, not Icathia.

ICA has 0 opening owner assignments and 0 tree selector candidates; `ICA` has 8 indexed source occurrences (index capped at eight); `generic_focus` has 8 indexed source occurrences (index capped at eight); `ICC` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ICA - Icathia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ICA - Icathia.txt:1>) · [common/country_tags/000_runeterra-extra-00_countries.txt:6](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/000_runeterra-extra-00_countries.txt:6>) · [common/names/runeterra-00_names.txt:1051](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/names/runeterra-00_names.txt:1051>) · [common/continuous_focus/generic.txt:2](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/continuous_focus/generic.txt:2>) · [common/national_focus/colonize_focus.txt:29](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/colonize_focus.txt:29>) · [common/ai_strategy/default.txt:1773](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/ai_strategy/default.txt:1773>) · [common/country_tags/azir_freljord.txt:8](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/country_tags/azir_freljord.txt:8>)

### Action 421

Current 990 state sources make states 91–98 VOI-owned with ICA cores. ICA history sets capital 93 but defines no starting OOB, recruit or technology; a separate ICA opening army/roster is not established.

ICA has 0 opening owner assignments and 0 tree selector candidates

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [history/countries/ICA - Icathia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ICA - Icathia.txt:1>)

### Action 422

The VOI tree contains Icathian restoration/mortal-recovery focuses. Its restoration effect conditionally handles ICA cores, claims and characters if `country_exists = ICA` is false; Quarior startup also assigns `VOI_Zilean` nationality to ICA and promotes him there. Runtime country existence and transfer behavior remain unverified.

Focus `VOI_Zilean` exists in effective source; ICA has 0 opening owner assignments and 0 tree selector candidates; `VOI_Zilean` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/void_focus.txt:278](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/void_focus.txt:278>) · [history/countries/ICA - Icathia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ICA - Icathia.txt:1>) · [common/characters/VOI_characters.txt:343](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/VOI_characters.txt:343>) · [common/characters/VOI_characters.txt:363](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/characters/VOI_characters.txt:363>)

### Action 423

Author decision: should ICA remain a core-only Icathian nation under VOI, or should it become an independent playable/releasable country with its own start and roster?

ICA has 0 opening owner assignments and 0 tree selector candidates

Author decision or approval remains required under the recorded action

Sources: [history/countries/ICA - Icathia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ICA - Icathia.txt:1>)

### Action 424

If ICA is meant to exist independently in 990, define its owned land, army, character roster and focus tree before changing the current VOI restoration route.

ICA has 0 opening owner assignments and 0 tree selector candidates

Source or scope review remains outstanding

Sources: [history/countries/ICA - Icathia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ICA - Icathia.txt:1>)

### Action 425

Verify Zilean alive/dead handling and the existing-versus-absent ICA restoration cases in a native run; check event order, save/reload and multiplayer.

ICA has 0 opening owner assignments and 0 tree selector candidates

Native or gameplay evidence remains outstanding

Sources: [history/countries/ICA - Icathia.txt:1](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/history/countries/ICA - Icathia.txt:1>)

## Runeterra faction-by-faction checks

### Action 426

Rechecked 3 December against the current local source: all 11 `create_faction_from_template` call sites resolve to one of the nine local template IDs, including both branches of the Ionian joint-response callback. The local `faction_template_DEM_1` and `_2` intentionally override Quarior's matching templates; duplicate generic templates are inherited from Quarior and the base game. This is a source-ID check, not engine creation or load-order behavior proof.

`create_faction_from_template` has 8 indexed source occurrences (index capped at eight); `faction_template_DEM_1` has 2 indexed source occurrences (index capped at eight); `_2` has 2 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/RT_faction_formation.txt:13](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:13>) · [common/decisions/RT_faction_formation.txt:31](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/RT_faction_formation.txt:31>) · [common/factions/templates/runeterra_faction_templates.txt:39](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/factions/templates/runeterra_faction_templates.txt:39>) · [common/national_focus/DEM.txt:195](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:195>) · [common/scripted_effects/rt_faction_portraits.txt:101](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/rt_faction_portraits.txt:101>) · [common/scripted_effects/rt_faction_portraits.txt:217](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/scripted_effects/rt_faction_portraits.txt:217>)

### Action 427

Rechecked 3 December against the current sources: all nine templates contain exactly three goal references (27 references to 24 unique definitions); every goal resolves and every referenced template/goal localization key, manifest and all 16 full/miniature sprite registrations resolve across the active English/interface layers. All 16 full/miniature DDS logo files parse at 200 × 100 and 32 × 32. This verifies source keys and asset headers only; native rendering, faction creation, AI and multiplayer remain open.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 428

Template, goals, manifest, localization and icons exist; startup forms the Federation and adds BLZ.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 429

Federation membership is awaiting the author decision recorded under NOX above; test the initial BLZ-only roster in a fresh start meanwhile.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 430

User-run NOX Federation check (fresh-start preview rechecked 3 December: `-start_tag=NOX`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country NOX`. Verify the startup template forms the Noxian Federation with BLZ as its initial member, and inspect its localized name, icon, goals and rules. Save/reload once and record AI behavior; further invite targets remain subject to the member-scope decision above.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 431

Template, goals, manifest and icon exist; the DEM focus invites PLY.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 432

Decide which other eligible countries should be invited.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 433

Test focus creation, `generic.5` acceptance, rules, AI and multiplayer.

`generic.5` has 7 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/national_focus/DEM.txt:131](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:131>) · [common/national_focus/DEM.txt:212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:212>)

### Action 434

Template, goals, manifest, separate icon and localization exist; the DEM focus invites ARB.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 435

Decide which other eligible countries should be invited.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 436

Test mage-government dismissal, focus creation, `generic.5` acceptance, rules, AI and multiplayer.

`generic.5` has 7 indexed source occurrences (index capped at eight)

Native or gameplay evidence remains outstanding

Sources: [common/national_focus/DEM.txt:131](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:131>) · [common/national_focus/DEM.txt:212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:212>)

### Action 437

MRE formation decision is gated behind the friendly mage-government route and creates the template-backed alliance.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 438

Test route eligibility, faction creation, invite acceptance, goals, rules, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 439

BLG can form the template-backed alliance while independent, at peace and unaffiliated.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 440

Test eligibility, creation, membership/invites, goals, rules, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 441

Source trace rechecked 3 December: the 45-day, 20-PP invite is limited to five eligible Ionian provinces, requires a matching exclusive charter, blocks wartime invitations, and sets a 16-day pending lock on both countries. `ION_provincial_joint.1` runs for the invited province (`ROOT`) with the inviter as `FROM`. On acceptance, the callback returns to `FROM`, creates the defensive or command template from the founder's charter flag, records the founder's admission, adds `ROOT` only through the founder/member gate, and then checks their shared membership before reporting success. Both template names and invitation/result text have English keys. The installed effect reference defines template creation as a direct country-scope effect; no extra country-level permission is required in this callback. Native acceptance, membership, withdrawal, AI and multiplayer remain unverified.

`ION_provincial_joint.1` has 2 indexed source occurrences (index capped at eight); `ROOT` has 8 indexed source occurrences (index capped at eight); `FROM` has 8 indexed source occurrences (index capped at eight); `FROM` has 8 indexed source occurrences (index capped at eight); `ROOT` has 8 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/decisions/ION_provincial_joint_decisions.txt:31](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/decisions/ION_provincial_joint_decisions.txt:31>) · [events/ION_provincial_joint_events.txt:4](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/events/ION_provincial_joint_events.txt:4>) · [common/achievements.txt:328](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:328>) · [common/achievements.txt:332](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/achievements.txt:332>) · [common/abilities/CHI_abilities.txt:39](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:39>) · [common/abilities/CHI_abilities.txt:75](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/abilities/CHI_abilities.txt:75>)

### Action 442

User-run ION defensive compact check (fresh-start preview rechecked 3 December: `-start_tag=ION`): after closing the game, launch with `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country ION`. In one campaign, choose the defensive charter for the founder and an eligible province, then test acceptance; in a second, test refusal. Confirm the founder creates the defensive template, the province joins, and the neighbor-only, no-offensive-war, dismissal and withdrawal rules work. Save/reload once with an invitation pending; check AI and two-player behavior.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 443

Source trace rechecked 3 December: the same callback creates the command template when the founding country has no defensive charter; it grants no additional country-level faction-creation permission. The existing eligibility and membership effects remain subject to native acceptance testing.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 444

User-run ION command compact check (same fresh-start preview and launch command as above): in separate campaigns, choose the command charter for the founder and an eligible province, then test acceptance and refusal. Confirm the founder creates the command template and the correct leader/member flags and callback are set; test the existing faction rules, withdrawal, save/reload, AI and two-player behavior.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Author decision or approval remains required under the recorded action

### Action 445

Rechecked 3 December: the three SHU focus callers (BLG, AUR and NAZ) require the recipient to exist, be unaffiliated and not be at war with SHU; SHU must be unaffiliated or lead this template. Each forms the template if needed and calls `generic.5` only when SHU is the faction leader. The generic acceptance options require both sides to allow faction joining and the applicant to be unaffiliated; its refusal option remains available. The template's name, manifest, icon, three distinct goals, and four membership/dismissal rules resolve in local source. Recipient responses, duplicate delivery, AI and multiplayer remain native checks.

`generic.5` has 7 indexed source occurrences (index capped at eight)

Historical receipt retained; current-source parity requires the evidence listed here

Sources: [common/national_focus/DEM.txt:131](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:131>) · [common/national_focus/DEM.txt:212](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/DEM.txt:212>)

### Action 446

Test each invite route, recipient acceptance, duplicate-invite prevention, membership, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

### Action 447

Template, goals and icons exist; an independent non-VOI country already at war with VOI can form one coalition.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Historical receipt retained; current-source parity requires the evidence listed here

### Action 448

Test eligibility, one-coalition limit, faction rules, member invitations, peace behavior, AI and multiplayer.

The action requires its stated historical, approval or native evidence; this source pass does not close it

Native or gameplay evidence remains outstanding

