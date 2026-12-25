# Ixtal 990: the Guardian and the World

## Decision record - 3 December 2026

For the four existing elemental high-command advisors, the author chose command-cap bonuses that rise by tier: 10 at tier I, 20 at tier II, and 30 at tier III. `common/country_leader/IXT_traits.txt` now uses HOI4's `command_cap_increase` modifier and those values for all Earth, Water, Flora and Fire traits. This repairs the unsupported `command_cap` entries without changing the advisors, upgrade paths or their other bonuses. Static source verification is complete. PT-044's fresh IXT load produced no `command_cap` or `IXT_traits.txt` errors; the author-run upgrade, command-power and save/reload checks remain open in that session.

## Implementation receipt - 2 December 2026

The author requested implementation and confirmed that Skarner's recovery is gradual trust, with a possible purge outcome. The current shared checkout already contained a substantial uncommitted No Step Back-style IXT paranoia system with a gauge, weekly drift, investigations and purge events. It was incomplete: the opening did not start it, and older council and accord definitions were missing. The existing IXT-specific dirty files were copied to the task diagnostics folder with a manifest before integration. This is a local backup, not the requested Git checkpoint or a complete asset package.

The opening now calls the existing paranoia introduction. The old council decisions, missing scripted effects/triggers and free event IDs were restored alongside it. Qiyana can withdraw, take either side immediately, or choose to organize her conspiracy after the failed hearing. A peaceful accord and Skarner's isolation outcome no longer automatically end his paranoia; neither automatically kills Qiyana. The separate Shared Watch route uses three timed decisions, then a low-paranoia promise to remove the existing paranoia system while retaining the guardian. Completed evidence is kept across interruptions; lost Ixaocan cancels the latter two activities. These are scripted paths, not native-proven outcomes.

The tree imports historical accounts, economic and military development, outcome-specific continuations, and a foreign-policy branch. The Shuriman invitation requires independent and peaceful participants; SHU explicitly accepts or refuses. Each result preserves both countries' territory and domestic agency. The user's new geographic and character links are indexed in [the jungle source receipt](Ixtal%20and%20Shuriman%20Jungle%20-%20User%20Sources.md); the six original reference images and checksums are outside the mod under the task diagnostics folder. Direct League Wiki page opens were blocked, so indexed excerpts are not complete page reads.

Static checks on 2 December found all 52 IXT local and shared focus definitions and their English names/descriptions, and all 18 events in the new event files. `git diff --check` passed for the tracked IXT files changed in the integration. The repository-wide validator reported 210 DEM/MRE findings and no IXT matches. A running game's log reported shared-focus position and a scripted-effect reference error during hot reload; both were changed, and subsequent focus/effect reload excerpts did not repeat those specific IXT errors. The last IXT Yun Tal event reload reported no parser errors. This is not a fresh startup or evidence that the route was played. A foreign opinion modifier was added after the running session started; its loading and bilateral behavior need a fresh test.

Prepared, unsent request: `PT REQUEST: 0d34275c621b662df3329133d25b96811dd69c69 plus current local IXT modifications and ignored IXT art — installed HOI4 build 26921304, game version to confirm — fresh IXT 990; open the paranoia panel and prologue, test three Shared Watch activities and recovery, restore the accord and compare Qiyana conspiracy/crackdown, then invite SHU and test acceptance/refusal — Runeterra + Quarior + local Azir active playset; save before each split and reload — one launch with separate saves, requester Expand Ixtal campaign.` Sending to another Codex chat requires the author's explicit permission in the current chat under the supplied cross-chat instruction. The game was already running during the log review; no UI was operated.

Political endpoints now offer distinct choices over a common relief or defense mandate, guarded archives or local reports, and prefectural hearings or Qiyana's decrees. The larger authored campaign and every proposed focus in this document are not all implemented. The existing imported paranoia system and new paths need native parser, event, UI, save/reload, AI and multiplayer checks. The entire-repository validator currently reports pre-existing DEM/MRE findings; a separate IXT source and localization trace is required for each later revision. No push or merge. Preserve all unrelated changes, ignored assets, and the work of other country owners.

**Status: architecture draft, 28 November 2026.** This is a proposed extension of the live campaign, not an implementation or a claim that the author has approved every focus, reward, or character appearance. The author has chosen gradual recovery of trust through experience and relationships, with a possible descent into purges. Skarner is not magically or medically cured. Figures below are initial test values, not balance claims. Preserve the existing tree, artwork, authored content, and counterpart agency.

## Evidence and authority

