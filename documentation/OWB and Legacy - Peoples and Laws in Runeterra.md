# Who belongs, who serves, and who remembers?

12 December 2026 · Static comparison of OWB 5.1.13, Enclave Reborn Legacy 3718086118 and the local Azir checkout. The recommendations below are design proposals. The [ten-row preview](<Freljord Law Council.html>) is separate from the live seven-row panel.

## What OWB actually puts on screen

[OWB category definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/idea_tags/00_idea.txt>) · [Azir category definitions](../common/idea_tags/00_idea.txt) · [Earlier Legacy sample and counts](<Enclave Reborn Legacy - Law Samples.md>)

OWB uses five visible rows of six. Only twelve slots are policy laws. The other eighteen cover staff, advisers and production appointments. National spirits and hidden ideas have other jobs. The army, navy and air spirit categories explicitly disable the politics tab.

| OWB row | Six positions in display order | Where Azir puts that decision today |
|---|---|---|
| Military Staff | Army chief, navy chief, air chief, high command ×2, theorist | Last row with three high command seats. Theorist in Research & Production. Move staff first as War Council while preserving appointment IDs. |
| Military Policies | Mobilisation, outsiders, “undesirables”, mutants, officer training, army training | Mobilisation, recruitment, officer corps, training, war stance, supply. One recruitment slot must currently cover three different questions. |
| Economic Policies | Economy, trade, army wages, economic advisers ×3 | Economy, trade, labour, army pay, land, workshops. More economic rules, fewer people responsible for them. |
| Cultural Policies | Centralisation, drugs, press, cultural advisers ×3 | Administration and council in Government, substances in Civil Law, speech in Cultural Policies. Three general advisers in Government. |
| Production Policies | Engineering, construction ×2, vehicle, naval and aircraft restoration | Four manufacturers, an industrial concern and a theorist. Preserve these until each appointment has a replacement. |

Azir has **27 policy positions** across five policy-bearing rows, including three inherited systems and 24 custom groups. Civil Law already covers courts, sentencing, mage status, servitude, substances and rites. Culture already covers magical practice, faith, contact, social order, education and speech. The previous ten-row proposal would create more positions before demonstrating how each changes a campaign. Start by giving existing choices consequences.

### What changes within the same slot

* [Outsiders](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/ideas/gov_outsiders.txt>) uses non-core manpower modifiers of +4%, +8% and +12% for volunteers, auxiliaries and battalions. The latter two trade away 2 and 4 stability points. Non-core territory is a recruitment abstraction. It cannot identify a tribe.
* [Other recruitment](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/ideas/gov_undesirables.txt>) includes criminal records, separate and mixed battalions, and community-specific options. A mutant-led country can face the reverse question of admitting humans. The political majority matters. Never classify Vastaya or emancipated households as criminals.
* [Mobilisation](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/ideas/gov_manpower.txt>) distinguishes volunteer and funded militias, two-year and four-year service and indefinite service. [Army organisation](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/ideas/gov_military.txt>) separates officer selection from training the ranks.
* [Economy](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/ideas/gov_economic.txt>) includes scavenging, trade spheres and family stipends or pensions. [Culture](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/ideas/gov_cultural.txt>) gives tribes and settlers different forms of centralisation. The same six buttons can mean different things to different countries.

## What Legacy adds through the focus tree

The [Legacy tree](<E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline/common/national_focus/erb_nf.txt>) uses at least four distinct ways to connect policy and story. Its 87 dedicated definitions across twelve law slots include mutually exclusive and unused entries. They are not 87 simultaneous purchases.

