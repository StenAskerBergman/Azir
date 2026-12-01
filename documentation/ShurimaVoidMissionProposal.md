# Shuriman Void mission repair proposal

Recorded 8 October 2026, 00:00 Stockholm. Review only; disabled content remains disabled.

## Source contract and contradictions

`common/decisions/SHU_dec.txt` defines `investigate_void`: 10 PP, five days, repeatable, excluding DuneBreaker/DuneSwallower/XersaiCaller/found_void flags. With `void`, removal sets found_void and calls shurima.34/.35/.36 (33/33/34 weights). Those definitions were not found in local events. Otherwise shurima.33 offers +1% stability. No implemented investigation reward guarantees reduced penalties or a 90-day mission.

`DuneBreakerFound`, `DuneSwallowerFound`, `XersaiCaller` each define 180-day missions with allowed and available always=no. Timeout removes void_attack from every controlled state and calls shurima.38 then .310 or .39. Disabled gates are intentional until author direction establishes the intended chain.

`events/Shurima_void_events.txt`, shurima_void.4, instead attaches demon_attack to a random owned state, grants evelynnidea, sets DuneBreaker and activates evelynnFound. It uses found_demons, not found_void. This is a demon chain with inherited flags, not evidence that the disabled Xer'Sai chain functions.

`SHU_void_martial_law` requires found_void plus a controlled void_attack state satisfying has_ROOT_at_least_1_div_in_current_state_scope; no local scripted trigger definition found. It costs 0 PP but immediately spends 10,000 manpower. Thirty-day decision duration does not itself create a buff. DuneBreaker subtracts 30 days from DuneBreakerFound; XersaiCaller subtracts from DuneSwallowerFound; DuneSwallower subtracts from XersaiCaller. The latter bindings are crossed. No cleanup happens directly in this decision.

## Alternatives requiring direction

1. Separate Xer'Sai chain: retain existing decision/mission IDs, define outcomes shurima.34-.36 and timeout events .38/.39/.310, assign each threat one flag/mission pair, then explicitly authorize enabling the three missions. Determine state scope and aftermath before adding rewards. This preserves the authored three-threat design but requires new event outcomes and native progression testing.
2. Consolidate with demon chain: adapt investigation and responses to the existing shurima_void.4 / found_demons / demon_attack contract and the actual demon mission. This reduces parallel systems but changes narrative identity and must resolve Evelynn versus Xer'Sai intent; do not blindly rename flags.
3. Keep the unfinished Xer'Sai content dormant and finish demon content separately. This minimizes activation risk but leaves the investigation's missing outcomes unresolved and needs an explicit visibility policy.

Acceptance requires valid events and scripted triggers in the effective dependency set, exact per-threat activation/response/timeout bindings, flag cleanup, state ownership/control transitions, affordability of manpower costs, repeated decisions, native UI and multiplayer progression. Static localization checks alone clear none of these gates.

## Equipment response receipt - 00:05 Stockholm

SHU_void_prepare_a_defense requires found_void and more than 499 infantry_equipment_1, costs 25 PP, lasts 30 days and immediately removes 500 generic infantry_equipment with producer SHU. It repeats the same three -30-day mission branches and crossed XersaiCaller/DuneSwallower bindings as martial law. No fort, defense modifier, unit or direct state cleanup is granted. The subtype availability check versus generic/producer stockpile removal requires native mixed-equipment testing before an exact consumed model or producer can be promised. Repair alternatives above must include consistent equipment eligibility/removal and behavior when a flag exists without an active mission; do not spend equipment on a nonexistent timer silently.

## Administrative response receipt - 00:12 Stockholm

SHU_void_relocate_resources requires found_void, costs 50 PP, is repeatable with a 30-day duration and immediately subtracts 30 days from one flagged mission using the same crossed mappings. It moves no factories, resource deposits, equipment, manpower or state modifiers. Localization now describes administrative prioritization. The inactive-mission and flag cleanup gates remain identical to the other responses.