- Author-set 990: Skarner leads through the Yun Tal; Qiyana is the challenger; CRY is a Piltover colony administered by Ferros. The Elemental Engineering Company is Ixtal's first signature unlock. See [regional record](Ixtal%20Regional%20Planning.md) and [research packet](IXT%20Signature%20Research%20Packet.md).
- Source baseline: `eca471c` checkpoints the 19-focus tree; `27efd7e` includes city gate follow-through. The shared checkout advanced to `ff5b149` during this investigation. The dedicated branch `codex/ixtal-campaign` currently points to `27efd7e`. Neither branch nor commit includes Git-ignored artwork. Untracked IXT documents and assets need an ownership-aware checkpoint; the existing baseline is not a complete package.
- Current implementation: [focuses](../common/national_focus/IXT_focus.txt), [decisions](../common/decisions/IXT_yun_tal.txt), [events](../events/IXT_yun_tal.txt), [effects](../common/scripted_effects/IXT_yun_tal.txt), [localisation](../localisation/english/IXT_yun_tal_l_english.yml). The startup and both civil-war outcomes remain unverified after the latest native parser fixes.
- `IXT Regional Prompt Packet.md` predates the newer Skarner opening and dedicated tree. Its mandate and hearing ideas are useful proposals; its Qiyana-start and generic-tree instructions are superseded for this campaign. Other material in that packet has not automatically been approved.
- Existing Soviet source `common/scripted_effects/SOV_scripted_effects.txt` in the installed game uses a bounded paranoia variable, change effects, periodic modifiers, counters and UI updates. Its source is an implementation reference, not permission to copy its characters or specific history. The existing IXT vigilance variable and its existing callers are the primary authority.

## Historical foundation