| Mechanism | Verified sequence | Runeterra use |
|---|---|---|
| Unlock a purchase | [Outsiders, lines 27–86](<E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline/common/ideas/zzz_gov_outsiders.txt>) hides volunteers after enc_purity and requires enc_reform to buy them for 100 PP. Opposition affects the initial stability cost. The Purist alternative needs an owned Brotherhood core. | A treaty permits a subsequent paid recruitment decision. The community and agreement must actually exist. |
| Install a binding outcome | Tree lines 1597–1675 grant enc_mutant_law_ghoul and then swap it for enc_mutant_law_both. The second requires the first focus, excludes rejection and checks expulsion. The stability cost follows elite strength. | Ratification installs the settlement. Charge no second PP fee to acknowledge it. Let later law choices concern implementation. |
| Solve the same problem another way | Tree lines 6608–6620 install the robot alternative in the [same recruitment group](<E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline/common/ideas/zzz_enc_gov.txt>). | A government denied guides might pay for surveys and escorts. That does not grant access to restricted groves. |
| Change an institution outside the law panel | Tree lines 6647–6688 advance enc_slave_labour → enc_slave_labour_collars → enc_slave_labour_mutants. The last requires a capture flag or control of state 235. [The three effects](<E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline/common/ideas/zzz_enc_ideas.txt>) at 2427–2480 are national spirits with production, recruitment and political consequences. | Keep an economic disruption or power vacuum separate from the legal status of a person. Avoid copying production bonuses as the whole story. |
| Let a law unlock a focus and affect the ending | Tree lines 2195–2216 require ENC_free_press, then replace it with ENC_free_press_2. The [epilogue](<E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline/events/enc_events_epilogue.txt>) checks both at 90–101. | Preserve past licensing or treaty breaches even when the current government has since changed the law. |

## Read the supplied species chart as a list of questions

The screenshot mixes peoples, inherited identities, supernatural conditions, exceptional beings and nested categories. It gives no population counts, territory, loyalty or legal status in 990. A celestial dragon appears twice. A yordle falls under Spirit. A Darkin falls under Ascended. None should count twice.

| Entries from the chart | Ask first | Appropriate treatment |
|---|---|---|
| Humans, Vastaya, minotaurs, trolls, yetis, yordles and other established communities | Is there a resident community, a visiting individual or a separate polity? | Civil protection, local jurisdiction, treaty, voluntary service and office eligibility can differ. |
| Ascended, Baccai, Darkin, God-Warriors, Aspect hosts, undead | What happened to this person, and who has authority over them? | Individual recognition, sanctuary, command, custody or an exceptional event as the story warrants. No automatic racial manpower pool. |
| Brackern, dragons, golems, spirits and celestial beings | Is this a speaking party, a guardian, an artifact dispute or an individual encounter? | Negotiate with an established party. Do not equate custody of an object with ownership of a person. |
| Voidborn, Watchers, ancient Titans and Vastayashai’rei | Does the campaign establish a specific actor capable of agreement? | Use the actual encounter or route. Preserve Icathia’s hybrid and purist distinction. An ancient lineage does not establish a modern electorate. |
| The chart’s “lesser” list, from Chireans to poros | Is a community, individual or creature documented locally? | Do not derive diminished rights from the heading. Investigate the particular case before creating law or recruitment content. |

**Key test:** An emancipated human and a free Kiilash hunter may have exactly the same right to refuse a contract. The hunter may also have treaty rights over a hunting range. Neither fact determines eligibility to hold a magical office. Track community, legal freedom, magical aptitude and military obligation separately.

## Vastaya and the land

