# Troll Kingdom: proposed focus tree and design handoff

28 November 2026 · **Superseded draft.** The author's approved post-990 feast premise and the current proposed focus graph are recorded in the authoritative [Phase H approval handoff](<Freljord 990/Troll Kingdom - Phase H Approval Handoff.md>). This earlier draft is retained for research history; its unresolved chronology and graph are no longer the active proposal. Neither document is approval to implement gameplay.

## Acceptance and phase boundaries

| Phase | Acceptance criterion | Deliverable and outstanding work |
| --- | --- | --- |
| C — relationships | Named people, tribes, rival interests and foreign powers have credible motives and keep agency. | Relationship and character briefs below. Cross-country interfaces must follow the regional handoff and need specific designs. |
| D — prologue | Start with the king and club already established; distinguish published sequence from the chosen 990 adaptation. | Four short historical focuses and one opening scene proposed. Yettu's 990 status remains an author decision. |
| E — political graph | A connected, readable opening reaches three distinct and playable policy routes; prerequisites, choices, effects and AI intent are explicit. | Full proposed graph and numeric starting effects below. Values and implementation syntax require verification in the target build. |
| F — side quests | Northern rivalry, food, legends, arms, defenses, warbands, Noxus and humans lead to observable outcomes with fallback paths. | Side graph and events below; external treaties and conquest need the shared contract. |
| G — endings | Epilogues respond to what actually happened, including failures and loss of control. | Triggers, precedence and representative paragraphs below. |
| H — approval | Author can review a concrete graph and its alternatives before gameplay changes. | Await author approval and the Yettu timing decision; exact test build and specific cross-country interfaces remain dependencies. |
| I–J — implementation and verification | Approved content only; test reachability, scoping, AI, localization, exact build and regressions. | Blocked until approval and authoritative implementation contracts. No gameplay files changed. |

Repository changes: this design document and the earlier Phase A/B research document only. Neither changes game behavior. No commit or contact with another chat.

## Design premise and evidence

The author wants **tribal kingship and political cunning**, with the southern king facing Yettu and distinct northern trolls. FRT is already Trundle's independent ally of FRO in the referenced branch snapshot, with one state and one ordinary infantry division. Do not recast him as Lissandra's subject or add a new parliamentary political system. His leverage is a mixture of reputation, a dangerous club, food, followers, personal bargains and calculated threats.

