# Troll Kingdom — Phase H approval handoff

28 November 2026 · **Phase H approved: APPROVE ALL. Phase I in progress; implementation and verification are not complete.** This is the authoritative Troll Kingdom design; it supersedes the focus graph and undecided chronology in the earlier [design draft](../Troll%20Kingdom%20-%20Design%20Handoff.md). Read its [research and audit](../Troll%20Kingdom%20-%20Phase%20A%20and%20B.md) for evidence and the [regional technical handoff](Regional%20Technical%20Handoff.md) for the binding coordination baseline. Values below require balance and engine verification. A historical focus or event does not change the start retrospectively.

**Approval procedure:** `APPROVE ALL` accepts the recommendations in section E and authorizes FRT Phase I within this documented scope, subject to the identified shared-owner and build blockers. `APPROVE WITH CHANGES` authorizes the same scope with specified decision overrides. `REVISE` requests a revised review. `HOLD` preserves the proposal. Silence, partial feedback and approval of one decision are not Phase H approval. New shared regional mechanics, other-country changes or a material scope change still require the corresponding authorization and coordinated owner; this handoff does not give FRT unilateral authority over them.

## A. Executive summary

At the **990 AN branch start**, FRT owns state 261; `FRT_trundle` leads an independent member of FRO's faction, with one ordinary infantry division. This is source evidence from Freljord commit `03d9348d9424b77940c7a2553b56f2cab354ec91`, not native confirmation. Lissandra gave Trundle Boneshiver, and he already defeated his old chief. On 28 November the author **approved** a campaign premise that the Yettu feast has not yet occurred. That is a 990 adaptation of an undated story, not a claim Riot dated it to 990.

Trundle must hold southern followers together while an ambitious northern king threatens his authority. His tools are intimidation, a terrifying weapon, cunning, promises of food and command of warbands. Southern followers seek shares and safety; northern groups value their own chiefs; Yettu wants kingship and a horde; Little Sligu has reasons to survive a stronger king. These are personal interests, not invented modern parties. The Frostguard alliance offers opportunity and obligations without making FRT a subject; WIN and nearby communities can resist; Noxian incursions are a possible threat. FRT cannot promise another country’s forces, land, acceptance or secrets.

The campaign progresses through survival, the northern confrontation, a political settlement, and a regional ambition. **The distinctive mechanic is a small set of remembered commitments**, not a new population or food economy: the method used against Yettu changes who will cooperate, what obligations must be met and what route or recovery decisions become available. The player spends ordinary PP, manpower and equipment. Territorial integration means ordinary occupation management or a specifically coordinated agreement; no state or core is awarded merely for beating Yettu.

**Preserve:** Trundle, the existing state and independent FRO faction relationship, existing generic and shared focus access, decisions, Council, Destiny, Union, diplomacy, character roles and accepted art. The dedicated tree and FRT-owned domestic event/decision/idea/localization files are proposed; cross-country responses and shared-focus adjustments remain with their owners. No gameplay file has been changed. The author has approved the 990 feast placement and the direction of tribal kingship and cunning; the tree, numerical values and alternate outcomes below have **not** been approved.

## B. Complete proposed focus tree

Every focus identifier is proposed with prefix `FRT_` and must pass collision and HOI4 1.19 checks. Default focus cost is **35 days**; the four historical focuses cost **5 days** each. A focus gives FRT-only effects unless explicitly marked as a coordinated offer. Percentages are percentage points for stability/war support and relative modifiers for other statistics. Resource costs require sufficient unreserved resources at selection; where unavailable, a no-cost fallback remains. Equipment means ordinary infantry equipment. Actual ownership, controller, recipient, current tag and original tag must be checked on settlement. No focus auto-declares war or annexes a country.

```text
old_kings → exiled_troll → ice_witch → boneshiver → king_among_trolls
  → challenge_chiefs → rumors_yettu → north_path → feast → settle_north
       ├─ witch_king → terms_with_witch → pay_the_price → allied_kingdom
       ├─ bow_no_one → fend_for_ourselves → test_the_oath → sovereign_kingdom
       └─ worth_ruling → chieftains_bargain → common_hunt → kingdom_that_lasts

king_among_trolls → old_tales → legend_club
challenge_chiefs → hunt → preserve_food → winter_reserves
                        └→ loot → fortresses
challenge_chiefs → warbands → train_warband → break_gates
settle_north → human_question → borders_and_bargains
settle_north → eastern_intruders → watch_passes
settle_north → territorial_ambition → hold_what_we_take
one political endpoint + settle_north → kings_legacy
```

