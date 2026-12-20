# Military recruitment in Runeterra, 990

**Design proposal for review.** 62 territorial candidates, 248 national choices. No approval or gameplay change implied. Read a country’s first line as its recommended opening package. Each row beneath it is a mutually exclusive eligibility law. The last column gives the entire effect while active. Replacing a law removes its old modifiers. The lower-priced alternative is often a narrow accommodation, but it never unlocks the expensive one by itself.

**Example.** Demacia starts at 2.5% × 0.90 = 2.25% of core population before other modifiers. Equal Military Service yields 2.5% × 1.12 = 2.80%. On a million eligible-base residents that is a long-run difference of 5,500, with an organisation gain of two percent and a nine-point stability swing. It does not instantly deliver 5,500 trained troops. Registered auxiliaries instead improve entrenchment without adding a pool bonus. [Demacia](https://wiki.leagueoflegends.com/en-us/Demacia), [Noxus](https://wiki.leagueoflegends.com/en-us/Universe%3ANoxus) and [Ixtal](https://universe.leagueoflegends.com/en_GB/region/ixtal/) illustrate three different pressures on eligibility. Numerical values and local legal procedures are design estimates.

## How to read the offer

- **Eligibility** replaces Local Recruitment in this design. Each law changes the stated admissions or obligations only. Keep the opening exclusions, volunteer rights and exemptions wherever the new text is silent. “Barred” may apply to a named position alone. An exempt adult may still volunteer. A sworn volunteer owes service after joining. Nobody acquires the right to draft a neighbouring people by occupying their territory.
- **Cost** is political power on enactment. Starts are free, reinstatement costs 75 PP. All routes can be taken directly once unlocked. Gate checks use current army XP as a threshold without spending it. Proposed political agreements, votes, amnesties and guarantees are design requirements, not claims about existing focuses. In the absence of an existing settlement, propose a domestic ratification decision at 50% stability for 30 days, included in the listed price. A bilateral agreement also needs the other party’s consent. No generic vote overrides a locked route, emancipation, religious settlement or national story result.
- **Duration** is permanent except for explicitly wartime calls, which end at peace with free restoration of the previous legal choice. Losing a required treaty, taking an incompatible route or repealing a legal protection closes its intake. Restore the last compatible law without charging again. Keep existing recruits and acquired freedom. Never reinstate bondage, persecution or a broken oath by switching laws. After irreversible changes, amend the original baseline to respect the new rights. Void embrace has no human fallback.
- **Who benefits** is visible in the numbers. Positive training time and supply consumption are costs. Negative values for those two are benefits. Pool means a relative change to recruitable population. Stability and war support are percentage points. Values describe national modifiers, including when a law is justified by a specialist group. They cannot mechanically restrict a bonus to that formation.
- **Current evidence** comes from [mobilisation](../common/ideas/_manpower.txt), [military policies](../common/ideas/rt_policy_military.txt), [institutions](../common/ideas/rt_policy_institutions.txt), [alternative musters](../common/ideas/rt_muster_and_markets.txt) and [country histories](../history/countries). DEM and SHK explicitly set Limited Conscription. The remaining territorial entries use the apparent Volunteer Only default in this comparison. The shared inferred defaults are Local Levies, Local Command, Civilian Practice and customary service terms. Existing starts are static readings, subject to engine defaults and startup events. No exemption slot exists.
- **Proposed opening obligations** use Volunteer Only (1.5% eligible), Limited Conscription (2.5%), One per Hearth (2%, training time +3%, seasonal terms) or Standing Host (2.5%, army organisation +2%, expected consumer goods factor +4%, career terms and regular pay). Seasonal terms add −4% training time and −1% army organisation. Career terms add +2% organisation and +5% training time. Regular Pay adds +5% recovery and +3% consumer goods factor. Special supernatural hosts use scripted formation pools instead of applying human conscription. The package is a target design, not a series of purchases the player must make through the debug index.

## Shared policies alongside the national law

These prices are fixed proposals. Each row replaces the previous choice in its own category. Existing equivalent effects are counted once. Provincial rules are a proposed separate control so that national eligibility can change independently. Where a national row already specifies non-core manpower, use that value in place of the provincial value. Keep the other provincial costs. Never count the same volunteers twice.

Category | Choice | Gate and price | Entire effect
---|---|---|---
Obligation | Volunteer Only | Peace or release from emergency duty, 75 PP | 1.5% base, no general draft
Obligation | Limited Conscription | 40% war support or defensive war, 100 PP | 2.5% base, district liability
Obligation | One per Hearth | Seasonal terms, 100 PP | 2% base, +3% training time
Obligation | Standing Host | Career terms and regular pay, 125 PP | 2.5% base, +2% army organisation, +4% expected consumer goods factor
Provincial | Local rolls | 75 PP | No additional non-core intake or coordination cost
Provincial | Auxiliary | Owned non-core and a local charter, 100 PP | +4% non-core manpower, −2% planning speed
Provincial | Integrated | Owned non-core, common drill, equal commissions and stability above 50%, 150 PP | +8% non-core manpower, +5% training time, −2 points stability
Subject | Local Command | 75 PP | No requests and no passive modifiers
Subject | Volunteer Compact | Have a subject, 100 PP | Request 500 volunteers, 25 PP on acceptance
Subject | Negotiated Quotas | Have a subject and regular pay, 125 PP | Request 1,000 people, 25 PP on acceptance
Magic | Civilian Practice | 75 PP | No additional duty or passive bonus. A national restriction can still bar service.
Magic | Volunteer Mages | Permit reform and equal, registered or sanctioned status, 100 PP | +1% army organisation, −1% research speed
Magic | Sworn Orders | Permit reform and sanction orders, 125 PP | +4% planning speed, −1.5% research speed
Exemptions | Named protections | 75 PP | Keep national exemptions, no extra modifier
Exemptions | Relief crews | Regular pay and public granaries, 100 PP | +4% eligible pool, −3% factory output for training replacements
Exemptions | Emergency recall | Defensive war, 50 PP | +8% eligible pool, −4 points stability and −3% factory output until peace

**Defaults for every country below.** Subject policy is Local Command and exemptions are Named protections, except for the nonhuman host where both are inapplicable. The proposed province and magic entries apply only where the underlying status permits. If a nation holds no non-core land, its stated provincial preference remains dormant. For a proposed magic start lacking a compatible civil settlement, retain Civilian Practice pending approval. National exclusions take precedence. No levy may recall sole carers, a protected refugee, an enslaved person or an irreplaceable safety worker through the shared emergency option. A national law already recalling the same crews blocks both shared pool bonuses. Allied diplomacy never counts as subject ownership. Subject requests can be refused or countered through the [existing agreement system](../common/decisions/rt_contingent_agreements.txt).

**Gate vocabulary.** Academy means Military Academy, field promotion means Field Promotions, common drill means Common Drill, supply depots means Public Granaries. Regular pay and seasonal or career terms refer to the current policies. War includes defensive war. An owned non-core is an owned state outside the country’s cores. A gate listing a national political outcome requires that particular outcome. Emergency authorisations remain contingent on the emergency.


## Demacia, Noxus and neighbouring states

### Demacia · DEM

**Current** Limited Conscription → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Known mages from ordinary ranks, even if loyal. **Exempt** — Sole household providers. **May volunteer** — Nonmagical residents with local sponsors. **Owes service** — Selected free households furnish a trained recruit.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Crown Muster (Exclusion of Mages)** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points stability, −10% eligible pool
Registered Magical Auxiliaries | Registered mages may serve only in engineering units | Registry authorised by the Crown | 75 | +12% entrenchment speed, +2% army defence, −3 points stability
Protected Volunteer Service | Mages may enlist without compulsory disclosure by relatives | Enact sanctuary for volunteers and permit mage service | 100 | +6% eligible pool, +3% army recovery, −4 points war support
Equal Military Service | Apply the same draft and commissions regardless of magic | Repeal exclusion, guarantee equal standing and reach 60% stability | 150 | +12% eligible pool, +2% army organisation, −5 points stability

Admit mages to protected engineering companies for better siege defence. Registration risks exposing families and provoking resistance. Open enlistment would require a political settlement.

### Noxus · NOX

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Auxiliary · Volunteer Mages.

**Barred** — Fighters still under enemy command. No general ban on mages or conquered peoples. **Exempt** — Newly annexed households before incorporation. **May volunteer** — Provincials, former enemies released from oath, mages and nonhumans. **Owes service** — Sworn legionaries serve their term wherever posted.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Legion by Merit** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% army organisation, +4% training time
Provincial Quotas | Draft incorporated provinces without waiting for volunteers | War and an owned non-core | 75 | +8% non-core manpower, +10% mobilisation speed, −4 points stability
Standards of Their Own | Accept intact conquered companies under their captains | Obtain a surrender compact from a province | 100 | +5% non-core manpower, −6% training time, −7% planning speed
A Commission for Every Rank | Permit provincial veterans to command imperial units | Field promotion and 50 army XP | 150 | +5% eligible pool, +5% army recovery, +7% training time

Require provincial quotas for fast replacements at the cost of cooperation. Keep open careers to attract veterans and retain cohesion.

### Warmasons · WAR

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Auxiliary · Civilian Practice.

**Barred** — Unvetted applicants from secret survey and infiltration work. **Exempt** — Civil builders. **May volunteer** — Local guides for specific missions. **Owes service** — Commissioned survey teams and sworn escorts.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Entrusted Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +8% planning speed, −6% eligible pool
Guides on Retainer | Admit local guides for one expedition | Regular pay | 75 | −4% supply consumption, +3% division speed, −2 points stability
Provincial Survey Corps | Commission vetted provincial guides | Academy and an owned non-core | 100 | +4% non-core manpower, +5% construction speed, −5% planning speed
Open Engineering Levy | Draft civilian builders into field works | Defensive war | 50 | +18% entrenchment speed, +8% mobilisation speed, −7% construction speed

Commission local guides to gain intelligence and reduce attrition at greater risk of leaks.

### Arbormark · ARB

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Orchard and forest crews during harvest. **May volunteer** — Tenant families and resident craftsmen. **Owes service** — Each ward maintains a watch rotation.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Ward Guards** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +8% entrenchment speed, −4% eligible pool
Tenant Watch | Give tenants independent places on ward rolls | Ward vote ends landlord sponsorship | 75 | +6% eligible pool, +2% army defence, +5% training time
Paid Forest Guard | Recruit year-round ward rangers | Regular pay and career terms | 100 | +4% division speed, +3% army organisation, −4% construction speed
Harvest Recall | Call exempt orchard crews for emergency defence | Defensive war | 50 | +12% eligible pool, +12% mobilisation speed, −6% factory output

Offer permanent wages for year-round readiness at the expense of construction.

### Boleham · BLH

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Unsettled newcomers from the armed town watch. **Exempt** — Essential mill crews. **May volunteer** — Settled apprentices. **Owes service** — Chartered households rotate sentries.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Borough Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3 points stability, −6% eligible pool
Guild Sureties | Accept newcomer recruits sponsored by guilds | Ratify guild guarantees | 75 | +6% eligible pool, +4% planning speed, −3 points stability
Apprentice Reserve | Require a rotation from each workshop | Common drill | 100 | +12% mobilisation speed, +5% eligible pool, −4% factory output
Free Borough Companies | Let residents enlist without guild or property papers | Open borough residence and reach 55% stability | 150 | +10% eligible pool, +3% army recovery, +8% training time

Admit newcomers on a guild guarantee to expand the pool, giving guilds leverage over appointments.

### Delverhold · DEL

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Untrained entrants from underground guard duty. **Exempt** — Rescue and ventilation crews. **May volunteer** — Surface workers for perimeter patrols. **Owes service** — Certified shifts cover the approaches.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Defence of the Workings** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% army defence, −5% eligible pool
Surface Patrols | Hire surface workers for outer positions | Regular pay | 75 | +10% entrenchment speed, +4% eligible pool, −3% factory output
Second Rescue Shift | Certify replacements so veteran rescuers may deploy | Academy and 25 army XP | 100 | +4% army organisation, +4% eligible pool, +7% training time
Evacuate the Workings | Release miners and rescue crews for general defence | At least 10% surrender progress | 50 | +15% eligible pool, +15% mobilisation speed, −9% factory output

Train a second rescue shift to release veterans for field duty. Lose mining output during training.

### Holdrum · HLD

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Civilian Practice.

**Barred** — Unattached applicants from household guard posts. **Exempt** — Tenant farmers. **May volunteer** — Sponsored retainers. **Owes service** — Retainers accompany their patron on campaign.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Retainers of the Holds** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army organisation, −7% eligible pool
Tenant Substitutes | Allow households to offer trained substitutes | Regular pay | 75 | +4% eligible pool, +8% mobilisation speed, −3 points stability
Public Retainers | Let applicants bypass a patron | Establish a public payroll and career terms | 100 | +8% eligible pool, +2% army organisation, −5% construction speed
Service for Land | Grant tenancies to returning volunteers | Ratify grants from hold estates | 150 | +6% army recovery, +4 points war support, −4 points stability

Replace patronage with public enlistment for a larger army and a permanent wage bill.

### Kalstead · KLS

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Last working adult on a farm. **May volunteer** — Landless residents for paid service. **Owes service** — Farm districts supply a rotating company after harvest.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**District Muster** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% factory output, −8% mobilisation speed
Landless Volunteers | Pay residents without farms for year-round duty | Regular pay | 75 | +5% eligible pool, +2% army organisation, −3% construction speed
Spring Call | Retain the farm levy through planting | War | 100 | +10% eligible pool, +10% mobilisation speed, −6% factory output
Household Substitution | Protect sole workers by pooling neighbouring quotas | Seasonal terms and 50% stability | 150 | +4 points stability, +4% army recovery, −6% eligible pool

Extend service through planting for spring offensives at a food cost.

### Nockmirch · NOC

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Active raiders without a truce. **Exempt** — Frontier homesteads. **May volunteer** — Border guides and pardoned raiders. **Owes service** — Only contracted warriors.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Border Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% division speed, −5% eligible pool
Pardoned Scouts | Accept former raiders as individuals | Grant a border amnesty | 75 | +5% division speed, +4% eligible pool, −3 points stability
Bands Under Truce | Accept intact former enemy bands | Sign a truce with a raiding captain | 100 | +9% eligible pool, −5% training time, −4% army organisation
Homestead Reserve | Require each frontier settlement to post defenders | Defensive war | 50 | +4% army defence, +12% mobilisation speed, −5% construction speed

Give pardoned bands their own commands to improve scouting while weakening central control.

### Palclyff · PLY

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Unqualified climbers from high posts. **Exempt** — Rope makers and rescue teams. **May volunteer** — Valley residents for supply escorts. **Owes service** — Cliff settlements maintain signal stations.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Watch of the Heights** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +12% entrenchment speed, −5% eligible pool
Valley Escorts | Enrol valley residents for supply duty | Supply depots | 75 | −5% supply consumption, +3% eligible pool, −4% planning speed
Cliff School | Qualify lowlanders for signal stations | Academy and 20 army XP | 100 | +4% army defence, +2% army organisation, +8% training time
Recall the Rope Crews | Call rescue and rigging workers to hold the heights | Defensive war | 50 | +10% eligible pool, +15% entrenchment speed, −6% construction speed

Train valley recruits for high posts to free experienced guards, consuming equipment and time.

### Rijenland · RIJ

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Ferry and grain transport crews. **May volunteer** — Resident traders. **Owes service** — Communities rotate home defence.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Parish Muster** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3 points stability, −3% division speed
Ferry Escorts | Enrol relief boat crews to protect crossings | Supply depots | 75 | −5% supply consumption, +2% division speed, −3% factory output
Interdistrict Levy | Require companies to serve beyond their home district | Ratify reciprocal district service | 100 | +5% division speed, +10% mobilisation speed, −4 points stability
Permanent River Guard | Recruit full-time guards instead of parish rotations | Regular pay and career terms | 150 | +4% army organisation, +4% army recovery, −6% eligible pool

Make service portable across districts for faster concentration and less local protection.

### Skaggorn · SKA

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — Crews serving hostile captains. **Exempt** — Working fishing crews during the catch. **May volunteer** — Visiting sailors under bond. **Owes service** — Shore settlements man warning posts.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Coastal Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +10% entrenchment speed, −4% eligible pool
Bonded Sailors | Admit foreign crews under harbour bond | Sign a port guarantee | 75 | +5% naval organisation, +4% eligible pool, −3 points stability
Fishing Fleet Recall | Draft fishing crews for extended patrols | War | 100 | +10% eligible pool, +6% naval organisation, −6% factory output
Shore Battalions | Train watch families for inland operations | Common drill and 20 army XP | 150 | +3% army defence, +3% army organisation, −5% naval organisation

Draft sailors for long patrols to gain naval manpower and lose winter stores.

### Stonewall · STO

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Masons repairing the walls. **May volunteer** — Town residents. **Owes service** — Households holding defensive plots owe garrison duty only.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Garrison Tenure** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% army defence, −5% division speed
Paid Substitutes | Allow plot holders to hire replacements | Regular pay | 75 | +10% mobilisation speed, +2 points stability, −3% army organisation
Mobile Standards | Convert garrison tenants into field companies | Common drill and a tenure settlement | 100 | +6% division speed, +2% army organisation, −15% entrenchment speed
Builders at the Wall | Include exempt masons in the defensive levy | Defensive war | 50 | +20% entrenchment speed, +7% eligible pool, −7% construction speed

Commute tenure into wages to field mobile units at a cost to fort readiness.

### Gray Claw · TGC

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Unsponsored outsiders from hunting parties. **Exempt** — Winter providers. **May volunteer** — Adopted hunters. **Owes service** — Sworn bands answer a local alarm.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Hunting Bands** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% division speed, −6% eligible pool
Guest Trackers | Let outsiders qualify through a public trial | Hold a joint hunt with a neighbouring clan | 75 | +5% eligible pool, +3% division speed, −4% planning speed
Winter Hunt Levy | Recall household providers for the campaign | War | 100 | +10% eligible pool, +3% army attack, +6% supply consumption
Keeper Companies | Pay experienced hunters to teach new bands | Regular pay and 25 army XP | 150 | +5% army recovery, +3% army organisation, −4% factory output

Accept independent scouts for reconnaissance. More hunting parties in the field reduce food security.

### Tokogol · TOK

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Sole carers and displaced families. **May volunteer** — Displaced adults after resettlement or by choice. **Owes service** — Established camps rotate perimeter duty.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Survivors’ Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points stability, −8% eligible pool
Camp Volunteers | Accept displaced adults without proof of residence | Open a protected camp muster | 75 | +6% eligible pool, +3% army recovery, +4% supply consumption
Shared Watch | Rotate duty across established and new camps | Resettle displaced families and reach 50% stability | 100 | +3% army defence, +6% eligible pool, −4% construction speed
Last Perimeter | Require every fit adult except sole carers to defend camp | At least 15% surrender progress | 50 | +15% eligible pool, +18% entrenchment speed, −6 points stability

Enrol newcomers immediately for emergency defence, slowing resettlement.

### Varju · VAR

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Civilian Practice.

**Barred** — Unqualified recruits from climbing detachments. **Exempt** — Mountain guides maintaining civilian routes. **May volunteer** — Lowland porters and trainee climbers. **Owes service** — Sworn climbers defend the passes.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Pass Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% division speed, +5% training time
Porter Reserve | Give lowland porters a paid route to service | Regular pay | 75 | −5% supply consumption, +4% eligible pool, −3% construction speed
Open Climbing Trials | Qualify outsiders for pass companies | Academy and 25 army XP | 100 | +6% division speed, +2% army defence, +8% training time
Lowland Infantry | Raise general infantry without a climbing test | Common drill and war | 150 | +12% eligible pool, +10% mobilisation speed, −4% army organisation

Establish a lowland infantry arm to fight beyond the passes at the expense of specialist training.


## Freljord

### Avarosa · AVA

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Volunteer Mages.

**Barred** — Active oathbreakers pending judgment. **Exempt** — Newly sheltered families and winter providers. **May volunteer** — Hearthbound and Iceborn newcomers on equal terms. **Owes service** — Settled hearths rotate defence and escort work.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Shelter and Service** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points stability, −6% mobilisation speed
Refugee Companies | Admit newcomers as intact volunteer units before settlement | Guarantee winter shelter and supply depots | 75 | +7% eligible pool, +2% army defence, +5% supply consumption
Spears of the Coalition | Accept allied hearths for joint campaigns by consent | Sign a joint command pact with a free tribe | 100 | +3% army organisation, +6% planning speed, +6% training time
Equal Hearth Duty | Apply district quotas to newly settled families after one winter | Complete resettlement and reach 60% stability | 150 | +12% eligible pool, +8% mobilisation speed, −5 points stability

Recognise refugee companies immediately to protect more roads, consuming rations and risking disputes over settlement.

### Winter’s Claw · WIN

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Volunteer Mages.

**Barred** — Captives from armed membership until released and accepted. **Exempt** — Indispensable hunters and carers. **May volunteer** — Outsiders accepted by a band, including Hearthbound. **Owes service** — Sworn warriors answer the raid call. Other hearths defend camp.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Warband Shares** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army attack, +4% supply consumption
Shares for the Adopted | Release captives and admit them to full shares | Ratify adoption and division of spoils | 75 | +8% eligible pool, +3% army recovery, −4 points war support
Call the Hunters | Require winter providers to join expeditions | War and 50% war support | 100 | +12% eligible pool, +4% division speed, +8% supply consumption
Sworn Companions | Restrict expeditions to veteran volunteers | Career terms and 30 army XP | 150 | +5% army organisation, +3% army attack, −12% eligible pool

Open the spoils to adopted fighters for more raiders. Established bands lose shares and loyalty.

### Frostguard · FRO

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Sworn Orders.

**Barred** — Uninitiated recruits from sealed sites. **Exempt** — Civilian settlements and shrine workers. **May volunteer** — Vetted initiates for the outer watch. **Owes service** — Draklorn serve wherever ordered.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Oath of the Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% army organisation, −9% eligible pool
Outer Watch | Admit village volunteers to routine patrols only | Common drill and an outer oath | 75 | +6% eligible pool, +3% army defence, −5% planning speed
Draklorn Initiation | Extend inner service to tested outsiders | Keepers of the Three Sisters and a completed initiation | 100 | +4% army organisation, +4% eligible pool, +10% training time
Custodians of the Frozen | Assign bound thralls to hauling under sworn guards | Custody of the Frozen Thralls and intact seals | 150 | −8% supply consumption, +10% entrenchment speed, −5 points stability

Train village auxiliaries to relieve veterans while risking disclosure. Frozen thralls belong under separate custody rules.

### Ursine · URS

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Volunteer Mages.

**Barred** — Those refusing communion from sacred warbands. **Exempt** — Unsworn kin. **May volunteer** — Willing converts. **Owes service** — Those who take the vow follow the warband.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Call of the Storm** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% army attack, −8% planning speed
Unsworn Allies | Allow outsiders to fight without communion | Agree a war pact with an independent clan | 75 | +8% eligible pool, −3% supply consumption, −4 points war support
Storm Initiates | Accept solitary converts without sponsorship | Hold a public communion and reach 50% war support | 100 | +7% army recovery, +5% eligible pool, −3% army organisation
The Wild Host | Require all sworn bands to answer, including camp guards | War and 65% war support | 150 | +18% mobilisation speed, +4% army attack, −5% army defence

Permit unsworn allies to fight beside the host for numbers and supply access, weakening ritual authority.

### Broken Tooth · BKT

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Captives held for ransom. **Exempt** — Herd keepers. **May volunteer** — Fighters sponsored by a raiding band. **Owes service** — Participants uphold the expedition oath.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Spoils Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −5% training time, −2% army organisation
Newcomers’ Shares | Offer outsiders equal spoils | Guarantee a share at the clan assembly | 75 | +9% eligible pool, −3 points war support
Ransom for an Oath | Release captives before inviting them to serve | Conclude a ransom settlement | 100 | +6% eligible pool, +3% division speed, −4 points stability
Veterans Take the Van | Restrict raiding companies to proven fighters | 30 army XP | 150 | +5% army attack, +3% army organisation, −11% eligible pool

Guarantee shares to newcomers for recruitment, reducing the veteran share.

### Da’arvong · DAV

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — Untrusted visitors from guarded routes. **Exempt** — Winter guides on civilian duty. **May volunteer** — Neighbouring scouts. **Owes service** — Route households rotate escorts.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Passage Oath** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +6% planning speed, −4% eligible pool
Guest Scouts | Let neighbours guide patrols beyond outer trails | Route treaty with a neighbour | 75 | +4% division speed, −3% supply consumption, −2 points stability
Permanent Watch | Convert rotating escorts into salaried guards | Regular pay and career terms | 100 | +4% army defence, +10% entrenchment speed, −4% construction speed
Foreign Wardens | Accept Frostguard officers over local recruits | Frostguard protection agreement with command rights | 150 | +5% army organisation, −5% training time, −5 points stability

Accept Frostguard detachments for permanent coverage at the price of local command.

### Frost-Oath · FOC

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Those repudiating the oath. **Exempt** — Unsworn dependants. **May volunteer** — New oath takers. **Owes service** — Sworn hearths send one shield on call.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Bound Shields** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points war support, −5% eligible pool
Hired Shields | Permit paid substitutes for sworn hearths | Regular pay | 75 | +10% mobilisation speed, +3% factory output, −4 points stability
Oath by Choice | Admit individual volunteers without a sponsoring hearth | Hold an open oath ceremony | 100 | +6% eligible pool, +4% army recovery, +6% training time
Double Obligation | Call a second shield from large families | Defensive war and 50% war support | 50 | +14% eligible pool, +10% entrenchment speed, −6% factory output

Allow substitutes to keep skilled workers home, creating unequal burdens.

### Frost Trolls · FRT

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Rival claimants under feud. **Exempt** — Unaligned families. **May volunteer** — Trolls accepted through a challenge. **Owes service** — Victorious bands follow their chosen chief for the campaign.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Clan Challenges** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% army attack, +6% training time
Rival Champions | Allow defeated challengers to retain followers | Reconcile two rival bands | 75 | +9% eligible pool, +2% army attack, −4% army organisation
Clan Shield Rings | Open guard duty to families outside the chief’s band | Common drill | 100 | +4% army defence, +5% eligible pool, −4% division speed
Chosen Breakers | Reserve assault service for proven champions | 35 army XP | 150 | +6% army attack, +4% army recovery, −13% eligible pool

Admit whole rival bands for shock power with rival captains still in command.

### Ice Children · ICC

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Foreign agents from inner posts. **Exempt** — Sheltered households. **May volunteer** — Adult residents and returning kin. **Owes service** — Established families guard approaches.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Sanctuary Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army defence, −6% eligible pool
Shelter Volunteers | Admit displaced adults without ending household protection | Guarantee sanctuary | 75 | +6% eligible pool, +10% entrenchment speed, +4% supply consumption
Joint Patrols | Let allied soldiers join outer patrols without inner access | Obtain military access and a patrol agreement | 100 | +6% planning speed, +4% division speed, −3 points stability
Wardens’ Call | Require a rotation from every settled adult household | Defensive war | 50 | +12% eligible pool, +10% mobilisation speed, −5 points stability

Allow allied patrols for border coverage, conceding influence over access.

### Lokfari · LFR

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Travelling households. **May volunteer** — Caravan guards from other clans. **Owes service** — Hired escorts finish the journey.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Travelling Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −5% supply consumption, −6% mobilisation speed
Convoy Duty | Require travelling households to furnish escorts | Supply depots | 75 | +6% eligible pool, −5% supply consumption, −4% factory output
Caravan Retainers | Enrol foreign guards for full seasons | Regular pay | 100 | +3% army organisation, +4% division speed, −4% construction speed
Recall the Road Crews | Turn hired escorts into a common field reserve | War and a renegotiated escort charter | 150 | +15% mobilisation speed, +8% eligible pool, +6% supply consumption

Require convoy service for safer supply at the cost of free trade.

### Mother-Garde · MGT

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Primary carers. **May volunteer** — Fostered kin and unattached adults. **Owes service** — Each settlement maintains a relief watch.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Hearth Defence** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5 points stability, −8% eligible pool
Shared Care | Pool carers to let willing providers serve | Supply depots and establish a care fund | 75 | +7% eligible pool, +4% army recovery, −4% construction speed
Foster Companies | Permit fostered kin to enlist independently | Council recognises foster ties | 100 | +3% army organisation, +5% eligible pool, +5% training time
Defence in Relays | Draft settlement relief shifts but preserve sole carers | Defensive war | 50 | +16% entrenchment speed, +10% mobilisation speed, −5% factory output

Pool carers and provisions to release more adults, increasing civilian upkeep.

### Northern Barbarian Clan · NBC

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Feuding enemies without safe conduct. **Exempt** — Unpledged bands. **May volunteer** — Independent fighters. **Owes service** — Captains deliver only their pledged numbers.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Independent Spears** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% division speed, −5% planning speed
Pledged Quotas | Bind participating captains to coalition numbers | Join a coalition and ratify quotas | 75 | +8% eligible pool, +5% planning speed, −4 points stability
Open Spear Moot | Recruit individuals without a captain | Field promotion | 100 | +7% eligible pool, +8% mobilisation speed, −3% army organisation
Handpicked Bands | Restrict long raids to veteran volunteers | 25 army XP | 150 | +4% army attack, +4% division speed, −9% eligible pool

Accept a coalition quota for reliable reinforcements, sacrificing freedom to withdraw.

### Notai · NTA

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Displaced families, even after accepting shelter. **May volunteer** — Adults choosing escort work. **Owes service** — Sworn escorts protect the travelling camp.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Guests Under Protection** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points stability, −7% eligible pool
Shelter Compact | Promise escorts in exchange for winter shelter | Conclude a shelter agreement with a host | 75 | −5% supply consumption, +3% army organisation, −3% army defence
Returned Families | Enrol resettled families in local defence | Secure a permanent settlement | 100 | +7% eligible pool, +10% entrenchment speed, −4% factory output
Free Travelling Guard | Admit volunteers from other camps under independent leaders | Regular pay and no overlord | 150 | +5% division speed, +4% army recovery, −5% planning speed

Exchange a fixed escort commitment for shelter and supplies. Fewer guards stay with the camp.

### Red Snow · RSW

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Unreconciled enemies. **Exempt** — Mediators under truce. **May volunteer** — Reconciled rivals. **Owes service** — Affected kin groups answer defensive calls.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Feud Muster** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points war support, −2% army organisation
Truce Companies | Accept reconciled rivals in separate units | Ratify a blood settlement | 75 | +8% eligible pool, −4% training time, −6% planning speed
Common Levy | Replace feud claims with duties for every settlement | Common drill and 55% stability | 100 | +10% eligible pool, +3% army defence, −5 points stability
Peacekeepers | Exempt mediators and restrict patrols to mutual guarantors | At peace after settlement | 150 | +6 points stability, +3% army organisation, −10% eligible pool

Replace kin obligations with a common levy to broaden defence and reopen old disputes.

### Stonepicks · STP

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Essential toolmakers. **May volunteer** — Seasonal labourers. **Owes service** — Work crews rotate pass defence.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Work Crews Under Arms** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% construction speed, −7% mobilisation speed
Paid Sappers | Recruit skilled toolmakers for permanent field work | Regular pay | 75 | +18% entrenchment speed, +2% army organisation, −5% factory output
Apprentice Reserve | Train apprentices as replacements | Common drill | 100 | +7% eligible pool, +10% mobilisation speed, +6% training time
Tools to Arms | Release full work crews for emergency service | Defensive war | 50 | +14% eligible pool, +12% entrenchment speed, −8% construction speed

Permanently detach crews as engineers, trading tools and repairs for field fortifications.

### Snow Followers · SWF

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — None identified. **Exempt** — Herd drivers during migration. **May volunteer** — Travellers accepted by the camp. **Owes service** — Each camp provides scouts while moving.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Moving Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% division speed, −10% entrenchment speed
Fixed Outposts | Require permanent sentries from migration camps | Supply depots | 75 | +4% army defence, +12% entrenchment speed, −5% division speed
Guests on the Trail | Enrol passing scouts on short contracts | Sign a seasonal passage pact | 100 | +6% eligible pool, −4% supply consumption, −4% planning speed
Herders’ Recall | Call herd drivers before migration ends | War and 55% war support | 150 | +10% eligible pool, +12% mobilisation speed, +7% supply consumption

Establish permanent outposts for earlier warning at the cost of mobility.

### Valar · VLR

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Unrepresented bands from council guard posts. **Exempt** — Messengers and truce envoys. **May volunteer** — Guests under a council sponsor. **Owes service** — Represented bands owe equal detachments.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Council Spears** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +6% planning speed, −6% mobilisation speed
Proportional Spears | Scale contingents by represented population | Approve a new council apportionment | 75 | +10% eligible pool, +6% mobilisation speed, −4 points stability
Guest Seats | Let unrepresented bands elect officers | Field promotion and admit guest delegates | 100 | +6% eligible pool, +3% army organisation, +6% training time
Permanent Council Guard | Take only sworn full-time volunteers for council duty | Regular pay and career terms | 150 | +5% army defence, +4% army recovery, −9% eligible pool

Allocate by population for more soldiers, increasing opposition from large bands.


## Shurima, the Sai, Icathia and Targon

### Shurima · SHU

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Auxiliary · Volunteer Mages.

**Barred** — People held in bondage from independent enlistment while claims stand. **Exempt** — Free itinerant households without a settled levy and indispensable water keepers. **May volunteer** — Free residents, including mages and recognised freed people. **Owes service** — Registered districts furnish living soldiers. Sand soldiers do not enter the human levy.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Imperial Standards** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points war support, −6% eligible pool
Sanctuary Under the Standard | Release claimants from bondage before enlistment and protect families | Ratify enforceable sanctuary while slavery persists | 75 | +8% eligible pool, +4% army recovery, −5 points stability
Levy of the Wells | Include itinerant free households but retain well keepers | War and supply depots | 100 | +12% eligible pool, +8% mobilisation speed, +6% supply consumption
Free Imperial Service | Admit freed people to every rank under equal district duty | Enforce abolition and ratify equal commissions | 150 | +10% eligible pool, +3% army organisation, +8% training time

Grant sanctuary and legal release to recruits for manpower and legitimacy among the freed, risking conflict with slavers. A general levy instead strains farms and wells.

### Xerath’s Order · XER

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Sworn Orders.

**Barred** — Holders of rival military oaths and people still under private coercion. **Exempt** — Untrained civilians, including those with magical potential. **May volunteer** — Free applicants of any origin may seek examination. Others may join the ordinary guard. **Owes service** — Accepted arcane cadres owe continuing service.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Service of the Gifted** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% research speed, −7% eligible pool
Open Examination | Admit unsponsored applicants for arcane training | Pass the Open Examination and allow mage volunteers | 75 | +6% eligible pool, +5% planning speed, +8% training time
Freed Household Guard | Recruit freed volunteers independently of former owners | Abolition completed and freed households heard | 100 | +9% eligible pool, +3 points stability, −5% construction speed
Guard of the Ungifted | Admit nonmages to command ordinary companies | Field promotion and ratify separate command authority | 150 | +4% army organisation, +6% eligible pool, −3% research speed

Protect escapees and fund preparation for the examination to widen the officer pool at the expense of existing patrons. After abolition, recruit freed households without a former owner’s consent.

### Bel’zhun · BLZ

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Auxiliary · Civilian Practice.

**Barred** — Unpardoned insurgents from imperial ranks. **Exempt** — Local households outside the legion. **May volunteer** — Residents accepted as interpreters, scouts and auxiliaries. **Owes service** — Legionaries and contracted auxiliaries.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Imperial Garrison Rolls** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% army organisation, −3% non-core manpower
Port Auxiliaries | Admit vetted locals to port patrols | Approve paid local billets and own a non-core | 75 | +5% non-core manpower, −4% supply consumption, −5% planning speed
Provincial Commissions | Permit locally recruited officers in regular units | Field promotion and an imperial commission charter | 100 | +6% eligible pool, +3% army organisation, −4 points stability
Amnesty Companies | Enrol pardoned insurgents in separate units | Sign a local amnesty and own a non-core | 150 | +9% non-core manpower, +8% mobilisation speed, −5% army organisation

Offer regular commissions for greater local cooperation and a weaker monopoly for imperial officers.

### Eastern Sai · GES

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Enslaved people from bearing arms for their own account. **Exempt** — Free camp followers. **May volunteer** — Free hired guards. **Owes service** — Contracted guards protect caravans.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Caravan Masters’ Guard** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% division speed, −6% eligible pool
Sanctuary for Guides | Free defecting escorts before paid service | Guarantee legal release and regular pay | 75 | +6% eligible pool, −5% supply consumption, −4 points stability
Free Camp Levy | Draft free caravan households beyond their contracts | War | 100 | +11% eligible pool, +10% mobilisation speed, −5% factory output
Guards Without Masters | Allow former captives to form independent escort companies | End captive trading and recognise free contracts | 150 | +9% eligible pool, +3% army organisation, +7% training time

Guarantee freedom for defecting escorts to gain guides and intelligence, alienating caravan masters.

### Western Sai · GWS

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Captives from armed bands. **Exempt** — Water carriers attached to wells. **May volunteer** — Free riders accepted by captains. **Owes service** — Participating bands owe riders per expedition.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Raid Captains’ Retinues** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army attack, −3% army organisation
Freedom at the Wells | Release captives and accept volunteers for local defence | Cancel ownership claims and protect dependants | 75 | +8% eligible pool, +3% army defence, −5 points stability
Riders by Quota | Require free camps to provide mounted detachments | War and 50% war support | 100 | +15% mobilisation speed, +4% division speed, +7% supply consumption
Paid Outriders | Replace band quotas with individual contracts | Regular pay and career terms | 150 | +4% army organisation, +3% army attack, −8% eligible pool

Free and arm captives under an independent guarantee to defend camps. Lose captive revenues and risk desertion if promises fail.

### Shakkal · SHK

**Current** Limited Conscription → **Proposed** Standing Host · Local rolls · Civilian Practice.

**Barred** — People held for sale. **Exempt** — Brokers and indispensable handlers. **May volunteer** — Free guards hired at market. **Owes service** — Contracted escorts complete the circuit.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Market Escorts** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −6% training time, −2 points stability
Market Constables | Enrol free townspeople for patrols | Establish a market court | 75 | +4% army defence, +5% eligible pool, −4% construction speed
Free Escort Contracts | Accept former captives as independent paid escorts | Market settlement protects release and regular pay | 100 | +8% eligible pool, −4% supply consumption, −4% factory output
Raiders’ Recall | Call brokers and handlers into the field | War while raiding markets still operate | 150 | +12% eligible pool, +3% army attack, −6 points stability

After a market settlement, offer protected paid service to freed people for safer routes and higher wages. Keep the existing political settlement authoritative.

### Jakkel · JKL

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Civilian Practice.

**Barred** — Active slaving parties from protected patrols. **Exempt** — Families in transit. **May volunteer** — Escaped guides under sanctuary and local scouts. **Owes service** — Contracted guides return their charges safely.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Trail Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −5% supply consumption, −4% eligible pool
Guides in Sanctuary | Grant escaped guides permanent protection | Guarantee asylum and secure a settlement | 75 | +7% eligible pool, +4% division speed, −4 points stability
Trail Wardens | Make escort duty compulsory for settled households | Supply depots and 50% stability | 100 | +3% army defence, +8% eligible pool, −4% factory output
Expedition Brokers | Hire outside scouts for paid journeys | Regular pay | 150 | +5% division speed, +5% planning speed, −4% construction speed

Guarantee permanent settlement to guides for reliable intelligence, drawing retaliation and increasing protection costs.

### Nashramae · NAS

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Volunteer Mages.

**Barred** — Crews under outstanding raiding warrants. **Exempt** — Pilots during the sailing season. **May volunteer** — Foreign merchants’ guards under city oath. **Owes service** — City wards rotate harbour duty.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Harbour and Caravan Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% naval organisation, −4% eligible pool
Caravan Citizenship | Enrol visiting guards with a path to city standing | Ratify residence rights | 75 | +8% eligible pool, −3% supply consumption, −4 points stability
Harbour Impressment | Recall pilots and crews for defence | Defensive war | 50 | +8% naval organisation, +12% mobilisation speed, −6% factory output
Inland Companies | Let port recruits sign on for desert campaigns | Regular pay and supply depots | 150 | +3% army organisation, +4% division speed, −6% naval organisation

Convert visiting guards into permanent companies to defend inland routes, sacrificing customs revenue to fund them.

### Kalamanda · KAL

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — Private claim enforcers from adjudicating rival sites. **Exempt** — Rescue crews. **May volunteer** — Independent prospectors. **Owes service** — Settled claims rotate perimeter guards.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Claim Defence** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% factory output, −6% eligible pool
City Marshal Service | Transfer private guards to public command | Ratify a claims settlement and regular pay | 75 | +4% army organisation, +3 points stability, −5% factory output
Prospector Scouts | Accept independent prospectors beyond the perimeter | Field promotion | 100 | +5% division speed, +4% eligible pool, −4% planning speed
Close the Shafts | Release rescue crews and claim workers to defend the town | Defensive war | 50 | +15% eligible pool, +15% entrenchment speed, −9% factory output

Put rival guards on the city payroll to end private feuds, reducing extraction during retraining.

### Nazumah · NAZ

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Civilian Practice.

**Barred** — Untested volunteers from monster hunts. **Exempt** — Water and food crews. **May volunteer** — Any resident may apprentice, including newcomers. **Owes service** — Qualified hunters answer threats to the settlement.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Hunters’ Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army defence, +5% training time
Apprentice Hunts | Expand protected training places to newcomers | Academy and 20 army XP | 75 | +6% eligible pool, +5% army recovery, +9% training time
Spears of the Wells | Allow untested residents into ordinary field units | Common drill | 100 | +11% eligible pool, +8% mobilisation speed, −4% army organisation
Master Hunters | Restrict expeditions to proven hunters and trackers | 40 army XP and career terms | 150 | +4% army attack, +5% division speed, −10% eligible pool

Train ordinary spears for field campaigns, preserving elite hunters at home but consuming scarce equipment.

### Crystal Scar · CRY

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Private raiders from common shaft defence. **Exempt** — Cutters and rescue crews. **May volunteer** — Surface workers and guides. **Owes service** — Working claims furnish guards.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Shaft Guards** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +10% entrenchment speed, −5% eligible pool
Surface Companies | Hire free surface workers under common command | Regular pay and a shaft settlement | 75 | +7% eligible pool, +3% army organisation, −4% factory output
Independent Shaft Watch | Let cutters choose officers and end private enforcement | Field promotion and a hearing for every shaft | 100 | +5 points stability, +3% army defence, −5% construction speed
Recall the Cutters | Draft nonessential cutting crews while preserving rescue teams | Defensive war | 50 | +12% eligible pool, +10% mobilisation speed, −7% factory output

Replace claim quotas with paid local patrols for cooperation at lower extraction revenue. Treat the Bracken formation and Ferros claims as separate evidence until their relationship is settled.

### Icathia · VOI

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Volunteer Mages.

**Barred** — Entities acting under hostile Void control. **Exempt** — Survivors under observation and displaced civilians. **May volunteer** — Cleared survivors, including those altered but still autonomous. **Owes service** — Fit settlement members rotate breach defence.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Watch at the Breach** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army defence, −6% eligible pool
Hybrid Accord | Admit autonomous altered volunteers under protection | Resist the Void and adopt hybrid accord without purist vow | 75 | +9% eligible pool, +6% army recovery, −5 points stability
Purist Vow | Exclude altered survivors from armed service | Resist the Void and take the vow without hybrid accord | 100 | +5% army organisation, +12% entrenchment speed, −14% eligible pool
First Claim of the Brood | Replace voluntary service with brood control | Embrace the Void and relinquish resistance | 0 | +18% mobilisation speed, +5% army attack, +9% supply consumption

Recognise autonomous hybrids for specialist defence at the cost of purist support. A purist vow excludes them and shifts the burden to unaltered survivors. Embrace replaces the human muster altogether.

### Targon · TAR

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Sworn Orders.

**Barred** — Open Lunari adherents from Solari formations. **Exempt** — Pilgrims, guests and shrine carers. **May volunteer** — Accepted Rakkor volunteers for temple service. **Owes service** — Rakkor war households maintain mountain defence.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Solari Shield Duty** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army organisation, −8% eligible pool
Rakkor Civil Guard | Accept clan defenders without temple ordination | Council approves a secular watch | 75 | +7% eligible pool, +3% army defence, −4% planning speed
Night Patrols | Admit Lunari volunteers under protected identities | Guarantee safe passage and end persecution of patrols | 100 | +5% division speed, +6% eligible pool, −5 points war support
Shared Summit Oath | Permit all faiths to enlist and command on equal terms | Ratify religious coexistence and reach 60% stability | 150 | +11% eligible pool, +4% army recovery, +9% training time

Establish a civil mountain guard open to Lunari for night patrols and wider recruitment, risking a split with temple command. Serving together would not settle worship rights.


## Ionia and the occupation

### Ionia · ION

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Volunteer Mages.

**Barred** — Occupation agents from sanctuary posts. **Exempt** — Monastic orders and autonomous communities. **May volunteer** — Village fighters, independent practitioners and consenting vastayan bands. **Owes service** — Sworn guardians defend their own charges.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Defence by Consent** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points stability, −8% mobilisation speed
Island Reserve | Call consenting villages beyond their home districts | Obtain a joint provincial mandate | 75 | +15% mobilisation speed, +6% eligible pool, −4 points stability
Sanctuary Compacts | Invite independent orders and vastayan bands under their own leaders | Ratify a voluntary sanctuary covenant | 100 | +4% army organisation, −4% supply consumption, −6% planning speed
Emergency Assembly | Require represented districts to supply defenders | Defensive war and council authorisation | 50 | +14% eligible pool, +3% army defence, −7% construction speed

Establish an island-wide reserve to concentrate forces faster, losing local discretion. Kinkou formations do not imply authority over every monastery.

### Bahrl · BHL

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Volunteer Mages.

**Barred** — None identified for ordinary service. No automatic right to Wuju instruction. **Exempt** — Teachers and remaining pupils. **May volunteer** — Returning families and displaced villagers. **Owes service** — Settled villages rotate sentries.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Village Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4 points stability, −5% eligible pool
Travelling Instructors | Accept village recruits without granting Wuju access | Fund a travelling class and common drill | 75 | +4% army organisation, +4% eligible pool, −3% research speed
Returnees’ Watch | Accept displaced adults without old village papers | Hold public hearings and recognise returnees | 100 | +8% eligible pool, +10% entrenchment speed, +5% supply consumption
Keep the Garden | Exempt all remaining teachers and pupils from patrols | Protect the teaching grounds in peacetime | 150 | +4% research speed, +3 points stability, −10% eligible pool

Fund a travelling militia school to improve training while diverting teachers from preserving their tradition.

### Houhjo · HJO

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Volunteer Mages.

**Barred** — Known occupation scouts from refuge routes. **Exempt** — Displaced families. **May volunteer** — Local trackers and displaced adults who freely enlist. **Owes service** — Sworn patrols guide evacuees.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Threshold Patrols** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −4% supply consumption, −4% eligible pool
Landing Watch | Train a standing coastal reserve among settled adults | Common drill and secure the landings | 75 | +12% mobilisation speed, +3% army defence, −4% factory output
Lantern Escorts | Accept displaced volunteers without disclosing their homes | Guarantee refuge confidentiality | 100 | +6% eligible pool, +4% division speed, −5% planning speed
Trackers’ Compact | Recruit autonomous trackers for reconnaissance by consent | Obtain a Nistaram patrol agreement | 150 | +6% division speed, +4% army recovery, −8% eligible pool

Register a coastal reserve for faster response at the risk of exposing refugees and trails.

### Shon-Xan · SXN

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Volunteer Mages.

**Barred** — Unmandated captains from requisitioning recruits. **Exempt** — Seed keepers and harvest crews. **May volunteer** — Paid veteran cadres. **Owes service** — Grain districts furnish defenders after harvest.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Grain Moot Levy** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% factory output, −8% mobilisation speed
Standing Mandate | Allow captains to retain district levies year-round | Moot grants a standing mandate | 75 | +16% mobilisation speed, +3% army organisation, −6% factory output
Grain Volunteers | Feed landless recruits in exchange for service | Supply depots and funded grain stores | 100 | +9% eligible pool, +4% army recovery, +6% supply consumption
Southern Defence Call | Release harvest crews except seed keepers | Defensive war | 50 | +14% eligible pool, +12% entrenchment speed, −8% factory output

Give captains a standing mandate for rapid mobilisation at a cost to food security and moot authority.

### Zhyun · ZHY

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Volunteer Mages.

**Barred** — Unauthorised armed groups from council posts. **Exempt** — Shrine custodians and mediators. **May volunteer** — Communities outside the council by agreement. **Owes service** — Represented districts supply rotating companies.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Council Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% planning speed, −5% mobilisation speed
Common Command | Allow district companies to serve beyond recall | Council adopts common command | 75 | +4% army organisation, +10% mobilisation speed, −4 points stability
Shrine Volunteers | Accept willing custodians with replacement carers | Guarantee shrine relief and 50% stability | 100 | +6% eligible pool, +4% army recovery, −3% research speed
Guest Districts | Invite unrepresented communities to provide their own units | Conclude a district representation pact | 150 | +9% eligible pool, +2% army defence, −6% planning speed

Accept a common command for coordinated operations, reducing the council’s ability to recall its forces.

### Noxian Ionia · NIO

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Auxiliary · Volunteer Mages.

**Barred** — Active resistance members without amnesty. **Exempt** — Uncontracted local civilians and sanctuary residents. **May volunteer** — Local auxiliaries, interpreters and settlers. **Owes service** — Imperial regulars and sworn garrison companies.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Separate Settlement Rolls** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% army organisation, −3% non-core manpower
Local Scouts | Accept amnestied guides outside sanctuary grounds | Sign a local amnesty and own a non-core | 75 | +5% non-core manpower, +4% division speed, −4 points stability
One Service Roll | Admit local veterans to imperial commissions | Merge settlement rolls and adopt field promotion | 100 | +7% eligible pool, +3% army organisation, +7% training time
Occupation Quotas | Draft non-sanctuary districts under military authority | War and an owned non-core | 150 | +10% non-core manpower, +12% mobilisation speed, −7 points stability

Merge the rolls for advancement and intelligence, risking settler opposition. Compulsory local quotas raise replacements faster and strengthen resistance.


## The twin cities, coast, islands and jungle

### Piltover · PLT

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Civilian Practice.

**Barred** — Applicants denied recognised papers or sponsorship from regular posts, disproportionately affecting Zaunites. **Exempt** — Civilian inventors and lift engineers. **May volunteer** — Qualified sponsored residents regardless of birthplace. **Owes service** — Paid enforcers serve their appointment.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Enforcer Appointments** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +6% planning speed, −7% eligible pool
Public Enforcer Examination | Admit qualified residents without merchant sponsors | Council replaces sponsorship with an examination | 75 | +7% eligible pool, +2% army organisation, −4 points stability
Joint Lift Patrols | Accept Zaunite volunteers under shared oversight | Conclude a reciprocal policing agreement with Zaun | 100 | +4% division speed, −4% supply consumption, −5% planning speed
Technical Reserve | Call certified civilian engineers while protecting lift maintenance | Defensive war and academy | 50 | +16% entrenchment speed, +10% mobilisation speed, −5% research speed

Replace sponsorship with a public examination for wider recruitment and better undercity knowledge, losing patron support. Keep sensitive equipment certification separate.

### Zaun · ZAU

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Volunteer Mages.

**Barred** — Rival crews from another patron’s armoury. **Exempt** — Ventilation workers and dispensary staff. **May volunteer** — Residents, including chemically altered people. **Owes service** — Contracted crews defend their own district.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Neighbourhood Crews** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −5% training time, −3% army organisation
Public Defence Payroll | Accept recruits without baron sponsorship | Regular pay and guarantee safe discharge | 75 | +8% eligible pool, +4% army organisation, −6% construction speed
Augmented Companies | Allow qualified augmented volunteers into specialist assault teams | Fund medical supervision and protected dispensaries | 100 | +4% army attack, +4% army recovery, +7% supply consumption
Sump Watch | Require neighbourhood rotations while shielding ventilation crews | Ratify a district compact and common drill | 150 | +4% army defence, +7% eligible pool, −5% factory output

Guarantee public wages and safe discharge for a common defence force, weakening baron control while creating payroll and medical costs.

### Mudtown · MUD

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — Unlicensed crews from armed customs duty. **Exempt** — Flood rescue crews and delta pilots. **May volunteer** — Residents without title as boat escorts. **Owes service** — Chartered properties contribute guards.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Charter Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +10% entrenchment speed, −5% eligible pool
Residents’ Watch | Accept untitled households for full service | Recognise occupants above the flood line | 75 | +8% eligible pool, +3 points stability, −5% construction speed
Delta Boat Companies | Train local pilots for military escort | Fund a pilots’ school and relief crews | 100 | +6% naval organisation, −4% supply consumption, −4% factory output
Charter Levy | Require property holders to furnish permanent guards | Renegotiate charter obligations with the grantor | 150 | +14% mobilisation speed, +3% army organisation, −5 points stability

Recognise unregistered households for full service and pay, broadening flood defence while challenging charter privileges.

### Bilgewater · BLG

**Current** Volunteer Only (inferred) → **Proposed** Volunteer Only · Local rolls · Volunteer Mages.

**Barred** — Oathbreakers from crews that have outlawed them. **Exempt** — Independent dockside households. **May volunteer** — Anyone accepted by a captain, including foreigners and nonhumans. **Owes service** — Signatories serve for the voyage and share its risks.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Crews by Articles** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% naval organisation, −5% planning speed
Harbour Fleet | Put independent crews on a public retainer | Regular pay and guaranteed prize shares | 75 | +8% naval organisation, +2% army organisation, −5% construction speed
Press Gangs | Compel dock workers and visiting sailors to serve | War and emergency port authority | 100 | +14% eligible pool, +15% mobilisation speed, −8 points stability
Free Captains’ Compact | Recognise foreign crews under their own articles | Ratify mutual recognition of articles | 150 | +8% eligible pool, +5% naval organisation, −7% planning speed

Charter a harbour fleet for dependable coastal defence by guaranteeing prize shares and surrendering revenue. Pressing crews instead drives ships away.

### Aurma · AUR

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Civilian Practice.

**Barred** — Crews in breach of harbour truce. **Exempt** — Pilots keeping winter routes open. **May volunteer** — Visiting sailors who sign local articles. **Owes service** — Berth holders furnish winter watches.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Winter Fleet Articles** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +5% naval organisation, −6% mobilisation speed
Berths for Service | Admit foreign crews for year-round service | Allocate winter berths and regular pay | 75 | +8% naval organisation, +5% eligible pool, −6% construction speed
Pilots’ Reserve | Enrol licensed navigators after training relief crews | Open a common chart house and academy | 100 | −5% supply consumption, +5% naval organisation, +7% training time
Harbour Alarm | Call all berth holders to coastal defence | Defensive war | 50 | +15% mobilisation speed, +3% army defence, −6% factory output

Offer year-round berths for a permanent fleet, displacing merchant shipping.

### Conquerer Isles · CQI

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Civilian Practice.

**Barred** — Rival privateers from survey voyages. **Exempt** — Home crews and civilian navigators. **May volunteer** — Foreign specialists under contract. **Owes service** — Expedition crews complete their charter.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Expedition Charters** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% division speed, −5% eligible pool
Independent Voyagers | Admit foreign captains with their own crews | Publish common sailing charts | 75 | +6% naval organisation, +5% eligible pool, −6% planning speed
Survey Service | Restrict expeditions to certified crews | Academy and career terms | 100 | +8% planning speed, −4% supply consumption, +8% training time
Home Fleet Recall | Require returning crews to defend home waters | Defensive war | 50 | +8% naval organisation, +10% mobilisation speed, −5% division speed

Open charts and commissions to independent crews for greater range at the cost of secrecy.

### Harelport · HAR

**Current** Volunteer Only (inferred) → **Proposed** Limited Conscription · Local rolls · Civilian Practice.

**Barred** — Hostile privateers without amnesty. **Exempt** — Dock repair crews. **May volunteer** — Foreign sailors under harbour bond. **Owes service** — Wharf districts maintain boarding parties.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Port Companies** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +3% army defence, −3% naval organisation
Privateer Amnesty | Accept former raiders after surrendering warrants | Declare a port amnesty | 75 | +7% naval organisation, +5% eligible pool, −5 points stability
Boarding Guilds | Give paid specialists exclusive boarding duty | Regular pay and common drill | 100 | +8% naval organisation, +2% army organisation, −8% eligible pool
Wharf Recall | Call repair crews for harbour defence | Defensive war | 50 | +14% mobilisation speed, +8% eligible pool, −6% construction speed

Offer amnesty for experienced boarding crews, sacrificing merchant confidence.

### Ixtal · IXT

**Current** Volunteer Only (inferred) → **Proposed** Standing Host · Local rolls · Sworn Orders.

**Barred** — Outsiders from concealed approaches and restricted elemental posts. **Exempt** — Civilian practitioners and isolated communities. **May volunteer** — Trained residents for elemental service and ordinary residents for support. **Owes service** — Sworn guards protect the hidden approaches.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Guard of Ixaocan** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% research speed, −9% eligible pool
Outer Guard | Train screened frontier volunteers outside concealed approaches | Authorise screened frontier posts | 75 | +5% division speed, +6% eligible pool, −4 points stability
Open Elemental Schools | Extend formal elemental training to qualified residents | Academy and permit mage volunteers | 100 | +4% army organisation, +7% eligible pool, −4% research speed
Veiled Reserve | Call civilian practitioners for defence only | Defensive war and sworn orders | 50 | +5% army defence, +12% mobilisation speed, −6% factory output

Recruit frontier guides into a screened outer guard for early warning at greater risk of discovery. Opening elemental training is a separate choice.

### Kumangra · KUM

**Current** Volunteer Only (inferred) → **Proposed** One per Hearth · Local rolls · Volunteer Mages.

**Barred** — Uninvited expeditions from guarded routes. **Exempt** — Healers and families maintaining food gardens. **May volunteer** — Guests sponsored by a local settlement. **Owes service** — Settlements rotate path patrols.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Forest Path Watch** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | −5% supply consumption, −4% eligible pool
Treaty Scouts | Accept outside guides under a secrecy compact | Conclude a forest passage agreement | 75 | +5% division speed, +5% planning speed, −4 points stability
Garden Reserve | Require a rotation from food gardens while protecting healers | Defensive war | 50 | +11% eligible pool, +12% entrenchment speed, +7% supply consumption
Trail Keepers | Reserve patrols for full-time local specialists | Career terms and regular pay | 150 | +4% army organisation, +5% army recovery, −9% eligible pool

Admit outside scouts by treaty for supplies and wider intelligence at the risk of revealing safe paths.

### Shadow Isles · SHI

**Current** Volunteer Only (inferred) → **Proposed** Bound formations · no provincial or mage intake.

**Barred** — Living outsiders from the spectral host. **Exempt** — Unbound spirits outside the ruler’s reach. **May volunteer** — Autonomous spirits may bargain for allegiance. **Owes service** — Bound dead answer the power holding them.

Eligibility law | Who enters or leaves | Unlock | PP | Effects while active
---|---|---|---:|---
**Bound Host** · start | Opening rules above | Opening or lawful restoration | 0 / 75 | +4% army organisation, −7% mobilisation speed
Pacts with the Unbound | Offer autonomous spirits command in exchange for service | Conclude a pact with an independent host | 75 | +7% army recovery, +3% army organisation, −6% planning speed
Chains of the Mist | Compel additional spirits into the host | Extend control over a new haunted domain | 100 | +20% mobilisation speed, +4% army attack, −6% army organisation
Keepers of the Anchor | Bind the host to defence of its source | Defensive war and retain the anchor | 50 | +6% army defence, +18% entrenchment speed, −8% division speed

Negotiate with independent spirits for reliable specialist service at reduced control. Bind more by force for immediate strength and greater dependence on the Mist. No living population draft.

## Balance and exceptions

Standing Host with Career Service and Regular Pay contributes +4% army organisation, +5% training time and +5% recovery before the national law. Legion by Merit brings those first two to +7% and +9%. Expected consumer goods and consumer goods factor are separate engine keys. Do not treat their sum as seven factories per hundred. One per Hearth plus Seasonal Service nets −1% training time and −1% army organisation. Factor changes within one key add. For example, +8% from a national law and +4% from relief give +12% relative pool, subject to the overlap rule. Non-core manpower changes do not create a recruitment pool on core-only maps.

**Limits for a first balance pass.** Require the actual group to exist before paying for it. Never let a national auxiliary choice evade an exclusion, combine provincial intake twice or unlock independently controlled troops by annexation. Restrict base changes to the four human obligations here for balance comparisons. Recheck the emergency tiers separately before pairing them with relative pool bonuses. A defensive recall can return after 180 days to prevent repeated emergency switching. AI should keep the opening law in peace unless a settlement changes. In war prefer an available pool expansion below 2,000 free manpower per military factory with equipment in reserve. Below 45% stability avoid choices costing stability. Protect winter supplies and essential production before calling workers. These are tuning proposals without AI or multiplayer results.

**Special cases.** The Icathian embrace outcome is imposed by its route at no extra price. When it fires, replace the human obligation and disable shared intake. Apply brood bonuses to its controlled forces only. Shadow Isles binding and Frozen Thrall custody need dedicated formation or logistics scripts. A national modifier alone would affect ordinary forces too. CRY’s claim-guard design concerns living surface communities only. Do not recruit Brackern through human mine quotas. Keep distinct the supplied army label and the political premise.

**Other tags.** The territorial count excludes registered candidates without a local opening owner entry. ICA, MRE, TRS and UZR have conditional notes below. BLI, TRB, EBT, ICV, YET, STT, RAI, GSD, MAR and WRL need a release or formation context before assigning a government’s starting obligations. TST and XYZ are test or non-national entries. Vanilla country registrations are outside this campaign list. A state owner line alone cannot confirm a playable government.

## Changes of government and later entrants

These are conditional openings, outside the count of 62. Preserve existing political triggers and national settlements.

- **Demacian Mage Rebellion — Sanctuary Companies.** Bar active persecutors from sanctuary duty. Exempt rescued prisoners. Accept willing mages and nonmage allies. Only sworn guards owe service. A compulsory register gives quicker replacements at the cost of the trust that makes sanctuary work.
- **Renekton’s Enclave — Surviving Standards.** Bar active hostile cadres from command. Exempt civilians at the cisterns. Accept released veterans regardless of former standard. Each surviving company owes water defence. Pool them into one army for coordination at the risk of breaking the water truce.
- **Icathian Resistance — Survivor Companies.** Start with the breach watch unless a vow already governs admission. Under the hybrid accord, accept autonomous altered volunteers and exempt them from forced experimentation. Under the purist vow, bar them from armed ranks. Both paths owe the same perimeter watch. Each gives up the other’s recruits or political backing.
- **Void embrace — First Claim of the Brood.** No civilian enlistment. Autonomous adherents can offer service. Unassimilated survivors remain outside the host. Brood formations obey their controlling will. Feeding new formations competes with sustaining existing ones.
- **Other Noxian Shuriman ports — Contracted Billets.** If Tereshni or Urzeris enter under Noxian rule, bar active enemies, exempt uncontracted households and admit paid locals. Only regulars owe expeditionary duty. Exchange local commissions for cooperation at the cost of imperial patronage.

## What the player should see

1. **Eligibility** answers who can join. A ban must refuse the relevant recruitment action, company or officer appointment. A command restriction leaves rank-and-file access intact. Flag role-only restrictions on the law card.
2. **Mobilisation** answers how heavily the eligible population is called. Volunteer raises no compulsory levy. Career adds paid long terms. Seasonal releases workers between calls. Limited imposes a standing district or household obligation. Binding is a special supernatural rule. These are design terms, not a claim that every term is currently selectable.
3. **Terms and command** answer whether troops may leave home. A levy confined to home defence needs a local formation, garrison or defensive bonus. Unrestricted manpower would erase that bargain.
4. **Subject Contingents** starts at local command unless an existing settlement says otherwise. An ally, refugee community or occupied district is not automatically a subject. A compact requests people from a separate government, which may refuse.
5. **Mage Service** should distinguish a ban, permission, specialist certification and compulsory service. Civilian Practice currently states only that magical ability creates no special obligation. It cannot represent a ban by itself.
6. **Civil standing** is an independent political question. I have assumed military admission can precede full citizenship. A promise of freedom must actually end bondage for the people admitted. No automatic broad civil reform is implied.
7. **Price and AI**. Prefer one published enactment price per reform without skipped-level charges. Let wartime shortages favour widening admission where equipment and wages exist. Preserve vital-worker exemptions during shortages. Avoid recruiting for foreign campaigns from communities promised home defence. Never let a routine AI manpower check undo a binding settlement.

## Evidence and limits

- **Roster.** Local [state histories](<../history/states>) with owner entries, [990 bookmarks](<../common/bookmarks/990.txt>) and [country histories](<../history/countries>). Static candidate list. Registration conflicts such as KAL and duplicate country histories remain runtime questions. This is not a census of every named culture or releasable tag.
- **Authored setting.** [National laws and settlements](<Runeterra National Laws - 990.md>), [Freljord](<Freljord 990/README.md>), [Ionia](<990 Ionia - Second invasion implementation.md>) and [country and army evidence](<technology-990/World Country Evidence.csv>). Army names suggest roles. They do not prove a legal restriction. The older army inventory predates the expanded map.
- **Lore anchors.** [Demacia](https://wiki.leagueoflegends.com/en-us/Demacia), [Ashe](https://universe.leagueoflegends.com/en_US/champion/ashe/), [Sejuani](https://universe.leagueoflegends.com/en_US/story/champion/sejuani/), [Trundle](https://universe.leagueoflegends.com/en_US/story/champion/trundle/) and [Vastaya field journal](https://universe.leagueoflegends.com/en_US/story/vastaya-field-journal/). These inform social distinctions. There is no comprehensive published 990 statute book. This is a first design pass, not an individual lore audit of all 62 governments.
- **Reference designs.** [OWB](<E:/SteamLibrary/steamapps/workshop/content/394360/2265420196/common/ideas/gov_outsiders.txt>), [Legacy](<E:/SteamLibrary/steamapps/workshop/content/394360/3718086118/common/ideas/zzz_gov_outsiders.txt>) and [Redux](<E:/SteamLibrary/steamapps/workshop/content/394360/3027327881/common/ideas/zzz_gov_outsiders.txt>) inform the political tradeoffs. None establishes Runeterra lore.
- **Mechanical limits.** [Local Recruitment](<../common/ideas/rt_policy_military.txt>) currently changes aggregate non-core manpower, planning, training and stability. [Mage and subject laws](<../common/ideas/rt_policy_institutions.txt>) do not track individuals. Without dedicated eligibility checks, a percentage cannot distinguish a mage, refugee, free worker or oathbound soldier. No new checks, values or starts have been installed.



## Modifier reference

Each signed percent or point is expressed in hundredths for the listed key, e.g. +4% gives 0.04. Shared base conscription uses `conscription`. Standing Host and Regular Pay use `consumer_goods_expected_value` and `consumer_goods_factor` respectively. See the [local modifier index](modifiers_documentation.md).

Display term | HOI4 key
---|---
eligible pool | `conscription_factor`
stability | `stability_factor`
army organisation | `army_org_factor`
training time | `training_time_factor`
army defence | `army_defence_factor`
army attack | `army_attack_factor`
army recovery | `army_morale_factor`
factory output | `industrial_capacity_factory`
construction speed | `production_speed_buildings_factor`
mobilisation speed | `mobilization_speed`
supply consumption | `supply_consumption_factor`
planning speed | `planning_speed`
war support | `war_support_factor`
division speed | `army_speed_factor`
naval organisation | `navy_org_factor`
entrenchment speed | `dig_in_speed_factor`
research speed | `research_speed_factor`
non-core manpower | `non_core_manpower`
