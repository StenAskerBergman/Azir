# Focus and event dependency repairs

## Implemented and statically checked — 18 December 2026

The shared canal decisions now call their existing authored counterparts. The one-day warning uses `country_event` with `runeterra-operations-events.1`. Destruction and reconstruction use `news_event` with `runeterra-adjacency_rules-events_news.1` and `.2`, each delayed six hours. The old IDs incorrectly added `generic` to the namespace. The canonical event definitions and all referenced canonical text keys exist. Decision timing, costs, flags, scopes, effects and AI remain byte-identical outside these three call replacements.

The author approved connecting Ixtal's naval-air research bonus to its aviation progression while preserving the rest of the tree. `IXT_naval_air_effort` uses the original icon, x/y, relative position, cost, capitulation behavior and reward. It requires `aviation_effort_2`. The shared `NAV_effort` hides only for tag IXT; other countries retain its original `flexible_navy` prerequisite. The two IXT text keys reproduce the original English wording. Source comparison verifies reward and layout parity. The expanded graph and propositional prerequisite/exclusion check now pass all 2,165 node/tree cases.

The event-type scan also found both existing wound callbacks using `unit_leader_event` for the country-event declaration of `generic.18`. Its declaration now uses `unit_leader_event`, matching its callers and the neighboring sickness notification. The event body, text and 90-day wound behavior are preserved.

## Verification

`tools/check_focus_event_dependency_repairs.py` passes exact focus reward/position/art/cost/localization and prerequisite isolation, all three shared event links and the two wound callers. The byte receipt verifies that only the intended changes occurred in ten gameplay/localization files. Freljord opening, 990 naval start, Shakkal and doctrine validators pass. The original repository validator still reports its 98 baseline findings and the unchanged Demacia overlay checker reports its six known differences. Existing validators were preserved.

Fresh launch previews for IXT and PLT returned the matching start tags and verified Workshop Runeterra plus live local Azir. They launched no game. Native event dispatch, layout, research effects, wound context, save/reload and multiplayer remain user-run evidence.

[Targeted checks](completion-audit/dependency-targeted-checks.json) · [Exact changes](completion-audit/dependency-repair-receipt.json) · [Byte isolation](completion-audit/dependency-repair-byte-checks.json) · [Regression results](completion-audit/dependency-regression-checks.json).

## Approved Marai mechanics and remaining evidence

The author approved both separate response events. Seize the Marai Coast queues `SHU_marai_dockyards.1` after five days and offers 35 PP negotiation or -10% national dockyard output for 90 days. Marai Shipbuilding Company queues `.2` after five days and offers 35 PP for +10% national dockyard output for 180 days or 15 additional navy XP for free. The paid option triggers use `NOT = { has_political_power < 35 }`, so the 35 PP boundary is inclusive. Each free alternative has no affordability trigger. AI weights are 70 for the affordable paid choice and 30 for the free choice.

Two country ideas use `industrial_capacity_dockyard`, verified in the installed modifiers reference, with values -0.10 and +0.10. The event effects grant them for exactly 90 and 180 days. New events and spirits reuse existing art. All original focus bytes are preserved except the two event IDs. No state-specific worksite, territory change, named-character outcome or additional resource consequence was added. The full source contract and decision record appear in [Shurima opening and regional decisions](<SHU Opening and Regional Decisions.md>).

The dormant border-conflict entry and `VOI_banditry` retention questions remain parked under their existing author scope. Imported WWII event-call candidates retain their source classifications and require an approved playable entry before gameplay repair. No broad event restoration is part of this batch.

## User-run checks

Start fresh as IXT and follow the aviation progression through Aviation Effort II, then NAV Effort. Confirm one naval-air reward node at its former position and the unchanged one-use 100% naval-bomber bonus with two years of ahead reduction. Save/reload. Check the original generic tree in another country still requires its naval branch.

For the canal decisions, meet the existing war, control and factory gates. Starting sabotage should send the existing one-day warning. After its 30-day period, destruction should send the existing news six hours later. The reconstruction decision retains its 365-day duration and sends the repaired news six hours after its removal effect succeeds. Check canal flags, access and a pending-decision reload.

For a wounded army leader, confirm the existing owner-country notification shows the correct leader and the existing 90-day trait on either combat callback. Save/reload once with the trait active. These checks are pending author-run evidence.


For Marai, use separate branch saves to test each focus and both of its choices. Check the original focus rewards first, then the five-day event. Below 35 PP the paid choice must be absent; at 35 it must be available and leave zero PP after selection. Confirm the seizure penalty expires at 90 days and the partnership bonus at 180 days. The free partnership choice adds 15 navy XP to the original focus reward. Reload both a pending event and an active timed spirit. The SHU fresh-start preview returned -start_tag=SHU on the checked main playset.


Native follow-up, 18 December: the engine rejected the former political_power trigger spelling. The paid guards now use documented has_political_power with the same inclusive 35 PP threshold. The historical dependency checker still asserts the old spelling and is retained unchanged; current contract proof is in [the native repair report](<Native Error Repairs - 2026-12-18.md>).
