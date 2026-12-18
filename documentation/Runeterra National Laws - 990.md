# National laws in the 990 campaign

12 December 2026 · Local implementation against c93be93 and shared changes. See [the comparison and lore sources](<OWB and Legacy - Peoples and Laws in Runeterra.md>) for the proposals behind this revision. Names, prices and effects are gameplay decisions. No character or appointment eligibility changed. The new SHU history marker distinguishes a complete register from an older save.

## Finding a law

Politics has **five rows of six**. War Council and Research & Production retain the original posts. The three advisers in Economic Policies remain general political advisers with their previous eligibility. The 15 directly selectable law groups keep the two-column picker.

| Row | Positions, left to right |
|---|---|
| War Council | Army, Navy, Air, three high command seats |
| Military Policies | Mobilisation, Local Recruitment, Subject Contingents, Mage Service, Officer Corps, Army Training |
| Economic Policies | Economy, Trade, Land Tenure, three political advisers |
| Government & Culture | Administration, Council Authority, Civic Standing, Slavery & Servitude, Magical Practice, Faith |
| Research & Production | Four manufacturers, an industrial concern, a theorist |

### Debug only · Decisions → Laws and Ordinances

The author has reserved direct law changes through this index for human players in debug mode for now. In a normal game the entire category stays hidden. The five Politics rows, existing laws, national decisions, focus rewards and settlement effects keep their usual rules. A law that depends on a hidden reform still requires it.

For comparison, check the same country in a normal game and with `-debug` (launcher option `-GameDebug`). Only the debug human should see [the category](../common/decisions/categories/rt_legislation.txt). The index builder generates its visibility rule alongside the decisions.

Choose a book and a topic. Hover to see the current law. Reading and returning are free. The six books cover 30 additional law groups. Changes use the original law prices and national requirements. A binding settlement is read-only and its own legislation remains authoritative. AI does not navigate the index.

| Book | Subjects |
|---|---|
| Rights and Justice | Emancipation status, local jurisdiction, courts, sentencing, public order |
| Treaties and Custom | Treaty rights, foreign contact, social order, substances, speech |
| Military Service | Foreign volunteers, service term, reserves, war stance, equipment |
| Provisioning and Work | Labour, army wages, workshops, supply, education |
| Arcane Affairs | Mage status, arcane teaching, wild magic, artifacts, forbidden arts |
| Religious Practice | Rituals, spiritual leaders, sacred sites, burials, shrines |

**Frostguard debug check.** Select Keepers of the Three Sisters under Faith. In Religious Practice open Rituals and inspect Vigil of the Deep Seal before and after the Frostguard oath focus. Repealing the Keepers while the Vigil is active must remain blocked. Return to Rituals and restore the previous custom before trying again. Verify the back buttons, displayed cost and a save reload.

**Cross-row checks.** Seasonal Service opens One per Hearth. Career Service and a paid host require a payroll. Public Granaries in supply opens the corresponding economy. Guild Charters opens Workshop Contracts. Open Exchanges enables Scholars’ Exchange. These are enactment checks. Changing the prerequisite later does not automatically undo a purchase.

**National settlements.** SHU legislation drives the locked status without surrendering the existing trade progression. Follow the caravan hearing through the rights act and the later response from the guides. Compare a never-licensed fresh game with repeal after licensing. An older unknown record prompts an inquiry. XER shares the guarded abolition effect. SHK follows its market decisions. The two Sai states start with slaver status and have no generic abolition decision from that status alone.

**Ionia.** Ratifying the covenant sets the binding Treaty Roads or Sanctuary Guards settlement. After the assembly at the grove, open Decisions with the council seated and state 77 owned and controlled. Compare rerouting, negotiated access and direct cutting. A breach withdraws the corresponding cooperation and ends Protected Groves if active. Restitution restores only the cooperation and permits a fresh protection vote.

