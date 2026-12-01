# Ursine focus tree: Phase H design draft

28 November 2026. **Proposal for author review, not approved or implemented.** This draft covers C–G and prepares H. It uses the [audit and source ledger](URS%20Focus%20Tree%20Research.md), [regional packet](URS.md) and [Regional Technical Handoff](Regional%20Technical%20Handoff.md). The handoff pins the coordination baseline to Freljord commit `03d9348d9424b77940c7a2553b56f2cab354ec91`; its test recipe is not a launch result or approval to implement. The final release stack and 990 chronology remain unresolved. The proposed IDs, numbers, interfaces and AI weights are design placeholders, not verified HOI4 syntax or approved balance.

## Player experience and 990 baseline

The player leads a people gathered around an actual, dangerous god. Volibear's favor brings strength, but asking for more power risks consuming the people through whom he acts. Mortal hunters, bear-devotees and spirit walkers are overlapping communities, not separate proven political parties. A follower's visible shape is not proof of a fixed political position. The central question is how far a community can use the storm without surrendering itself or making survival impossible.

**Established lore:** the Bear is hostile to the taming of the wild; worship and sacrifice can strengthen him. Najak is the Bear's instrument in *Silence*. Ornn's people died in the brothers' confrontation; Anivia and other spirit gods have distinct interests. Sejuani bargains for strength and Udyr fears the cost. **Branch source:** URS is a Volibear-led country, starts in WIN's faction and has BKT as a subject, while the optional rule may remove state 236. **Author-set chronology, 28 November:** the river bargain, failed hunt and Cauldron expedition have not occurred at the 990 start and can occur during play. **Uncertain:** whether named characters are available, the exact location and custody of the Cauldron, and whether mortal Ursine can overrule Najak. [WIN chronology record](Winter%20Claw%20-%20Phase%20H%20Approval%20Handoff.md) · [Ursine–WIN interface review](URS-WIN%20Winter%20Interface%20Review.md).

The player acts through three visible levers: ordinary equipment and manpower for hunts and war; a limited pool of preparations for seasonal patrols, offerings and emergency summons; and political choices about how much authority to yield to the Bear. The implementation should first seek existing HOI4 decision costs, equipment stocks, national spirits and timed modifiers. A separate abstract resource is justified only if the shared handoff and an implementation trace show existing systems cannot convey the choice. Exact values need balance and engine checks. No passive promise of sustainable factories or conjured divisions should conceal the actual source of equipment or recruits.

## C. People, powers and relationships

| Actor | Evidence and player-facing role | Agency and boundary |
| --- | --- | --- |
| Volibear / Valhir | A storm and war god whose response to mortal devotion can be immediate and destructive. Remains the formal leader in the audited branch. | No route makes him a peaceful constitutional monarch. Rituals can request his attention; the narrative must show his will and the cost to others. |
| Lost Ones and Najak | Najak speaks for the Bear in *Silence*; transformed followers are powerful and perilous. | Do not assert that Najak independently moderates the Bear, or that every altered person is identical. His named involvement requires chronology and character checks. |
| Mortal hunters, worshippers and shamans | Hunting, shelter, offerings and memory require people, including those not shown wholly subsumed. | Distinct domestic interests are a design inference. A keeper can refuse to bring their own people; whether they can overrule Najak or defy Volibear is open. Do not invent a named established council. |
| Udyr | Sejuani's protector struggles to control spirits and objects to the Bear's price. | A conversation or refusal is more defensible than automatic recruitment. No transfer, leader role or control of Udyr without a character-lore and ownership decision. |
| Sejuani and Winter's Claw | Mutual need supports a bargain, not automatic submission. Famine gives urgency to passage and the Cauldron. | WIN controls its own offer and response. An existing faction is not proof it would accept sacrifices, subjugation or war against its interests. |
| Ornn and Anivia | Ornn protects mortals and remembers his lost people; Anivia protects the land and has a different response to mortals. | Neither is a subordinate recruit. A nonaggression or shared defense can fail; reconciliation requires a substantial earned bridge and their own response. |
| Iron Boar and Seal Sister | The Iron Boar opposed the sisters in Volibear's biography; Seal Sister appears in sea lore. | Their followers' rites are leads. Do not create an automatic alliance, location, personality, navy or exclusive priesthood from sparse evidence. |
| Frostguard and Avarosa | Suppression and expanding settlements respectively create conflict with the Bear. | Both retain agency. Lissandra's Watcher burden is distinct from her treatment of worshippers, and URS needs a source of knowledge before acting on it. |

