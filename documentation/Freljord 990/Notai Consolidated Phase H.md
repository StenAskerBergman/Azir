# Notai — consolidated Phase H approval handoff

28 November 2026 · **Phase H approved; independent NTA implementation in progress.** The author approved the consolidated design in the Freljord Development Coordinator chat and confirmed **APPROVE ALL** directly in the country chat, directing independent implementation while regional interfaces remain open. Country owner: [Develop Freljordian focus tree](codex://threads/01a22003-c4cd-7212-9c4b-b950ba0ec6a3). Regional technical baseline and implementation boundaries: [Regional Technical Handoff](Regional%20Technical%20Handoff.md). Approval does not establish implementation, integration or verification.

This document supersedes, for future Notai design decisions, both the earlier [27-focus approval handoff](Notai%20Focus%20Tree%20Approval%20Handoff.md) and the separate proposal in [Develop Runeterra focus trees](codex://threads/01a21ff9-ca83-7240-85f3-f78ad5c28731). Both remain historical records; neither was approved separately. Exact numerical balance and shared dependencies remain open.

## Premise and evidence

In the pinned Freljord branch, NTA starts as a neutral, landed chiefdom in 248/249, with capital 249, one seven-battalion escort, and `neutrality_idea` plus `NTA_notai_musicians`. Those are **mod premises**, not evidence of a fixed canon homeland or central government. Its mapped economy and army are game abstractions. Generic tree selectors tie; actual tree assignment has not been observed. WIN has a recorded land border; AVA has a shared political influence interface. The full effective diplomacy and target package still require native checks.

The two proposals cite [Frozen Hearts](https://universe.leagueoflegends.com/en_US/story/frozen-hearts/) for a travelling caravan, Layka and Nunu, the knotted heart-song and Anivia as hope and freedom; a [readable attributed text](https://luis.toino.pt/story/frozen-hearts) also shows that some villages distrust Notai traders or fear the winter accompanying them. Welcome is therefore not automatic. The [League Wiki Notai index](https://wiki.leagueoflegends.com/en-us/Universe%3ANotai) and [Notai Puppeteers card index](https://wiki.leagueoflegends.com/en-us/LoR%3AList_of_cards_from_The_Path_of_Champions) support the travelling/storytelling theme; the card's title alone does not establish an institution. [Riot confirms Song of Nunu is canon](https://www.leagueoflegends.com/en-us/news/dev/tl-dw-champs-lore-more-dev-update/), but the exact relationship between its events, the conflicting attack accounts and this campaign is unresolved. A wiki chronology places the caravan attack in 991; that is a secondary date, not an approved fixed mod event. The campaign's 990 Prime coexistence premise does not settle this family's status.

The branch capital is in state 249 Naljaag. In [Stone Cold](https://therune.lol/lore/stories/nunu-color-story/), the village Naljaäg is cursed; Nunu and Willump restore its water, but the curse remains. A village and a game state are different scales: the story does not establish a Notai capital, a state-wide curse, or its condition at the 990 start. Do not force the story or set that condition without a continuity decision. The [reproduced biography](https://liquipedia.net/leagueoflegends/Nunu_%26_Willump) describes unidentified raiders and Frostguard taking survivors to safety, while the Notai wiki attributes the attack to Frostguard; that attribution remains unresolved.

Therefore the opening portrays seasonal travel and a generic road emergency. It does not identify an attacker, decide Layka's fate, force Nunu's separation or recruit a named champion. A camp gathering is an invented temporary forum, not a claimed historical institution. Named-character involvement, the actual attack, its date and outcome require separate lore and author decisions before any such episode is built.

## Reconciliation and decision register

| Element in the original proposals | Disposition in this proposal | Reason, evidence and remaining dependency |
|---|---|---|
| 27-focus graph: independence, AVA shelter, tribal compact | **Retained, refined.** These are the only exclusive national directions. | Clear sovereignty choices suitable for the branch start; AVA and compact recipients retain agency. Native interfaces unverified. |
| Open Roads, Common Hearth, Guarded Caravans as three internal political paths | **Merged** into all-path choices on hospitality, stores and escorts. | They complement, rather than compete with, the external sovereignty fork. A camp can protect a road and negotiate shelter. |
| Seven-focus historical/start sequence | **Retained, revised.** Early events describe a living culture and 990 situation; side branches start before the fork. | Preserves history without letting the player rewrite an established biography. |
| Promise and consequence mechanic | **Retained, simplified** to one optional escort promise with a 90-day deadline and visible state. | Makes choices matter without a general-purpose trust system or region-wide scan. Exact engine hook requires testing. |
| Culture, winter stores, travel and escort side quests | **Merged.** Four short chains stay available to all routes. | Serves both proposals and the branch's existing escort; modest mechanics only. |
| Layka, Nunu, yeti discoveries and Anivia as actors | **Deferred**, not erased. Songs and belief remain; no named character is assigned a role or fate. | 990 status and source accounts are unresolved; character-lore review is mandatory. |
| Coercive takeover and civil war | **Discarded for this first design.** | Neither is required to give meaningful decisions to a small mobile community; no sourced belligerents or map contract. Reopen only with a concrete proposal. |
| Protection and voluntary integration | **Revised.** A non-subject protection agreement is the designed path; annexation or subject conversion is not its automatic reward. | Country response and genuine autonomy matter; existing shared systems may still subjugate or annex NTA. Any new subject or integration option needs separate approval and player-control design. |
| Foreign compact / regional faction | **Retained as limited bilateral agreements**, with domestic fallback; no new faction. | Avoids duplicating faction rules or binding neighbors without consent. Eligibility and an actual partner must be verified. |
| Country epilogue reflecting conduct | **Merged**, once only, delayed until peace, with outcomes for refusal, invalidated promise and lost states. | A local decision does not shield NTA from another country's existing Union. No epilogue for a nonexistent tag is promised. |
| Mandatory or preventable canonical caravan attack | **Deferred.** | Neither proposal's alternatives are established by the 990 premise; the first version does not present a fabricated canonical result. |

## Focus graph

All 27 focuses are proposals. Standard duration **35 days**; political commitment focuses P1, P4 and P7 are **70 days**. The focus IDs below are specification labels, not reserved production IDs. Independent side branches may be completed before or after the political commitment. `→` means prerequisite; completing one of P1/P4/P7 excludes the other two.

```text
S1 Songs on the Wind → S2 Thread Between Camps → S3 When Snows Settle
       │                       │                         ├→ C1 → C2 → C3
       │                       └→ L1 → L2 → L3          └→ E1 → E2
       └──────────────────────────────────────────→ S4 Burden of Road → D1 → D2 → D3
                                                    ↓
                                  S5 Call Caravans → S6 Guard Camps → S7 Road of Our Choosing
                                                                    ├→ P1 → P2 → P3  Independence
                                                                    ├→ P4 → P5 → P6  Avarosan shelter
                                                                    └→ P7 → P8 → P9  Tribal compact
```

In the diagram, C1, L1 and E1 require S3, S2 and S3 respectively; D1 requires S4. S4 requires S3. The horizontal branches do not gate S5–S7. Mainline S5 requires S4; S6 requires S5; S7 requires S6. 7 shared + 9 political + 11 side focuses = 27.

### Shared opening: focus and event specifications

Rewards use bounded categories pending branch balance and valid modifier checks; no new building or numeric grant is implied. Each entry's prerequisite is shown above; all are available while NTA exists and has not capitulated unless a narrower rule is stated.

| ID / focus | Completion and player-facing outcome |
|---|---|
| S1 Songs on the Wind | Introduce travelling song and Anivia through a short historical text; small stability reward. No fixed direction, speaker or deity is asserted. |
| S2 The Thread Between Camps | Introduce the temporary gathering; small political-power reward. Unlock culture chain L1. |
| S3 When the Snows Settle | Explain seasonal movement; modest supply preparation. Unlock C1 and E1. |
| S4 The Burden of the Road | Trigger **Road Choice** below; unlock D1. No attacker or canon event is asserted. |
| S5 Call the Caravans Together | Trigger **Gathering**, reflecting any resolved escort choice and culture/store choices; leave all three political paths available. |
| S6 Guard the Winter Camps | Modest defensive army experience or temporary defensive preparation; does not spawn a new army. |
| S7 A Road of Our Choosing | Reveal the three mutually exclusive political commitments. No immediate foreign transfer. |

**Road Choice:** NTA chooses (a) promise an escort, (b) offer limited supplies without a promise, or (c) decline honestly. Option (a) opens a single visible 90-day timed task and records `pending`; player can allocate a modest equipment/PP cost through a decision to fulfill it. Fulfilment records `kept` and a modest reward; deliberately letting a still-possible task expire records `broken` and a modest stability penalty. If war, annexation or loss of a required route makes it impossible before the deadline, close it once as `invalidated`, explain why and apply no broken-promise penalty. Options (b)/(c) record no promise; declining is never treated as a breach. Exact cost, route eligibility and cancellation hook must be selected against the pinned branch and exposed in the tooltip before implementation. No recurring world scan.

**Gathering:** A short NTA event summarizes the actual promise state and a domestic preference—welcome guests, share stores or prioritize escort readiness. Each option offers a small, comparable bonus and sets one descriptive policy flag for flavor/epilogue; none locks a national path or establishes a permanent parliament. If the escort is pending, say so and allow its later outcome to appear in the ending.

### Three mutually exclusive political paths

| ID / focus | Gate, event and consequence |
|---|---|
| P1 Keep Our Own Counsel | S7; excludes P4/P7. Declare independent intent, with no automatic treaty. |
| P2 Safe Passage by Agreement | P1. If a verified eligible neighbor exists and both sides can negotiate, send an access/non-aggression offer; recipient may accept or refuse. If no valid recipient, make a domestic road-preparation choice available. Never silently take territory. |
| P3 The Road Remains Ours | P2. If NTA still exists, give a modest domestic reward; record whether independence survives. Unlock its ending when eligible. |
| P4 Ask for Avarosan Shelter | S7; excludes P1/P7. If AVA exists and is eligible, send a time-limited request; AVA accepts or refuses. Missing, hostile or ineligible AVA immediately selects refusal/unavailable fallback. |
| P5 Terms at the Hearth | P4. On AVA acceptance, NTA may accept a documented **non-subject** defensive/access agreement or decline the terms. On AVA refusal/unavailability, offer self-reliance with comparable modest domestic benefit. Recheck both parties before applying any agreement; no automatic faction or autonomy change. |
| P6 Protection with a Voice | P5. Record accepted agreement or independent fallback accurately and unlock ending. If war or annulment ended the agreement, do not claim it still protects NTA. |
| P7 Invite the Traveling Neighbors | S7; excludes P1/P4. Offer one verified, existing, independent, eligible regional neighbor a bilateral arrangement. A recipient can refuse; do not nominate a subject as an independent signatory. |
| P8 A Compact of Open Roads | P7. On acceptance apply only the agreed supported pact/access; on refusal, invalidation or no recipient, provide a domestic alternative. No automatic new faction, annexation or chain of offers to every tag. |
| P9 No Hearth Stands Alone | P8. Record whether a partner accepted and whether the agreement still exists; unlock ending, including the solitary fallback. |

The recipient, precise diplomatic effect, AI acceptance weights and timeout must be set after tracing the branch's legal effects, faction rules and eligible countries. Until then these are bounded **interface specifications**, not claimed working scripts. Incoming `FRELJORD_embrace_notai`, influence, puppet and Union effects remain possible across all three paths; the player must not be promised protection against them.

### Side branches: eleven focuses

| ID / focus | Prerequisite and specified effect |
|---|---|
| L1 The Heart-Song Knots | S2; storytelling vignette, modest stability. |
| L2 Teach the Next Verse | L1; modest political-power or stability reward. |
| L3 The Stories We Keep | L2; record cultural-preservation flag for the epilogue, no invented written archive. |
| C1 Follow the Frost | S3; modest logistics preparation, seasonal travel. |
| C2 A Place by the Fire | C1; domestic hospitality choice and modest stability, acknowledging that some villages may distrust or fear the caravans; no foreign grant without acceptance. |
| C3 Repair the Traveling Carts | C2; modest supply/repair benefit using a supported modifier. |
| E1 Food for the Next Crossing | S3; modest equipment or supply preparation, conditional on an actual supported resource. |
| E2 Trade at the Hearths | E1; modest economic bonus; actual foreign trade/access requires eligible consenting partner. |
| D1 Eyes Along the Road | S4; small recon or planning benefit. |
| D2 An Escort, Not an Army | D1; defensive bonus to existing forces, no free division. |
| D3 Shelter the Scattered | D2; modest recovery/stability and a flag for survival text. Does not restore lost states. |

Rewards are intentionally **not balanced numbers**: the country owner must propose exact magnitudes against the generic tree, NTA's existing spirits and actual version/DLC effects, then verify tooltips. This is not permission to add an unsupported custom resource, building slot or named hero.

## Foreign response, ending and AI contracts

Every offer identifies a single issuer/recipient, cost and response window; offer, response and settlement revalidate both tags, war and authority. Record accepted, refused, unavailable and expired distinctly. Stale replies do nothing; pending costs and rewards settle once. A faction invite is separate from a pact and separate again from a transfer of sovereignty. If an offer fails, P2/P5/P8 remain completable through their domestic fallback.

After P3, P6 or P9, a surviving non-capitulated NTA receives exactly one ending when at peace. If at war, defer with a targeted recheck at peace or a limited visible decision; never grant multiple endings across save/reload. Conditional paragraphs report the selected path, actual current agreement, partner refusal, the escort's kept/broken/invalidated/no-promise state, cultural flag and ownership or loss of 248/249. If the tag has ceased to exist, no country event fires; a recipient-side annexation epilogue is outside this design. An outstanding escort task must resolve or invalidate before the ending.

For historical AI, propose independent/diplomatic caution, domestic preparation and honest refusal where it cannot fulfil a promise. AI must not select an unavailable partner, pay twice, loop offers or fabricate a kept promise. Exact weights need balance review. Default behavior is a design proposal, not evidence of current AI behavior.

## Regional integration and implementation backlog

1. **Before implementation:** author approves the consolidated campaign direction; owner completes outstanding lore and 990 chronology review. The requested full texts/comics, exact attack accounts, ownership of cultural content and source access limitations remain recorded in the previous handoff. No character changes without the required character-lore workflow.
2. **P1 build and shared interfaces:** use the pinned standalone target in [Regional Technical Handoff](Regional%20Technical%20Handoff.md); confirm target game version and NTA tree selection. Trace NTA access direction, `FRELJORD_embrace_notai`, influence thresholds and callbacks, puppet/annex/Union effects, AVA's response and eligible compact partners. Resolve dedicated-tree selector without removing deliberately retained shared focuses.
3. **P1 implement after approval:** country owner specifies exact focus IDs, localization keys, supported rewards, valid partner and timed-event hooks; collision-check existing flags. Implement opening and one promise, then political paths and all refusal/invalidation cases. Keep original offers and receiving-country autonomy intact.
4. **P2 content and balance:** implement side chains, path-sensitive ending and AI. Trace normal and aborted cases, current/original tags, equipment costs, absent or annexed recipients, war and external absorption. Review readability and no duplicated modifier authority.
5. **P1 verification after implementation:** static checks and actual engine references, then fresh 990 tree selection, every political route, AVA/neighbor refusal, absent recipient, honest decline, successful/failed/invalidated promise, war/peace, state loss, incoming shared absorption and save/reload. Two-player test simultaneous cross-country offers and matching build. Record each evidence level separately.

**Country research review, 28 November:** The [regional technical handoff](Regional%20Technical%20Handoff.md) agrees with the branch evidence for NTA's neutral start, selector tie and incoming absorption risk; no evidence-backed disagreement was found. Its source baseline and contracts supersede assumptions about the installed playset. In particular, Destiny requires more than 100,000 army manpower and Gather/Impose require absence of `neutrality_idea`. The proposed compact does not bypass or automatically reuse those gates. The [additional research continuation](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22003-c4cd-7212-9c4b-b950ba0ec6a3/Notai%20research%20continuation.md>) records further source and state-economy observations. Exact interface, source coverage, state-249 continuity and native tests remain open.

## Approved Phase H scope

The approved campaign structure comprises three external sovereignty paths; all-path culture, stores and escort branches; one optional escort promise; a peace-time conditional ending; and no forced canonical caravan attack, new subject conversion or civil war in the first version. Exact balance, unverified source details and technical integration remain open after design approval. Shared responses and mechanics remain under regional coordination.

## Phase I staging receipt — 28 November 2026

**Avarosan shelter review:** [NTA–AVA reconciliation](NTA%20AVA%20Shelter%20Reconciliation.md) finds the proposed one-way guarantee compatible in principle with the approved non-subject path, conditional on explicit AVA and NTA consent and verified engine behavior. The proposed 30-day recipient response and 180-day offer window are routine integration parameters. The review specifies distinct pending versus refusal/expiry states and truthful current-guarantee narration; shared scripting remains disabled and native verification is open.

The NTA-only draft overlay is under `C:/Users/stena/.codex/visualizations/2026/11/28/01a22003-c4cd-7212-9c4b-b950ba0ec6a3/nta-overlay/`, based on the pinned branch SHA `03d9348d9424b77940c7a2553b56f2cab354ec91`. It is a collection of new files, not a build, worktree, installed mod or integrated branch change. It contains a 27-focus draft graph, domestic opening and choices, timed escort mission, local fulfillment decision and an independent-route-only epilogue draft. Its provisional numerical values, art and layout need balancing and review. The foreign routes and the independent passage step are explicitly unavailable pending their shared contracts. The protection and compact effects and endings are not implemented. The generic economy/military/political roots are imported; Destiny is intentionally not imported until the coordinator resolves its gate and placement. The draft tree is therefore incomplete and must not be shipped as a finished campaign.

Static checks passed for balanced braces, unique focus IDs, local prerequisites and localization keys, and event references; the installed engine's documentation and vanilla examples were checked for timed missions, equipment checks and effects. These are structural checks, not evidence that the engine loads or runs the content. Selector, layout, effects, cancellation versus expiry, actual support-equipment affordability, AI, epilogue conditions, diplomatic outcomes, save/reload and multiplayer remain unverified. The regional coordinator received the tree ID, weight, proposed gate, local coordinates and incomplete interfaces. A full standalone test requires a reconciled package and the project's authorized playtest route.

The coordinator reports a [diagnostic shared Destiny patch](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22009-dea9-7b83-882b-1c6b85590b90/freljord-shared/WIN-NTA-destiny-compatibility.patch>) that applies to the pinned file and uses the proposed NTA finale gate. Its source coordinate scan reports no same-cell collisions at offset `(0,0)`; that is not native layout evidence. The NTA overlay deliberately continues to omit the Destiny import until a combined package is reconciled and tested. Independent bitmap research found NTA's raw land contacts to DEL, WIN, FRT, RSW and TOK, not LFR; no travel route or compact eligibility is established by this alone. RSW belongs to AVA's faction and FRT to FRO's faction; LFR is a possible regional lead without a confirmed NTA land edge. The coordinator owns the recipient and instrument contract. A non-aggression pact is not a defense pact.

The domestic draft gives the cart spirit a proposed 5% supply-consumption reduction and the escort spirit a proposed 3% army-defense bonus. Both use modifiers present in the installed documentation; they are provisional balancing choices, not observed gameplay. The timed promise requires 20 support equipment and 10 political power; the branch's starting NTA force does not establish an available stockpile, so affordability must be tested. The mission checks loss of control of state 248, war and capitulation; literal route travel is not modeled. Annexation may eliminate the country before invalidation can be recorded. The independent ending is currently unreachable because its preceding regional passage focus is deliberately gated. Other two endings are not yet implemented. Exact evidence and six file hashes belong to the [staging receipt](<C:/Users/stena/.codex/visualizations/2026/11/28/01a22003-c4cd-7212-9c4b-b950ba0ec6a3/Notai%20staging%20receipt.md>).

## 15 December live diplomacy

The live Azir checkout contains the NTA tag and 248/249 opening. The dedicated NTA passage and AVA shelter scripts are now wired. WIN is the passage counterpart based on the verified border. The offered instrument is non-aggression and grants no travel right. AVA shelter uses two independent consents for an ordinary guarantee. Both diplomatic paths retain domestic outcomes. The dedicated NTA_prepare_for_regional_annexation effect is ready for #104 to call in NTA scope immediately before absorption. Its live caller, selector and Destiny remain with #104.

Open design choice. The compact signer and instrument remain undecided. Red Snow offers a direct border and small-tribe reciprocity but it belongs to the Avarosan faction. A pact with Red Snow would represent local cooperation by a sovereign faction member. An unaffiliated signer would make the route more clearly independent, but the reviewed map has not established a suitable direct neighbor. Recommend Red Snow if faction membership is allowed and the compact can deliver a concrete reciprocal benefit. Until this choice is settled, the staged compact fallback remains the live result.

PT REQUEST: current live Azir checkout with completed NTA and coordinator changes — record actual HOI4 version — all three NTA endings — Workshop Runeterra plus local Azir, optional Radio, separate Workshop patch disabled, Fresh NTA 990. Start each exclusive route from the common fork. Confirm WIN pact requires consent and grants no access. Confirm AVA can refuse, AVA offer alone grants nothing, NTA acceptance grants a guarantee if valid, and expired or invalid offers permit domestic completion. For compact, check partner acceptance/refusal and loss against the final contract. At peace and after escort resolution, each finale should unlock exactly one ending with current diplomatic status. Check a reload before settlement and after the ending, and Union absorption with a pending offer. Hold this request until the compact and Union integration are present — Develop Notai.

Follow-up verification. The live Anschluss handler now calls NTA_prepare_for_regional_annexation in NTA scope when the absorbing country has FRELJORD_UNIFIED. Passage and shelter now use guarded delayed events for reply and offer expiry. Cleanup clears those same phase flags, so a delayed callback cannot settle a cleared request. Refusals during an invalid offer record invalidation when the request is still open. Static checks found 27 focuses and 11 unique events with resolved event calls. Native coverage is pending, including exact deadline ordering and whether the Union dispatch satisfies the caller flag at runtime.

Union source audit. The live unite_freljord decision sets FRELJORD_UNIFIED before sending Anschluss.1. In Anschluss.2 the annexing option is restricted to FROM.FROM. Its FROM block checks NTA and the absorbing ROOT's FRELJORD_UNIFIED flag, calls Notai cleanup and then proceeds to transfers and annexation. The cleanup clears both request prompts, the passage reply, the shelter reply and offer, and the escort deadline. The live source therefore covers the accepted Union path. Test refusal separately to confirm the country survives and the Notai request stays open. Native event scopes and deadline ordering remain unverified. Include one run with an existing AVA guarantee and one without when checking the shelter ending.

Repository validation on the live checkout reported 98 issues. None of the emitted diagnostics named the Notai focus IDs or the three Notai event namespaces. The reported issues include DEM_fordemacia and shared generic focus localization. This does not establish a clean repository or native Notai behavior. The compact signer and instrument remain the implementation gate, and the live three-ending playtest remains queued behind that gate.