**Subject Contingents.** A current overlord may enact Volunteer Compact or Negotiated Quotas and open Decisions. Acceptance transfers 500 or 1,000 people for 25 PP. A counteroffer exchanges 20 support equipment for 10 PP. Refusal transfers nothing. Check independence and changed terms during the 45-day response period. The cooldown is 180 days per subject. Neither non-core population nor tribal membership establishes a subject.

## National law chains

**The first law in each line costs 100 PP.** Each dependent law costs 75 PP and appears in its own slot. Adopt the first to unlock the others. Repeal the dependent laws before replacing their parent. A law can be visible but unavailable when a focus or reform is still needed. The three ordinary thrall laws are alternatives, described separately below. The visible numbers in the picker are the authoritative gameplay effects.

| Country or route | First law and slot | Dependent law | Dependent law |
|---|---|---|---|
| Icathian Resistance, Hybrid | Hybrid · The Second Skin Accord (magic) | Standing for the Changed (mage status) | Breach Guides (army supply) |
| Icathian Resistance, Purist | Purist · The Unbroken Seal (magic) | Keepers of the Last Lamp (Rituals) | Archive of the First Breach (education) |
| The Void | Chorus of the Rupture (Rituals) | Tithe of Living Memory (magic) | First Claim of the Brood (army supply) |
| Xerath's Order | Conclave of the Unbound (magic) | The Open Examination (social order) | Hear the Freed Households (Slavery & Servitude) |
| Renekton's Enclave | Council of the Surviving Standards (council authority) | The Water Truce (courts) | Sanctuary at the Cisterns (land tenure) |
| Ursine | The Thousand-Pierced Oath (Rituals) | No Masters of the Shrines (faith) | The Unfenced Hunt (land tenure) |
| Aurma | Courts of the Returning Tide (courts) | The Common Chart House (education) | Berths for the Winter Fleet (Workshop Organization) |
| Frostguard | Keepers of the Three Sisters (faith) | The Sealed Chronicle (public speech) | Vigil of the Deep Seal (Rituals) |
| Avarosans | Adoption Instead of Thrall-Taking (Slavery & Servitude) | A Voice for Every Hearth (council authority) | Winter Rights to the Harvest (land tenure) |
| Winter's Claw | The First Share Goes to the Hungry (social order) | Caches Along the Winter Roads (army supply) | Witnesses to the Death Knot (courts) |
| Demacian Mage Rebels | Sanctuary Without a Register (mage status) | Testimony from the Cells (courts) | Schools Beneath the Roads (education) |
| Frozen Thralls under the Frostguard | Custody of the Frozen Thralls (magic) | The Silent Watch (public order) | The Icebound Train (army supply) |
| Noxian Shurima | Two Seals at the Customs House (courts) | Appeals Against the Survey (land tenure) | Paid Billets in the Ports (army supply) |
| Noxian Ionia | The Three Settlement Rolls (administration) | Sanctuary Boundaries (Rituals) | The Coastal Repair Levy (Workshop Organization) |
| Crystal Scar | The Ferros Claim Register (land tenure) | A Hearing for Every Shaft (courts) | The Cutters’ Seal (Workshop Organization) |
| Undercity | Sump Dispensary Licences (Controlled Substances) | The Lift Toll Tribunal (courts) | Ventilation Before Expansion (Workshop Organization) |
| Mudtown under the Medarda Charter | The Charter Bench (courts) | Titles Above the Flood Line (land tenure) | The Delta Pilots’ School (education) |

## Thralls and Frozen Thralls