`witch_king`, `bow_no_one` and `worth_ruling` are mutually exclusive **policy commitments**. Expansion is a compatible ambition, not a fourth mutually exclusive ideology. A northern pact is a settlement, not a modern constitutional faction; it can make the pragmatic route easier but cannot permanently block another route. Historical AI prefers the existing Frostguard relationship; the canonical feast result is its default.

### Opening and prologue

| Focus / prerequisite | Problem, decision and result | Future relevance |
| --- | --- | --- |
| `old_kings` · The Tales of Grubgrack / none | Tell the warband why a clever king matters; +5 PP. Oral legend stays legend. | Opens historical chain; no recruitment of a legendary figure. |
| `exiled_troll` · The Exiled Troll / `old_kings` | Recall the costly raid and exile; +5 army XP. | Establishes that measured exploitation is consistent with Trundle's cunning, not proof of pacifism. |
| `ice_witch` · A Bargain with the Ice Witch / `exiled_troll` | Acknowledge the club and existing alliance; +5 PP. | Names the bargain that later policy must address; no faction change. |
| `boneshiver` · The Might of Boneshiver / `ice_witch` | Recall defeating the old chief; +2 war support. | Legitimacy is already established; no second club or invented True Ice production. |
| `king_among_trolls` · A King Among Trolls / `boneshiver` | Followers ask for evidence of food and strength; +25 PP and opening scene. | Opens domestic branches; the king remains Trundle. |
| `challenge_chiefs` · Challenge the Rival Chieftains / `king_among_trolls` | Event: bargain costs 25 equipment and sets `chiefs_bargained`; demonstrate force costs 100 manpower and sets `chiefs_forced`; talk without a reward is always available and sets neither. | Bargaining reduces later northern pact cost; force opens a direct challenge without its normal preparation cost. No foreign country or named person is removed. |
| `rumors_yettu` · Rumors of Another King / `challenge_chiefs` | Yettu's competing title threatens southern loyalty; opens the northern chain. | Starts a visible, non-expiring rivalry; no random timer. |
| `north_path` · The Northern Path / `rumors_yettu` | Little Sligu guides Trundle through northern lands; choose to promise him a share (25 equipment, `sligu_promised`) or rely on fear (free). | Promise enables a lower-cost negotiation and a later obligation; fear does not make the canonical trick impossible. |
| `feast` · A Feast Fit for a King / `north_path` | Opens the four-outcome event described below. | One and only one settlement flag; affects manpower, subsequent decisions, crises and endings. |
| `settle_north` · Gather the Clans / `feast` settled | Review the outcome: gains 100 manpower for rivalry, 200 for canonical trick, 300 for force, 400 for pact. Opens route commitments and settlement-specific decisions. | Followers are not ownership or all northern trolls; pending promises remain visible. |

### Political commitments

