# Inherited event dependencies — 18 December 2026

The active playset is Workshop Runeterra plus local Azir. Azir replaces events, so base and DLC event definitions hidden by that replacement cannot resolve these calls. The complete original population of 379 calls is preserved in completion-audit/event-379-baseline.json. Stable per-row keys, source hashes and line checks are recorded in event-379-dispositions.json. There was zero caller-line drift in this pass.

## Confirmed repair

The generic resistance_90 hook in common/resistance_compliance_modifiers/resistance_modifiers.txt:126 queues occupied_countries.2 after one hour. The event definition was hidden by the events replacement. Restored that single exact event block from the installed events/LAR_occupation.txt into events/azir_occupation_uprising.txt. Its original uprising logic and six-infantry resistance template are preserved. The remove_from_allowed_party helper remains inherited because common/scripted_effects is not replaced and its base filename has no local override. The handler declares no further events. Native transfer, political selection, war creation, dynamic-country scope and reload behavior require user-run verification.

## Border-clash decision and repair

The author chose on 18 December to keep clashes dormant and remove only the obsolete China callbacks. Removed the china.14 and china.16 country_event lines from on_border_war_lost. Every other byte of common/on_actions/00_on_actions.txt is preserved, including other border-war effects. The initiation gate can_do_border_clashes still has no literal setter. The exact removed lines and hashes appear in border-callback-removal.json.

## Disposition limits

326 baseline calls have an opening blocker established from country scopes, positive trigger predicates, missing focus conditions or country-specific pulse context. This proves their inspected opening disposition and does not prove permanent impossibility after future country activation. 21 named-script cases lack a retained literal engine entry, leaving dynamic activation unproven. 29 conditional activation cases remain open. False allowed/visible gates do not prohibit scripted grants. No placeholder event or blanket removal was used to reduce those counts.

[Per-call reconciliation](completion-audit/event-379-dispositions.md) · [Repair provenance](completion-audit/occupation-uprising-repair.json).

The original 379 keys remain stable. Two current-line mismatches correspond exactly to the authorized callback removals. The repaired uprising retains its caller, and the other 376 baseline calls remain in the effective missing-definition population. The installed uprising handler calls no follow-on events, inherits remove_from_allowed_party, and uses inherited annex_everything/independence_wargoal types. Those dependency paths are verified separately from native scope behavior.

## Final 50-call follow-up

[Thirty itemized caller groups](completion-audit/event-final-50.md) account for every one of the remaining 50 baseline keys. Forty-seven have no retained ordinary entry established in the inspected sources. Three retain the exact future character conditions described in the report. No further clear-intent repair was selected. PTT has queued the natural 90% uprising check for its next suitable campaign. Native results remain pending.