A living thrall has a subordinate place in a tribe. [The Freljord regional account](https://wiki.leagueoflegends.com/en-us/Universe%3AFreljord) describes people seeking a place as kin or thralls. [Riot's Ashe biography](https://universe.leagueoflegends.com/en_US/story/champion/ashe/) contrasts taking thralls with accepting scattered hearths as full members. These sources do not establish universal hereditary status, a uniform term of service or a separate sovereign nation. No ordinary thrall law starts active by assumption.

- Under **Peoples & Rights → Terms of Service**, WIN, URS and FRO can choose Taking Thralls in War, Thrall Service for a Winter or Abolish Thrall-Taking for 100 PP each. War is needed to institute captive service. Peace does not repeal the law. Winter service is a standing rule on the term of individual pledges, with no scheduled seasonal event. These options are player-directed. AVA instead has its own adoption law, which opens representation and harvest rights.
- [Frozen Thrall and Frostguard Thrall](https://wiki.leagueoflegends.com/en-us/LoR%3A04FR001T1) supply a separate card precedent for a magically bound troll. This is inspiration for the FRO route, not a claim that these laws existed in canon. **Magic Laws → Magical Practice → Custody of the Frozen Thralls** requires `FRO_the_price_of_the_seal`. Reinforce True Ice enables The Silent Watch under Public Order. Harvest True Ice enables The Icebound Train under Army Supply. The original focus fork makes those outcomes alternatives. These policies neither grant new units nor change seal integrity. Both remain compatible with abolishing human thrall-taking.

## Route checks

- **Icathia** follows [the two creeds](<Icathian Resistance and the Two Creeds.md>) within Resistance. `resisted_the_void` opens both entries in Magic. Selecting either hides the rival until the chosen law is repealed. Embrace instead opens the Void's Rituals entry. `VOI_primary_civil_war_side` permits dynamic sides. Both flags together, or neither, fail closed. An existing `VOI_hybrid_path` excludes Purist. These laws do not set that legacy flag, which also changes character content. The choice is a policy choice only. Both creeds are left to the player.
- **XER** uses the Order under mages before the handoff and the Enclave under chiefdom. Hear the Freed Households requires the actual `XER_slavery_abolished` result. It cannot perform abolition or remove the power vacuum. Existing slave market systems keep authority. The labour guard also recognizes both advanced Shakkal market spirits.
- **FRO, CRY and MRE** require `FRO_the_frostguard_oath`, `CRY_ferros_charter` and `MRE_aid_the_escape` respectively for their third national law. The Mage Rebels use MRE. Demacia keeps control of its own Mageseeker system.
- **Noxus** requires a current NOX subject. Bel'zhun (BLZ, NORTH_SHURIMA) holds the coastal role at opening. TRS and UZR share the set if active under NOX. NIO has separate settlement laws. No state ownership, garrison obligations or colonial burdens are overwritten.
- **Piltover** requires a current PLT subject. CRY and ZAU use their own sets. Mudtown additionally needs `MUD_medarda_charter`, granted by `MUD_mudtown.21` after acceptance. An offer, refusal, trade ties, or the Ixtal route cannot qualify on their own.
- **Transitions** use country-local effects on subject release, puppeting, changes of government and civil war end. Replacement checks the outgoing ID and restores that slot's neutral default. There is no monthly country scan. Availability, visibility and the cancellation setting supplement those hooks. Engine ordering still needs a fresh test.
- **AI** uses a reserve of more than 250 PP and the existing neutral law for most national choices. Icathian creed selection, ordinary thrall-taking policies and Frozen Thrall choices are player-controlled in this pass. No automatic AI commitment to these disputed policies was assumed.

## Evidence and limits

The [validator](../tools/validate_rt_policies.py) checks five visible rows, 42 custom law groups plus three inherited groups and 195 custom policy entries. The [index builder](../tools/build_rt_legislation.py) derives 120 paid alternatives, 12 binding records and 72 free navigation entries from the law sources. They are filtered by the open book and topic. Rebuild with `python -B tools/build_rt_legislation.py` after changing those sources and use `--check` to check for drift.

[Category order](../common/idea_tags/00_idea.txt) · [Decision index](../common/decisions/rt_legislation.txt) · [Regional badge inventory](<Runeterra law artwork.md>) · [Settlement effects](../common/scripted_effects/rt_settlements.txt)

Verify the off-panel defaults, PP deductions, replacement, AI purchases, old saves and multiplayer separately in game. Static checks do not prove the engine's treatment of ordinary law slots on a category with politics_tab disabled.