**Established:** the [biography](https://therune.lol/lore/champions/trundle/) gives the exile, Iceborn discovery, bargain, club and seizure of his original warband. [The feast](https://therune.lol/lore/stories/feast-fit-for-a-king/) makes Yettu a direct rival, shows different northern customs, and has Little Sligu help defeat him. **Branch premise:** Trundle rules FRT with a Frostguard alliance in the branch at the audited snapshot. **Proposed adaptation:** place the feast after the 990 start for a playable rivalry, subject to the author's 990 timing decision; if rejected, replace its playable confrontation with a historical account and a distinct post-feast challenge, not a second Yettu. Its publication is not evidence of a 990 date.

The [League Wiki's reconstruction](https://wiki.leagueoflegends.com/en-us/Universe:Reign_of_Darkwill) estimates Darius's first northern campaign at around 977 AN, based on other narratives. This is a secondary calculation, not a date for the specific [Trundle confrontation](https://wiki.leagueoflegends.com/en-us/Universe:Welcome_to_Noxus). A Noxian threat can arise from a new campaign in play; no focus asserts the duel is still ahead or reenacts it automatically.

## C. People and relationships

| Actor | Motivation and recognized basis | Proposed FRT experience and boundaries |
| --- | --- | --- |
| Trundle | Wants to be king of trolls; strong and opportunistic, he exploits others' assumptions and recognizes the value of food, a club and an alliance. | Existing `FRT_trundle` remains ruler. Player choices make him choose how to maintain loyalty; no extra commander role is implied. |
| Original southern warband | Follows the troll who defeated its chief and carries the Witch's club. Its loyalty is personal and can be strained by hunger or weakness. | Opening events show followers questioning shares and rivals. They are not a fixed modern political party. |
| Yettu | A northern challenger who adopts the king title and kills other chiefs. | A direct rival, not a playable country or generic yeti. His feast outcome is conditional on the unresolved start date and player choice. |
| Little Sligu | Northern guide who recognizes and assists Trundle's trick. | Appears in the feast scene as a person with his own self-preserving choice. A court or advisor appointment is not proposed. His brother Big Sligu is separate. |
| Other northern chieftains | The story depicts different communities and reluctance to accept titles, not a single polity. | A victory over Yettu yields a northern reputation and willing followers, not automatic ownership or permanent consent from all clans. |
| Lissandra and Frostguard | Offered Boneshiver and a political alliance; has her own interests. | Existing FRO faction membership is respected. Cooperation can be honored or renegotiated, but FRT cannot create FRO troops, promise its secrets or force a foreign response. |
| Human neighbours | Competing claims to hunting ground and safety; no universal human response. | FRT chooses raids, defense, or an offer. Any agreed passage, trade or recognition needs an eligible recipient, acceptance and a fallback; claims do not equal ownership. |
| Noxus | Prior incursions provide context for possible renewed pressure. | Defense can progress without a living Noxian tag or a Noxian war; a real border/war check gates any military escalation. |

The choices below are different strategies of the **same Trundle**, not evidence that the listed follower interests are organized factions or named offices. Grubgrack is a legendary model, not a recruitable ancient king; LoR's Tarkaz is not silently made FRT's general.

## D. Historical prologue

Use short recollections as playable focuses, not choices that rewrite history or grant Boneshiver a second time. All four cost **5 focus days** and lead directly to the political opening. Their small rewards represent present followers learning from past stories, not a historical change. The initial state gives no new equipment, character or territory.

| ID suffix / title | Prerequisite | Present-tense result |
| --- | --- | --- |
| `old_kings` · The Tales of Grubgrack | none | 5 political power (PP); remember the stories as stories. |
| `exiled_troll` · The Exiled Troll | `old_kings` | 5 army XP; recall the cost of unthinking raids and exile. |
| `ice_witch` · A Bargain with the Ice Witch | `exiled_troll` | 5 PP; acknowledge the existing alliance and its obligation without changing faction. |
| `boneshiver` · The Might of Boneshiver | `ice_witch` | 2% war support; the former chieftain's defeat is already past. |

These titles describe backstory. Boneshiver is a unique club, not a mine, an equipment stockpile or proof that ordinary trolls can wield True Ice.

## E. Political graph

All IDs below are proposed `FRT_` suffixes; check collisions at implementation. Unless stated otherwise, each costs **35 focus days**, requires FRT to exist, and rewards only FRT. Permanent modifiers use existing HOI4 modifier types only after version-specific syntax checks. Bonuses marked temporary last 180 days and do not stack with a repeat. Focuses are one-time. No numeric value is claimed balanced.

### Common opening

| ID · title | Prerequisite | Proposed effect and player-facing consequence |
| --- | --- | --- |
| `king_among_trolls` · A King Among Trolls | `boneshiver` | 25 PP and opening event: followers demand proof that the king can provide. One flavor acknowledgment; no false historic choice. |
| `challenge_chiefs` · Challenge the Rival Chieftains | `king_among_trolls` | Event: **boast and bargain** costs 25 infantry equipment and grants 5% stability; **defeat the loudest rival** costs 100 manpower and grants 5% war support. Each paid option requires its resources at selection. If neither is affordable, **wait and talk** costs nothing and grants neither bonus. All establish the same political gate. Neither annexes a country or kills a named existing character. |
| `gather_clans` · Gather the Clans | `challenge_chiefs` | 300 manpower and +5% recruitable population factor for 180 days; gathering is voluntary/small-scale, not a new population simulation. |
| `kingdom` · Establish Our Kingdom | `gather_clans` | 50 PP and unlock the three mutually exclusive policy commitments below. The name means Trundle asserts authority over followers, not automatic diplomatic recognition or map claims. |

### Route commitments

The first focus in each route is mutually exclusive with the other two. Each route has a domestic endpoint even if FRO disappears or every other country refuses. There is no automatic change of ruler or ideology. Existing faction and subject rules remain under the authoritative build's contract.

| ID · title | Prerequisite | Effect / consequence |
| --- | --- | --- |
| `witch_king` · The Witch and the King | `kingdom`; excludes `bow_no_one`, `worth_ruling` | 50 PP; acknowledge the bargain. Keep existing faction status, no new FRO obligation without consent. |
| `honor_bargain` · Honor the Bargain | `witch_king` | +5% stability; FRT prepares its own warbands. Does not command FRO. |
| `frostguard_stores` · Frostguard Stores | `honor_bargain` | FRT gains 100 infantry equipment through a **domestic stockpile preparation**, not an invented transfer. Flavor acknowledges reliance on the alliance. No foreign inventory is spent. |
| `witchs_price` · The Witch's Price | `frostguard_stores` | Choose: supply 100 infantry equipment from FRT stores for 5% war support and a temporary 5% defense bonus, or withhold it for 25 PP and no bonus. Neither option changes FRO's forces. |
| `allied_kingdom` · The Allied Kingdom | `witchs_price` | 5% defense on core territory for 180 days; unlock alliance epilogue when its conditions are true. This represents preparedness, not an automatic shared war or territorial expansion. |
| `bow_no_one` · A King Bows to No One | `kingdom`; excludes `witch_king`, `worth_ruling` | 50 PP; assert independent policy. No forced faction departure on completion; the player retains the normal diplomatic action if allowed. |
| `our_own_word` · Our Own Word | `bow_no_one` | +5% stability; the warband's oath is to Trundle. |
| `no_free_army` · No Free Army | `our_own_word` | +5% war support; does not revoke another country's scripted permissions. |
| `king_without_master` · A King Without a Master | `no_free_army` | If FRT is independent and not a subject, 50 PP; otherwise 25 PP as an organizational fallback. Does not falsely say FRT has left a faction. |
| `troll_sovereignty` · Troll Sovereignty | `king_without_master` | +5% core defense for 180 days; sovereignty epilogue requires actual independence and no faction-led claim of autonomy in its text. |
| `worth_ruling` · A Kingdom Worth Ruling | `kingdom`; excludes `witch_king`, `bow_no_one` | 50 PP; decide that a king should keep followers fed. This is pragmatic survival, not an assumed peaceful character conversion. |
| `share_the_kill` · Share the Kill | `worth_ruling` | +5% stability; make a promise the king can keep. |
| `winter_stores` · Stores Against Winter | `share_the_kill` | 100 infantry equipment and 5% construction speed for 180 days, representing preserved supplies and tools. No new food resource. |
| `terms_of_passage` · Terms of Passage | `winter_stores` | 25 PP; unlock an optional offer only after a shared cross-tag contract exists. Domestic fallback gives 5% stability; the focus itself never asserts acceptance. |
| `a_kingdom_that_lasts` · A Kingdom That Lasts | `terms_of_passage` | 5% stability and access to prosperity epilogue, conditional on the stores side quest and current survival. |

### AI and expected pacing

Proposed historical AI gives `witch_king` a strong preference (factor 10 versus 1 for alternatives), reflecting the existing alliance, but only when available; it is a preference, not a claim about a canon future. Player free choice always remains. AI uses bargain at `challenge_chiefs` if it has equipment, otherwise the strength option if affordable, otherwise the free fallback; it selects the canonical feast trick when the feast adaptation is enabled. No AI declares war automatically merely because a focus completes. Four 5-day prologue focuses plus four 35-day common focuses place route choice no earlier than day 160 with uninterrupted progression. Five 35-day route focuses place its endpoint no earlier than day 335. Side content competes for focus time; none is a mandatory hidden wait.

## F. Side quest graph

All branches begin at `king_among_trolls` unless specified and remain accessible under every political route. Side-quest state is recorded once at event resolution; no polling or repeatable resource system is proposed.

| ID · title | Prerequisite | Outcome |
| --- | --- | --- |
| `rumors_yettu` · Rumors of Another King | `challenge_chiefs` | 25 PP; Yettu's ambition reaches the southern warband. Only enabled if the author selects the pre-feast opening adaptation. |
| `north_path` · The Northern Path | `rumors_yettu` | 5 army XP; Trundle meets Little Sligu, whose guide choice reflects his own interests. No transfer or diplomatic access is implied. |
| `feast` · A Feast Fit for a King | `north_path` | The event below settles the direct rivalry; both outcomes leave FRT a playable path forward. |
| `northern_clans` · Gather the Northern Clans | `feast` settled | 300 manpower if the feast succeeded; 150 if Yettu escaped. Both grant 5% stability. These are followers, not full unification or conquered states. |
| `old_tales` · The Old Kings | `king_among_trolls` | 25 PP; hear contrasting Grubgrack tales without declaring a legend historical fact. |
| `legend_club` · The Club and the King | `old_tales` | 5% war support; followers recognize Boneshiver. No artifact manufacture. |
| `hunt` · Feed the Horde | `gather_clans` | 100 infantry equipment and 5% stability; productive hunts and recovered equipment are narrated separately. |
| `preserve_food` · Keep Meat for Winter | `hunt` | 25 PP and +5% stability; records stores for the prosperity epilogue. Does not model a food commodity. |
| `loot` · Loot and Craftsmanship | `hunt` | 100 infantry equipment; salvage and domestic repair, no special equipment archetype. |
| `fortresses` · Troll Fortresses | `loot` | One land fort in an owned and controlled eligible province in FRT's capital state; if no eligible controlled province exists at completion, 100 infantry equipment instead. State ownership/control must be rechecked at settlement. |
| `warbands` · Troll Warbands | `gather_clans` | 10 army XP; ordinary infantry organization. No division magically appears. |
| `siege` · Break Their Gates | `warbands` | 5% attack for 180 days; siege methods without an unsupported new siege unit. |
| `eastern_intruders` · The Eastern Intruders | `warbands` | 5% defense for 180 days; recognize the possibility of new incursions, not a mandatory duel or claim on Noxus. |
| `watch_passes` · Watch the Passes | `eastern_intruders` | 10 army XP and 5% planning speed for 180 days; no prerequisite that Noxus exists. |
| `human_question` · The Human Question | `kingdom` | Choose **protect the hunting ground** (+5% core defense for 180 days) or **seek terms** (25 PP and optional future offer). No automatic foreign opinion, treaty or annexation. |
| `kingdom_and_neighbors` · Kingdom and Neighbors | `human_question` | 5% stability. Text reflects chosen stance; acknowledges that neighbours can resist. A treaty is described only if the recipient explicitly accepted a separately implemented contract. |

### Feast event proposal

At the cave, the player sees Yettu's size, northern independence, Little Sligu's position and the risk of simply smashing the rival. **Outwit him:** Trundle hides meat and makes the cut; Sligu encourages the imitation, Yettu kills himself and FRT gets 5% stability plus the `feast_won_by_cunning` history flag. **Challenge him openly:** Trundle forces a confrontation; Yettu escapes, FRT loses 100 manpower and gains 5% war support, recorded as `feast_yettu_escaped`. The paid confrontation is available only with 100 manpower; the cunning option remains available regardless. This is an explicit alternate, not a claim that the story says Yettu escaped. Neither option changes a foreign country. The successful outcome does not make Little Sligu an advisor or automatically transfer territory. If the author selects an already-completed feast for 990, remove this event and replace `rumors_yettu → north_path → feast` with a history acknowledgment plus a new, unnamed northern loyalty challenge; use no invented successor as established canon.

### Cross-country and territorial outcomes

The allied route's future joint expansion, a human non-aggression pact or recognition, and a larger troll empire are **interfaces, not completed promises**. The regional handoff defines the offer lifecycle, but does not specify these individual agreements. Do not implement them until a specific coordinated design establishes recipients, consent/refusal, ownership, costs, war-state checks and callbacks. A valid conquest must follow ordinary war, occupation and settlement rules. Recognition requires an actual recipient and acceptance; a unilateral focus cannot grant it. Regional consolidation is an earned endgame extension, not a core-state giveaway. If the target is missing, at war with FRT, changes tag or refuses, the domestic endpoints above remain reachable. FRT cannot consume or modify another country's stockpile, faction, subjects, troops, leaders or state through an unagreed effect.

### Shared-focus compatibility finding

At pinned source `03d9348d`, `generic-freljord.txt` imports `industrial_effort`, `army_effort`, `aviation_effort`, `naval_effort`, `political_effort` and `FRELJORD_destiny_of_freljord`. Destiny's availability in `freljord_shared.txt` checks a late political focus only for `generic_freljord_focus` or `generic_focus`, or Ashe's focus for `ava_focus`. A newly named FRT tree would match none of those branches. Simply importing Destiny could therefore omit the existing late-political prerequisite; its placement offsets also name only the existing Freljord generic and Avarosa trees. This is a source-level compatibility risk, not proof of an in-game regression.

Before implementation, the shared owner must decide and test a dedicated-tree prerequisite and placement that preserve intended access without silently relaxing it. Retain or deliberately replace the five generic shared branches only after comparing their actual rewards and the approved FRT graph. Do not modify the shared focus or selector unilaterally. This finding agrees with the regional handoff's preservation rule and does not propose a change to FRO, NTA or other country content.

## G. Endings and epilogues

Propose a one-shot FRT country event, available by decision after **one political endpoint plus `northern_clans` and `preserve_food`**, with the player still controlling at least one state. If the proposed feast is historical, the alternate northern challenge replaces `northern_clans` as a prerequisite. The event is optional and does not end the campaign. It checks current conditions at firing; separate paragraphs may coexist, rather than reducing the entire history to one score.

| Paragraph | Condition at firing | Representative meaning |
| --- | --- | --- |
| The Witch's King | `allied_kingdom`, FRO exists and the countries are in the same faction | Boneshiver remains a sign of a bargain that has strengthened the king and tied his fortunes to the Witch. No assertion of subjugation. |
| A Broken Bargain | `allied_kingdom`, but the alliance condition above is false | The king once counted on the Witch; now his followers must judge him without that promise. No claim about who broke it. |
| No Master | `troll_sovereignty` and FRT is independent | Trundle asserts that his warbands answer to him. Faction membership may remain, so the wording does not claim diplomatic isolation. |
| A King Worth Following | `a_kingdom_that_lasts` and `preserve_food` | Kept stores and shared kills give followers a material reason to stay. No promise of permanent abundance. |
| A Clever Victory | `feast_won_by_cunning` | The tale of Yettu's feast is told as a victory of cunning and Sligu's timely help. |
| Strength and a Rival | `feast_yettu_escaped` | A rival escaped, and the king's strength must still persuade those who remember. |
| Northern ties | `northern_clans` | Some northern followers have joined or pledged support; the story does not claim all the north is united. |
| Territory | Any relevant currently controlled conquered state, after an approved mapping exists | Mention only held places; losing them before the epilogue removes the claim. No fabricated recognized empire. |

If FRT is annexed or has no controlled state, the epilogue decision is unavailable; it may appear again if a valid FRT returns and still satisfies the predicates. Add no event on a different country to simulate an ending. Verification must check mutually exclusive route text, alliance loss, Yettu outcomes, owner changes, and save/reload before and after firing.

## Canon and counterfactual review

| Route | First divergence / verdict | Bridge or limit |
| --- | --- | --- |
| Alliance | Continuing the existing bargain: **credible as framed**. | Do not equate allied with obedient or claim Lissandra disclosed her secrets. Any jointly planned expansion needs both sides' actual consent and means. |
| Sovereignty | The oath to Trundle rather than reliance on the Witch: **credible with a missing bridge**. | A real faction exit is a separate player action; a durable split needs motives, reaction and the shared diplomacy contract. The domestic endpoint makes no claim it occurred. |
| Material kingdom | Deliberately keep food and followers rather than spending everything on immediate raids: **credible as framed**, consistent with his childhood observation. | Sustainable production and safe relations are player achievements, not proof of a benevolent democracy or unconditional peace. |
| Northern unity | Recruiting supporters after the rivalry: **credible with limits**. | Full unification or territorial empire requires distinct communities' submission or conquest and map evidence. The present focus awards followers only. |
| Yettu duel | Alternative to the canonical feast: **uncertain at 990**, plausible as an explicit divergence if the author places the meeting after start. | Story provides no verified 990 date. If the event is already past, don't replay him; supply the replacement described above. |
| Noxian encounter | A later border crisis is plausible but the specific duel date is **uncertain**. | No mandatory reenactment; check actual Noxian war, location and the authored chronology before offering a real campaign. |

## Mandatory verification and shared handoff

1. Resolve exact target branch/commit, game version, dependencies and active playset. Confirm `FRT`, ownership, `FRT_trundle`, existing starting alliance and focus-tree selection on that exact build. Never create or switch worktrees without explicit user request.
2. Check unique IDs, all prerequisites and exclusions, shortest dates, every event and fallback, each cost before deduction, current-state control at reward, flag exclusivity, FRT-only scopes, localized tooltips and AI priorities. Compare the replacement tree with any inherited shared focuses so existing working access is not silently removed. Check art bindings without replacing accepted artwork.
3. Apply the [regional technical handoff](<Freljord 990/Regional Technical Handoff.md>): preserve intended shared-focus access, treat Destiny and Union as separate from this tree, and use an issuer-owned, timed offer with recipient accept/refuse and settlement checks for any future agreement. The standalone test baseline excludes separate Workshop Runeterra, Quarior and Azir; a combined build needs a separate adapter and layer audit. No country design may unilaterally implement a recipient's response. This document does not authorize changes to any other country.
4. Run static checks, then native tests of all three policies, both feast results or approved historical alternative, foreign refusal/unavailability, loss and regain of territory, save/reload, AI selection and multiplayer. Record exact build and outcomes separately. Route native checks through the applicable project playtest procedure and current cross-chat authorization.
5. Document unresolved 990 chronology, any unimplemented interface, balance changes, and test failures at each phase boundary. Do not call the country complete from static validation.