## D. Prologue: the world remembered

The four requested titles form a short **optional historical recollection**, not four compulsory lengthy focuses. Present them as a sequence of event pages during the opening; the player can skip after each page and receive no hidden mechanical advantage. Only the first playable focus carries a normal focus cost. This avoids spending months claiming ancient events are current actions.

1. **Before the Three Sisters:** a keeper recalls Vorrijaard before mortal peoples, introducing the demigods. Clearly mark the framing as stories remembered by worshippers.
2. **The First Thunder:** the Bear's followers recount the creation of the fjords and battle with Rhond. The narrator describes a saga, not an archaeological certainty.
3. **The Age of the Old Gods:** memories of rites, old wars and the brothers' former closeness. A separate Ornn tradition disputes their relationship; use two voices, not a synthesized definitive history.
4. **The Fall of Ancient Traditions:** the sisters rise, the gods disagree and old worship declines. End with the bear-cult's present survival, not an invented date for its founding or a claim that all Three Sisters were worshipped equally.

Source anchors: [Volibear biography](https://universe.leagueoflegends.com/en_US/story/champion/volibear/), [The Lost Tales of Ornn](https://universe.leagueoflegends.com/en_US/story/tales-of-ornn/) and [Anivia biography](https://universe.leagueoflegends.com/en_US/champion/anivia/). The 990 placement of later stories is a separate design gate.

## E. Political and religious focus graph

### Conventions

Each row is one proposed focus; arrows are prerequisites. The common opening is linear. Focuses default to 35 days for planning, with major route commitments at 70 days; the actual schedule and costs need testing. Rewards described below are intended effects, not verified identifiers. The tree must remain playable while allied, when state 236 is absent, when a neighbor is already defeated, or when a human controls a counterpart. Prerequisites involving lost land require an alternative defensive or recovery route. No focus automatically absorbs an allied country or transfers its character.

| Opening focus | Prerequisite → intended action and consequence |
| --- | --- |
| The Storm Awakens | Start → introduce the land and open the optional prologue; modest temporary mobilization spirit with a visible upkeep or stability drawback. |
| Gather the Lost Ones | Storm Awakens → rally existing warriors and offer one paid manpower/equipment muster; do not create free permanent divisions. |
| Restore Our Sacred Grounds | Gather → begin a bounded decision for a currently held eligible ground, with a capital-based alternative if designated land is lost; reward a small defensive benefit. |
| The Will of Valhir | Restore → present three mutually exclusive commitments. Volibear remains leader. The selection event states expected power, cost and foreign consequences. |

### The Ancient Faith — followers and persuasion under a demanding Bear

The route seeks wider worship through remembered rites, personal bargains and tribal influence. It does not promise nonviolence or force another country to convert.

| Focus | Gate and intended result |
| --- | --- |
| Carry the Old Names | Will → mark this route; unlock outreach decisions with ordinary political or equipment cost. |
| The Keepers of the Rites | Carry → improve recovery or stability while keepers retain their voice; storm muster remains weaker than on the Bear route. |
| Sacred Fires in Winter | Keepers → fund one local gathering; grant a timed recruitment or organization benefit after a completed decision. |
| Words Beyond the Den | Carry → prepare a request to a neighboring tribe; no foreign conversion without a separately owned, consenting response. |
| The Price of a Blessing | Sacred Fires + Words → an event chooses a limited, costly storm call or preservation of mortal strength; repeated rites have a cooldown. |
| A Fellowship of the Old Ways | Price → earn the domestic capstone after multiple successful rites; alliance remains a conditional negotiated outcome. |

**Tradeoff:** more reliable manpower and diplomacy, weaker immediate offensive strength. Refusals leave a domestic route to the capstone; converting others is not a prerequisite to progressing.

### The Thousand-Pierced Bear — war, transformation and loss

| Focus | Gate and intended result |
| --- | --- |
| Give Ourselves to the Storm | Will → mark route; temporary attack benefit and a visible cost to stability or recovery. |
| The Blood of the Hunt | Give → pay equipment/manpower for a limited war preparation; failure to pay leaves the focus available. |
| Claws Amid the Blizzard | Give → earn a cold-terrain or supply-related modifier, subject to supported modifier verification. |
| Let the Lost Ones Roar | Blood + Claws → unlock a short, expensive storm muster; cap frequency and make depletion visible. |
| Break the Hearths of Conquest | Lost Ones → unlock decisions against hostile expansion only when valid, with warnings and a foreign response window. Target selection and war goals require exact branch checks. |
| The Land Remembers | Break → domestic capstone after a paid muster and either an actual victory or a completed defensive preparation. Its text distinguishes preparation from victory; no automatic destruction of map infrastructure or population. |

**Tradeoff:** strongest concentrated offensive window, recurring manpower/equipment costs and a measurable domestic penalty. The player chooses whether to destroy or spare captured sites only through a later approved, bounded consequence; a title must not claim destruction when none occurred.

### The Gods of Vorrijaard — a contested spiritual coexistence

The first divergence is a mortal appeal to honor other spirits' grounds without demanding that their followers kneel to Volibear. The Bear tolerates the effort only for a concrete threat to the land and retains his hostility to settlement. It is a fragile convergence of interests, not proof of a reconciled pantheon. A successful Ornn reconciliation is an optional, much later outcome with separate author approval and Ornn's freely given answer; protection of his ground alone is not reconciliation.

| Focus | Gate and intended result |
| --- | --- |
| Listen Beyond the Thunder | Will → mark route; keep the Bear's leadership and trade some storm strength for scouting and rites. |
| Names Carried by Snow | Listen → restore a local rite to Anivia; a prayer produces a modest domestic benefit, not a divine alliance. |
| The Iron Boar's Trial | Listen → a paid martial rite awards an army training benefit; do not portray it as the Boar's political endorsement. |
| Where the Sea Remembers | Listen → a coastal journey is available only with access; an inland oral-history fallback preserves progression. No free ships or invented maritime nation. |
| The Mountain Will Not Answer | Snow + Boar → recognize the Hearthblood and withdraw from interference; an unanswered appeal remains a valid result. |
| A Covenant of Separate Voices | Mountain + Sea → domestic spiritual capstone; external cooperation requires independently granted consent and a defined threat. |

**Tradeoff:** resilient terrain defense and more spiritual variety, weaker offensive summons and a credible risk of the Bear rejecting restraint. A grand alliance cannot be guaranteed by completing a focus.

## F. Common side quests and military development

All quests use existing event/decision patterns if validated. Nothing below requires editing a counterpart in this design phase. An external event is a **requested interface**, not a claim that the other owner has agreed or implemented it.

| Quest | Entry and choices | Failure, outcome and owner dependency |
| --- | --- | --- |
| Manifestation of the Storm | After Will, spend ordinary stores and manpower for a short, capped defensive or offensive summon; alternatively refuse the price. | Insufficient resources prevent initiation; loss of required site cancels or refunds according to an explicit rule. Its expiry removes its modifier. Never promise a permanent god-unit. |
| The Lost Ones | After Gather, choose a paid muster or preserve ordinary bands. | A transformed muster expends real resources; available recruits cannot be spent twice. Depict the cost to identity in an event, not an unexplained penalty alone. |
| Udyr and the Bear | If a valid, available WIN/Udyr context and a shared interface exist, request a meeting on the cost of surrender. | He can refuse or defend Sejuani's people; denial ends the episode and does not block URS. No recruitment, transfer or control. |
| The Brothers' Scar | Any route can acknowledge the Hearthblood. The broader-order route may later seek an accord. | Default is silence or refusal. Any reconciliation requires an author-approved story bridge and independently owned response; no immediate alliance. |
| Anivia's Flight | Respect a shared landscape or seek her followers' help against a concrete threat. | A rite is a domestic act, not Anivia's assent. A relationship needs an independently controlled response. |
| Iron Boar and Seal Sister | Trial of sacrifice and maritime remembrance respectively, with landlocked fallback for the latter. | These are rites inspired by sparse sources; do not assign invented canon doctrine. |
| Sacred Hunting Grounds | Mark eligible owned and controlled sites; fund scouts and recover supply through bounded decisions. | Site loss interrupts patrols; offer a different held site. No dependence on optional state 236. |
| The Winter's Claw | Respect the existing alliance or seek a negotiated change; consider Sejuani's food needs and the Bear's demands. | Use the eventual shared contract. Sejuani may refuse. No forced faction change or joining her wars merely from selecting a focus. |
| Ornn's Cauldron | If WIN's expedition interface fires, choose whether to bar, offer withdrawal or consider a specifically negotiated request. A search or temporary loan requires separate, explicit URS consent. | A withdrawal is not a relic transfer. Location, custody and authority remain open. Hostile recovery is deferred to future expansion; pressing on does not grant access, initiate combat or recover the relic in this iteration. See the [interface review](URS-WIN%20Winter%20Interface%20Review.md). |
| Frostguard | Defend rites or prepare a conflict against suppression. A later Watcher intersection requires a credible report and a distinct threat. | No omniscience about Lissandra or automatic destruction of the seal. Shared event ownership and human refusal remain essential. |
| Avarosan frontier | Guard a disputed hunting ground, demand a halt, or choose raid/war if valid. | Avarosa retains its response; no automatic loss of another player's state or buildings. Peaceful refusal and no-target fallback remain available. |

### Military and economy support branch

These focuses are available in all routes and can be taken alongside political choices. Each provides a clear ordinary-system effect, with exact implementation and balance left to Phase I.

| Focus | Prerequisite → purpose |
| --- | --- |
| Follow the Herds | Storm Awakens → modest supply or logistics benefit, not a new factory. |
| Winter Stores | Follow → one paid stockpile/shortage decision and a small preparation benefit. |
| Read the Storm Trails | Follow → reconnaissance or movement benefit earned through two bounded patrols. |
| Warriors of the Wild | Gather the Lost Ones → training or organization benefit to existing infantry. |
| Fangs Against Iron | Warriors → support equipment or limited infantry combat benefit; equipment stays in the normal production system. |
| Shelter Beneath the Snow | Winter Stores + Storm Trails → defensive terrain or entrenchment benefit; verify actual modifier and terrain scope. |
| The Bear's War Host | Fangs + Shelter → limited paid wartime preparation; route changes its cost and intensity. |

Economic language describes hunters, caches and maintained equipment. The starting HOI4 industrial/production systems remain in place unless an approved source-backed design changes them.

## G. Endings, epilogues and counterfactual review

| Outcome | Trigger concept and player-visible consequence | Verdict and missing bridge |
| --- | --- | --- |
| Ancient faith restored | Fellowship capstone plus completed domestic rites; optionally acknowledge consenting foreign communities. | Credible as a local religious revival. Freljord-wide conversion requires individually evidenced participating communities, not a blanket flag. |
| The Bear dominates | Bear capstone plus an actual winning campaign or controlled objectives. | Credible with a balance and conquest bridge. Show material sacrifices and distinguish territory held from voluntary worship. |
| Settlements broken | A separate explicit action, only against eligible controlled target sites, with transparent concrete effects. | Credible in character but exact targets, ownership, reversibility and repercussions are unapproved. No off-map extermination claim. |
| Separate voices | Covenant capstone plus successful protection of at least one local rite or ground. | Credible as mortal practice with no divine treaty. A reunited pantheon strains the premise without an extraordinary negotiated bridge. |
| Traditionalist alliance | A specific willing partner accepts an explicit offer; refusal leaves a local ending. | Credible with a shared interface, costs and consent. Old faith alone is not a diplomatic faction. |
| Frostguard war | A legal cause and actual war/victory against FRO; its Watcher consequences follow independently. | Credible as hostility, but no automatic claim that Lissandra is defeated permanently or the Watchers are contained. |
| Confronting the Void | A witnessed threat or credible report, followed by a playable response against a real actor. | Uncertain until shared northern contracts and knowledge are defined; cannot reuse Icathia's southern gate as if it were the northern seal. |
| Ornn reconciled | Voluntary contact after acknowledgment, restraint, meaningful sacrifice and a counterpart-controlled decision. | Uncertain and substantial alternate history. Ornn's refusal is a valid ending; requires separate design approval. |

Epilogues use separate conditions for the selected route, actual completion, and the observable fate of agreements, territories and people. The religious ending names participating communities only if they consented; the Bear ending remembers who paid for its power; the separate-voices ending does not claim unity of gods. If no external interface exists, a domestic epilogue still fires. Check one-time delivery, cancellation, mutually exclusive outcomes, target disappearance and save/reload.

### Ending precedence and samples

Each route has a single domestic epilogue eligible after its capstone and a completed relevant local action. Record route selection and one-time delivery separately. Foreign agreements and wars add paragraphs or follow-up scenes only when their own completed receipts exist; they do not replace the domestic ending. If URS is annexed or in civil war, postpone the epilogue until the rightful tag is playable and at peace; do not silently declare victory. Whether a released tag retains prior receipts needs an engine and campaign-design decision.

* **Faith:** A keeper returns to a ground where people gather to remember the storm. If a foreign offer was accepted, name that particular agreement; if it was refused or never sent, the rite remains local. The promise is a sustained community, not universal conversion.
* **Bear:** After a completed rite and either victory or defense, describe what the host actually achieved. A victory scene can recount the enemy's defeat; a preparation scene describes the people waiting and the resources committed. If the player spent repeated musters, show their toll. No destruction claim without a corresponding implemented action.
* **Separate voices:** A keeper names more than one spirit in an ongoing rite while the thunder remains audible. Anivia's presence is not asserted merely from a prayer; Ornn's reply, if any, is recorded separately. This ending permits a fragile local coexistence without declaring a council of gods.

The test matrix should include no eligible foreign state, a refused offer, an accepted offer whose signatory later disappears, victory before selecting an end focus, no war at all, and reload immediately before and after delivery. A target's separate changing ownership must not retrospectively turn a refusal into consent.

## AI, implementation gates and verification

Proposed historical AI keeps the starting alliance and selects the Bear-centered path after its common opening; this preference needs the author's decision once the 990 timeline is settled and is not a claim that the future story already occurred. Do not make it declare war on an ally, accept an impossible offer, spend unowned equipment or choose a focus with permanently unavailable targets. Alternate AI may choose other paths through game rules only after those rules and weights are verified. Every foreign request has a timeout and a neutral fallback; simultaneous requests cannot spend the same stockpile twice. Test both human recipients and AI refusal.

Before Phase I, recheck the [shared handoff](Regional%20Technical%20Handoff.md) and any updated contract, without contacting another chat absent authorization. Freeze the actual Freljord build and effective mod order; resolve the equal tree-selection score; check all existing IDs, triggers, effects, localization, graphic bindings and applicable DLC. Confirm no interference with existing shared focuses, optional 236 transfer, WIN alliance, BKT subject status, any Notai work or unrelated country ownership. Apply the character-lore skill before changing a character's role or availability. Verify any cold-terrain, unit, research, stockpile and timed-effect mechanics against the installed game documentation and a working consumer.

### Reconciliation with the regional handoff

* **Tree access requires a coordinated design, not just a higher selector weight.** At the pinned commit, `generic-freljord.txt` includes `FRELJORD_destiny_of_freljord` and the generic political root. The Destiny focus in `freljord_shared.txt` applies `ideological_fanaticism` or `why_we_fight` inside a condition specifically naming `generic_freljord_focus` or `generic_focus`. A new `URS` tree would have a different identity. Simply including Destiny does not establish equivalent prerequisite behavior or layout for that tree; the shared owner must trace and decide a compatible gate and preserve intentionally available shared content. Its current eligibility also distinguishes a faction leader or unaffiliated country from an ordinary faction member, so starting as WIN's ally matters. Do not change the shared script or infer an automatic unlock in this country design.
* **Offers and sovereignty:** WIN owns its Cauldron expedition; FRO owns its northern-seal episode. Proposed URS answers and costs are subject to their eventual agreed interfaces, expiry and settlement checks. WIN faction membership does not give WIN control of URS rites; URS's BKT subject status does not give it automatic authority to pledge BKT's land or forces. The generic acceptance language in this proposal applies to new negotiated offers and does not rewrite existing shared influence, puppet or Union behavior.
* **Notai and other participants:** the pinned branch identifies NTA as a landed country, but its mapped territory is a campaign premise. No specific NTA partner, transfer, immunity from the existing regional influence/Union paths, or new consent rule is assumed here. The separate consolidated Notai proposal and existing shared pathways remain under their owners.
* **Testing:** the first controlled native target is base HOI4 plus a separate export of the pinned branch, with fixed DLC and no separate Runeterra, Quarior, Azir or other gameplay layers, as detailed in the handoff. An Azir combined build needs a separate layer audit and compatibility design. The game version and focus selection remain unverified; do not change the user's active launcher selection or run a native test from this chat. The handoff and country proposal agree on this distinction; no substantive source disagreement was identified.

Phase J must exercise all three routes from a fresh 990 start; test 236 absent, no coastline, lost sacred site, resource shortage, target annexation, counterpart refusal/timeout, war interruption, duplicate callbacks, AI and save/reload. Verify normal completion of each epilogue and a multiplayer session with human-controlled WIN or FRO. Static validation, native load, campaign progression and multiplayer are separate evidence. Follow current project requirements and seek explicit current-chat authorization before contacting a separate playtest chat.

## H. Author decision packet

The three routes, common opening and side quests above are offered for review. **No gameplay implementation may start until the author approves the final design.** The shared handoff has been incorporated, while its selector, shared gate and native verification dependencies and the remaining source gaps stay open; present the concrete graph and dependencies rather than claiming verification.

Open decisions, to ask one at a time where they affect design: (1) whether mortal keepers can overrule Najak, or only refuse to contribute their own people; (2) the intended location and custody of Ornn's Cauldron and who can consent to its temporary loan; (3) whether a very difficult voluntary reconciliation with Ornn is desired or the route should stop at respectful noninterference; and (4) which, if any, settlement-destruction effects the author wants. The WIN proposal specifies a finite 180-day relief benefit; its interface and the approval-record discrepancy are tracked in the [interface review](URS-WIN%20Winter%20Interface%20Review.md). These remain design questions, not Ursine implementation approval.

## Phase H specification: values and decisions for review

The following completes the reviewable domestic design without asserting that any number, engine trigger or shared interface works. Values are initial proposals for the pinned branch, not tested balance. All focus rewards are once only and go to URS. Each 35-day focus follows its listed prerequisites; a two-parent focus requires both. At four opening focuses the political selection is first reachable on day 140; a straight six-focus route ends on day 350. A 70-day political commitment is **not** assumed: every focus listed here is proposed at 35 days, including the route roots. Only one focus can run at a time, so completing the seven-node side branch extends the schedule. An approved implementation must verify the branch's focus-day conversion, availability checks and intended layout.

### Opening and three settlements

| Focus | Proposed exact review reward |
| --- | --- |
| The Storm Awakens | +25 political power (PP); open the optional four-page recollection. No temporary mobilization spirit is proposed in this version. |
| Gather the Lost Ones | +10 army experience (XP); establish the prerequisite for the military support branch, without creating a division. |
| Restore Our Sacred Grounds | +2% stability; unlock paid patrols at an eligible site. |
| The Will of Valhir | +25 PP; expose the three mutually exclusive route roots. The player chooses by starting one root; no automatic selection event. |
| Carry the Old Names | Choose Ancient Faith; +25 PP. |
| The Keepers of the Rites | +3% stability. |
| Sacred Fires in Winter | Unlock a 60-day gathering decision costing 25 PP and 100 infantry equipment; on valid completion gain +3% war support once. |
| Words Beyond the Den | +25 PP and enable a future outreach request only when a separately approved recipient interface exists. The focus completes without an eligible foreign country. |
| The Price of a Blessing | +10 army XP and unlock the common temporary storm muster. The focus itself does not trigger a forced rite. |
| A Fellowship of the Old Ways | After The Price of a Blessing and one completed gathering, record Faith settlement and grant +3% stability. Foreign consent is not a prerequisite. |
| Give Ourselves to the Storm | Choose Thousand-Pierced Bear; +15 army XP; unlock the Bear doctrine. |
| The Blood of the Hunt | +3% war support. |
| Claws Amid the Blizzard | +10 army XP. A specific snow modifier is deferred until the correct 1.19 key and its scope are verified. |
| Let the Lost Ones Roar | +25 PP; unlock the common temporary storm muster with the Bear terms below. |
| Break the Hearths of Conquest | +10 army XP and enable eligible future hostile-target decisions only after separate interface and war-goal checks. No war goal or destroyed building is granted by the focus. |
| The Land Remembers | After its prerequisite and either a completed Bear muster or one completed defensive patrol, record Bear settlement and grant +3% war support. A domestic preparation ending must not claim victory. |
| Listen Beyond the Thunder | Choose Gods of Vorrijaard; +25 PP. |
| Names Carried by Snow | +2% stability; records a local rite, not Anivia's participation. |
| The Iron Boar's Trial | +10 army XP; records a local rite, not the Boar's endorsement. |
| Where the Sea Remembers | +25 PP; a local oral account always works, whether or not URS has a coast. No ship is granted. |
| The Mountain Will Not Answer | +2% stability; record recognition of the Hearthblood, not Ornn's consent or forgiveness. |
| A Covenant of Separate Voices | After its two prerequisites, record Separate Voices settlement and grant +3% stability. No divine alliance or Ornn reconciliation is created. |

The roots are mutually exclusive and retain their choice for the campaign. No route pivot is included in this proposal: it avoids unapproved changes in Volibear's authority, overlapping capstones and repeated focus rewards. A later pivot would need its own cost, invalidation and narrative consequences approved. Route-selection doctrines are a possible presentation refinement; the Bear doctrine above is proposed as a **90-day** +5% attack and −5% stability modifier, applied on completing the root and expiring normally. No permanent political or religious spirit is implied. All modifier keys and percentage behavior need target-version verification.

### Hunting and military support

| Focus | Exact review reward |
| --- | --- |
| Follow the Herds | +100 infantry equipment; represents maintained hunting equipment in the existing stockpile. |
| Winter Stores | +25 PP. Faith's separate Sacred Fires focus unlocks the gathering decision. |
| Read the Storm Trails | +10 army XP; unlock patrols. It does not itself grant a new scout company. |
| Warriors of the Wild | +10 army XP. |
| Fangs Against Iron | +50 support equipment; no new equipment archetype or company. |
| Shelter Beneath the Snow | +2% stability; eligibility is domestic, not dependent on any one state. |
| The Bear's War Host | +15 army XP; exposes the paid war muster to all routes. |

**Patrol:** 25 PP and 50 infantry equipment, paid at start; 60 days. Select an owned and controlled core or capital, including 238 when eligible, with a maximum of one patrol active at a time. On completion, if URS still exists, is not capitulated and still owns and controls that site, grant +5 army XP and record one completed patrol, capped at two for prerequisites. If eligibility fails, the patrol ends with no reward and no refund; the supplies were committed. The optional transfer of 236 must not prevent choosing another site. A 180-day cooldown begins on any settlement. Site selection, cancellation and cooldown syntax must be checked in the actual game before implementation.

**Gathering:** 25 PP and 100 infantry equipment at start, 60 days, one active at a time; on completion while URS exists and is not capitulated, award +3% war support and the once-only gathering receipt. It does not require a foreign response or an individual spirit. Cancellation gives no award or refund. Do not allow another gathering after the receipt.

**Storm muster:** available once per 180 days after the relevant unlock, only at war and while URS exists and is not capitulated. Spend 25 PP, 100 infantry equipment and 500 manpower once at activation. Proposed temporary army attack: +5% for 60 days on Faith or Separate Voices, +10% for 60 days on Bear; Bear also receives −5% stability for the same duration. No division, character, permanent manpower increase or magical equipment is created. A political route root is required so an unselected route cannot receive an accidental default. The actual effect must not be described as a battlefield manifestation unless the game presents one. If valid timed modifier, manpower payment and war predicates are unsupported, return with a revised concrete mechanic rather than claiming this works.

**Cross-branch overlap rule:** the Faith gathering and ordinary patrol consume separate resources, but all costs are checked at each start; the player cannot commit equipment or PP they no longer have. Only one patrol and one gathering may run at a time; the storm muster is a separate immediate wartime spend. Each receipt and cooldown is owned by URS and awarded once. A foreign offer does not reserve or deduct URS stockpiles under the agreed WIN river interface.

### River and Cauldron: agreed interface boundary

The [WIN–URS contract](WIN-URS%20implementation%20interface.md) and [recipient review](URS-WIN%20Winter%20Interface%20Review.md) are the integration record. WIN Phase H is approved with changes; that approval does not approve the URS tree. `WIN_winter.30` is the URS river choice; `.31` and `.32` are WIN acceptance and refusal callbacks. WIN owns `WIN_river_offer_deadline`, `WIN_offer_river_pending`, `WIN_foreign_offer_pending`, the `WIN_offer_river_greater` terms flag and `WIN_bargain_resolved`. A response is valid only while the mission is active and pending, both exact current and original tags are valid and neither country is capitulated or at bilateral war. WIN owns expiry, invalidation and terminal receipts. A stale response cannot settle an expired request. These are an agreed specification, not implemented URS code.

For `.20–.24` and `.33–.35`, approaching is distinct from an explicit temporary loan; the same original 30-day negotiation deadline applies. WIN's 60-day expedition begins only after valid specific consent and payment, and the negotiation deadline does not end an already-started expedition. There is no agreement that URS has the relic, knows its location, or that Volibear, Najak or a mortal keeper can legally lend it. Until the author establishes the actual custodian and site and the implementation can verify authority, loan/recovery must be unavailable. Refusal, withdrawal and WIN domestic survival continue. Hostile recovery is explicitly future expansion.

### AI and endings for approval

Proposed historical selection after Will: Bear 100, Faith 0, Separate Voices 0. This is a scripted campaign choice, not a claim that all future canon is predetermined. Alternate AI weights: Bear 50, Faith 30, Separate Voices 20. If the selected root cannot run, AI must choose an eligible alternative rather than stall. AI starts a paid action only when it can pay all costs and would retain at least 100 infantry equipment; it never calls a muster at peace or repeats a completed gathering. URS river AI acceptance weights and historical behavior remain a shared interface parameter, not established by these domestic route weights: recommend limited 70 accept/30 refuse and greater 40 accept/60 refuse, conditional on the live offer; expiry and unavailable remain possible independently. These numbers require consent by the WIN owner and native testing; human choice is never overridden.

Each domestic epilogue fires once after the matching capstone, and for Faith its gathering receipt, Bear its muster or patrol receipt, and Separate Voices its recorded local rite. A counter-specific delivered flag suppresses duplicate delivery. The scope is original URS while it exists and is not capitulated or in civil war; otherwise it waits rather than awarding a country that conquered the land. An externally agreed alliance, real war, settlement destruction or Watcher response appears only as a separately earned coda after its own valid receipt. A country disappearing before an epilogue leaves no claim of victory. Prose must distinguish a completed domestic rite from the gods' consent and a defensive preparation from conquest.

### Approval register

The recommended design can be approved as a whole with explicit changes to individual items; no individual entry or silence approves implementation. Ask the author one substantive question at a time if decisions are needed before the complete approval presentation.

| ID | Decision and default offered | What changes if the author chooses otherwise |
| --- | --- | --- |
| U01 | Approve the three route structures and 29 focuses, their listed timing and rewards. | Node structure, sequencing and balance change; review the entire graph and epilogues. |
| U02 | Prologue as four skippable event pages attached to the opening. | Four actual focuses would consume player time and need their own effects and layout. |
| U03 | Volibear remains leader; mortal keepers may withhold their own help but are not shown overruling Najak. | Stronger mortal authority needs a source-backed alternate-history bridge and changes both domestic and WIN choices. |
| U04 | Separate Voices is local spiritual coexistence; Ornn may remain silent, with no automatic reconciliation. | A true reconciliation needs a separate story, sacrifice, independently granted consent and ending. |
| U05 | Use the bounded ordinary-stock patrol, gathering and storm muster above; no new resource or units. | A bespoke spirit resource or transformed unit adds UI, implementation, balance and multiplayer scope. |
| U06 | No policy pivot and no settlement-destruction mechanic in this version. | A pivot or destruction option needs explicit costs, control and durable consequences. |
| U07 | Preserve WIN interfaces as documented, with Cauldron loan unavailable until custody and authority are established. | Choosing a site and custodian can permit a negotiated loan after separate shared validation; it must not assume hostile seizure. |
| U08 | Bear-centered historical AI and proposed nonhistorical weights above. | A different default changes historical AI behavior, not the player’s ability to choose. |
| U09 | Retain an intentional route into existing shared Freljord content only after coordinated selector, gate and layout work. | Excluding a shared branch would remove existing player access and needs explicit approval. |
| U10 | Domestic endings require actual receipts; external agreements and crises become conditional codas. | A broader regional or divine ending requires the counterpart's actual consent or outcome and shared contracts. |

### Verification receipts required after approval

Static review must enumerate all new focus, idea, decision, event, effect and localization IDs against the pinned source and final integrated package, validate exact modifier/trigger availability, branch exclusivity, costs, timers and event scopes, and inspect all calls in both directions. The initial controlled native build uses the standalone branch package described by the regional handoff; record the exact game build, DLC, package hash, game rule and selected tree. Normal play must exercise all three routes to domestic endings, exact deadlines and costs, each WIN reply, optional 236 removal, insufficient stockpiles, no coast, lost site, capitulation, war and interrupted actions. Reload before and after each receipt and timer; test two-player simultaneous offers and synchronization on matching packages. A static pass is not proof of native behavior, AI balance or multiplayer. The current instruction is to prepare design only: no gameplay staging, code emission, launch or shared content changes are authorized by this document.
