# Frostguard · FRO

## Role & Objective

Design Lissandra’s answer to evidence from the Howling Abyss in the Freljord branch at `03d9348d`. The player must sustain the vigil and decide who can know enough to help. This packet proposes a domestic incident first and a limited combined-build interface later.

## Strict Technical Guardrails

Read `Runeterra/history/countries/FRO - Frostguard.txt`, `history/units/FRO.txt`, `common/characters/FRO.txt`, `common/national_focus/generic-freljord.txt` and `freljord_shared.txt`. `FRO_lissandra` rules the theocracy from the Citadel, 265/1625. Her three leader entries and portraits grant no command role. Fourteen Draklorn divisions stand watch. FRO’s subjects ICC and DAV and ally FRT retain their existing permissions. The Abyss itself is 266/5854. Preserve the shared Council and Lissandra’s historical AI weighting.

Own `common/decisions/FRO_vigil.txt`, `events/FRO_vigil.txt` and matching localization. Use one FRO-owned incident and advance it at decision completion, expiry or a validated receipt. Require ownership/control of 266 for inspections or containment and of 265 to convene a Citadel response. Losing 266 interrupts work and allows withdrawal, with the evidence retained. If FRO is annexed, the incumbent gets no free victory or technologist. Existing branch VOI threat flags and Azir’s southern events remain under their respective owners. [Regional interface](README.md)

## Lore & Asymmetric Doctrine Constraints

Sigvar and Halla have firsthand evidence. Ralakka has authority to bring it to Lissandra. Their report can establish a thaw and the loss of a Keeper. Lissandra alone has her demonstrated dreamwalking capability. The earlier account and named characters anchor a new inspection. Their use in a playable 990 episode is a proposed adaptation. [The Eye in the Abyss](https://universe.leagueoflegends.com/en_AU/story/the-eye-in-the-abyss/) · [The Dream Thief](https://universe.leagueoflegends.com/en_US/story/dream-thief/)

## Prefilled Doctrines & Counterfactuals

- **Closed Vigil.** Hold 265 and 266, escort a descent, then fund two 30-day relief rotations under sworn Keepers. Lissandra authorizes a costly dream vigil. Completing the rotations earns a temporary domestic containment option. This preserves control over the evidence, concentrates expense in the Citadel and leaves outside camps without warning. Use fatigue or political cost at each repeat.
- **Guardians’ Warning.** After a Keeper returns with evidence, authorize a limited warning and complete an evacuation drill. Offer URS a voluntary guard role. A local fallback pays extra for escorts. The endgame is a trained evacuation route with witnesses who can challenge the Citadel’s account. Their work protects access and people. Lissandra still bears responsibility for the seal.
- **Pivot.** Pay 50 PP and 60 days to swear or release the new guard terms. Suspend work in the current rotation and pay again for a new one. Earlier witnesses, received reports and learned methods persist.
- **Lissandra permits a witness’s statement to leave the Citadel.** Credible when the proof shows that Keeper coverage alone cannot manage the exposed route. `FRO_ask_for_passage_guards` sends `FRO_vigil.10` to URS. Its acceptance/refusal `.11/.12` settles only local escort work. `FRO_release_the_keeper_report` may separately dispatch `.20` to VOI in the combined build. One 14-day courier, one optional receipt, no authority over Icathian policy. Disclosure must cost the Citadel stability or exclusivity of the route.
- **Howling Abyss Sealworks.** Grant `FRO_sealworks_methods` once after two funded Keeper inspections and ordinary engineers. Use exact and original FRO gates, then allow a timed engineering decision that improves the warded approach in 266. The decision uses rope, tools and ordinary stores. Keep the method through a pivot. Foreign guards receive passage duties only. A conqueror cannot produce a seal, gain the decisions or learn the method by occupying 266.

## Immediate Execution Task

After authorization, implement `FRO_inspect_the_nine` → `FRO_vigil.1` and a domestic choice with two consequences. Prove the player can reach it from the 990 map without a foreign tag or the later regional Destiny. Cover occupation, partial cost, both policy paths, save after the report and before settling it, and proof that southern flags are untouched. Add the seasonal URS receipt and combined-build VOI report in separate, independently testable steps.
