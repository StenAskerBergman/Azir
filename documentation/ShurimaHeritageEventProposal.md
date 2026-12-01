# Shurima heritage and Nazumah contact proposal

Status: reviewable proposal; no runtime wiring changed. Source checked 2026-10-07 21:55 Stockholm at main/c440049.

## Established mismatch

`SHU_we_remember_shurima` calls `shurima.56` after one day (shurima_focus.txt:4565). Both options in56 require NAZ; the focus runs in SHU. Event55 options require SHU and its acceptance sends56 to FROM. Event56 acceptance sends57 to SHU;57 grants10% stability and10% war support to ROOT and FROM. These are a foreign-contact chain, not a domestic remembrance event.

`SHU_tribe_unity` adds tribal_family to SHU and NAZ before either has accepted, then queues55 in ROOT and FROM after100 days. Its focus-context FROM is not an explicit Nazumah recipient. Changing FROM without a defined sender contract can redirect benefits or duplicate requests.

## Concrete existing domestic alternative

`shurima.565` already exists in events/Shurima_events.txt:536, headed Remember Shurima, with title/description keys explicitly commenting the focus name. It has no current caller in local common/events. Four options have empty triggers and equal AI factor1:

- SHU_opt_revive_traditions:10% absolutists popularity and5% stability.
- SHU_opt_invest_in_infrastructure: random owned controlled state +1 shared slot/+1 infrastructure;5% stability; SHU_infrastructure_bonus for365 days.
- SHU_opt_promote_cultural_renaissance:5% stability/50PP; SHU_cultural_renaissance for365 days.
- SHU_opt_expand_military_glory:50 armyXP/10% war support; SHU_military_glory for365 days.

All four option keys and565 title/description are localized in focus_SHU_shurima_l_english.yml:922 onward. Absolutists is defined locally and in Runeterra. Timed-idea modifiers, event picture and native options still need full acceptance checks before wiring. Existing unused content must not be assumed approved or activated because its name matches.

## Alternatives and tradeoffs

A. Domestic remembrance: replace only this focus's56 call with565, preserving one-day delay. This preserves heritage intent and uses an authored four-choice event, but activates currently unused content and its rewards. Review all three timed ideas, picture binding and text; remove the description's focus/meta language and promise of automatic unity before approval. No new event ID necessary.

B. Foreign outreach: keep55-57 as diplomacy, explicitly dispatch55 to SHU and56 to NAZ from SHU on acceptance. Remember would need a rewritten foreign-contact theme or a separate domestic event; this changes its current narrative purpose. Guard NAZ existence and validate ROOT/FROM through every response. Do not retarget all56 calls globally.

For Tribe Unity, independently choose whether tribal_family is an unconditional focus reward or conditional on Nazumah acceptance. The former preserves existing upfront grants; the latter changes reward timing and refusal consequences. Retain Nazumah's independent voice and avoid claiming faction membership, annexation or submission: the chain has none of these effects.

## Acceptance and tracking

Before implementation: select A or B and Tribe Unity reward timing; inspect timed ideas/picture and all local callers. After implementation: static caller/recipient checks; native SHU focus event with selectable options; NAZ present/absent, accept/refuse and sender-benefit tests; two-client response test. Record each gate independently. Trello is inaccessible; pending card update must preserve original criteria and link exact changed paths and evidence. No COMPLETE or synchronization claim.

## Dependency trace completed 2026-10-07 22:00 Stockholm

All three timed ideas exist locally in common/ideas/shurima_ideas.txt:825-851 and allow original_tag SHU. Infrastructure grants20% building construction speed and10% maximum production efficiency; culture grants10% research speed and5% recruitable-population factor; military grants10% army attack and10% defense. The365-day duration is applied by565 options, not the idea definition. Their descriptions were corrected in repair_ideas_events_l_english.yml to reflect these modifiers. No ideas/events were activated.

GFX_evt_sun_disc has no matching local or installed Runeterra interface .gfx binding in the focused search. Treat picture resolution as open; do not guess an asset path or publish a visual claim. Idea picture bindings generic_construction_bonus/generic_research_bonus/generic_aggression still require sprite/native visual checks.

Minimal domestic wiring candidate (proposal only): in SHU_we_remember_shurima completion_reward replace country_event id shurima.56 with shurima.565, retaining days=1. Keep all four option outcomes intact unless author chooses rebalance. Before approval, resolve event picture and rewrite565.d to a short domestic-choice introduction; inspect available images and ideology/idea applicability in a SHU native test. The international55-57 chain and Tribe Unity must remain a separate patch with an explicit sender and reward-timing decision.

## Introduction and picture candidates - 22:05 Stockholm

Implemented concise565.d introduction in focus_SHU_shurima_l_english.yml, presenting the four existing choices without automatic unity promises or referring to a focus as UI machinery. This is wording only;565 remains uncalled.

Existing local sprite candidates: GFX_news_event_sundisc_risen -> gfx/event_pictures/news_event_sundisc_risen.dds and GFX_report_event_empty_throne -> gfx/event_pictures/report_event_shurima_empty_throne.dds. Both files exist; local _news_eventpictures.gfx defines the bindings. Existence is not rendered suitability or event-panel dimension proof. The Sun Disc image would emphasize revival; the empty throne emphasizes contested legitimacy. Select after visual inspection; no replacement binding applied. Keep unbound GFX_evt_sun_disc recorded as a blocker for activation.

## Exact international contract candidate - 22:10 Stockholm

Proposed recipient sequence, preserving IDs55/56/57: SHU_tribe_unity queues55 only in SHU after100 days;55 acceptance dispatches56 explicitly to NAZ after1 day if NAZ exists.56 acceptance dispatches57 explicitly to SHU after1 day if SHU exists. ROOT must be SHU at55, NAZ at56, SHU at57. Replace final57 FROM reward with explicit NAZ scope guarded by existence so benefit delivery is tied to the named participant rather than an inherited focus sender. This is a proposal, not proof of engine event-source behavior.

Refusal alternatives: preserve current empty refusal effects (SHU retains tribal_ties and upfront family), or remove SHU tribal_ties on NAZ refusal and send a new separately localized refusal notice. The latter changes mechanics and requires a new unused event ID chosen after inventory; do not reuse565 for refusal. Cancellation when either country disappears must skip dispatch/rewards cleanly. Subject status, war and sovereignty eligibility are currently unrestricted; adding peace/independence gates would be a further design choice.

Reward timing choices remain explicit:

- Preserve: focus grants tribal_family to both immediately,55 adds ties,56 acceptance reconfirms family/removes SHU ties,57 delivers10% stability and10% war support to each surviving named country. Cooperation spirits are empty local definitions and confer no numerical bonus themselves.
- Consent-based: omit focus family grants; add family only after56 acceptance, with the same57 bonus. Refusal leaves no family reward. This makes Nazumah's decision meaningful but changes the author's upfront reward.

Suggested wording candidates for a future approved patch:55.d, "Our council is considering closer ties with Nazumah. We can send an offer of cooperation, but their people must decide whether to accept it."56.d, "Shurima has offered closer cooperation. We must decide whether these ties serve Nazumah's people."57.d, "Nazumah has accepted the offer of closer cooperation. Both governments can now draw public support from the agreement." No alliance, puppet status, annexation or trade resource is promised.

Review matrix: NAZ absent at focus/dispatch; SHU absent before reply; SHU decline; NAZ decline; both accept; country disappears during delay; repeated event dispatch; one human and one AI; two human clients. Assert exact recipients/options, idea timing and each country's stability/war-support deltas. Keep domestic565 repair separate.