## Night Hunter receipt - 00:17 Stockholm

SHU_void_request_night_hunter is visible with the vayne country flag and available with found_void, costs 0 PP and is repeatable with a 30-day duration. Completion only applies the same flagged -30-day mission adjustments, including crossed mappings; it recruits no character/unit, calls no arrival event and directly removes no attack modifier. No vayne flag setter was found in the local decisions/events search. A repair must establish the availability producer and choose whether assistance is merely accelerated response or a separate character/event contract. Preserve current IDs and disabled mission gates until that choice is made.

## Installed dependency resolution - 00:32 Stockholm

Focused installed Runeterra events/decisions search found no definitions for shurima.34/.35/.36/.38/.39/.310 or SHU_military_plot_nationalists. It does define evelynnFound in common/decisions/DEM.txt:1193: 180 days, allowed always=no, available noDemons; timeout removes demon_attack from every controlled state and calls demacia.8/.9. Thus the Shuriman caller targets a dependency Demacian aftermath, not a local Shuriman mission contract. Native forced activation and event country assumptions require testing/design review; presence is not proof of compatibility.

## Detection event wording and unreachable branch - 00:42 Stockholm

shurima_void.4 text previously aliased a Xer'Sai report despite demon_attack/evelynnidea/evelynnFound effects. Its three text keys now describe a demon report and response without naming an unsupported species or promising victory. The outer NOT found_demons guard makes the inner has found_demons reduced-penalty/-90-day branch unreachable in this option: the ordinary -15% stability/-10% war support/-75 PP branch runs on first entry. Choose whether prior detection should be represented by a separate flag, or remove the obsolete branch after reviewing intended detection flow. No branch behavior changed.

## Local aftermath event - 01:07 Stockholm

shurima.8 exists in Shurima_void_events.txt:19 but no local/installed Runeterra caller was found in the focused events/decisions search. Its option removes at most one evelynnidea/fiddleidea/nocturneidea by flag, adds10% stability, clears three threat flags/voids/found_demons and sets xersaiGone. It does not remove demon_attack state modifiers; cleanup is expected elsewhere, while the dependency mission calls demacia.8 instead. Missing local title/description/option text now describes recovery without guaranteeing state cleanup. Choose an exact mission aftermath binding and cleanup scope before connecting the event; no activation or caller change made.

## Hidden selection contract - 11:42 Stockholm

shurima_void.7 is hidden/triggered-only and, without any of three threat flags or xersaiGone, selects shurima_void.4 (33), shurima.5 (33), shurima.6 (34) after one day. This is a mixed-namespace contract requiring the .5/.6 definitions and caller to be verified next; do not infer those branches from species comments. Hidden shurima.9 only clears xersaiGone. Seven visible event text receipts are now recorded separately from these hidden events, which require no player title/description.

## Resolved selector collision - 9 October 2026, 11:47 Stockholm

The 33/34-weight shurima.5/.6 branches are defined in events/Shurima_events.txt:234/267 as imperial unity events, not demon discoveries. Both test SHU/Shurima_apart/stability>0.50 and their options invoke SHU_increase_unity and replace Shurima_apart with Shurima_united. Hidden shurima_void.7 therefore schedules unrelated unity content for 67% of its selection weight; native triggered-event gate behavior must be verified before claiming the unity effect occurs. No local or installed dependency .7 caller was found in the focused search, so this is a dormant integration risk, not proven gameplay reproduction.

Concrete author choices: (A) retain three-demon design by assigning new shurima_void.5/.6 discovery events with explicit flag/idea/mission contracts and updating the two calls after approval; this adds authored outcomes. (B) reduce the selector to existing shurima_void.4 only, changing variety/probabilities and leaving other threats unavailable. (C) keep selector dormant and finish the existing demon route separately. Never redirect to the unity events or overwrite their IDs. No calls, weights, flags or mechanics were changed.