| Focus / prerequisite | Player-facing purpose, effect and sacrifice | Future gameplay |
| --- | --- | --- |
| `witch_king` · The Witch and the King / `settle_north` | Continue the established bargain. Unlock FRT's domestic aid request preparation; no automatic FRO grant or new obligation. | Allows coordinated FRO offer if and only if the regional interface is approved and available; otherwise domestic supply route remains. |
| `terms_with_witch` · Terms With the Witch / `witch_king` | Prepare 50 PP for bargaining; unlock `seek_frostguard_support`. | Acceptance, refusal, expiry and FRO's absence yield distinct recorded outcomes, never an assumed response. |
| `pay_the_price` · The Witch's Price / `terms_with_witch` | If aid was accepted, choose and perform the agreed FRT-side obligation or reject it; otherwise organize domestic reserves for 50 PP. | Unfulfilled aid triggers a one-time choice; aid does not grant FRO command of FRT forces. |
| `allied_kingdom` · The Allied Kingdom / `pay_the_price` | End the domestic route after aid is settled, refused, expired or unavailable. | Allied legacy requires actual FRO and shared faction at epilogue; broken relationship gets different text. |
| `bow_no_one` · A King Bows to No One / `settle_north` | Choose self-reliance. Block new FRT aid requests from this tree; keep starting faction membership unchanged. | Unlock self-supply and a domestic oath challenge; neither focus claims FRT has left a faction. |
| `fend_for_ourselves` · Fend for Ourselves / `bow_no_one` | Choose to spend 50 PP on 100 equipment, or conserve PP and gain 5 army XP. | Demonstrates the cost of replacing external assistance; no imaginary FRO transfer. |
| `test_the_oath` · Test the Oath / `fend_for_ourselves` | Settle any northern demand or rival challenge; a free delay option advances the route but retains unresolved opposition. | Pending opposition affects endpoint/legacy and can be recovered through the relevant decision. |
| `sovereign_kingdom` · Troll Sovereignty / `test_the_oath` | Unlock sovereignty legacy; no country or faction state is changed by focus. | An actually independent, unaffiliated FRT is described as diplomatically separate; an allied sovereign is described accurately as allied. |
| `worth_ruling` · A Kingdom Worth Ruling / `settle_north` | Organize food and tribal cooperation. Unlock a chief's bargain even after a defeat or deception; existing conflict still has to be addressed. | Pact outcome pays less to settle the bargain; no forced neutrality. |
| `chieftains_bargain` · The Chiefs' Bargain / `worth_ruling` | If pact, pay 25 equipment; otherwise pay 50. If short, postpone for free. Fulfilment sets `bargain_kept`. | Kept bargain opens common-hunt recruitment; postponement retains a future recovery decision. |
| `common_hunt` · The Common Hunt / `chieftains_bargain` | If bargain kept, gain 200 manpower; otherwise unlock later recovery without manpower. | A material promise changes available recruitment, not foreign ownership. |
| `kingdom_that_lasts` · A Kingdom That Lasts / `common_hunt` | Gives 25 PP and a domestic endpoint whether bargain was kept or postponed. | Prosperity ending requires `preserve_food` and `bargain_kept`; otherwise describes an incomplete bargain. |

### Side branches and endgame

| Focus / prerequisite | Problem, action and result | Ongoing implication |
| --- | --- | --- |
| `old_tales` · The Old Kings / `king_among_trolls` | Chiefs dispute Grubgrack's tales; choose a version, +25 PP. | Storytelling validates cunning without claiming the legend is literal history. |
| `legend_club` · The Club and the King / `old_tales` | A visiting chief doubts Trundle; display Boneshiver or feed the camp. Display is free; feast costs 25 equipment and counts toward fulfilling Sligu's promise if pending. | Changes how an existing obligation can be settled; no artifact stockpile. |
| `hunt` · Feed the Horde / `challenge_chiefs` | Send a hunt: gain 100 equipment from recovered stores and unlock `share_stores`; no new food resource. | The choice to spend stores on promises competes with arming troops. |
| `preserve_food` · Keep Meat for Winter / `hunt` | Pay 25 PP to set `stores_prepared`; if unaffordable, completion opens `prepare_stores` for 25 PP later. | Prepared stores satisfy one future demand and condition prosperity epilogue. |
| `winter_reserves` · Winter Reserves / `preserve_food` | If stores prepared, gain 100 equipment; otherwise gain 5 army XP and retain recovery. | Grants supplies only after actual preparation. |
| `loot` · Loot and Craftsmanship / `hunt` | Pay 25 PP to gain 100 equipment by repairing salvage, or defer payment and receive 5 army XP instead. | Adds equipment without a new factory or invented weapon model. |
| `fortresses` · Troll Fortresses / `loot` | Build one land fort in an eligible owned and controlled province of state 261; otherwise receive 50 equipment. | Capital loss never builds for the occupier. Verify construction limits and exact state/province selector. |
| `warbands` · Troll Warbands / `challenge_chiefs` | Gain 10 army XP and unlock `muster_northern_warriors` if the pact or recovered bargain is kept. | Recruiting a northern warband competes with keeping commitments. |
| `train_warband` · Warbands Under One Banner / `warbands` | Pay 50 equipment for 10 XP, or train later for free and gain 5 XP. | Demonstrates organization without silently spawning a division. |
| `break_gates` · Break Their Gates / `train_warband` | Gain a single 100% land-doctrine research bonus; check technology applicability in the actual build. | Siege preparation is earned military learning, not a magical siege unit. |
| `human_question` · The Human Question / `settle_north` | Choose a defensive border policy or authorize a future peace offer. No other country is changed. | Defensive policy opens `hold_border`; diplomacy opens `seek_passage` only with an approved shared contract. |
| `borders_and_bargains` · Borders and Bargains / `human_question` | +25 PP; acknowledge rival people's ability to resist. | Text describes a treaty only if a recipient actually accepted it. |
| `eastern_intruders` · The Eastern Intruders / `settle_north` | Recall past Noxian pressure and prepare an actual frontier, not a compulsory Darius duel. +5 army XP. | `watch_passes` is available even if NOX is absent. |
| `watch_passes` · Watch the Passes / `eastern_intruders` | Pay 25 equipment or use free patrols; paid option yields 5 army XP, free yields none. | Creates no war or access right. |
| `territorial_ambition` · Beyond the Hunting Grounds / `settle_north` | Choose a declared ambition; unlock `hold_what_we_take`. No automatic war goal, target, state or core. | Conquest still requires ordinary laws, diplomacy and conflict. Ambition can be declined. |
| `hold_what_we_take` · Hold What We Take / `territorial_ambition` | Unlock `secure_occupied_approach`: a 50-equipment preparation for one currently owned and controlled non-core state; no core, compliance grant or ownership transfer. | Local defense preparation only; if the state is lost before completion, cancel with no reward and refund reserved cost. Exact valid modifiers require engine validation. |
| `kings_legacy` · The King's Legacy / one political endpoint AND `settle_north` | Unlock a one-shot optional legacy event if FRT controls a state. | Conditional paragraphs read actual prior choices and present ownership; the campaign continues. |

