# Civil and arcane laws for Runeterra

12 December 2026 · Design proposals and national implementation notes. See the [implemented choices and remaining tests](<Runeterra National Laws - 990.md>). Wider options and event chains below remain proposals.

## The question in the council chamber

A healer without a licence performs a forbidden rite to save a village. Can the healer testify? Was the offence practising without a licence, conducting the rite, or being born a mage? Which court hears the case? Can that court impose a death sentence?

Five existing or proposed laws should answer those questions. The player then decides what to do about the village. A law should change at least one decision, eligible institution, political constituency or later event.

## Panel decision

**Implemented for testing, 12 December 2026.** The author asked to proceed with national laws and specifically distinguished ordinary and Frozen Thralls. The implementation uses a seventh row of six slots, between Government and Military Policies. Slavery and Servitude share one slot. Frozen Thralls are regulated independently through Magic. The row count and costs are implementation choices.

### Six new slots

| Slot | Possible settlements | What changes in play |
|---|---|---|
| Courts | Customary Mediation · Temple Courts · Royal Courts · Civil Code · Independent Judiciary | Who hears a petition, whether a written ruling binds the next province and who can overturn a sentence. A code can standardize justice without making judges independent. |
| Capital Punishment | Abolished · Moratorium · Treason Only · Specified Grave Crimes · Judicial Discretion | A moratorium suspends sentences pending review. Abolition removes capital sentencing. Treason requires a separate charge. Being a mage or breaching a permit never establishes treason by itself. |
| Mage Status | Outlawed · Wardship · Compulsory Registration · Recognized Community · Equal Citizenship | Determines testimony, office, protection from detention and access to public service. Equal citizenship still allows licensing of dangerous practices. Wardship allows supervised work while restricting independent appointments. |
| Slavery | Prohibited · Unregulated Markets · Protected Classes · Licensed Markets · Recognized Rights · Transition to Freedom · Emancipation Enforced | Record whether people can be owned, whether markets operate and which petitions are possible. Prohibition at the start differs from abolition after a campaign. Preserve the history of licences and broken promises. |
| Controlled Substances | Prohibition · Apothecaries Only · Licensed Sale · State Monopoly · Open Market | Poisoning, diversion and supply disputes produce different choices. A monopoly can fund inspections but puts shortages at the government's door. A medical exemption permits care without legalizing retail sale. |
| Rituals | Proscribed · Household Rites · Community Custodians · Licensed Circles · Free Observance | Who can assemble, who must consent and who answers for harm. A licensed mage cannot automatically convene a public rite. A local rite may be entirely nonmagical. |

### Five existing slots to deepen

| Current slot | Proposed choices | Consequence |
|---|---|---|
| Magic → Magical Practice | General Ban · Healing Exemption · Licensed Practice · Chartered Orders · Open Practice | Move the personal registry to Mage Status. Practice permits regulate acts. A healing exemption permits a clinic but does not confer public office. |
| Labour → Labour and Servitude | Free Contracts · Indenture for a Fixed Term · Debt Service · Tenant Obligations · Corvée · Guild Charters | Track terms, exit rights and inheritance. A debt cannot become hereditary under emancipation. Courts can void an unlawful contract. Guilds that coexist with another labour system can instead receive a charter through Workshops. |
| Social Order → Access to Office | Hereditary Privilege · Patronage · Service Meritocracy · Open Examinations · Elected Office | A soldier can rise through service while civil offices remain closed. Open examinations need schools or an equivalent national institution. Admission follows legal status. Never silently replace an existing leader or advisor. |
| Faith → Religious Settlement | Local Traditions · Established Faith · Recognized Faiths · Freedom of Worship · Secular State · Enforced Orthodoxy | Determines public patronage, eligibility for temple courts and protection of minority worship. State neutrality and restrictions on harmful rites can coexist. Each country names its own traditions. |
| Land Tenure → Land Ownership | Clan Stewardship · Village Commons · Crown Domain · Chartered Estates · Freehold · Land to the Tiller | Decide who owns fields, water rights and improvements. Redistribution is a reform with claims and compensation decisions. It should leave a settled ownership law after the transition. |

These lists describe different constitutions and disputes. They are not a sequence of upgrades. Show plausible options for the current route. Keep reachable options visible with their unmet requirements. Hide incompatible route outcomes.

## Three playable chains

### The healer's hearing

1. Equal Citizenship lets the healer testify. Licensed Practice makes the missing licence relevant. Community Custodians lets the village establish whether it authorized the gathering.
2. With a Civil Code, the player can recognize an emergency exception for future cases. With customary mediation, the village can accept restitution without establishing a national rule. An independent court can reject a minister's proposed verdict.
3. If only a permit offence is established, Treason Only rules out a capital sentence. During a moratorium the case can be reviewed. No scripted execution or character loss follows from a generic law.
4. A later epidemic checks the precedent. Protected healers volunteer openly. A government that broke its promise must negotiate assurances or rely on its own institutions.

