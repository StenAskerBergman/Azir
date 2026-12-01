# Winter’s Claw — Phase H approval handoff

28 November 2026 · **APPROVED WITH CHANGES; Phase I in progress.** The author approved D01–D10 and implementation, subject to the conditions below. They clarified that their recommendation was based on the decision register, not an independent review of all 61 focuses. This document remains the authoritative design, superseding conflicting provisional details in the [earlier WIN draft](<Winter Claw proposed focus tree.md>). Evidence and limits are in the [research ledger](<Winter Claw focus research.md>); the [regional technical handoff](<Regional Technical Handoff.md>) owns shared contracts at pinned Runeterra commit `03d9348d9424b77940c7a2553b56f2cab354ec91`. Numbers, IDs and syntax remain subject to implementation verification.

**Author's conditions:** D01 begins with consent-based Cauldron recovery; hostile recovery remains future expansion and refusal must not deadlock survival. D03 shared Destiny prerequisites and positioning belong to the regional coordinator and require compatibility confirmation for the other dedicated trees; WIN must not independently edit shared files. D04 recipient acceptance, refusal and expiry are coordinated with the Avarosan and Ursine owners. D09 pivots preserve prior promises, justified distrust and political opposition, keep excluded branches excluded and prevent repeated reward accumulation; 50 PP/60 days are provisional. Independent WIN work continues while these interfaces are resolved. No material scope change or unsupported claim of native verification is authorized.

## A. Executive summary

The branch starts Winter’s Claw (`WIN`) under Sejuani at Ornnkaal, with 16 divisions and a faction including URS, BKT and FOC. Their separate subject relationships remain distinct. That starting faction is existing gameplay, not the river-city pact. Survival forces Sejuani to balance raiding, protection of camps, the authority of warbands and the costs of supernatural help.

The player can establish a **War Host**, a **Camp Compact**, or an **Old Oaths** settlement. Ordinary equipment and political power fund camps, sorties and an optional Cauldron expedition; limited spirits express the cost of choosing divine aid. The design keeps the normal army and economy, existing Sejuani leader definitions, regional Council, Destiny/Gather/Impose, influence, Union, formables and Mage Rebellion’s independent aid offer. It adds a WIN focus tree, domestic events, decisions, spirits, localized text and conditional endings, with narrowly defined foreign responses subject to D04. No art replacement or new country is proposed.

### Approved decisions — not asked again

- **28 November: Ursine chronology.** The river-city bargain has not happened in 990. The bargain, failed mammoth hunt and expedition for the Cauldron occur during play, with variable choices and outcomes. Udyr’s intervention must matter; negotiation, rejection and greater influence are possible.
- The authored 990 project timeline permits recognizable characters from different source periods to coexist. It does not automatically confer new offices or military roles.
- The development destination is the Freljord branch. The technical handoff pins the source baseline; switching the shared checkout or creating a worktree is not authorized by this design.
- No gameplay implementation before explicit collective Phase H approval. Individual answers, silence and inactivity are not approval.

