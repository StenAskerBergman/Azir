# Void containment contract

Source receipt: 2026-10-07 22:15 Stockholm, main/c440049. Proposal only; no content activation or new mechanics.

VOI_void_containment is available/visible on resisted_the_void, costs5, sets VOI_maintain_control_timer=180 and displays VOI_void_containment_category unlock tooltip twice. Category allowed original_tag VOI; visible requires completed focus, resisted_the_void and VOI_void_containment_started. Local common/events search finds no setter for that flag. The timer has two focus setters (containment and cult countryside) but no local decisions/events/on-actions consumer. Local decision files contain no VOI_void_containment_category child block. Therefore adding the missing flag alone would not deliver playable containment missions, and180 is not evidence of a running180-day deadline.

## Bounded alternatives

A. Policy focus: retain its current non-mission meaning, remove duplicated unlock preview and orphan timer only after author confirms no intended mission dependency; give a deliberately chosen existing policy reward if requested. Do not fabricate resources or a countdown. This is smaller, but removes authored future mission intent.

B. Survivor mission route: retain category; set VOI_void_containment_started in the focus; define explicit containment decisions under this exact category. Choose success/failure outcomes and controlled-state targeting before implementation. Use an actual timed decision/mission contract rather than merely setting an unused variable. Mortal Icathian voice: survivor protection and restraint, not cult submission or dominance over the Void. Existing timer180 can inform the proposed duration but must not become active without outcome approval.

C. Shared crisis: connect both countryside and containment to separate route-specific mission categories while sharing only a defined crisis state. Cult aims to preserve its grip; survivors aim to protect settlements. Reusing the same timer currently has no operational benefit and risks crossing mutually opposed route semantics. This is a major design expansion.

## Review requirements

Select policy vs mission intent, duration, exact states, costs, success/failure rewards, cancellation on country/civil-war changes, and whether cult counterpart belongs in scope. Preserve focus IDs, resisted/embraced branches and paused content. Do not call the category unlocked solely because a tooltip is present. Native acceptance: focus completion, category/decision appearance, elapsed time, success/failure/cancellation, retained characters and two-client parity. Static source checks separately confirm every flag/variable has a producer and consumer. Trello inaccessible; pending update must record absent child decisions/flag setter/timer consumer and unmet card criteria without COMPLETE.

## Speech-policy contradiction - 22:20 Stockholm

Existing VOI_void_threat_decision_silence_z/m cost25PP, fire once, require embraced/resisted respectively and present VOI_Zilean/VOI_Malzahar. They only set silence_zilean/silence_malzhar. Their corresponding38-day speech missions use those same flags in available, with no explicit visible trigger in their definitions, and timeout adds5% mages/desolation popularity, removes5% stability/15PP and calls icathia.3. Availability alone is not proof of mission activation or cancellation, so these orders cannot safely promise suppressed future speeches. Added two policy descriptions without changing behavior. Character definitions exist locally. Decide whether mission visibility should require NOT silence flag (suppression cancels future speech), or silence should trigger a backlash mission; these are opposite story outcomes and require direction. Trace icathia.3 and native mission start/cancel before repair.

## Speech activation trace - 22:25 Stockholm

icathia.3 is hidden/triggered-only, guarded NOT global icathian_civil_war; random50/50 selects either mission. Each weight becomes0 when the corresponding VOI_*_imprisoned flag is set, not when silence_* is set. Startup schedules3 at100+0-30 days; VOI_The_Voids_Influence schedules3 at5 days; each38-day mission timeout calls3 again. Thus silence availability and imprisoned selection are distinct contracts. New mission title/description keys reflect exact timeout consequences without asserting which flag starts/cancels a native mission. Both-imprisoned zero-weight list, duplicate scheduled events and global-war cancellation need native tests. A future suppression repair must decide whether to gate random weights by silence, mission visibility by silence, or introduce a backlash route; do not invert flags blindly.

## Northern operation mismatch - 22:45 Stockholm

VOI_void_threat_decision_exterminate requires VOI_northern_void_threat, completed VOI_The_Voids_Influence and more than5 divisions in state97;25PP/once/70-day removal. Completion costs1000 manpower/500 infantry equipment and grants10 armyXP, but clears MAN_northern_bandits/removes MAN_maintain_northern_control and conditionally MAN_banditry, not the VOI threat flag. Removal strips demon_attack from every controlled state, not just97. Corrected raw literal prerequisite tooltip to VOI_influence_required_tt and removed false northern-creature-removal promise from its existing effect tooltip. No condition/effect changed. Future repair must trace VOI threat producers and demon_attack attachments before choosing scoped cleanup and mission IDs; do not globally rename MAN references or assert extermination from a tooltip.

## Northern producer and modifier scope - 22:50 Stockholm

VOI_northern_void_threat is set at startup in history/countries/VOI - Void.txt:25; local common/events/history search found no clearing effect. demon_attack is attached by Shurima_void_events: shurima_void.10 random controlled state and shurima_void.4 random owned state, neither constrained to97. Other demon events consume attachments across controlled states for damage/manpower losses. Focused local/installed Runeterra common text search found no demon_attack definition. Do not claim its numerical modifier or globally remove all attachments to resolve one northern flag. Added northern-operation description without promising extermination. Exact future cleanup choices: clear VOI threat only at successful70-day removal; scope modifier removal to agreed northern-state set; separately define/resolve demon_attack if missing in the effective load stack. These choices alter timing/geography and require author direction plus native tests.

## Study decision gap - 22:55 Stockholm

VOI_void_threat_decision_study exists under threat category, VOI-only visible/allowed, available requires void_threat,25PP/once; complete_effect empty. No local common/events/history setter/clearer for void_threat was found. Added title and restrained intent description, not a research reward or specimen resource. This is an existing unavailable or inert draft, not gameplay completion. Options: leave policy intent while author chooses a research/event outcome; replace missing generic flag with a deliberately selected existing regional threat only after deciding scope; or implement a separate survivor/cult study choice with distinct safeguards and consequences. Do not enable a25PP empty reward by adding the flag solely to satisfy text.

## Generic decision draft - 23:00 Stockholm

VOI_void_threat_decision_mission is a regular25PP/once VOI decision: visible/available tag VOI, empty complete_effect, no mission timeout, no activation caller or target. Its name does not make it a timed mission. Added neutral review title/intent text without invented reward, duration or specimen. It can consume political power without an implemented outcome; author should choose removal from the active interface, a deliberately designed policy/event outcome, or a real timed mission contract. Hiding/deleting it alters current content and is not done here. Do not claim this draft satisfies containment. Next existing resistance decisions need reward/text review; keep commented cult expansions paused.

## Northern resistance decision - 23:05 Stockholm

VOI_pacify_resistance_in_the_northern_countryside requires completed VOI_pacify_the_countryside, VOI_northern_resistance and more than5 divisions in714. Visible requires flag and VOI_banditry; category visible resisted_the_void while prerequisite focus belongs to embraced route. Local common/events/history search finds no flag setter or VOI_banditry definition. Completion clears flag/+3% stability/+10 armyXP; no idea removal, province/state transfer or mission cancellation. Added missing title/description/effect tooltip accurately. Do not activate by inventing producers: choose cult pacification category versus survivor security design, explicitly select state714's intended map region and reconcile flag/idea producers before repair.