### Freedom without a field

1. A province abolishes slavery. Estate holders present contracts that bind the next generation to inherited debts. The emancipation decision remains final.
2. Freehold owners can contest titles in court. A village with commons can vote to grant households use rights. Chartered estates can seek compensation for improvements, without receiving a claim over people.
3. The government can fund hearings, protect tenancy during the dispute or negotiate access to common land. A later harvest checks whether families secured a livelihood. A former licensing state faces petitions about its past conduct even after abolition.
4. Preserve the existing transition penalties. The new dispute concerns land and enforceable rights. Do not award the emancipation manpower bonus twice.

### The apothecary and the council

1. A shortage puts a licensed dispensary in conflict with a state monopoly. Under Apothecaries Only, an emergency permit can supply clinics. Under Prohibition, a medical exemption needs a public ruling.
2. Open Examinations lets a qualified outsider apply to supervise distribution. Patronage gives the appointment to a sponsor's nominee. Mage Status determines whether a mage may hold the office.
3. Public Speech determines whether an inquiry is open. A public promise of equal access can be tested at the next shortage. Shimmer-specific options require actual national access and their own content. A generic law grants no resource, factory, technology or doctrine.

## Costs and safeguards for a first test

- **Routine regulation** costs a proposed 75 political power and takes 30 days. Examples include dispensary permits and local ritual licensing.
- **Institutional reform** costs a proposed 150 political power and takes 90 days. A court reform or land settlement needs a named supporter and a credible source of opposition. Show both before commitment.
- **Foundational settlements** such as emancipation, equal citizenship after persecution and abolition of capital punishment use legislation or a national route. A completed focus or bill installs the result once, with no second purchase. An emergency decree can expire without repealing a permanent right.
- **Existing national systems take priority.** Use the enacted law as a readable record where another system already decides the outcome. Preserve the existing costs and timing. Never infer a country's practices from region or government type alone. Unknown starts require a neutral local settlement until reviewed.
- **Contradictions need a response.** If courts lose their religious authority, resolve pending appeals before transferring jurisdiction. If an estate disappears, convert outstanding tenure disputes. A new office law must explain remaining exclusions. Reject impossible combinations before charging the player.
- **AI and multiplayer.** Check conditions on adoption, national transitions and relevant events. Avoid recurring country or state scans. The AI should reserve political power for existing legislation and avoid oscillating between mutually exclusive settlements.

## Existing dependencies and migration risks

| Live source | Constraint |
|---|---|
| `common/decisions/DEM.txt`, Quarior `common/on_actions/DEM_on_actions.txt`, `common/national_focus/DEM.txt` | Mageseeker influence has decisions, thresholds and focus consumers. Keep enforcement power separate from legal status. A low-influence institution does not automatically grant equal citizenship. |
| `common/decisions/SHU_slavery_laws.txt`, `common/ideas/SHU_labour_trade.txt`, `common/on_actions/SHU_labour_trade.txt`, `events/SHU_witness_events.txt` | Preserve protection, optional licensing, rights, Sun Service and emancipation. Record the settlement without duplicating effects. The five stages still occupy trade. Moving them also requires preserving the 25% export share, startup recovery and emancipation's trade handoff. |
| `common/scripted_effects/SHU_lawless_slavery.txt` | Xerath's abolition effect is guarded and triggers a power vacuum. A generic picker must never bypass it or trigger it twice. |
| `history/countries/GES - EasternSai.txt`, `GWS - WesternSai.txt`, `common/decisions/categories/SHU_lawless_slavery.txt` | Both histories grant `SHU_slaver_state`. The standard non-Shuriman abolition decision requires `Lawless_slavery`. Verify effective startup grants and provide a reachable exit before requiring all countries to use that decision. |
| `common/decisions/SHU_lawless_slavery.txt`, `common/scripted_triggers/rt_policy_triggers.txt` | Shakkal swaps the initial spirit for `SHK_slave_profiteers` and later `SHK_abhorrent_slave_empire`. The current generic labour guard checks neither successor. Include those stages in eligibility tests before expanding labour choices. |
| `common/decisions/TAR_dec.txt`, `common/on_actions/rt_land_doctrine_on_actions.txt`, `common/technologies/rt_land_doctrine_specializations.txt` | Preserve Targon's existing religious struggle. Treat Zaun's Shimmer doctrine visibility as a separate question from civilian regulation. |

**First prototype after approval:** Courts, Mage Status and Magical Practice, with the healer's hearing as the test. Verify that changing one law changes the options for the correct reason, that saving during a hearing preserves it and that national routes retain control. This example hearing has not been implemented.