The community chronology offers a research lead around 996–997; the primary stories establish relative ordering but no absolute year. The current wiki’s 996–997 heading concerns another storyline, while its later entry places the failed hunt in 997; a fan chronology dates the river episode to 996. Neither proves Riot’s date or requires a game timer. [Community chronology](https://wiki.leagueoflegends.com/en-us/Universe%3ARecent_History) · [Campaign timeline](<../Master Lore Collection/Runeterra Campaign Timeline.md>)

## B. Tree structure

```text
Legacy of Serylda → Fall of Our Tribe → Broken Sisterhood → Rise of Sejuani
 → Survival Above All → Rally the Warbands → Secure Winter Supplies → Future of the Claw
   ├─ Strength of Our Ancestors → Oath → Scarred → Host → Spoils → Tribes
   ├─ Pragmatic Warmother → Council → Stores → Migration → Trade → Compact
   └─ Return of Old Gods → Walkers → Rites → Bargain → Oaths → Faith

After Rise: Udyr / Olaf / Bristle / Scarmothers / winter supplies /
            maritime / Noxian frontier / Demacian frontier / Ashe
After the hunt: Kriek’s report → prepare the expedition → outcome
After earned conditions: domestic and optional foreign endgames → epilogues
```

The four prologue focuses recall events; players do not rewrite them. Serylda’s legacy is a belief, not proven descent. Ebrataal is distinct from the later Noxian ship; Kalkia dies during the Frost Priests’ intervention before Sejuani reaches her. [Sejuani biography](https://universe.leagueoflegends.com/en_US/story/champion/sejuani/) · [Warmother #4](https://universe.leagueoflegends.com/en_US/comic/ashewarmother/issue-4/0/)

## C. Focus specifications

All proposed focuses are once-only, for WIN while it exists and is not capitulated, 35 days unless specified. No foreign recipient, war or coastal control is required unless a row states otherwise. PP means political power; granted equipment enters WIN’s stockpile. Research targets and modifier keys must be mapped to verified HOI4 1.19 definitions. Political roots exclude one another; each child requires its listed predecessor. Rewards are initial balancing values, not tested claims.

### Prologue and common opening

| Proposed ID / focus | Prerequisite | Days | Reward |
| --- | --- | ---: | --- |
| `WIN_legacy_of_serylda` · Legacy of Serylda | — | 7 | +25 PP; `WIN_winter.1` |
| `WIN_fall_of_our_tribe` · Fall of Our Tribe | Legacy | 7 | +2% stability; `.2` |
| `WIN_broken_sisterhood` · Our Broken Sisterhood | Fall | 7 | +25 PP; `.3` |
| `WIN_rise_of_sejuani` · Rise of Sejuani | Sisterhood | 7 | +10 army XP; `.4` |
| `WIN_survival_above_all` · Survival Above All | Rise | 35 | +25 PP; unlock council and bargain |
| `WIN_rally_the_warbands` · Rally the Warbands | Survival | 35 | +15 army XP |
| `WIN_secure_winter_supplies` · Secure Winter Supplies | Rally | 35 | +200 infantry equipment |
| `WIN_future_of_the_claw` · Future of the Winter’s Claw | Supplies | 35 | +25 PP; open political roots |

Each prologue event has one acknowledgment; its reward represents present-day commemoration. Earliest consecutive political capstone is day 378; side focuses extend it.

### Political branches

| Route / ID / focus | Prerequisite | Reward |
| --- | --- | --- |
| A `WIN_strength_of_ancestors` · Strength of Our Ancestors | Future | +15 army XP; War Host doctrine |
| A `WIN_oath_of_warbands` · Oath of Warbands | Strength | +3% war support |
| A `WIN_honor_the_scarred` · Honor the Scarred | Oath | +15 army XP |
| A `WIN_the_warmothers_host` · The Warmother’s Host | Scarred | 50% infantry research bonus, one use |
| A `WIN_spoils_for_the_camps` · Spoils for the Camps | Host | +25 PP; unlock funded sorties |
| A `WIN_tribes_under_the_claw` · Tribes Under the Claw | Spoils | +3% stability; record War Host settlement |
| P `WIN_pragmatic_warmother` · Pragmatic Warmother | Future | +3% stability; Camp Compact doctrine |
| P `WIN_council_of_camps` · Council of Camps | Pragmatic | +25 PP |
| P `WIN_stores_before_glory` · Stores Before Glory | Council | +150 infantry equipment |
| P `WIN_guard_the_migration` · Guard the Migration | Stores | 50% support-company research bonus, one use |
| P `WIN_trading_under_oath` · Trading Under Oath | Migration | +25 PP; optional contact, no agreement assumed |
| P `WIN_compact_of_the_camps` · Compact of the Camps | Trade | +3% stability; record Camp Compact settlement |
| G `WIN_return_old_gods` · Return of the Old Gods | Future | +25 PP; Old Oaths doctrine |
| G `WIN_hear_the_spirit_walkers` · Hear the Spirit Walkers | Return | +3% stability |
| G `WIN_rites_of_the_tribe` · Rites of the Tribe | Walkers | +10 army XP |
| G `WIN_bargain_with_the_storm` · Bargain with the Storm | Rites | +25 PP; unlock or recall the river bargain |
| G `WIN_keep_the_old_oaths` · Keep the Old Oaths | Bargain | +3% stability; no favorable-answer gate |
| G `WIN_faith_and_the_claw` · Faith and the Claw | Oaths | +15 army XP; record Old Oaths settlement |

Each root grants its corresponding mutually exclusive doctrine. A later paid **policy-only pivot** changes the active doctrine, not completed focuses, historical consequences or foreign agreements. It does not unlock a second exclusive political focus line.

### Side branches, economy and military

Each node costs 35 days and is once-only. Unless otherwise stated, availability is WIN exists and is not capitulated. The winter-camp focus needs any **two of the three** preceding preparations; implement the three pairwise alternatives. Fishing needs an owned and controlled coastal state at its start, but completion remains valid after subsequent loss of coast. All grants are to WIN and create no new unit or territory.

| Proposed ID / focus | Prerequisite | Reward and restriction |
| --- | --- | --- |
| `WIN_spirit_walker` · The Spirit Walker | Rise | +25 PP; Udyr scene when available |
| `WIN_listen_to_udyr` · Listen to Udyr | Spirit Walker | +2% stability; remembers bargain |
| `WIN_boundaries_of_the_bargain` · Boundaries of the Bargain | Listen | +10 army XP; limited-oath option |
| `WIN_warriors_curse` · The Warrior’s Curse | Rise | +10 army XP; Olaf scene if available |
| `WIN_olafs_oath` · Olaf’s Oath | Curse | +3% war support; no automatic recruitment |
| `WIN_bristle` · Bristle | Rise | +10 army XP; remembrance |
| `WIN_druvask_herds` · Drüvask Herds | Bristle | +100 infantry equipment |
| `WIN_riders_of_the_claw` · Riders of the Claw | Herds | 50% cavalry research bonus, one use |
| `WIN_scarmothers` · Scarmothers | Rise | +10 army XP |
| `WIN_veterans_council` · Veterans’ Council | Scarmothers | +25 PP; Vrynna scene if available |
| `WIN_lessons_of_the_raid` · Lessons of the Raid | Veterans | 50% infantry research bonus, one use |
| `WIN_follow_the_herds` · Follow the Herds | Rise | +100 infantry equipment |
| `WIN_guard_the_hunting_grounds` · Guard the Hunting Grounds | Rise | +10 army XP |
| `WIN_fish_the_cold_waters` · Fish the Cold Waters | Rise; controlled coast at start | +50 support equipment |
| `WIN_the_winter_camps` · The Winter Camps | Any two of herds, hunting and fishing | +3% stability; unlock camp recovery |
| `WIN_repair_the_laid_up_ships` · Repair the Laid-up Ships | Rise | +10 convoys with a controlled port; otherwise +25 PP |
| `WIN_glaserport_harbor` · The Harbor and the Ice | Repair Ships | +25 PP; no assumed Glaserport location |
| `WIN_coastal_raiding` · Coastal Raiding | Harbor | +10 naval XP with controlled port; otherwise +10 army XP |
| `WIN_watch_the_southern_roads` · Watch the Southern Roads | Rise | +15 army XP |
| `WIN_break_the_invader` · Break the Invader | Watch Roads | +3% war support; no forced war |
| `WIN_southern_raid` · Southern Raid | Rise | +10 army XP; optional raid only if legal target and access exist |
| `WIN_the_stranger_in_chains` · The Stranger in Chains | Southern Raid | +25 PP; existing MRE interface if eligible; domestic fallback |
| `WIN_the_broken_oath` · The Broken Oath | Rise | +25 PP |
| `WIN_open_a_channel` · Open a Channel | Broken Oath | +2% stability; enables conditional AVA offer |
| `WIN_claim_the_freljord` · Claim the Freljord | Broken Oath | +3% war support; no automatic war goal |
| `WIN_krieks_report` · Kriek’s Report | Supplies and crisis resolved | +25 PP; enable expedition choice |
| `WIN_prepare_the_expedition` · Prepare the Expedition | Report | +10 army XP; no automatic crossing |
| `WIN_what_the_winter_took` · What the Winter Took | Prepare and expedition resolved | +2% stability; outcome scene |

Udyr, Olaf and Vrynna appear only if their story availability is established for the chosen 990 build. An unnamed walker or veteran provides the necessary information if a named person is absent; the focus does not recruit a general or transfer a character. Bristle is an individual, not a division. Thorva’s old-faith title is not evidence of Frostguard membership. Stone Tooth is attested as incorporated, not as an independently organized party. [Silence](https://universe.leagueoflegends.com/en_US/story/silence-for-the-damned/) · [Shackles](https://universe.leagueoflegends.com/en_US/story/shackles-of-belief/)

### Conditional endgame focuses

Each costs 35 days, requires a political capstone and the stated additional condition, and is independently once-only. A focus recognizes an earned result; it does not create its own foreign prerequisite.

| Proposed ID / focus | Additional prerequisite | Reward |
| --- | --- | --- |
| `WIN_a_freljord_under_the_claw` · A Freljord Under the Claw | Sejuani rules; actual existing shared union/formable completed | +3% stability |
| `WIN_oaths_between_camps` · Oaths Between Camps | WIN is independent | +25 PP |
| `WIN_sisters_choose_peace` · Sisters Choose Peace | WIN and AVA accepted and upheld an agreement; both exist | +3% stability |
| `WIN_the_old_ways_endure` · The Old Ways Endure | Ancestors or Old Gods capstone | +10 army XP |
| `WIN_the_price_of_the_storm` · Price of the Storm | River bargain resolved | +25 PP |
| `WIN_the_frontiers_hold` · The Frontiers Hold | WIN survived a real war with NOX or DEM to peace | +3% war support |
| `WIN_answer_the_warning` · Answer the Warning | Eligible FRO warning actually delivered | +10 army XP |

Multiple recognitions can coexist if their actual conditions hold. None automatically annexes land, declares war, summons a god or compels a foreign country.

### National spirits and decisions

One mutually exclusive doctrine is active: **War Host** (+5% planning speed, −5% supply grace); **Camp Compact** (−5% supply consumption, −5% planning speed); **Old Oaths** (+5% division recovery, −5% political-power gain). These express intended effects; use only verified target-version modifier keys and preserve the stated tradeoffs. Limited river aid gives +5% attack for one 90-day operation; greater influence gives +10% attack and −10% stability for 180 days. Rejecting aid gives neither. Each timed benefit expires and cannot silently renew.

| Proposed decision | Eligibility, cost and resolution |
| --- | --- |
| `WIN_call_the_winter_council` | Available after Survival, free, once; opens river choices. A missing URS resolves unavailable, not accepted. |
| `WIN_provision_camps` | After Survival: 25 PP and 100 infantry equipment up front, 60 days. If WIN still controls both 253 and 255, gain +3% stability and unlock a 90-day −5% supply-consumption recovery decision. If a site is lost, use any controlled core or capital for a reduced +1% stability fallback. One round at a time; retry after 180 days. |
| `WIN_provisioned_sortie` | War Host; 25 PP and 100 infantry equipment per sortie; two separate 60-day sorties, no duplicate in progress. A sortie returns if WIN still controls a core/capital at expiry; no real division is removed. At least one return unlocks a once-per-180-day expedition reserve of +10 army XP. Two failures leave domestic camp recovery available. |
| `WIN_change_doctrine` | After a political capstone: 50 PP, 60 days, at peace, at most once per 365 days. Replace only the active doctrine; cancel on war and never charge twice. |
| `WIN_seek_winter_terms` | After crisis, WIN and AVA exist and are at peace; 25 PP, one outstanding foreign offer; 30-day response. Accepted, delivered relief gives a 90-day −5% WIN supply-consumption spirit. Refusal, expiry and invalidation give none and do not reset the original hardship deadline. |
| `WIN_seek_lasting_peace` | After `WIN_open_a_channel`, WIN and AVA exist, are at peace, and WIN has avoided war with AVA for 90 consecutive days; 30 PP, one pending foreign offer, 30-day response. Acceptance opens a 180-day observation period; refusal, expiry, renewed war or either country ceasing to exist records an unsuccessful attempt without a second charge. |
| `WIN_sound_the_sea_approach` | After the report and expedition preparation, free; opens `.20` only if the single foreign-offer slot is free. At commitment verify a WIN-controlled port in 253, 255 or 256, an eligible URS-controlled destination port in 235, 236, 237, 239 or 240, and actual travel and access. If no route is valid, the expedition closes unavailable and domestic relief remains available. The 25 PP/100 equipment expedition cost is charged separately and only once. |
| `WIN_prepare_cauldron_expedition` | Crisis resolved and Kriek focus complete; 25 PP and 100 infantry equipment. Starts a single 60-day attempt only when the URS contract and route are valid. |
| `WIN_abandon_expedition` | Open expedition; free. Close as not launched or withdrawn; no second charge. Late replies do nothing. |
| `WIN_close_winter` | After the hunt crisis, while no expedition or foreign offer is pending; free. Record the Cauldron expedition as not launched and set `winter_closed`. Available without taking Kriek’s focus, so an optional quest cannot block the domestic epilogue. |

All costs are displayed and checked before payment, with no negative stocks. One WIN-wide foreign request may be pending at once. The separately proposed ice-road sledge equipment and research from [WIN.md](WIN.md) are **optional expansion**, not silently included in the mandatory 61-focus scope; their original-tag, production, licensing and asset contracts remain preserved for a later proposal.

### Interconnected events and persistent consequences

Use one WIN-local phase: `not_started`, `bargain_pending`, `bargain_resolved`, `hunt_pending`, `crisis_resolved`, `expedition_pending`, `winter_closed`. Record bargain as `limited`, `rejected`, `greater` or `unavailable`, and expedition as `not_launched`, `refused`, `withdrawn`, `failed`, `recovered` or `unavailable`. Pending is never success. IDs are proposed and require collision checks. `WIN_winter` retains the existing regional packet’s namespace and foreign response numbers.

| Entry | Choice, consequence and recovery |
| --- | --- |
| `.1–.4` | The four prologue remembrances; one acknowledgment each, rewards above. |
| `.5` · river council | After Survival, consider **limited terms**, **greater influence**, **reject aid**, or **defer**. Defer keeps the council available. Reject records `rejected`. An offer creates a 30-day URS response if eligible, otherwise records `unavailable`. No fabricated city, battle or automatic war. |
| `.6` · Udyr intervenes | Udyr warns against an open-ended personal pledge. Player can narrow a greater offer to one actual campaign and its dead, retain the greater offer, or refuse. If absent, a local walker communicates the risk but is not Udyr. URS must still respond. |
| URS response to bargain · proposed `.30–.32` | URS accepts, refuses, or lets the 30-day window expire. A valid acceptance records the offered terms. Activation of the temporary military aid requires a real eligible war/operation. Revalidate existence, target, phase and recipient; an unavailable URS gives no aid. Faction membership is not acceptance. |
| River-city outcome | Limited aid follows the source’s warning: in an actual qualifying operation the devastation forecloses a proposed +100 manpower and +2% stability shelter reward. A solo successful operation can receive that reward only if an independently verifiable qualifying operation exists; otherwise neither result is falsely claimed. Greater pledge applies its larger, costly temporary spirit and the same devastated-city consequence. Record `aid=limited/greater/refused` and `shelter=preserved/lost/unresolved`. |
| `.7–.9` · aftermath | Show actual acceptance, rejection, expiry or unavailability. Sixty days after a terminal result, trigger the failed mammoth hunt; this is a proposed pacing rule, not a claim about Riot’s exact date. |
| `.10–.12` · AVA winter terms | WIN may seek relief after the hunt. AVA accepts or refuses `.10`; `.11` grants the seasonal relief and `.12` records refusal. Expiry is distinct. Proposed acceptance spends 20 support equipment from AVA only after a valid settlement; no faction change or territorial transfer. The regional packet's proposed additional reserve draw requires a shared reserve contract that is not yet established, so this proposal does not assume or debit one. The packet’s 30-day deadline and callbacks are preserved. |
| `.15` · failed hunt | Choose rationing (+2% stability for 10 PP), another sortie (+10 army XP for 100 infantry equipment), or seek AVA terms. Show only affordable options; a free no-bonus emergency ration fallback always exists. Set `crisis_resolved` and begin a visible 180-day hardship deadline. If no camp round, accepted AVA relief or recovered Cauldron has settled by expiry, lose 3% stability once; otherwise record relief. A canceled or refused foreign request does not reset this deadline. |
| `.16` · Kriek’s report | After the report focus, choose to prepare an expedition or preserve supplies. Kriek’s claims are a lead, not a guaranteed food source. Preserving supplies closes `not_launched`; domestic camp and political paths remain available. |
| `.20–.24` · Ursine sea approach | WIN’s `WIN_sound_the_sea_approach` dispatches `.20` to eligible URS. URS may bar passage (`.21`) or offer withdrawal (`.22`); WIN answers `.23` if withdrawing or `.24` if pressing. Total negotiation stays within one 30-day deadline. Pressing on is not automatic recovery or war. Validate actual embarkation, destination control/access and route; faction membership is not access proof. |
| `.25–.29` · expedition resolution | A specifically agreed search or loan can proceed only with a valid URS reply and 25 PP/100 equipment. After 60 days, success delivers the finite D01 benefit if WIN, URS, agreed site and permission remain valid. Withdrawal, denial, site loss, war invalidation, expiry and disappearance produce distinct closed results with no Cauldron grant. Recovery never follows passage permission alone. |
| `.50–.53` · lasting peace | WIN requests a truce only after the restraint condition. AVA receives a separately owned accept/refuse event; acceptance records the agreement and, after 180 consecutive days of peace while both exist, sets the kept-peace condition for `WIN_sisters_choose_peace`. Refusal, expiry or a broken peace records its actual result. Any non-aggression pact is applied only if both accept and the target version supports it; no territory or faction changes. |
| `.40` · domestic epilogue | After a political capstone and closed winter episode, snapshot settled facts and present four sections: political settlement, survival, bargain, and foreign state. Each has a fallback for none, missing actors and unresolved events. It never claims a victory, recovery or peace from a preparatory focus. |
| `.41–.43` · later codas | Once-only scenes for actual unification, kept Ashe peace or delivered northern warning, respectively. The domestic epilogue does not foreclose later accomplishments. |

In *Silence for the Damned*, Udyr’s narrower bargain prevents a personal pledge, but the Ursine and Claw devastate the city and potential recruits or shelter are lost. Kriek claims the Cauldron could sustain people; *The Call* shows fighting but does not settle custody. The proposed larger pledge and a negotiated recovery are alternate outcomes, not established canon. [Silence](https://universe.leagueoflegends.com/en_US/story/silence-for-the-damned/) · [Dead of Winter](https://universe.leagueoflegends.com/en_US/story/dead-of-winter/) · [The Call](https://www.youtube.com/watch?v=mDYqT0_9VR4)

Historical AI weights political roots Ancestors/Pragmatic/Old Gods **100/0/0**; nonhistorical uses **45/35/20**, subject to availability. Historical AI calls the council within 30 days, prefers limited terms when a valid recipient response exists, otherwise refuses or records unavailable. It funds camp recovery before optional raids when reserves are low, retains 200 infantry equipment after expedition cost, and closes the expedition domestically after 90 days if it cannot afford or reach it. It never repeats a settled episode, buys an unaffordable option or assumes a foreign acceptance. Exact AI syntax and values need testing.

All offers have one authority, a target, phase, cycle receipt, fixed deadline and once-only settlement. Recheck actor, current/original tag where relevant, capitulation, war, site, equipment and recipient. Costs are consumed once; stale/duplicate callbacks are harmless. No new regional daily scans. Loss of 253/255 uses the reduced camp fallback; no coast blocks neither hunting nor domestic politics; no character or foreign country blocks the main ending.

## D. Regional integration

The controlled baseline is the branch alone over base HOI4, pinned `03d9348d`, with an identified DLC set and candidate 1.19.3 confirmed at launch. The descriptor’s `1.19.*` is not a successful compatibility test. The inspected saved League playset includes additional mods, while the active playset was Vanilla; neither proves the composition of the controlled package. A future Azir combination needs its own layer audit. [Regional handoff](<Regional Technical Handoff.md>)

| Interface | Proposal and ownership |
| --- | --- |
| WIN selector / shared tree | Give `win_focus` unique selection weight above 1 and intentionally retain generic military/economic roots and shared `FRELJORD_destiny_of_freljord`. Existing Destiny has tree-specific prerequisite branches and no final fallback; a dedicated tree could bypass its political gate. D03 proposes a minimal shared compatibility change, preserving all existing IDs, manpower and faction conditions, effects and other tags’ behavior. |
| URS | URS owns its separate answer to bargain and sea approach. Faction membership grants no authority over its people, BKT, ritual, territory or Cauldron. Specific response scripts require D04 and regional ownership coordination. |
| AVA | AVA owns acceptance/refusal and pays its own agreed cost. The shared Council’s WIN/FRO-host participant/truce defects are separately recorded; this design does not silently repair or replace the Council. |
| MRE / DEM | Preserve `MRE_request_help_frejord`, its choice of WIN or eligible subject, separate acceptance/refusal and deferred territorial payment. No new Sylas recruitment or DEM transfer is implied. |
| NTA / ICC | NTA’s existing agency, influence and Union remain; WIN access to ICC is not ownership of FRO’s subject. No new forced transfer or immunity to existing regional mechanics. |
| FRO / Void | WIN can respond only to a real delivered warning. FRO owns the northern seal and Icathia owns its separate southern crisis; no WIN flag silently advances either. |

## E. Consolidated decision register

Every row below requires Phase H approval. Recommendations together form the proposed implementation scope. **APPROVE ALL** accepts the complete document and these defaults, including the narrowly bounded shared prerequisite change and recipient-owned responses in D03–D04. It does not authorize unrelated shared redesign, altered 990 start, art replacement or other country content. **APPROVE WITH CHANGES** accepts the document with specified decision-ID overrides; **REVISE** requests a revised review; **HOLD** leaves the design unimplemented. Silence, partial feedback or approval of an individual row is not collective Phase H approval.

| ID | Decision | Available alternatives | Recommended option | Reasoning | Gameplay consequences |
| --- | --- | --- | --- | --- | --- |
| D01 | Cauldron custody and relief | Negotiated recovery; contested seizure; no recovery | **Negotiated, conditional recovery** with actual URS consent and a verified route; one 180-day −10% WIN supply-consumption spirit, then the borrowed vessel is returned or the benefit ends. No permanent item. | Kriek’s account is a lead; the cinematic leaves recovery and custody unresolved. A finite effect expresses relief without establishing unlimited food. | URS may refuse. Withdrawal and domestic survival remain viable; no mandatory theft. A combat seizure needs separate design and approval. |
| D02 | Volibear’s demands and Udyr | Refuse; limited oath; greater influence; force one fixed outcome | **Offer all three.** Udyr can narrow the pledge to one campaign; limited aid is +5% attack for 90 days; greater is +10% attack and −10% stability for 180 days; refusal has neither. | The story supports Udyr narrowing the price to a war and its dead. A greater bargain is an explicit counterfactual; no named sacrifice is asserted. | Greater military help has a visible domestic cost; aid requires a real operation and URS consent. Limited or greater Ursine action can destroy shelter/recruitment opportunities. |
| D03 | Shared focus access | Import without changing gate; minimally extend gate; replace regional branch | **Extend the existing Destiny prerequisite check minimally for `win_focus`**, and assign a unique WIN selector priority. Preserve IDs and behavior for all existing trees. | Branch source has tree-specific gating and no final fallback; simply importing Destiny can bypass the political prerequisite. | Explicitly authorizes this narrow shared-file compatibility edit, contingent on coordinated ownership and regression testing. |
| D04 | Cross-country responses | Assume agreement; recipient-owned callbacks; omit foreign interactions | **Recipient-owned URS and AVA accept/refuse/expiry callbacks**, preserving the regional packet’s `.10–.12` and `.20–.24` where applicable. | The recipient must retain meaningful agency; being in a faction is not acceptance. | Authorizes only the named WIN-related responses and adapters, after interface ownership is settled. Missing participants and refusal lead to domestic fallback. |
| D05 | Ashe endgame | Guaranteed reconciliation; reciprocal earned peace; no reconciliation | **Reciprocal earned peace**, requiring WIN restraint, AVA acceptance and follow-through, with no forced union. | Their history supports rivalry; reconciliation is alternate history requiring a bridge and independent choice. | AVA can refuse or disappear. Existing conflict and domestic outcomes remain playable. |
| D06 | Pacing | Fixed 996–997; immediate mandatory 990; player-started sequence | **Player starts after Survival; historical AI starts within 30 days; hunt follows 60 days after bargain resolution; expedition is optional after crisis.** | The community dates are not established Riot dates; normal games need playable content. | A human can delay or refuse; foreign unavailability cannot strand the winter. No river-city victory is fabricated. |
| D07 | Domestic politics and provisions | New regional food economy; bounded local mechanics; flavor only | **WIN-local equipment/PP decisions and the three doctrine spirits specified in C.** | Ordinary stocks and bounded modifiers make scarcity visible without creating a shared resource system. | Raids and camp provisioning compete for equipment; each doctrine has an explicit tradeoff. Numeric balance remains testable and tunable. |
| D08 | Empire and supernatural endings | Automatic war/knowledge; actual conditions; omit them | **Require real wars and an actually delivered FRO warning.** | NOX, DEM and FRO retain their own agency and independent starting conditions. | Endings recognize genuine resistance or cooperation; absent foreign actors never block a domestic ending. |
| D09 | Political pivot | No pivot; reopen exclusive roots; paid policy-only pivot | **50 PP and 60 days at peace to replace only the doctrine** after a capstone. | Keeps a meaningful change of course without completing mutually exclusive focus branches or erasing history. | Old route focuses and consequences remain; doctrine bonuses cannot stack. |
| D10 | Existing winter packet’s sledge equipment | Add full unique equipment now; omit permanently; defer | **Defer the sledge equipment and research as optional expansion.** | Its original/current-tag, production, licensing, transfer and art contracts are not yet established on the final build. Ordinary equipment already supports the main winter story. | Mandatory tree remains playable; no unique sledge production or asset is added under this approval. |

## F. Implementation backlog

Nothing below begins before explicit collective approval. Recheck the target branch, shared checkout and ownership before edits. Paths are candidates inside `Runeterra/`; actual filenames may follow the owning repository’s conventions without widening scope.

| Task | Files / dependencies | Acceptance criteria |
| --- | --- | --- |
| 1. Exact build and selector | `common/national_focus/WIN.txt`; shared selector and Destiny compatibility under D03 | WIN selects its tree in a fresh build, generic/shared roots and intended political prerequisite remain reachable, no existing ID removed. Shared change has a coordinated owner. |
| 2. Focus graph and text | WIN focus file, English localization, existing approved sprite bindings | Eight opening, 18 political, 28 side and seven ending focuses match C; any-two-of-three camps works; missing foreign actors do not block the domestic campaign. |
| 3. Winter state and decisions | `common/decisions/WIN_winter.txt`, decision category, `events/WIN_winter.txt`, localization | Approved 990 chronology; bargain, hunt and expedition have the specified choices, once-only costs, timeout and fallbacks; no invented prior bargain. |
| 4. Spirits and AI | `common/ideas/WIN_winter_ideas.txt`, decisions, AI weights and localization | One doctrine at a time; paid pivot, finite aid, affordable AI and costs mapped to verified 1.19 syntax. |
| 5. Foreign response adapters | WIN issuer plus narrowly scoped URS/AVA-owned events and callbacks under D04; existing MRE/FRO owners | Real consent/refusal/expiry, correct target, no forced transfers, collision-checked IDs and country-owner interface agreement. |
| 6. Epilogues | WIN events and localization | Domestic scene fires once after settled winter, contains four exhaustive sections, later codas use real outcomes. |
| 7. Verification and records | Existing validation tools, this handoff and research ledger | Record exact build, files and accepted overrides; keep static, startup, gameplay, reload and multiplayer proof separate. |
| Optional | Battlefield adapter; contested Cauldron seizure; ice-road equipment; new models or portraits | Separate concrete scope and approval if outside accepted decisions; establish site, ownership, production, asset and distribution requirements first. |

## G. Verification plan

1. **Static:** validate focus IDs and selectors; shared Destiny prerequisites; braces, localization, event and decision references, equipment payment, sprites and actual supported modifiers against the exact target game. Check no existing shared ID or effect was removed.
2. **Political:** complete each root and capstone, all permitted policy pivots, both orders of domestic preparations, two-of-three camp gates, loss of coast and 253/255, missing characters, no foreign countries, unaffordable options and cancellation by war.
3. **Episodes:** test limited, greater and refused bargain; URS accept/refuse/expire/vanish; Udyr present/absent; every hunt choice; expedition decline, denial, withdrawal, site loss, failure and valid recovery. Check that deadlines and payments settle once.
4. **Regional:** exercise AVA accept/refuse/disappear; all Council originators and existing Union; NTA existing influence; URS faction and BKT/FOC subject distinctions; existing MRE offers to WIN and an eligible subject; FRO warning present/absent.
5. **AI:** verify historical and nonhistorical weights, stockpile floor, valid targets, refusal, timeouts, progression and no repeated settled event. Test both ordinary and disrupted starts.
6. **Regression:** record exact branch package, game build, DLC and playset; check fresh 990 map, starting army, faction and subject relations, startup errors and localization; reload before and after each offer, timed operation and epilogue; test duplicates, annexation, exile and civil war. Run two-player simultaneous-response and synchronization checks on matching packages. Native testing follows the project playtest process and applicable cross-chat authorization.

## H. Outstanding blockers

**Prevent implementation:** Phase H is not approved. The target branch/package and coordinated owner for the shared prerequisite and exact URS/AVA response interfaces must be established without switching the shared checkout contrary to the user’s instruction. Resolve any collision, incompatible foreign-country design or unsupported engine operation before emission. If that requires a material change to the approved scope, return for approval.

**Prevent final runtime acceptance, not review:** the actual game version/DLC, effective tree selection, map and diplomatic starts, port access, focus progression, numeric balance, exact route legality, callbacks, reload, AI and multiplayer remain untested. The four comics were read through OCR across all page images with selected visual checks; not every wordless panel was visually reviewed. Community 996–997 dating remains secondary and is not a hard game date.

**Approval procedure:** reply **APPROVE ALL**, **APPROVE WITH CHANGES** plus decision IDs, **REVISE**, or **HOLD**. Only explicit collective approval authorizes implementation within the accepted scope.