The [Vastaya overview](https://wiki.leagueoflegends.com/en-us/Vastaya) distinguishes the ancient lineage and later tribes. [Xayah](https://universe.leagueoflegends.com/en_US/story/champion/xayah/) describes Lhotlan loss of land and broken agreements. [Rakan](https://universe.leagueoflegends.com/en_US/story/champion/rakan/) explains why settlements restrict wild magic and why the tribes negotiate for its flow. Civil equality can coexist with the destruction of a community’s habitat. That is the missing policy question.

| Community | Proposed local decision | What consent buys |
|---|---|---|
| Lhotlan and other affected Ionian signatories | Divert a road, agree on guarded passage or breach the grove boundary | Guides on named roads or sanctuary patrols. A road agreement grants neither unrestricted building nor conscription. |
| [Shimon](https://universe.leagueoflegends.com/en_US/story/champion/monkeyking/) | Recognise a forest community’s authority over entry and training | An individual can seek a teacher without binding the entire community to service. |
| [Kiilash](https://universe.leagueoflegends.com/en_US/story/champion/rengar/) of Shurima | Negotiate hunting grounds and paid escorts when contact is established | A specific contract for scouts. Their hunting tradition is no evidence they participate in slave raids. |
| [Marai](https://universe.leagueoflegends.com/en_US/story/champion/nami/) | Protect the shore meeting and pearl–moonstone exchange | Access for a particular mission. A general export law must never sell the community’s protection. |
| [Aurora’s Freljordian community](https://universe.leagueoflegends.com/en_US/story/champion/aurora/) | Decide shrine access and whether to accept mediation | One intermediary’s unusual perception cannot be assigned to every member of her people. |

The remaining names in the supplied Vastaya row are leads for local research. Do not infer a 990 settlement from a subspecies list. In particular, Xayah’s biography uses *juloah* for ambassadors. Reconcile that usage before treating the chart entry as a separate negotiating state.

**Existing Ionia route.** [ION_ratify_vastayan_covenant](../common/national_focus/ION_provincial_990.txt) requires the council, ownership and control of state 77 and the groves agreement. It excludes three other constitutions. [ionia_constitution.5](../events/ION_constitution.txt) records treaty roads or sanctuary guards. ION_an_assembly_at_the_grove already reads that distinction for infrastructure in 77 or 20 army experience. ION_a_covenant_among_peers marks the lasting settlement.

**Proposed extension.** Show the existing outcome under Peoples & Rights. When a later construction project crosses protected ground, let signatories request a reroute, negotiate a corridor or face a breach. Suspend only the affected cooperation on breach. Let restitution restore it. Do not rerun the focus rewards or give all Vastaya a single opinion.

## Slavery in the Shuriman deserts

**Published history.** [Azir](https://universe.leagueoflegends.com/en_US/story/champion/azir/) and [Xerath](https://universe.leagueoflegends.com/en_US/story/champion/xerath/) establish ancient enslavement, denial of names, personal service, a promise of freedom and the emancipation proclamation before the catastrophe. [Taliyah’s story](https://universe.leagueoflegends.com/en_US/story/taliyah-color-story/) records fear of renewed enslavement as a rumour. That fear is credible political evidence. It does not prove a restored emperor has issued such an order.

**Authored 990 opening.** [Country histories](../history/countries) give SHU both Lawless_slavery and SHU_trade_lawless. XER, WRL and RAI have Lawless_slavery. JKL has both Lawless_slavery and SHU_slaver_state. SHK, GES and GWS have SHU_slaver_state. These are distinct starting conditions. They establish active slavers in this campaign. They do not identify every desert community as a participant.

| Authority | Existing sequence | What the law panel should tell the player |
|---|---|---|
| Restored Shurima | [SHU_question_of_slavery](../common/national_focus/shurima_focus.txt) opens [legislation](../common/decisions/SHU_slavery_laws.txt). Child protection precedes either licensing or rights. Licensing can later be revoked through rights. Rights → Sun Service → enforced emancipation, limited exports and a 120-day transition. | Show the current settlement and the next legal step. Licensing opens SHU_limits_of_freedom. Rights or emancipation opens SHU_freedom_under_law. Do not let a generic PP purchase skip either branch. |
| Xerath’s Order | Focus and decree share [one guarded abolition effect](../common/scripted_effects/SHU_lawless_slavery.txt). It removes slavery and creates a power vacuum. [Decisions](../common/decisions/SHU_lawless_slavery.txt) cover estate seizure, enlistment and magistrates. Enlistment already gives 4,000 manpower. | Preserve abolition. [Hear the Freed Households](../common/ideas/rt_national_laws_shurima.txt) requires the conclave and abolition. It addresses debt claims. A hearing must never require enlistment. Let Baccai disorder complicate enforcement as a separate proposed consequence. |
| Shakkal | Existing SHK chain moves from a slaver state through profiteers to an entrenched slave empire. | Escalation should provoke responses from neighbours and escaped households. Neither species nor a generic trade slider determines complicity. |
| Other desert governments | The generic outlaw decision requires Lawless_slavery and stability above 30%, with exclusions. It removes both starting ideas if present and applies 270 days of unrest. | Check GES and GWS before claiming universal access. The slaver-state idea alone does not open this decision. Confirm a separate exit or flag an unresolved route. |

**The current slot conflict.** The five [SHU trade states](../common/ideas/SHU_labour_trade.txt) are deliberately locked. [Generic trade visibility](../common/scripted_triggers/rt_generic_law_triggers.txt) and [startup restoration](../common/on_actions/SHU_labour_trade.txt) depend on them. [Civil Law](../common/ideas/rt_policy_civil.txt) separately offers a customary default and later indenture or exit rights. The player can thus see a generic civil label while the binding settlement appears under Trade. First make the existing settlement legible in the civil tooltip. Only move it after mapping the history, decisions, startup restoration, modifiers, AI and saves together. Avoid two independently purchasable versions.

### Proposed event — The seal on the caravan papers

At a well, a family recognises the state seal on the licence used to take them. The patrol captain says the document is no longer valid. The family asks who signed it and where their relatives went.

1. **Never licensed.** A caravan presents a forged seal. Investigate the officials who accepted it and protect witnesses. This branch requires affirmative evidence of a clean record.
2. **Still licensed.** Enforce the charter or suspend the caravan pending a hearing. Merchants and the affected settlement respond differently. Do not silently enact empire-wide emancipation in a local event.
3. **Formerly licensed.** Publish the register and pay for restitution, or defend the earlier administration and face distrust at the next request for guides. Emancipation remains in force either way.
4. **Unknown record in an older save.** Allow a records inquiry without presuming guilt or innocence.

Record prior licensing when the legislation actually finishes. SHU_pass_slave_rights_act removes the current licence and its associated measures. [Existing labour events](../events/SHU_labour_terms.txt) check current licensing. Keep their immediate effects intact. Record the affected settlement’s response separately from the national record. A former subject may remember harm after independence. Its next escort agreement should require its own consent.

## Recommended six-slot changes to the preview

| Row | Six slots | Why this changes play |
|---|---|---|
| War Council | Army · Navy · Air · High Command ×3 | Move existing appointments first. Cultural replacements remain undecided. |
| Peoples & Rights | Civic standing · Local jurisdiction · Treaty rights · Land and passage · Slavery and emancipation · Terms of service | Protect a community’s territory independently of citizenship. Enforce freedom independently of wages. |
| Army Recruitment | Muster · Local service · Foreign volunteers · Subject contingents · Mage service · Officer selection | Differentiate a resident, a free volunteer and a contingent owed under a political agreement. Army pay stays in Economy. |
| Magic Laws | Mage status · Practice · Teaching · Wild magic · Artifact custody · Forbidden arts | Regulating a practitioner and preserving a community’s source of magic become separate decisions. |
| Economy & Trade | Economy · Trade · Labour and hiring · Army pay · Land tenure · Workshops | Separate the law governing freedom from the cost of hiring a free worker. Keep land title distinct from passage rights. |

Use the existing civil, religious, military and production fields for the remaining decisions. These are changes to the earlier proposal, not a simultaneous increase in live rows. Make a unique law replace its generic counterpart within a slot. Put temporary results in spirits and local consent in decisions. When a subject is released, stop future quotas without deleting the treaty record. Test both parties’ costs and ensure a pre-existing volunteer reward is paid once.

**First comparison to playtest if approved.** Follow Ionia through both covenant outcomes and Shurima through direct rights versus licensing followed by rights. In each pair, the player should see a different response from the affected community even if the final national law is identical. Validate the existing rewards, timed effects, save reload, AI and multiplayer separately. No gameplay or balance test was run for this study.