**Established:** Ixtal's elemental civilization joined Shurima in an alliance; Skarner opposed the relationship. The Icathian catastrophe and later Rune Wars shape his fear of the outside world. The Yun Tal preserve Ixtal through seclusion. Ixaocan's cardinal arcology is a seat of the Yun Tal; arcologies combine habitation and elemental learning. The Axiomata are disciplined elemental knowledge, practiced in work as well as combat. The Vidalion is a magical loom and a trial for Yun Tal candidates; candidates learn that civilizations survived outside Ixtal. See [Ixtal](https://wiki.leagueoflegends.com/en-us/Universe%3AIxtal), [Skarner](https://www.leagueoflegends.com/en-us/champions/skarner/) and [Riot's Milio insights](https://www.leagueoflegends.com/en-us/news/dev/champion-insights-milio/). The League Wiki pages were accessible through indexed excerpts; individual claims should be cross-checked against underlying Riot texts before scripting.

**990 adaptation:** Ixtal starts playable with Skarner in formal leadership. The representation of prefectures and external powers follows the scenario's states and existing scripts, not a claim that every map state is a separate canon city. Magical agriculture, terrain control and sealed routes are capacities inferred from the setting and need specific source and balance checks before use. The country may face Shurima's return, a Piltover expedition or neither: no domestic ending requires another player to act.

**Story order:** an opening assembly encounters five short focus-triggered chains: the founding and first duty; the Shuriman alliance and Icathian disaster; the Rune Wars and withdrawal; the Vidalion and the secret; the prefectures and the present frontier. Each is a perspective, not a quiz with one correct interpretation. A surviving speaker or record connects history to a decision the player will make. At least three chains must conclude before the final hearing. Events can be scheduled so no more than one outstanding prologue choice waits at a time; delayed events check the owner and crisis state.

The new convergence hearing is an additional route gateway; it must not retroactively make the existing Qiyana hearing unavailable to a player who follows the current tree. If the two hearings are presented together, make their different purposes clear: one records historical testimony and the other resolves an active succession challenge.

### Prologue event beats

| Chain | Scene | Player commitment | Later consequence |
| --- | --- | --- | --- |
| First duty | The council compares accounts of Skarner saving the early settlement and the obligations that followed. | Record the guardian's duty as personal command or shared protection. Both acknowledge his rescue. | The selected wording returns at the joint-watch hearing; it does not itself prove trust. |
| Desert and Void | A scholar and warden compare the Shuriman alliance with the accounts of the catastrophe in Icathia. | Preserve both dissent and alliance records, or restrict the archive for security. | A preserved dissenting record can help a later review; a sealed record can be reopened at a cost. The Void is dangerous in both readings. |
| Concealment | The Yun Tal revisit the Rune Wars and the decision to hide Ixtal. | Review the age of a route seal, or reaffirm it pending local reports. | Sets up the corresponding route decision without forcing the gate open. |
| Vidalion | A candidate reacts to learning that other civilizations survived. | Hear their account privately, or allow a supervised audience. | The audience supplies a witness; it reveals no map or technology to another tag. |
| Paths and prefectures | A delayed relief request exposes a conflict between secrecy and timeliness. | Send an escorted crew with local consent, or reinforce the sealed watch. | A completed relief visit or defense drill is recorded separately. A canceled mission records neither. |

Example recovery scene, a proposal rather than final localization: a warden reports an unfamiliar vibration near a settlement. The prefect says a sanctioned work crew was present. Skarner demands the route be closed. The player can send a second observer, close the route immediately, or ask the prefect to escort an inspection. Each action has a time and crew cost. The outcome distinguishes an actual intruder from a false alarm, based on an already recorded incident or an explicitly domestic exercise. A successful inspection allows Skarner to acknowledge that someone else protected Ixtal; it does not declare the frontier safe forever.

## Player experience and political state

Ixtal manages **who can protect the country without asking Ixaocan for every answer**. A player assigns scarce practitioners to wardens, relief, engineering or military use, chooses how much of each route to reveal, and weighs independent reports against Skarner's fear. Each choice changes the available evidence, not just a national modifier.

1. Preserve the live `IXT_vigilance` 0–100, initialization, event callers and thresholds until a migration is designed. High vigilance is perceived danger, not proof of actual disloyalty. Existing low-vigilance organizing and crackdown aftermath remain possible.
2. **Shared trust** is a proposed bounded progress measure, gained only after distinct witnessed commitments with a settlement, a council participant and a warden. A decision to promise help alone earns no progress. The same event cannot be farmed after reload or by a policy pivot. Do not make a second continuously ticking paranoia meter.
3. **Exposure** represents specific disclosed approaches and agreements, not a magical world-detection percentage. Track each actual permitted route or incident separately. A revoked permit prevents further access; it cannot erase information already disclosed. The other party retains its own agency and knowledge.
4. **Specialists** are finite assignments proposed for implementation after a feasibility and performance check. One crew cannot simultaneously conduct relief, a domestic trial and a border preparation. Failures return eligible personnel; casualties or purges may reduce capacity. A national modifier is a fallback only if the UI cannot truthfully show assignments.
5. Avoid a zero-vigilance victory button: an attack can raise vigilance during recovery, while successful joint defense may strengthen trust. Do not guarantee that safety comes from either opening or isolation. Information should identify threat, source and uncertainty before a choice.

**Initial balancing contract, subject to test:** a 45-day relief mission and a 30-day joint exercise each use one available crew and 15 PP. A supervised incident review uses one crew for 21 days and 10 PP. A crew is released on success, cancellation, invalid ownership, civil-war transition or country removal. Each of the three distinct completed activities may create one persistent evidence receipt; the final promise requires all three, a living IXT under Skarner, no active civil war and no unresolved execution order. An external attack can interrupt a current activity without deleting prior receipts; review after the attack can resume. Values are design targets, not existing effects or verified engine syntax. If crew allocation cannot survive reload or splits reliably, postpone the mechanic rather than simulate unlimited crews.

When vigilance is high, preserve the existing warning rather than suppressing it. The recovery chain offers a review opportunity before a permanent punishment; if the warning timer expires, the existing crackdown still happens. The recovery endpoint does not wipe earlier casualties or restore revoked agreements. A proposed irreversible purge is a separate explicit choice after warnings; if its named-character dependencies or a no-war recovery fallback are unavailable, do not enable it.

### Recovery, crackdown and Qiyana

- **Recovery:** after relief conducted under local consent, an independently reviewed border incident and a shared defense exercise, convene a public accounting. Skarner must accept that the prefectures can refuse unsafe orders and keep a limited emergency authority. Repeated commitments, not a single helper, lead to the final agreement. An actual betrayal can interrupt it; one interruption does not erase completed evidence. A recovered Skarner remains cautious and may close a dangerous route after review.
- **Crackdown:** repeated unreviewed orders and escalating vigilance permit inquiries, restrictions, removals and finally a deliberate purge. Each escalation names affected offices, alternatives, cost and whether loss is reversible. Initial arrests can be reviewed; executions, if the author later approves named outcomes, are permanent and require verified character dependencies. Purges reduce competent crews and create resistance even while suppressing immediate opposition. Do not random-kill named people.
- **Qiyana:** she may acquire backing through the existing organization and hearing, then seek the accord, withdraw or initiate a playable split. After victory, she must honor or undermine promises to the people who backed her. Her ambition to rule and her manipulation of Tikras remain visible. A Qiyana outcome is not automatically democratic, nor is a prefectural accord automatically her victory.
- **Sealed Yun Tal:** maintain the archive and layered jungle defense, with real security benefits and delayed relief. A negotiated domestic mandate remains possible while the player has not chosen irreversible repression. Distinct from the purge route.

## Proposed visual tree

`[E]` means existing focus to keep and extend; `[N]` is a proposed addition. Lines show broad structure, not finalized grid coordinates. Cross-links and gates below control actual reachability; a line does not mean all prior branches are mandatory.

```mermaid
flowchart TD
 A["[E] Convene the Yun Tal"] --> H["[N] Our History: five accounts"]
 A --> E["[E] Qualify Field Crews → Elemental Engineering"]
 A --> C["[E] Hear the Prefectures → Qiyana's Challenge"]
 A --> F["[E] Terms of Entry / Close Inner Routes"]
 H --> C
 C --> R["[N] Guardian: Share the Watch"]
 C --> P["[N] Guardian: A Necessary Silence"]
 C --> AC["[E] Ratify Yun Tal Accord"]
 C --> W["[E] Rally Wardens / Muster Prefectures"]
 W --> Q["[E] Qiyana: Open on Ixtal's Terms"]
 R --> T["[N] A Trust Earned in Common"]
 P --> X["[N] The Price of Suspicion"]
 AC --> PR["[N] Prefectural Accord"]
 E --> EC["[N] Arcologies, Harvests and Works"]
 E --> M["[N] Wardens and Elemental Doctrine"]
 F --> D["[N] Ixtal Decides: Foreign Policy"]
 T --> D
 X --> D
 PR --> D
 Q --> D
```

## Focus-by-focus inventory

Each proposed focus lists its immediate prerequisite or entry and intended player effect. Existing ID and actual effect remain authoritative where prose is abbreviated. Durations, numbers and icons require validation. All new names below are design labels, not yet registered script IDs.

### Existing 19: preserve as the spine

| Existing focus ID | Preserve / connect |
| --- | --- |
| `IXT_convene_yun_tal` | Start petitions and vigilance; prologue may branch from this without resetting it. |
| `IXT_qualify_field_crews` | Authorize domestic qualification. |
| `IXT_elemental_engineering` | Requires qualified quarry crews; authorize the existing research path. |
| `IXT_supply_field_crews` | Existing industrial support for field crews; trace exact ownership before extending. |
| `IXT_terms_of_entry` | Existing entrance-policy work and city access. |
| `IXT_consult_kumangra` | Existing Kumangra contact; no automatic consent or territorial grant. |
| `IXT_close_inner_routes` | Existing option to close gates. |
| `IXT_reassert_isolation` | Existing Skarner follow-through after its prerequisites. |
| `IXT_guard_the_cardinal_arcology` | Existing isolation defense payoff. |
| `IXT_hear_the_prefectures` | Existing hearing entry. |
| `IXT_qiyana_challenge` | Existing challenge entry and political resolution. |
| `IXT_ratify_yun_tal_accord` | Existing negotiated outcome and signature requirements. |
| `IXT_aid_the_prefectures` | Existing accord relief. |
| `IXT_rally_the_wardens` | Existing loyalist war preparation. |
| `IXT_hold_the_inner_passes` | Existing loyalist wartime path. |
| `IXT_muster_the_prefectures` | Existing Qiyana camp war preparation. |
| `IXT_supply_prefectural_columns` | Existing Qiyana wartime supplies. |
| `IXT_open_on_ixtals_terms` | Existing Qiyana victory and frontier mandate. |
| `IXT_supply_frontier_escorts` | Existing follow-up to frontier mandate. |

The live rewards include +25 political power at Convene; Terms of Entry reduces vigilance by 8; Hear the Prefectures reduces it by 15. The successful accord grants the settlement spirit and stability, while the two war branches give different manpower/equipment preparation and their postwar outcomes. The engineering focus opens the existing research path, rather than immediately supplying a company. See the owning focus source for its exact conditions and the civil-war bypasses. These descriptions are a source trace, not proof the engine executed them.

### Prologue: history with living consequences

| Proposed focus | Prerequisite | Event or consequence |
| --- | --- | --- |
| The First Watch | Convene | Founding memory: accept Skarner's intervention as guardianship or a shared obligation. |
| The Desert Alliance | First Watch | Yun Tal and Skarner recall Shurima from different perspectives; preserve the dissenting record. |
| When Icathia Fell | Desert Alliance | Discuss Ne'Zuk and the Void without claiming a Monolith can be rebuilt or Malphite commanded. |
| The World Beyond the Veil | Convene | Rune Wars and concealment; choose who is told the history and at what risk. |
| Before the Vidalion | World Beyond | Candidate discovers the outside survived; choose how their testimony reaches the council. |
| The Paths Between Us | Convene | A prefect and warden dispute route access; record who may request emergency relief. |
| A Council of Witnesses | Any three completed chains | Produce the first joint testimony; opens relationship decisions alongside the existing challenge. |

### Skarner, Yun Tal and the accord

| Proposed focus | Prerequisite | Event or consequence |
| --- | --- | --- |
| Let the Wardens Speak | Council of Witnesses | A warden offers an independent incident report; the council can review or seal it. |
| A Relief Party Returns | Let the Wardens Speak | Complete a locally consented dispatch, with an alternative held site if the border is lost. |
| The First Shared Watch | Relief Party | Practice defense with a prefect; commit a crew and retain the right to cancel. |
| Hear a Difficult Truth | Shared Watch and evidence | Skarner confronts a mistake in an earlier warning; protect the witness or suppress the report. |
| The Guardian's Promise | Hear a Difficult Truth | Negotiate what authority Skarner delegates and what emergency power remains. |
| Trust Earned in Common | Promise and three distinct receipts | Complete the recovery arc; unlock accountable emergency defense, retain actual danger responses. |
| Keep the Archive Sealed | Existing close-inner-routes | Build domestic defensive preparations; relief is slower. |
| Protect the Arcologies | Keep the Archive Sealed | Allocate wardens to home defense without requiring a purge. |
| Question the Petitioners | Existing crisis, elevated vigilance | An investigation has a named institutional target and review option. |
| Silence the Dissent | Question the Petitioners | Restrictions cost specialists and prefectural confidence; allow a challenge to the order. |
| The Price of Suspicion | Silence the Dissent | Deliberate purge decision with visible permanent consequences and an off-ramp before execution. |
| A State Behind Closed Doors | Price of Suspicion | Purge endpoint: stronger internal coercion, weaker research and relief; reprisals remain possible. |
| The Prefects' Signatures | Existing accord | Set which matters require local consent; no automatic ownership change. |
| Routes Held in Trust | Signatures | Local copies and emergency aid improve response while increasing information exposure. |
| A Council That Can Refuse | Routes Held in Trust | Formalize review of Skarner's emergency order and prefectural accountability. |
| A Common Mandate | Council That Can Refuse | Accord endpoint: shared authority, supervised defense and recurring local consent. |

### Qiyana's ascendancy

| Proposed focus | Prerequisite | Event or consequence |
| --- | --- | --- |
| The Right to Rule | Existing Qiyana outcome | Explain her succession claim and invite, not compel, support. |
| Reward the Prefectures | Right to Rule | Fulfill wartime promises; a locality may choose repair instead of publicity. |
| A Record of Tikras | Right to Rule plus appropriate incident | If destruction actually occurred, hear Mara and Bayal separately; otherwise hold a domestic frontier inquiry without fabricating the incident. |
| The Strength of Three Axioms | Right to Rule | Train an elemental cadre; it is not a duplicate Qiyana unit. |
| An Empress and Her Council | Reward the Prefectures | Choose enforceable council oversight or concentration of authority, with an explicit cost. |
| The Frontier Is Ours to Choose | Existing open-on-Ixtal's-terms | Supervised access offers; country recipients may refuse. |
| Ixaocan's Ambition | Empress and Her Council | Long-term international influence, limited by real agreements and available resources. |

### Economy and education

| Proposed focus | Prerequisite | Event or consequence |
| --- | --- | --- |
| The Sixteenth Axiom | Existing qualification | Establish a quarry crew assignment and preserve the existing research gate. |
| Carvers and Builders | Sixteenth Axiom | Construction capacity through trained crews, conditioned on actual controlled sites. |
| Water Through the Terraces | Carvers and Builders | An agricultural water-work decision with a local relief payoff. |
| Teach the Axiomata | Convene | Expand elementary instruction; it does not automatically appoint Yun Tal. |
| The Arcology Workshops | Teach the Axiomata | Production work linked to domestic specialists. |
| Repair the Hidden Routes | Arcology Workshops | Recover damaged IXT-controlled infrastructure; no invented state ownership. |
| Store for the Monsoon | Water Through the Terraces | Reserve capacity for emergency dispatches; build time and crew opportunity cost. |
| Knowledge Under Seal | Teach the Axiomata | Retain domestic research access with a cost to foreign exchange. |
| Controlled Exchange | Knowledge Under Seal or Terms of Entry | With a consenting partner and live agreement, study specific technology; otherwise use slower domestic study. |
| Equip the Company | Existing elemental engineering | Signal the existing support-company production and deployment loop, not a duplicate grant. |

### Military and defense

| Proposed focus | Prerequisite | Event or consequence |
| --- | --- | --- |
| The Wardens' Map | Convene | Train route wardens and protect local knowledge. |
| Ambush in Depth | Wardens' Map | Jungle defensive preparation, only in owned and controlled states. |
| Secure the Withdrawals | Ambush in Depth | Reserve an evacuation route; helps recovery after damaged works. |
| An Army of Practitioners | Wardens' Map | Set specialist training priorities with an explicit civilian opportunity cost. |
| The Elemental Field Company | Existing engineering | Field and supply the existing company, independent of foreign trade. |
| Quarry Crews at the Front | Elemental Field Company | Support engineering doctrine; no instant fort or unlimited units. |
| Defend the Cardinal Arcology | Existing guard-the-cardinal or Shared Watch | Defense decision at the currently controlled capital, with a fallback if lost. |
| Beyond the Jungle | Army of Practitioners | Adapt to fighting outside home jungle with tradeoffs to local specialization. |
| Lessons from the Breach | A resolved actual intrusion | Adapt defense to observed events, including withdrawal and refusal outcomes. |

### Foreign policy

| Proposed focus | Prerequisite | Event or consequence |
| --- | --- | --- |
| Ixtal Decides | Terms of Entry or Close Inner Routes | Open foreign policy without committing to any power. |
| The Emperor Returns | Ixtal Decides and SHU exists | IXT determines its response to Azir: recognize, negotiate, refuse or prepare defense; no forced treaty. |
| No Ancient Claim Without Consent | Emperor Returns | Reject a unilateral claim; an aggressor may still wage war under its own rules. |
| A Meeting at the Border | Emperor Returns | Ask SHU for talks; receive acceptance, refusal or timeout, preserving domestic progress. |
| The Piltover Question | Ixtal Decides and PLT exists | Existing survey and Tikras hooks; distinguish permission from intrusion. |
| Inspect the Machinery | Piltover Question | Supervised technical study only after a relevant delivered incident or mutual agreement. |
| The Zaunite Offer | Ixtal Decides and ZAU exists | Reuse filtration contract; no benefit from an offer that was not completed. |
| The Kumangran Approach | Existing consult Kumangra | A proposal for a limited boundary attestation, requiring KUM's own response. |
| An Archive of Other Peoples | Ixtal Decides | Domestic study if all partners are absent or refuse. |
| The Jungle Has Borders | Ixtal Decides | Prepare for intrusion without granting an automatic offensive war goal. |

## Events, decisions and spirits

| Surface | Proposed loop and consequence |
| --- | --- |
| Prologue hearings | Five history chains plus a convergence hearing. Each offers at least two interpretations and records a distinct promise or witness; don't award every mechanical benefit at once. |
| Shared relief | Choose an eligible controlled site, spend time and a crew, obtain local permission, then show the result and return the crew. Cancellation or loss of control never grants success. |
| Inspect a warning | Present evidence as confirmed, disputed or unknown; compare warden and prefect reports. The choice to investigate delays other work but avoids treating a rumor as a fact. |
| Tribunal | Show the target office, evidence and cost. Options: review, restrict, release or escalate. No named permanent loss without its dedicated dependency and author decision. |
| Emergency defense | Temporary local preparations consume an available crew and have a cooldown. Recheck site control and active route; do not offer a fake state modifier. |
| Exchange | Partner response and a live revocable agreement precede foreign benefits. A domestic alternative is always reachable. |
| `IXT_vigilance` presentation | Extend the existing panel with current level, known pending pressure and available response. Preserve existing source and UI unless an actual gap is identified. |
| Proposed spirit: Burden of the First Watch | Opening tension, not a depiction of illness; changes with actual governance. |
| Proposed spirit: Shared Watch | Recovery outcome: better joint response with a continuing need for local consent. |
| Proposed spirit: Sealed Arcologies | Defensive preparation, with slower relief and restricted exchange. |
| Proposed spirit: Silence of the Council | Purge outcome: immediate political control at measurable specialist and legitimacy cost. |
| Proposed spirit: Prefectural Mandates | Faster relief and stronger local voice, with greater exposure of entrusted routes. |
| Existing `IXT_frontier_mandate` | Keep Qiyana's current outcome and inspect its real modifiers before any proposed upgrade. |

These surfaces need distinct, nonstacking effect definitions and English localization before implementation. The names are proposals; retained spirits must preserve existing IDs and effects until their owning source is audited.

### Existing decision and event inventory

The current decision source includes `IXT_frontier_petition` (10 PP, +20 vigilance, once), `IXT_hear_domestic_petitions` (20 PP, -15 vigilance, re-enabled after 42 days), `IXT_secure_prefectural_backing` (25 PP, 21 days, available below 35 vigilance or after a crackdown), `IXT_crackdown_warning` (at 65 or above, 14-day warning), `IXT_final_hearing` (42-day hearing), `IXT_present_yun_tal_accord` (a gated retry), `IXT_withdraw_challenge`, and `IXT_review_tikras`. The crackdown removes 25 PP and 6% stability, reduces vigilance by 10, restricts the council and closes the city agreements. Exact availability and resulting events are controlled by the source, and should not be duplicated by the proposal.

`IXT_yun_tal.1`–`.13` currently cover the warning, crackdown, challenge, two accord signatures, camp choice or withdrawal, invalid split, Tikras review, Kumangra request and reply, domestic fallback, and each side's victory. The split checks peacetime, independence, minimum army and held core sites; the player-selected side retains the IXT tag. A foreign war or missing site must not be represented as a successful split. Re-test native tag, flags, characters and specialist ownership on both choices and after reunification.

Existing ideas are `IXT_restricted_council`, `IXT_sealed_arcologies`, `IXT_warden_defence`, `IXT_yun_tal_settlement`, `IXT_prefectural_relief` and `IXT_frontier_mandate`. Some are timed and others persistent; retain their actual timings and effects until an explicitly reviewed migration. The existing engineer decision is 25 PP and 45 days; the support company needs 250 manpower and 10 field kits and is mutually exclusive with ordinary engineers in the source. Actual production, transfer, reinforcement and reload still need native evidence.

## Character motivation and availability register

| Person | Recognition / motive | Appropriate campaign use and limit |
| --- | --- | --- |
| Skarner | Founder and protector, opposed Shuriman alliance, fears the world and distrusts others' judgment. | Starting leader by author decision. A trust route needs repeated, credible demonstrations and his active choice; his purge route is a counterfactual. |
| Qiyana | Yunalai youngest daughter, gifted and ruthless, seeks the high seat and an empire. | Challenger and potential ruler already exist. She may bargain with prefectures, but need not honor them. The wiki lists 976 AN as her birth: her precise opening age and campaign adaptation require reconciliation. [Qiyana](https://wiki.leagueoflegends.com/en-us/Universe%3AQiyana) |
| Inessa | Eldest rival in succession and injured in her duel with Qiyana in the published biography. | Potential testimony only after checking the event's chronology and her individual agency. No automatic political office. |
| Mara and Bayal | Tikras and its witness in *Fit to Rule*. | Hear them only when the actual expedition and their knowledge justify it; no claim an attack happened in every campaign. [Story](https://universe.leagueoflegends.com/en_US/story/qiyana-color-story/) |
| Aliay Qunlan | Yun Tal initiate learned the truth outside and questions secrecy. | Possible later testimony or political partnership, with timing checked; cannot testify firsthand to Tikras. [Profile](https://wiki.leagueoflegends.com/en-us/Universe%3AIxtal) |
| Lupé and Luné | Family punishment and an earlier plot shape Milio's household. | Family testimony and optional relief provide a civilian perspective; neither is a compulsory healer for Skarner. |
| Milio | Kind young practitioner seeks to restore his family's standing; his own journey is at age twelve. | Timeline source lists birth 985 AN; his journey is therefore later than January 990 under that dating. Keep arrival and `VOI_Milio` ownership open; no duplicate person or child combat command. [Riot](https://www.leagueoflegends.com/en-us/champions/milio/) · [timeline](https://wiki.leagueoflegends.com/en-us/Universe%3AMilio) |
| Nidalee | Protects her pakaa and jungle; her loyalties do not imply service to Ixaocan. | Optional meeting, locally negotiated protection or refusal; no automatic general. [Profile](https://wiki.leagueoflegends.com/en-us/Universe%3ANidalee) |
| Neeko | Oovi-Kat wanderer with connections in the jungle, including Nidalee. | Optional encounter with her own interests and consent; no automatic political allegiance. [Profile](https://wiki.leagueoflegends.com/en-us/Universe%3ANeeko) |
| Rengar | Hunter seeking worthy prey, not a standing Ixtali officer. | A separate hunt or voluntary narrow bargain; preserve shared hunt consequences and his ability to leave. [Riot](https://www.leagueoflegends.com/en-us/champions/rengar/) |
| Malphite | Sentient last shard of Ne'Zuk's Monolith. | Independent encounter or historical context; discovering ruins does not recruit him. [Riot](https://www.leagueoflegends.com/en-us/champions/malphite/) |
| Zyra | Dangerous plant life with her own agency. | Encounter hazard or negotiated coexistence only after role and timeline research; do not treat her as a state resource. |

Model and portrait registrations in the in-progress [character catalog](Runeterra%20Character%20Catalog%20-%20Ixtal%20review.md) do not establish recruitment, ownership, final art acceptance or runtime behavior. Qiyana unit timing and champion departure are separate open decisions; this proposal does not resolve them.

## Foreign response contracts

Existing IXT city access flags and PLT/ZAU caller ownership remain authoritative. An offer sends a recipient event with explicit acceptance, refusal and expiry. Recheck existence, independence where required, peace, site owner/controller, live consent and recipient identity at completion. A refusal or absent tag leaves a domestic alternative and never silently grants benefits. If IXT is a subject or conquered, suspend sovereign offers; do not invent a new owner or release effect. Shurima may make a demand and later attack, but IXT chooses its answer and its fate is determined by actual diplomatic and war outcomes. Exposure is recorded only when a route was truly revealed. Existing foreign scripts require a separate integration trace before changing them.

## Preserve / classify

| Classification | Scope and reason |
| --- | --- |
| KEEP | Current 19-focus tree and IDs, Skarner/Qiyana starting roles, accord and playable split, existing engineering loop, current city agreement and gate contracts, accepted visuals. |
| ADAPT | Existing vigilance and hearing UI into the recovery/crackdown design after migration and save compatibility review; existing terms of entry and isolation connect to new route outcomes. |
| MERGE | The older packet's sealed route and prefectural relief concepts may feed the current live accord and choices; merge ideas only, not its obsolete script assumptions. |
| RESTORE | None identified with enough provenance to restore safely. Audit earlier Ixtal-related shared focuses and draft content first. |
| CUT | None proposed. In particular, do not delete existing focuses, characters, art or foreign outcomes. |
| DEFER | Named purge deaths, Milio's early arrival, all champion unit gates, claims to foreign territory, invented foreign access to unique equipment, new art, and unresolved counterpart contracts. |

The prior generic-tree audit found Quarior's dormant `FOCUS_rt_mages_2` Rune Academies, which carries a Conclave prerequisite, a mage-support gate and a permanent research modifier. It is not imported into the current IXT tree. Its teaching concept is an ADAPT candidate; restoring its strong reward or icon is not automatically justified. The dormant `XER_WAR_IXT` is a Xerath-owned conquest focus, not an Ixtal focus to restore. Historical generic political and naval branches likewise need provenance and relevance checked before any import.

## AI and verification plan

Proposed AI weights: peacetime favors hearings, relief and available domestic engineering; a genuine invasion raises defensive priorities; it may choose isolation or controlled contact. Purges require repeated eligible escalation and never a single random event. Qiyana AI must satisfy existing backing and camp gates; both peaceful and war outcomes remain reachable. Historical AI is a preference, not a claim of published canon. Avoid repetitive scans: respond to existing incidents, event callbacks and bounded decisions; any periodic check must be measured in multiplayer.

Before implementation: checkpoint all IXT-specific changed material with exact path/hunk provenance and required `commit-scope.json` checker; preserve unrelated shared files and concurrent index. Record ignored assets separately without force-adding them. Verify the dedicated branch's base against current shared work and avoid switching the checkout while other work is active. Build additions in scoped commits only after architecture and ownership are settled.

For every batch: validate focus IDs, prerequisites, mutually exclusive routes, layout positions, scope and ownership; event/decision targets, timers, cancellation and duplicate receipts; localization and sprites; AI weights and absent-country fallback. Run project validators and inspect installed scripting references for the actual version, DLC and effective layer. Native checks must cover fresh start, all five prologue chains, each peaceful and war outcome, both sides and rapid victories, route closure, real and absent incidents, save/reload during pending actions, and two-player reload/OOS. Static validation, parser success, playthrough and multiplayer evidence are distinct. Route any native run under the current AGENTS instructions; do not operate the game UI.

## Checklist entries prepared for Runeterra_Mod_Checklist.xlsx

The workbook is shared and untracked; these entries are prepared, not written into it. Match its actual columns and avoid duplicate rows when integrating.

| Item | Design | Implementation | Verification / next evidence |
| --- | --- | --- | --- |
| Preserve IXT baseline | Approved existing opening | Existing tree checkpoint `eca471c`; untracked docs and ignored art remain | Complete scoped checkpoint and asset manifest. |
| Historical prologue | Proposed five chains and convergence | Not implemented | Source, event order, choices and save/reload. |
| Skarner trust recovery | Author chose gradual recovery | Proposed | Three distinct receipts, interruptions, defense and endpoint. |
| Vigilance and purge | Existing vigilance; escalation proposed | Existing crackdown; full purge proposal only | Actual thresholds, specialist losses, target and dependencies. |
| Qiyana succession | Existing challenge | Existing accord and split, expansions proposed | Both camp assignments, short war and victory. |
| Prefectural accord | Existing accord; extended mandates proposed | Partial baseline | Signatures, local refusal, relief and pivot. |
| Elemental Engineering Company | First national unlock approved | Existing source | Qualification, production, unit assignment, ownership and reload. |
| Economy and defense | Proposed branches | Existing engineering and shared focuses | Prerequisites, held-state effects, specialist budget and balance. |
| Foreign agency | Author requires independent IXT response | Existing city hooks; others need trace | Each partner's accept/refuse/absent/war cases. |
| Character register | Draft evidence and gates | No new roles in this architecture | Timeline, authors' decisions, consent, existing callers and art. |
| Release validation | Required | Not completed | Installed build/DLC, native playthrough, save/reload and multiplayer. |


## Naval-bomber reward decision and repair — 18 December 2026

The dependency audit finds `NAV_effort` imported as an aviation descendant. It requires `aviation_effort_2` and `flexible_navy`, while IXT does not import the naval branch containing `flexible_navy`. The reward is one naval-bomber technology bonus of 100%, with two years of ahead reduction. The author chose to connect the bonus to Ixtal's aviation progression and preserve the rest of the tree.

The player-facing choices are to connect this reward to Ixtal's aviation progression, include the missing naval branch, or omit the reward from Ixtal's campaign. The selected aviation connection is approved. The unselected alternatives remain unapproved.


Implemented the approved choice with `IXT_naval_air_effort`, requiring `aviation_effort_2`. The original shared node is hidden only for IXT. The replacement preserves the former position, icon, cost, capitulation behavior, reward and English wording. Other countries retain the original shared node and its naval prerequisite. The targeted source checker passes and the repaired whole graph has zero structural route failures. Native progression and rendering remain open. See [the repair receipt](<Focus and Event Dependency Repairs.md>).
