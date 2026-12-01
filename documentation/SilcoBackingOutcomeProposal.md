# Silco backing: participant and outcome proposal

Review only; no script activation or character binding changes. This is mod alternate history, not a claim about canon.

## Evidence

`SHU_silco_plan` costs 5, requires `SHU_approach_zaun`, excludes `SHU_annex_zaun`, and checks that ZAU does not have country leader `ZAU_silco`. Its only rewards are 100 political power and `SHU_backing_silco`. The event-chain suggestion is a comment. Local and installed Runeterra/Quarior txt/yml searches found no definition of `ZAU_silco` or consumer of `SHU_backing_silco`. Installed localization mentions Silco; that does not supply a recruitable character.

`SHU_futher_funding` grants 50 political power and a domestic arms factory/slot. `SHU_shadow_plan` grants 15 army experience, 50 political power and `SHU_zaun_shadow_plan`. `SHU_shadow_deal` grants 100 political power, 0.03 stability and `SHU_zaun_shadow_deal`; neither proves a completed Zaun takeover. Current wording remains preparatory.

## Alternatives requiring direction

1. Retain a political backing route. Keep current rewards and wording. If an event is wanted, proposed unused namespace `azir_silco_policy` could present `azir_silco_policy.1` as a memorandum acknowledging imperial backing, with no leader or subject changes. Tradeoff: preserves the playable mandate route while leaving the takeover ambition unresolved. The missing leader reference still needs an explicit author decision.
2. Negotiate a limited arrangement. After an agreed participant is defined, proposed `azir_silco_policy.2` could let ZAU accept or refuse Shuriman assistance; `azir_silco_policy.3` could report the response to SHU. Acceptance may establish an agreed diplomatic benefit, but no specific benefit is selected here. Tradeoff: gives Zaun agency and requires response flags, recipient existence guards and multiplayer tests.
3. Implement the authored takeover/subject ambition. Define or identify Silco explicitly, establish an eligible starting leader, and specify the takeover resolution before any subject effect. Separate success, refusal and failed backing outcomes; do not turn funding into unconditional annexation. Tradeoff: closest to the script comment but requires substantial new design, legitimacy treatment and dependency compatibility.

## Decisions and gates

Choose whether Silco is a present participant in this mod chronology, which character definition/ideology is intended, whether Zaun retains independence, and what happens when ZAU is absent or Silco already leads. Preserve `SHU_silco_plan` and successor IDs. Do not silently remove the availability test or create a puppet merely to match old text.

Proposed event IDs have no local collision in the current search. They are reserved here only as review references, not implemented events. Trello WPweQloX is pending authenticated read/update; Chrome access remains unavailable. Static validator is separate from native event delivery, conditional progression, save and multiplayer acceptance.

## Shadow flag collision discovered 9 October

`SHU_zaun_shadow_plan` is also set by active `SHU_example_noxian_start`, which grants the same 15 army experience/50 political power and requires a controlled coast. Neither installed dependency snapshot contains a consumer of this flag; `SHU_zaun_shadow_deal` likewise has no discovered consumer. Before wiring the proposed events, choose whether these paths intentionally share a mandate. If not, retain the existing flag bindings until reviewed and add a separate route-specific signal, or approve an exact setter migration after a complete consumer/save audit. Testing this flag alone would let Noxian preparation impersonate completion of the Zaun plan. No current reward or localization repair requires changing it.
