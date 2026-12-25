# Inherited event dependencies · 19 December 2026

The expanded scan found one reachable missing handler. The game retains the compliance modifier while Azir replaces the events directory. At 80% compliance the modifier can schedule `occupied_countries.1` two days later. The local [occupation file](../../events/azir_occupation_uprising.txt) now supplies this offer alongside the existing 90% resistance uprising. These are separate mechanics.

## What can fire

An independent royalist such as Demacia has an explicit collaboration rule in `common/ideologies/000_runeterra-azir-00_ideologies.txt`. With La Résistance, eligible occupation, no existing equivalent subject and notifications enabled, the retained game file `common/resistance_compliance_modifiers/compliance_modifiers.txt` lines 47–85 provides a normal player entry. The local availability trigger is in `common/scripted_triggers/00_scripted_triggers.txt` at line 646.

The offer matches the installed `events/LAR_occupation.txt` block apart from whitespace. Approval rechecks compliance and the existing subject before using the same scripted effect as the local foreign politics decision. Deferral does nothing. Suppression sets the notification flag and leaves manual eligibility intact. The original AI weights favor deferral exclusively. The picture selector includes a generic fallback. No thresholds, country rules or ownership logic changed.

The fresh DEM preview verified Workshop Runeterra and local Azir. A user-run check was requested through the playtest thread. Observe natural dispatch, the occupied country in the text, the picture, all three choices across compatible checkpoints and the absence of duplicate subjects. The existing uprising test remains separate. Neither path has a new native result here.

## What remains

[Live inventory](event-live.json) covers loose game, Workshop and Azir scripts after descriptor exclusions and same-path overrides. The scan found 1,874 literal dispatches and 1,424 definitions. It covers direct calls, delayed blocks and on-action event lists. Of these dispatches, 440 point to 340 undefined IDs. No duplicate definition, undeclared namespace or direct event-type mismatch was detected. No further ordinary 990 route to a missing target was established.

| Calls | Evidence |
| ---: | --- |
| 294 | [Baseline guards](event-379-dispositions.md) block the opening branch or all traced entry pulses. This is opening evidence only. |
| 50 | [Earlier detailed trace](event-final-50.md) covers 47 without ordinary activation and three dependent on Siamese leaders or Swiss councilor roles. For the Finnish capitulation hook only the second dispatch needs another flagged country. |
| 32 | Additional baseline cases after correcting logical operators, reviewed below. |
| 64 | Retained game callers outside the original mod-only scan, reviewed below. |

The original 379 included two removed Chinese callbacks and the repaired uprising. The remaining 376 match the live local callers by file, ID and multiplicity. The broader scan added 65 retained game calls before repairing the compliance offer. Baseline line numbers are historical. The live inventory supplies current lines and fingerprints.

## Logical operators and the additional 32 cases

The old evaluator interpreted three-letter uppercase keys before evaluating logical blocks. It treated AND and NOT as absent countries. Norway's NOR is a real country scope in the inspected scripts. Correcting the two operators reduces the opening-blocked count from 326 to 294. Numbers below refer to the original baseline order.

| Cases | Required entry or missing producer |
| --- | --- |
| 2–4 | Italian power balance. The retained civil-war setup needs Italian successor tags and branches absent in 990. |
| 5 | Marcel Bucard's adviser on-add requires an actual appointment. No opening recruit or Vichy tree entry was found. |
| 14, 16, 18, 27 | Bulgarian restrictions and Chinese or Japanese agitation require acquisition of the respective idea. No live grant found. A false selection gate alone would be insufficient. |
| 49–50, 145–146 | The Iberian pact and Finnish continuation pact flags have no retained founding path. A war or puppeting alone does not dispatch the events. |
| 97 | The League of Nations startup list in 08_bba_on_actions has no overlap with the landed tags. War requires two members and a major attacker. |
| 111, 152, 154 | African defense agreement modifier or American organization membership required. No retained founding grant found. |
| 176–177 | The Raj array is populated from RAJ-owned states. There are none at the opening. |
| 241–244, 269 | Midway needs Japanese and American fleet ownership. The Romanian branch requires faction membership with ROM and a Bucharest Pact spirit. |
| 296, 312, 360–361, 365, 369, 372 | No retained literal engine entry traced for the Chinese illicit goods, Italian civil war, Soviet countermeasure, Swedish invitation, Swiss demand or Venezuelan blockade helpers. |
| 297, 319 | The officer return hooks require PRC defeat and lost officers. Japanese naval influence requires the tier-four faction system and its influence counter. Neither has a Runeterra opening producer. |

## Additional 64 retained game calls

The inventory names each script root. The following counts are call sites, including repeated targets.

| Calls | Trace |
| ---: | --- |
| 54 | No retained literal engine entry for the two SS resolution helpers (34), two WTT support helpers (12), Greek default (3), Philippine intervention extrema (2), ideology drift, occupation cost and French communist riot (one each). The Philippine extrema depend on an unentered value-change helper. |
| 4 | Ethiopian balance requires original ETH in 08_bba_on_actions. |
| 4 | Bulgarian faction and Boris hooks require BUL pulses and dates in 1941 or 1943. |
| 1 | French right-wing riot needs Maurice Thorez's French adviser role. |
| 1 | Philippine recall requires US civil war and MacArthur held by PHI in 14_sea_on_actions. |

Run `python -B tools/check_live_event_calls.py` to compare current dispatches and caller hashes with the reviewed inventory. Review drift before using `--write`. This check does not simulate dynamic keys, future tag creation, scripted grants, saved flags, AI choices or engine scope. Changes elsewhere can introduce new producers without editing a caller. Preserve the dormant callbacks until activation evidence changes.