## C. Gameplay specifications

### Yettu: four deliberate outcomes

The story's northern trolls are large, independent and generally dismiss titles; Yettu is capable of both violence and ugly cunning. [Riot's story as archived by The Rune](https://therune.lol/lore/stories/feast-fit-for-a-king/) establishes the eating trick, Yettu's death and Little Sligu's part in it. A voluntary equal alliance or a beaten Yettu's submission is **alternate history**, not established canon. Both require a credible incentive and continued leverage; neither turns him into a recruited leader or changes another tag. Sligu is a named story participant, not an advisor appointment.

On completing `feast`, choose one option. Each option is always visible with eligibility and costs explained; player can choose the free retreat. Store exactly one of the following persistent flags. A follow-up is triggered by the decision or event noted below, not a daily scan.

| Outcome | Immediate consequence | Persistent consequence and next problem | Recovery and ending |
| --- | --- | --- | --- |
| **Canonical deception** `north_trick` | Free; Sligu helps goad Yettu into copying the false cut; Yettu dies. Set `sligu_alive`; unlock `win_back_chiefs`. | Some followers believe the story while rival chiefs distrust being tricked. No pact obligations or Yettu availability. `worth_ruling` can reopen a bargain, while `territorial_ambition` remains available. | `win_back_chiefs` spends 50 PP or 50 equipment once, sets `trust_rebuilt`; otherwise an unresolved distrust paragraph appears. Cunning legacy available either way. |
| **Defeat and compel** `north_force` | Requires 100 manpower, or 50 if `chiefs_forced`; Yettu survives humiliated and submits provisionally. Unlock `bind_yettu`. | Yettu's conditional allegiance provides `muster_northern_warriors` only after `bind_yettu`; his resentment triggers a one-time demand on completing a political endpoint. | Pay 50 equipment to retain him, or reject the demand: flag `yettu_rival`, lose the muster decision and unlock a later 50 PP settlement. No automatic civil war or named death. |
| **Bargain for an alliance** `north_pact` | Pay 50 equipment, reduced to 25 if `chiefs_bargained` or `sligu_promised`. Yettu retains command of his own followers; set `yettu_pact`. | Unlock `muster_northern_warriors` and a 90-day `honor_northern_share` mission. Until fulfilled, a second muster is unavailable; Yettu and his followers are not a separate tag or subject. | Pay 50 equipment before deadline, or let it expire: set `pact_strained`, suspend muster, unlock `mend_pact` for 75 PP. Completion restores muster and records `bargain_kept`. Endings reflect kept or broken terms. |
| **Withdraw / fail** `north_rivalry` | Free; no one dies, Yettu remains an independent rival within narrative, no territory is lost. | No northern muster. A one-time `rivalry_challenge` becomes available after a political commitment and blocks only northern settlement, not the core tree or legacy. | `rivalry_challenge` costs either 75 PP to negotiate or 100 manpower to fight; success sets `rivalry_resolved` and opens one muster. It does not retroactively create a canonical feast victory. |

Yettu is not a country, recruitable commander or always-controlled army. His presence is a narrative state only. No invented territory for him, no automatic rebellion or transfer. A later armed response is represented by an FRT-owned challenge and its costs; a full civil war would require a separately designed and authorized tag and is not in this scope. A forced outcome requires military means, while a pact trades centralized control for a real time-limited obligation. Coercion cannot be portrayed as friendly agreement. Every outcome retains one way to progress, and no option is selected by a hidden random roll.

### Decisions, flags, spirits and event lifecycle

| Decision / scope | Available, cost and result | Expiry, recovery and checks |
| --- | --- | --- |
| `bind_yettu` / FRT | `north_force`, Yettu not rival; 50 equipment; marks `yettu_bound` and opens muster. | Once; resources rechecked. If commitment crisis changes Yettu to rival, disable until `settle_yettu_rival` (50 PP). |
| `settle_yettu_rival` / FRT | `yettu_rival`; spend 50 PP to clear that state and restore `yettu_bound`. | Once; no change to `north_force` history. If unaffordable, defer without blocking a political endpoint. |
| `honor_northern_share` / FRT | Pact only, 90 days from feast; spend 50 equipment to set `bargain_kept`. | Expiry sets `pact_strained`; `mend_pact` costs 75 PP, one-time. If FRT ceases to exist, close without spawning an event elsewhere. |
| `muster_northern_warriors` / FRT | Pact kept, Yettu bound, or rivalry resolved; spend 100 equipment and 200 manpower; gain 10 army XP. | Once per campaign. This models equipping and organizing existing volunteers; it does not create manpower or a division. Disable if pact is strained or Yettu becomes rival; prior XP is not revoked. |
| `win_back_chiefs` / FRT | `north_trick` and no `trust_rebuilt`; 50 PP or 50 equipment, mutually exclusive payment. | Once; later available regardless of political route. It does not revive Yettu or erase the original method. |
| `share_stores` / FRT | `hunt` and `sligu_promised`; 25 equipment fulfills the promise and sets `sligu_paid`; `legend_club` feast can also fulfill it. | One settlement only. At political endpoint, unpaid promise causes an event: pay 25 equipment or Little Sligu leaves the narrative (`sligu_departed`). No character is deleted. |
| `prepare_stores` / FRT | `preserve_food` completed without paying, and `stores_prepared` absent; pay 25 PP. | Once; sets `stores_prepared` and unlocks the appropriate legacy clause. No extra equipment grant is retroactively awarded. |
| `rivalry_challenge` / FRT | `north_rivalry` and any political commitment; 75 PP or 100 manpower. | Once; availability rechecked. Resolves rivalry, not Yettu's death or political subordination. |
| `hold_border` / FRT | Defensive option in `human_question`; pay 25 equipment to prepare the approaches. | Once; awards 5 army XP, no diplomatic change or automatic state defense modifier. |
| `seek_frostguard_support` / **coordinated interface** | `terms_with_witch`; FRO exists, both at peace with each other and eligibility/subject authority checked. Proposed offer: FRO sends 100 of its own available equipment; FRT promises 50 equipment within 90 days after settlement. | **Not implementable without shared-owner approved response.** FRO can refuse; 30-day expiry or invalidation closes offer; no cost or aid on refusal. Acceptance rechecks resources; FRO pays once, FRT receives once, then obligation starts. FRT can repay or default; default bars a second request and records broken bargain, no automatic war. Missing FRO, declined or expired unlocks domestic fallback. Only one offer ever pending. |
| `seek_passage` / **optional future interface** | Player chose negotiation; eligible neighboring recipient and authority are determined in the coordinated contract. | No pact, access or recognition is promised in this proposal. Until a specific offer/recipient contract is approved, focus provides its domestic 25 PP and no selectable offer. |
| `secure_occupied_approach` / FRT | `hold_what_we_take`; select an FRT-owned, FRT-controlled non-core state, pay 50 equipment. | One concurrent 30-day preparation; on loss/capitulation invalidate and refund once. At completion grant only a documented 180-day local defensive effect if supported by actual engine; no cores or control changes. If unsupported, replace with no effect until a valid version-specific proposal is approved. |

**Ideas:** one FRT-owned temporary `FRT_troll_warbands` idea may hold the optional 180-day local preparation effect only if engine modifiers can express its advertised scope. No mandatory permanent idea is needed to track relations. Persistent states are exact one-shot country flags listed above and `chiefs_bargained`, `chiefs_forced`, `sligu_promised`, `sligu_paid`, `sligu_departed`, `stores_prepared`, `bargain_kept`, `trust_rebuilt`, `yettu_bound`, `yettu_rival`, `pact_strained`, `rivalry_resolved`, plus separate `aid_pending`, `aid_accepted`, `aid_due`, `aid_repaid`, `aid_defaulted` only if the cross-country interface is authorized. Start with no outcome/obligation flags; `feast` initializes them. Clear pending flags on resolution and prevent contradictory flags. This is not a new currency or monthly ticking subsystem.

The forced-settlement demand fires once when a political endpoint completes if `north_force` and `yettu_bound` are both set. Pay 50 equipment to retain the bond, or refuse for free: clear `yettu_bound`, set `yettu_rival`, and disable future muster until `settle_yettu_rival`. If Yettu was never bound, he remains unbound and can still be bound later; do not fire an invented broken promise. The event checks equipment at selection and has a free refusal. The pending Sligu demand can fire at the same endpoint, but its state and payment are independent; each event resolves once.

**AI and diplomacy:** Historical AI chooses deception; it pays Sligu if able and prefers the Frostguard route (10:1:1 baseline). Otherwise it selects a valid available free fallback. AI attempts pact/share and aid repayment when resources allow, but never declares war simply from these focuses. Regional AI controls FRO's offer response via a separately agreed deterministic rule; it must have a real refusal option for players. FRT policies do not override diplomatic rules, faction invitations, war calls, peace conferences or shared influence. Historical AI is a preference, not proof of canonical future outcomes.

### Epilogues

At `kings_legacy`, one FRT event is available once while FRT controls a state. It does not end the campaign. Text has one political paragraph, one northern-settlement paragraph, then optional factual clauses for Sligu, stored supplies, aid and controlled conquests. Precedence: actual status overrides aspirational focus titles. A FRO paragraph requires FRO to exist and current faction membership; if absent, acknowledge the earlier bargain and present separation. Sovereignty text distinguishes independent faction member from unaffiliated country. Northern paragraph follows the original outcome plus current `trust_rebuilt`, `yettu_bound`/`yettu_rival`, `pact_strained`/`bargain_kept`, or `rivalry_resolved`. Clauses never call a narrative alliance state ownership, or a conquered state a core. No claim of wider recognition or empire exists without an actual approved interface and eligible state conditions.

### Three example campaigns

1. **The clever king and the Witch.** Trundle bargains with southern chiefs, promises Sligu a share and performs the canonical deception. The northern chief distrust is a tangible follow-up: pay 50 PP/equipment for `win_back_chiefs`, or accept a distrustful ending. He selects the Frostguard route. If the coordinated offer exists, FRO may accept or refuse; accepted aid must be repaid, while refusal leads to domestic reserves. Sligu departs if his separate promise is ignored. His ending distinguishes the clever victory, Sligu's actual status and whether the alliance persists.
2. **The king who compels.** A forceful opening makes the Yettu fight cheaper. After defeating him, Trundle must spend equipment to bind him before northern organization is available. He chooses independence and spends his own stores on self-supply. At the endpoint Yettu demands another share: pay or lose the ability to muster until a 50 PP settlement. FRT is sovereign from the start, but actual faction departure remains a separate diplomatic act. A rejected demand leaves a rival in the legacy; a settled one records an uneasy subordinate.
3. **A northern bargain.** Trundle negotiates rather than kill Yettu, gains the largest initial northern manpower but accepts a 90-day share mission and cannot repeat the muster. Choosing the pragmatic path makes the chiefs' bargain cheaper; paying both commitments enables the common-hunt manpower and a cooperative legacy. Ignoring the northern share suspends muster and requires a 75 PP repair. The player may pursue ordinary territorial ambition without turning neighboring countries into automatic allies.

These are target experiences, not tested execution. If the shared FRO interface is not yet implemented, walkthrough 1 uses its specified domestic fallback; it must not imply that FRO actually sent aid.

## D. Regional integration and coordinator handoff

The coordinator was explicitly notified on 28 November in [the regional coordinator chat](codex://threads/01a22009-dea9-7b83-882b-1c6b85590b90). At pinned source, `generic-freljord.txt` imports five generic roots and `FRELJORD_destiny_of_freljord`. Destiny's late-political requirement is conditional on the generic/AVA tree IDs; a dedicated FRT tree could omit it. Its positional offsets likewise name only those trees. A shared owner must specify and test a dedicated-tree prerequisite and placement, without altering existing AVA/WIN/FRO conditions. Source-level finding only; no native behavior is claimed. The dedicated FRT selector should receive an unambiguous weight, but generic branches and Destiny access must be intentionally preserved or explicitly replaced after reward comparison; shared-owner approval and collision review are required.

Reuse the existing Council, Destiny, Union, influence, faction and ordinary occupation paths; never duplicate them. The shared technical handoff says Destiny requires independence, faction leadership or no faction, >100,000 army manpower and no civil war, plus applicable focus prerequisites. Its faction-leader bypass is separate. The FRT domestic tree must not promise immunity from existing regional annexation demands or change FRO's rights. Starting FRO membership is an independent faction relationship, not overlordship. FRT can leave only through applicable normal game rules or a later approved coordinated contract. Any FRO aid or human passage response needs a real recipient, issuer-owned phase, cost, consent, expiry, callback, authority check and deterministic one-time settlement. It is optional and owner-blocked; no other country's content is authorized for unilateral edit here.

The target source baseline is `E:/Local Repo/Runeterra` commit `03d9348d9424b77940c7a2553b56f2cab354ec91`, root `Runeterra/`; the current worktree is on another branch and must not be switched without resolving concurrent use. First controlled test: standalone branch package plus base HOI4 and fixed DLC, targeting 1.19.3 only after exact executable version is confirmed. Combined Azir integration is a separate audited build, not assumed from installed Workshop layers.

## E. Consolidated decision register

**Already approved:** the feast is ahead at the 990 start; tribal kingship, political cunning and the northern/southern distinction are central. These decisions are not being asked again. Everything below is a recommended option awaiting the consolidated approval response.

| ID | Decision | Alternatives | Recommendation | Reasoning | Gameplay consequence |
| --- | --- | --- | --- | --- | --- |
| H1 | Yettu's available outcomes | Canon only; canon plus pact and failure; four outcomes | **Four outcomes in section C.** | Keeps canon available and gives plausible risky counterfactuals grounded in troll personal power. | Different recruitment, obligations, distrust and recovery; no automatic new country. |
| H2 | Political organization | Three exclusive policies; four exclusive routes including conquest; fully unrestricted | **Three exclusive policies plus compatible expansion ambition.** | Cooperation, independence and material loyalty are distinct; conquest can occur under each. | Different supply, promises, recovery and diplomacy access without multiplying generic trees. |
| H3 | Obligations and crises | Flavor only; flags and timed share; numerical loyalty meter; full civil war | **One-shot flags and a visible 90-day share mission, with recovery.** | Makes promises consequential using existing HOI4 resources without an invented parliament or new recurring economic system. | Missed payments suspend an opportunity and require repair; no unapproved new civil-war tag. |
| H4 | FRO support | Unilateral free equipment; domestic-only forever; negotiated conditional offer | **Conditional two-party offer with a domestic fallback.** | Honors the alliance and recipient agency; separates design approval from the shared owner's implementation. | Acceptance can deliver aid and a payable obligation; refusal, absence or expiry leaves the route playable. |
| H5 | Territory and supremacy | Auto-core northern states; normal conquest with local preparation; immediate unique empire | **Normal conquest plus controlled non-core defense preparation.** | The feast supplies followers, not mapped ownership; supremacy must be earned. | No automatic cores, claims, conquest, recognition or free transfer; late expansion is optional. |
| H6 | Shared focus compatibility | Omit shared tree; import unmodified; coordinate intended gates and placement | **Coordinate gates, placement and retained generic access.** | Import alone could silently relax Destiny's prerequisite. | FRT retains intended opportunities only after the shared owner provides a validated compatibility contract. |
| H7 | Named character roles | Recruit Yettu/Sligu as commanders; story-only roles | **Story-only roles.** | Published roles and branch definitions do not establish military appointments. | Characters can survive, depart or become rivals narratively; no unsupported character recruitment. |

## F. Implementation backlog and acceptance

| Order | Task and intended files | Dependency | Acceptance criterion |
| --- | --- | --- | --- |
| 1 | Freeze target branch/build, inspect current files and concurrent work; define FRT IDs and scope. | Phase H approval, safe checkout and exact build. | Commit, mod stack, version, DLC and dirty state recorded; no worktree or branch switch without authorization. |
| 2 | Obtain coordinated selector/shared-focus contract; `common/national_focus/` shared files owned regionally. | Shared owner, authorized shared change, collision and reward comparison. | Unique FRT selection and intended shared access/prerequisites/placement proven; no other tag regresses. If unresolved, hold dependent integration. |
| 3 | Implement FRT tree in its own `common/national_focus/` file and FRT-only localized text. | Tasks 1–2. | Every focus in section B has one valid ID, prerequisites, exclusion, actual reward, readable tooltip, AI weighting and fallback. |
| 4 | FRT-owned `events/`, `common/decisions/`, decision categories and conditional localization for Yettu, promises and recovery. | Task 3; character lore check for any role change. | Four exclusive outcomes settle once; resource costs, timer, AI, recovery and original/current tag checks behave as specified. No new country or role. |
| 5 | FRT side branches, legacy event, one-shot flags and optional idea in `common/ideas/` only if needed. | Tasks 3–4, validated game modifiers. | Focus effects match text; fort/territory checks prevent rewards to wrong owners; all legacy combinations describe current facts. |
| 6 | FRO aid interface in agreed FRT/recipient-owned files. | Separate approved coordination, FRO owner and regional contract; no unilateral recipient edit. | Acceptance, refusal, expiry, missing tags, one-shot payment/repayment and fallback all tested; otherwise leave interface disabled. |
| 7 | Validate exact package; document changes and tests. | Tasks 1–5, and 6 only if authorized/available. | Static tests, native path matrix, AI, save/reload and multiplayer receipts recorded separately. |

Optional future scope, **not included in approval**: human-recipient passage/recognition agreement, unique troll equipment, named advisers or commanders, a new troll country/civil war, a special empire/formable and any edits to other countries. Each needs a concrete owner, lore basis, response and separate approval.

## G. Verification plan

- **Static:** check brace/parser syntax against the target version; duplicate IDs and localization encoding; selector weight, shared imports, prerequisites and exclusions; all option costs, FRT event scope, mutually exclusive flags, deadlines, saved callbacks, focus and idea modifiers; tooltip claims and icon bindings. Calculate earliest completion and inspect layout; check existing shared generic branches are not lost.
- **Fresh-start and visibility:** controlled standalone build, fresh 990 FRT start: record actual owner of 261, Trundle, army, faction/subject status, selected tree, all focus availability and errors. Verify hidden options display requirements and Sligu/feast chronology. Static source is not native proof.
- **Political and event matrix:** each of four Yettu choices × each of three policies is reachable; each has an endpoint. Test both chief approaches and free fallback, Sligu promise paid/unpaid, pact on time/expired/repaired, force bound/rebelled/repaired, distrust repaired/unrepaired, rivalry recovery, insufficient resources and FRT capitulation. Verify no duplicated payment, equipment, manpower or event after reload.
- **Cross-country:** if the aid interface is authorized, test FRO accept/refuse, no FRO, capitulation, war between actors, invalid authority, depleted inventory, expiration, duplicate callbacks and save/reload. Verify FRO loses only agreed inventory, FRT receives it once, and domestic fallback works. Confirm no human pact or FRO obligation is fabricated if interface is absent.
- **AI:** historical AI chooses deception and prefers the alliance while respecting eligibility and cost; nonhistorical weights allow each route, no invalid option lock or unapproved wars. Test FRO's separate recipient AI only under the approved contract.
- **Regression:** existing Council, Destiny, generic shared roots, influence and Union remain accessible under intended conditions; run all affected neighboring starts and both original/current tag edge cases. Check no other country loses land, characters, armies, focus content or accepted art.
- **Evidence levels:** record exact package checksum, version, DLC and startup, save loading, observed play and multiplayer separately. Native launch and two-player determinism must use the project playtest process and current authorization; no runtime or multiplayer acceptance is claimed here.

## H. Outstanding blockers and phase status

**Design completion:** no blocker to presenting the FRT domestic proposal; external offers are deliberately specified as coordinated interfaces, not assumed delivered features. The user can approve or revise the register as one review.

**Implementation:** explicit Phase H approval; a safe authoritative checkout/build admission; coordinated shared selector, Destiny prerequisite/positioning and retained generic access; valid version-specific local-defense mechanic; and, if pursued, FRO owner approval and implementation of the aid response. Missing optional FRO response does not prevent domestic design, but must not be advertised as implemented.

**Runtime verification:** an exact standalone branch package, confirmed HOI4 version and DLC/playset, fresh campaign, designated playtest access and later multiplayer evidence. Existing source records are not native proof.

**Phase record:** A/B research is in the companion audit; C–G are specified in sections A–D; H was explicitly approved with `APPROVE ALL` on 28 November 2026. I is in progress; J remains outstanding. The designated checkout is on a different branch, so independent files are being staged in a diagnostic overlay against the pinned source. The shared Destiny and FRO support interfaces are being coordinated. No production gameplay files, other countries, launcher settings, shared focuses, commits or art have been changed.
