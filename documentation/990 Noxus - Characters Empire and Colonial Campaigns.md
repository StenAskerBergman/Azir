# Noxus · Characters, Empire and Colonial Campaigns

19 December 2026 · Research and design draft · [Mega-thread](<Noxus Mega Thread - 990.md>) · [Existing political proposal](<990 Noxus - The Empty Throne.md>) · [Proposed focus branches](<990 Noxus - Focus Branches.md>) · [Ionia colonial branches](<990 Ionia - Colonial branches.md>)

Everything below is a **baseline proposal**, including names, numerical effects, character offices and outcomes. It does not change the live game or approve replacement of authored content. The author's 990 premise and Runeterra Prime anchor the campaign; alternate routes diverge through play. Numbers are balance starting points, not verified modifier names. Percentages are relative factors unless marked percentage points; PP means political power. Trace existing laws, spirits and rewards before implementation to avoid duplication.

## Research and starting position

- [The Trifarix proclamation](https://universe.leagueoflegends.com/en_US/story/proclamation-of-the-trifarix/) sets out the new government's public program. [Darius's biography](https://universe.leagueoflegends.com/en_US/story/champion/darius/) explains his support for the settlement and opposition to wasted lives. These support disagreement within government, not an automatic coup.
- [Samira's biography](https://universe.leagueoflegends.com/en_US/story/champion/samira/) connects flight from Amakra, refuge in Bel’zhun, service under Indari and a later Rokrund disaster. Use that sequence, not an invented starting date. [Vladimir's story](https://universe.leagueoflegends.com/en_US/story/art-is-life/) offers evidence of personal ambition, not proof he possesses a state apparatus.
- Indexed [Noxus](https://wiki.leagueoflegends.com/en-us/Universe%3ANoxus), [Bel’zhun](https://wiki.leagueoflegends.com/en-us/Universe%3ABel%27zhun) and [Tereshni](https://wiki.leagueoflegends.com/en-us/Universe%3ATereshni) entries describe stewards, divided neighborhoods, resistance and trade. They reference Medarda succession events whose date, primary sourcing and compatibility with the 990 premise need checking. No such incident, death or resource discovery is imposed at the opening. The [source register](<Lore/Ionia and Noxus - Source Register.md>), [council dossier](<Lore/Noxus/The council and its provinces.md>) and [houses dossier](<Lore/Noxus/Houses and the Black Rose.md>) preserve prior research.
- [NOX history](<../history/countries/NOX - Noxus.txt>) recruits Swain, Darius, Draven, Kled, LeBlanc and Vladimir, among others. This is recruitment evidence, not proof that each is a playable head of government. The 84-focus tree is live; the expanded 96-focus design and political hearings remain proposals. [DEL history](<../history/countries/DEL - The Delverhold.txt>) names Alyssa, while the political draft proposes an earlier governor; neither is silently replaced here.

## Laws and national spirits

The empire needs soldiers, revenue, credibility and functioning provincial relations. Each policy trades one advantage for another; reuse the current Trifarix and law systems where possible instead of adding duplicate currencies.

| Proposed law menu | Options and indicative effects | Player-facing meaning |
|---|---|---|
| Imperial appointment | **Service examination:** +5% PP gain, −5% recruitable population factor. **House nomination:** +5% construction speed, −5% stability factor. **Emergency commission:** +5% planning speed, −5% PP gain; requires a defined crisis and expires unless renewed. | Who can award offices, whose claims are heard and which institutions can appeal. It does not appoint a character automatically. |
| Provincial contributions | **Negotiated quotas:** +3% stability factor, −5% factory output. **Fixed assessments:** neutral baseline. **Emergency levy:** +5% factory output, −5% stability factor for 180 days, then revert. | Predictable income versus capacity to contest a levy. Foreign subjects need their own agreement. |
| Citizenship and service | **Verified service:** +5% recruitable population factor, −2% stability factor while claims remain disputed. **Provincial petition:** +3% stability factor, −5% mobilization speed. **Closed registers:** +5% mobilization speed, −5% stability factor. | Access to recognition and office. Citizenship is not portrayed as proof that all coercion has disappeared. |
| Security oversight | **Public warrants:** +5% stability factor, −5% intelligence network gain. **Sealed warrants:** neutral. **Unchecked networks:** +10% network gain, −5% stability factor. | Who signs an investigation, what can be disclosed and who can challenge it. Provide a validated fallback without intelligence features. |

| Proposed spirit | Opening pressure | Resolution |
|---|---|---|
| A New Ascension | Keep the current spirit as the existing anchor. | A hearing and settlement can modify or replace it when achieved; do not duplicate `newAscension` or `noxianStrength`. |
| Accounts of the Provinces | −5% stability factor, +5% construction speed while assessments are disputed. | A hearing can create **Published Accounts** (+3% stability factor) or **Compulsory Assessments** (+5% factory output, −3% stability factor). Neither binds another country. |
| Veterans of Two Fronts | +5% division recovery, −5% mobilization speed. | Fund rotations and service records or retain deployments at a political cost. No free division follows from a ledger. |
| Competing Patronage | Proposed −5% PP gain during an inquiry. Inspect existing `corruptingInf` before adding anything. | A public investigation or negotiated compact creates different evidence and obligations. Recruitment of LeBlanc does not prove every official serves the Rose. |
| Ports Across the Sea | +5% convoy escort efficiency, −5% convoy production. | Audit shipping, negotiate local terms, maintain garrisons or withdraw. Only actual held ports and voluntary agreements receive local effects. |

The values are prototypes. Check actual modifiers, DLC fallbacks, costs, conflicts with existing national law systems, and balance before use.

## Character-led political paths

The first four settlements extend the existing proposal, retaining its hearing and vote design as the starting point. Each needs its own focuses, events and fallback; none is established as a live route. A missing character requires a credible acting officer or a clearly unavailable path. A character can contribute without becoming head of state.

### Swain · A council that can disagree

**Baseline:** Swain is the live opening political identity and proposed Vision officeholder. His coup and the settlement supply authority; they do not prove every province trusts him. **Divergence:** he publishes dissent and accepts review instead of relying solely on confidential orders.

- Constituency: administrators, service officers and provinces seeking predictable terms. Darius and the Faceless keep independent votes; high principle scores are not proof of consent.
- Focuses: **Publish the Dissents** → **Inspect Provincial Accounts** → **The Right to Appeal** → **A Council That Endures**. Fund inspectors for faster assessments, or grant delegates more time for improved acceptance.
- Decisions: **Hear a Provincial Petition** (25 PP, one selected case); **Request a Military Review** (requires Darius or an acting Hand and their response); **Publish a Redacted Order** (a specific case, not every secret). A refusal or missing province leaves a domestic review available.
- Spirit **Reviewed Mandate**: +5% PP gain, +3% stability factor, −5% justification speed. Ending: a durable but constrained council whose relationships reflect actual decisions. **Review: credible as framed** if offices can vote independently.

### Darius · A time-limited emergency

**Baseline:** Darius supported the new government and opposes wasteful command. **First divergence:** a defined war or institutional breakdown convinces him and the required offices to accept an emergency commission.

- Constituency: veterans, warhosts and officers seeking clear command; civilians retain a hearing. Focuses: **The Hand's Commission** → **Account for Every Legion** → **Inspect the War Contracts** → **The Return of Authority**. A visible 180-day mandate needs fresh consent to renew.
- **Emergency War Council**: +5% planning speed, −5% PP gain; renewal carries an additional civilian cost. Decisions recall forces, inspect supply and present a restoration timetable.
- Endings: restore the council, seek an openly approved extension, or pursue an exceptional protectorate only after Darius consents and a separate institutional bridge is established. **Review: credible with bridge**: define crisis, vote, consent, sunset and consequences.

### Provincial charter · A coalition of stewards and communities

**Divergence:** delegates receive a mandate after contested assessments, and the offices accept a charter convention. It is a coalition, not a governor's automatic conquest of the capital.

- Constituency: provincial stewards, merchants, soldiers' families and local petitioners, with conflicting interests. A chair needs an actual selection process.
- Focuses: **Call the Delegates** → **Separate Office from Inheritance** → **Negotiate the Assessment** → **The Provincial Charter**. Choose local appointment safeguards or faster central mobilization.
- **A Charter of Obligations**: +5% stability factor, −5% mobilization speed. Decisions propose an ore contract with DEL and a road contract with WAR; each government may decline. A domestic substitute gives modest PP, not foreign output.
- Endings: a settlement with real local obligations or a failed convention that returns to a functioning government. **Review: credible with bridge**: delegates need a mandate; DEL's opening governor remains unresolved.

### Guile · A cabinet behind the public offices

**Divergence:** the council loses a lawful majority or its members voluntarily authorize an acting cabinet. Guilds must form a coalition and secure a lawful or coercive way to govern. The Faceless remains anonymous; this does not establish the officeholder as LeBlanc.

- Focuses: **A Cabinet of Countersignatures** → **The Guilds' Security** → **The Price of Secrecy** → **A Mandate in Shadow**. Assign an acting Vision officer through an event, with a fallback.
- **Sealed Cabinet**: +8% PP gain, −5% stability factor. Public audit can exchange part of the bonus for stability; an exposed unlawful order can trigger a real challenge.
- Endings: submit to review, retain an agreed limited mandate, or openly suppress opposition. **Review: uncertain** until the succession and coalition are established.

### LeBlanc · A state captured through intermediaries

**Baseline:** the Rose has its own interests. LeBlanc's recruitment in source does not prove she controls the state, the Faceless, colonies or public opinion. **Divergence:** an inquiry or bargain gives an identifiable network access to institutions; it must build a coalition and acquire a public authority.

- Entry: survive a credible investigation or bargain, secure at least two institutional supporters, and select a public proxy or seek an overt settlement. Council and provinces can expose, reject or resist it. Failure closes the attempt temporarily and leaves functioning government.
- Focuses: **A Debt Called In** → **Place the Intermediaries** → **A Public Face** → **The Price of Protection**. Decisions trade a patron's help for a traceable debt, expose a rival account, or protect a witness.
- **A Web of Obligations**: +10% intelligence network gain, −8% stability factor; a public settlement exchanges some network power for legitimacy. Supply a validated DLC fallback.
- Endings: influence through an accountable bargain, control through a proxy with escalating resistance, or failed capture. **Review: credible only with a substantial bridge**; neither automatic takeover nor colonial allegiance follows from an intrigue focus.

### Vladimir · A kingdom bought with debts

**Baseline:** his ambition and patronage are leads, not proof of a ready-made kingdom or popular support. **Divergence:** a fiscal or constitutional crisis offers an opportunity to finance an alternative court; financiers, public authority, and the Rose's response must be established.

- Focuses: **The Salon's Credit** → **Purchase the Contracts** → **A Claim Before the Houses** → **The Price of a Crown**. An opponent may expose the terms or refuse his money.
- Decisions buy a temporary construction contract for PP, settle a patron's demand, or pay compensation to free an office from debt. Contracts expire and cannot buy a foreign country.
- **Crimson Credit**: +5% civilian factory construction, −5% stability factor; unpaid debts impose a temporary penalty rather than an endlessly stacking modifier.
- Endings: patron of another government, negotiated claimant with constitutional costs, or an exposed and defeated bid. **Review: uncertain** until the public authority and relations with rival patrons are established.

### Cast campaigns without automatic rule

| Character | Proposed playable contribution | Gate and other people's agency |
|---|---|---|
| Draven | Arena story: choose safety rules, fund promoters or hold a government rally. A paid temporary war-support benefit competes with a modest stability reward for safeguards. | His consent and promoter interests matter. He does not take Darius's vote; a ruler path needs a coalition. [Biography](https://universe.leagueoflegends.com/en_US/story/champion/draven/). |
| Katarina, Talon, Marcus, Cassiopeia | Du Couteau chain: a house contract, a disputed order and a choice to expose or obey it. Each person has a distinct role. | Use the [succession record](<Lore/Noxus/The Du Couteau succession.md>); opening status, succession and comic chronology remain open. No automatic transfer of office. |
| Samira and Indari | Contract-led missions, payment and veteran care; a chosen mission can yield army experience after cost and risk. Indari has her own choices. | The [biography](https://universe.leagueoflegends.com/en_US/story/champion/samira/) supplies sequence, not exact 990 placement. Do not automatically replay Rokrund or injury. |
| Riven | A hearing or investigation may confront the cost of invasion and damaged service records. | Her own choices and Ionia-side ownership govern any meeting or return. A focus never silently recruits her. [Biography](https://universe.leagueoflegends.com/en_US/story/champion/riven/). |
| Rell | A rescue or inquiry can reveal the costs of Rose experiments; survivors make their own choices. | Opposition to the Rose does not imply Noxian service. Her location, academy timing and any meeting need separate checks. |
| Kled, Farron and other soldiers | Warband, supply, veteran and land disputes, using distinct military perspectives. | Opening recruitment does not give a new political mandate; verify appointments before changing roles. |

## Colonial campaign framework

Each local country receives an opening problem, domestic development, at least two coherent positions toward NOX, and a workable fallback if talks fail. Noxus has reciprocal choices and may apply pressure, but a treaty never completes for both sides on one player's click. Historic identity, state boundaries and the actual starting government must be verified before an implementation packet. The effects below are illustrative.

**Shared interaction:** NOX pays 25 PP to send one named offer; the recipient has 30 days to accept, counter with a concrete cost or refuse. No answer defaults to no agreement. A counteroffer returns to NOX for an answer. Acceptance records both parties, conditions, duration and a single receipt. Expiry, war, subject release, disappearance or third-party occupation rechecks eligibility and ends or suspends the agreement. A human player's final territory is not transferred without explicit assent. Validate what the engine supports before choosing a UI.

### NIO · Three ports, four ministries, a choice of future

Build on the **existing** 30-focus [NIO tree](../common/national_focus/NIO_politics.txt), four ministry choices and the detailed 50-focus [expansion proposal](<990 Ionia - Colonial branches.md>). The local player governs an occupation with settlers, garrison personnel and Ionian communities; the imperial player has orders and supply commitments; Ionian governments have their own rights and interests.

- Proposed opening spirit **Divided Port Accounts**: −5% PP gain, +5% supply efficiency. Existing commissariat, directorate, Rose and municipal spirits retain current effects until a specific replacement is approved.
- Common focuses: **Audit the Stores** → **Hear the Households** → **Repair the Quays**. A local decision chooses return of documented property, funding of civilian cargo, or garrison stores; each spends local PP and gives a modest local reward, not foreign consent.
- Four existing directions remain distinct: commissariat requests an imperial mandate; directorate submits officers to review; Rose clients keep or open the ledger; settlement council seeks guarantees, a compact or negotiated transfer. Ministry exclusivity remains. No focus starts war or grants territory by itself.
- At one player-selected owned and controlled state among 68, 69 and 70, repair one infrastructure level if valid; on loss cancel incomplete work and leave completed buildings with the state. Fae’lor's ward and Kalan's role remain island-specific. Do not schedule Syndra's outcome or infer a whole-colony mandate.
- Endings: continued occupation with terms, independently funded local administration, negotiated compact, or individually consented phased handover. Refusal leaves domestic administration and defense playable. A joint war warrant is a separate agreement with expiry and participant checks.

### BLZ · The Bells and the Barrel

**Source lead:** indexed [Bel’zhun](https://wiki.leagueoflegends.com/en-us/Universe%3ABel%27zhun) describes wealthier and poorer neighborhoods, local resistance, merchants and a Noxian steward. It draws on Medarda succession events of uncertain 990 placement; city divisions inspire this scenario, while names and events require primary-source and opening checks. The planner records BLZ as the initial Federation member; verify the active setup.

- Opening dilemma: trade and infrastructure benefit the city unevenly. Proposed spirit **Two Sides of the Port**: +5% trade influence, −5% stability factor, subject to engine validation.
- Common focuses: **Open the Port Books** → **The Barrel's Wells** → **A Hearing in the Bells** → **One City, Many Claims**. Build a local account of service and repairs before selecting a permanent settlement.
- City decisions: **Repair the Wells** (25 PP, +2 percentage points stability; once); **Review Dock Dues** (choose +5% local infrastructure construction for 180 days or 25 PP, never both); **Publish Missing-Person Notices** (15 PP, unlocks a later inquiry, no assumed culprit). City names are narrative labels until actual map locations are verified.
- Routes: **Steward's Reform** retains imperial ties with petition rights; **Merchants' Charter** prioritizes revenue and negotiates a contribution; **Suns and a Local Assembly** builds a resistance coalition seeking negotiated self-rule or confrontation. Not every local person or resistance cell agrees. NOX accepts, counters or applies pressure; BLZ independently responds.
- Endings: reformed subject, voluntarily negotiated association, or independence through a separately justified process. Federation membership and sovereignty are distinct. If the capital falls, local administration and the port economy continue.

### TRS · Tereshni's contracts

**Source lead:** [Tereshni](https://wiki.leagueoflegends.com/en-us/Universe%3ATereshni) is identified as a port associated with Steward Ta'Fik, a Reckoner arena and the blood-glass trade; Medarda and Rose events are leads whose date and continuity remain unresolved. Blood glass is a narrative trade good, not authorization for a new global strategic resource.

- Opening spirit **Contracts at the Quay**: +5% dockyard output, −5% PP gain. The city weighs secure shipping, locally accountable administration and competition between imperial patrons.
- Focuses: **Inspect the Cargo Books** → **A Voice for the Warehouse** → **Terms for the Guard** → choose **Renew the Stewardship**, **The Merchants' Council**, or **Open the Provincial Charter**.
- Decisions: **Tender Harbor Repairs** (25 PP; one owned and controlled eligible port state gains one infrastructure level if valid); **Review the Arena Contract** (15 PP; choose a safety inspection and +2 stability points or a one-time 10 army XP without treating spectators as recruits); **Petition for Fair Dues** (offer to NOX, requiring response).
- NOX may fund repairs from its own budget only after TRS accepts terms; TRS can decline or counter with local oversight. A covert patron proposal must be separately investigated; it never grants the Rose control by default. Local government can remain loyal, seek a charter or work toward independence.

### UZR · Urzeris and the salt road

**Source lead:** the indexed [regional entry](https://wiki.leagueoflegends.com/en-us/Universe%3ANoxus) associates Urzeris with salt, Zikka Taum’Vin and the Du Couteau family's earlier stationing. It does not prove a specific 990 appointment or local map boundary. Confirm both before placing people or effects.

- Opening spirit **The Salt Road**: +5% infrastructure construction, −5% stability factor, representing a busy route and dispute over who benefits.
- Focuses: **Inspect the Salt Accounts** → **Protect the Caravan Wells** → **A Council for the Coast** → choose **Imperial Stewardship**, **A Local Compact**, or **Independent Administration**.
- Decisions: **Repair a Caravan Well** (20 PP; once, +2 stability points if the chosen state is held); **Negotiate Salt Dues** (timed bilateral local modifiers only after both accept); **Hear the Hinterland** (20 PP; opens a local council choice). Salt remains flavor and trade unless the existing economy already supports it.
- A Du Couteau link can produce correspondence or a witness, not relocate or recruit a family member automatically. NOX can request secure passage; UZR can approve, restrict or refuse. Refusal offers domestic investment rather than locking the tree.

### DEL · Ore, exemption and authority

DEL is a separate subject polity, not assumed to be a colony. The [provincial dossier](<Lore/Noxus/The council and its provinces.md>) identifies an ore dispute and an exemption; [Empty Throne](<990 Noxus - The Empty Throne.md>) proposes a hearing. Live history already names Alyssa; preserve the opening and ask before any change.

- DEL focuses **Inspect the Mine Accounts** → **The Exemption Before the Council** → **A Contract for Ore**. Choose a renewed service exemption with lower negotiated contribution or a paid labor and delivery agreement; refusal has a domestic fallback.
- NOX decides whether to recognize the exemption, offer compensation, or press a demand. DEL separately accepts, counters or refuses. Proposed **Mine Safety Charter** gives DEL +5% infrastructure construction and −5% factory output until a contract is settled. A successful agreement might give each side a modest time-limited economic modifier; exact implementation must not conjure a physical resource transfer.
- The current NOX iron focus has its own NOX-owned targets; do not describe it as DEL ore delivery. A crisis cannot silently annex DEL or appoint a new governor.

### WAR · Roads built by contract

WAR is a separate subject polity whose status and identity need confirmation, not an assumed interchangeable colony. Proposed focuses **Record the Surveys** → **The Surveyors' Terms** → **A Road for Both Sides** support a local engineering campaign.

- WAR chooses whether to send a surveyor; NOX can accept the cost and conditions or fund a domestic substitute. A contract might give each participant +5% infrastructure construction for 180 days, with one receipt and termination on war or expiry.
- Construction affects only a state the builder actually owns and controls. Access to another country's terrain, construction slot, forces or resources requires that country's explicit choice and a validated effect.

## Verification and next decisions

1. Trace live laws, ideas, NOX/NIO focuses, state ownership and effective Workshop/Azir layers before choosing script IDs. Verify named locations, map scope, construction capacity and control at completion. Localized city names alone do not prove a separate city-building mechanic exists.
2. The full Noxus lore corpus, individual character chronology, colonial starting rulers and Medarda source continuity have not been exhausted. Maintain sources and uncertainty per character and place. Do not turn wiki present-tense information into a 990 fact without corroboration.
3. Independent counterfactual review: preserve real votes for Swain; give Darius a crisis, consent and sunset; establish delegates' mandates; give the Guile cabinet a lawful or coercive succession; require institutions and a public front for Rose and Vladimir routes; preserve each NIO and Ionian response. These verdicts identify missing bridges, not final approvals.
4. Review the four institutional routes and each additional character route individually. The provincial chair, DEL governor and scope of LeBlanc or Vladimir rule are open author choices. Values are prototypes and may be rebalanced or removed.
5. For each approved chain, define one owner and test acceptance, refusal, timeout, war, tag disappearance, third-party occupation, loss of a target mid-focus, agency/DLC absence and save/reload. Check multiplayer with human players on both sides; a static source trace cannot establish synchronization or native behavior.
