# Who can bind the realm?

12 December 2026 · Law design for the 990 start. Recommendations only. No campaign files changed. The existing [law guide](<Runeterra National Laws - 990.md>) documents the playable panel.

## One new row, six questions

Preserve War Council first. Place **Realm & Succession** immediately below it. The [current rows](../common/idea_tags/00_idea.txt) already give us administration, council authority, social order, land tenure, faith, ritual, shrine access, courts, service and officer selection. Use those slots for the substance of local government.

| Slot | Example answers | What the player can change |
|---|---|---|
| Political community | City-state, territorial realm, league of communities, empire, dispersed resistance | Founding, federation, collapse or restoration changes whose consent is needed. A country is the common game object. State count alone never changes its constitution. |
| Sovereignty | Independent, associated, tributary, chartered dependency, directly governed colony | Reflect the actual relationship and charter. A subject kingdom can retain a crown. An annexed colonial province is governed locally and cannot choose national laws. |
| Head of state | Crown, elected magistrate, ruling council, priesthood, commissioned protector, emergency command | Show who can make a binding decision. Read the ruling route. A royalist party alone does not establish a particular sovereign. |
| Succession | Hereditary claim, confirmation by houses, council selection, religious investiture, named deputy, emergency regency | Governs vacancies, disputed accessions and recognition. A prepared heir may still need ratification. |
| Public appointments | Kin preference, house nomination, patronage, competitive examination, field distinction, mixed commission | Sets who may nominate and who confirms civil officials. Hereditary succession and merit appointments can coexist. Keep officer selection separate. |
| Rival governments | Recognition by treaty, conditional recognition, dynastic solidarity, asylum for exiles, refusal to recognise, support for claimants | Apply to a specific foreign government or claimant with visible diplomatic consequences. Do not equate religious difference with automatic war. |

**Royal privileges** belong under Social Order. Use Household Immunities, Privileges Subject to Review or One Civil Code. **Nepotism** should be a choice with a beneficiary and a cost. A relative may fill a vacancy immediately but owe loyalty to the sponsor. An open examination takes longer and can bring in outsiders. A nominated candidate confirmed on merit is a legitimate middle path. No new appointments or character changes are implied.

## Local religion and cores

Give Faith the national answer to “What may people practise in public?” Give communities their own customs, which can survive suppression, conquest and a change of government. Show the founding tradition by name in the national slot, with a tooltip listing distinct local obligations. Use a state decision only where an actual dispute exists.

| Evidence | Rule |
|---|---|
| Owned, controlled home core and a documented community | Recognise its custom at the start. Give the country its named law and obligations once. |
| Shared core or overlapping communities | Preserve each documented practice. Apply a local compact or dispute. Count the state once for costs. |
| Occupation or a claim without control | Keep the local custom. Suspend collection, appointments and shrine access that require control. No benefit for a paper claim. |
| New core, conquest, secession or release | Change jurisdiction and review access. Conversion requires a separate event with consequences. A newly independent subject keeps its own institutions. |
| Missing evidence | Use Local Observances. A party percentage, character portrait or state name cannot establish a census. |

Three counterexamples from the [installed Quarior histories](<E:/SteamLibrary/steamapps/workshop/content/394360/3297129305/history/states>) overlaid with [local states](../history/states) illustrate the risk. These are file observations before events and runtime changes.

* DEM owns 210–234. Eleven of those states carry MRE cores in place of DEM cores, including 216. The dominance focus can add DEM cores. That political action is not evidence that eleven districts converted.
* VOI owns 91–98. All eight carry both ICA and VOI cores. A shared claim cannot decide whether a survivor worships the Void.
* TAR owns 148–158. State 158 also has a MAR core. TAR has further cores in 116, 117, 119 and 121. A Marai claim does not identify every resident, and a distant claim grants no immediate temple levy.

Use authored state records only when a source establishes the community. Recheck affected states on a transfer or settlement. Avoid a monthly world scan or a faith bonus multiplied by every core.

## Demacia — who can rule in the king’s name?

[History](<../history/countries/DEM - Demacia.txt>) starts royalist with limited conscription, petricite_kingdom and growing_mage_support. [Jarvan IV](https://universe.leagueoflegends.com/en_US/story/champion/jarvaniv/) establishes a dynastic heir. The [Demacia account](https://wiki.leagueoflegends.com/en-us/Demacia) describes the houses’ role in succession. Use the institution in 990 without bringing the later death forward.

| Proposed law | Consequence |
|---|---|
| Kingdom of Demacia · Lightshield Crown | The king governs with the High Council. Give the houses a confirmation hearing during a disputed succession. A regency is temporary and cannot name itself hereditary by spending PP. |
| House Nomination and Crown Review | Family connections open doors. Royal commissions can reward service outside the great houses. [Fiora](https://universe.leagueoflegends.com/en_US/story/champion/fiora/) shows how marriage, honour and status intersect. Kinship is no proof an official is corrupt. |
| Great Estates and Village Holdings | Preserve existing household claims when a lord falls. A wartime levy can take provisions without transferring title. [Garen](https://universe.leagueoflegends.com/en_US/story/champion/garen/) establishes family estates. [Quinn](https://universe.leagueoflegends.com/en_US/story/champion/quinn/) supports a rural livelihood. Universal serfdom is unproven. |
| The Winged Protector | Public reverence and civic oaths. A proposed Veiled Petitions law allows private pleas for mercy. [Kayle](https://universe.leagueoflegends.com/en_US/story/champion/kayle/) and [Morgana](https://universe.leagueoflegends.com/en_US/story/champion/morgana/) explain the unequal memory of the sisters. No automatic celestial intervention. |
| Dealing with the Rebel Council | Refuse recognition, recognise a negotiating delegation or guarantee a settlement. A ceasefire need not concede independence or settle mage rights. |

**Lock checks.** [The focus tree](../common/national_focus/DEM.txt) sets preparedPrince, while [the succession events](../events/Demacia.txt) can displace the royal family. Check the actual incumbent, vacancy and surviving claimant. DEM_matters_of_the_high_council grants political power. It is insufficient proof of constitutional reform. DEM_hand_over_the_reigns can bypass when the prince is absent.

The [generic magic trigger](../common/scripted_triggers/rt_policy_triggers.txt) currently excludes original DEM permanently. Keep ordinary reform blocked under the Order. Read freeEffectsMageseeker as the explicit release, including [MRE outcomes](../common/national_focus/MRE.txt). That opens the question of civilian regulation. It does not automatically enact equality. Neither aNewDemacia, a low influence reading nor an exceptional recruit settles it. Keep petricite_kingdom separate from the legal authority of the Order.

**First case.** A noble heir and the daughter of a village healer both claim a vacated district office. House nomination resolves the appointment quickly. A public hearing costs time and may expose an unlawful confiscation. The succession to the throne is unaffected.

## Icathia — can the survivors bind a future kingdom?

[Jax](https://universe.leagueoflegends.com/en_US/story/champion/jax/) remembers the Mage King and the Kohari. [Zilean](https://universe.leagueoflegends.com/en_US/story/champion/zilean/) establishes a later autonomous satrapy and a governing council of scholars and lawmakers. That history supports competing claims to legitimacy. It does not establish hereditary transmission of magical skill or one faith for modern survivors.

* **Opening:** [VOI history](<../history/countries/VOI - Void.txt>) begins amid abandonment. Show authority in dispute until Resist or Embrace. Keep [Hybrid and Purist](<Icathian Resistance and the Two Creeds.md>) inside the Resistance. Use the [side checks](../common/scripted_triggers/rt_national_law_triggers.txt) on both sides of the civil war.
* **Resistance:** Provisional Refuge Councils → Grand Wizard Council or a restored crown under an agreed charter. Use VOI_grand_wizard_council_idea to recognise the council. A crown may coexist with it. VOI_Mage_King grants political power, stability and research. It does not enthrone anyone. [Restoration](../common/national_focus/void_focus.txt) changes the cosmetic identity and conditionally changes the ruling party. Read the outcome and distinguish the separate ICA tag.
* **Appointments and royalty:** Offer Council Examination after the law university, Kohari Service for guard commissions, or a contested dynastic claim if an actual claimant exists. The Axamuk ritual alone proves neither parentage nor resurrection. Both supremacy branches grant ascendant_supremacy. That spirit cannot identify the branch by itself.
* **Land:** While VOI_abandonment persists, prohibit irreversible grants of abandoned homes. After settlement opens, use provisional leases, a register of returning households or permanent grants following adjudication. A cleared road is no proof the original owners died.
* **Religion:** Keep household observances undetermined. Offer a public Vigil of the Lost as an original civic rite. The Last Lamp is a Purist obligation. The Hybrid witness rule protects altered survivors. Neither defines the faith of everyone in the ruins.
* **Embrace:** The mortal cult can establish public rites after VOI_Void_Rituals and its corresponding spirit. [Malzahar](https://universe.leagueoflegends.com/en_US/story/champion/malzahar/) and [Bel’Veth](https://universe.leagueoflegends.com/en_US/story/champion/belveth/) support different purposes. No automatic universal Void religion.
* **Foreign authority:** Refuse restored Shuriman jurisdiction, negotiate equal recognition, or consider autonomy only through a real settlement. A royalist Icathia can oppose a royalist neighbour.

**Lock checks.** The current Hybrid Accord and Standing for the Changed occupy the very slots that [generic mage service](../common/ideas/rt_policy_institutions.txt) checks for another law. Add a specific Voluntary Breach Service option requiring both Hybrid laws. Never make exposure a professional qualification. The Purist vow prohibits drawing power from a breach. It need not exclude an exposed person from civilian protection.

**First case.** A family returns to a house a relief column granted to settlers. A register delays construction while the council hears the claim. A permanent grant settles the dispute quickly but can cost the next expedition a local guide.

## Targon — who may speak for the mountain?

[History](<../history/countries/TAR - Targon.txt>) gives the theocratic government a Solari advantage. The [live tree](../common/national_focus/targon_focus.txt) and [commission checks](../common/scripted_triggers/TAR_00_unified_triggers.txt) govern the later mandates. [Leona](https://universe.leagueoflegends.com/en_US/story/champion/leona/), [Diana](https://universe.leagueoflegends.com/en_US/story/champion/diana/) and [Aphelios](https://universe.leagueoflegends.com/en_US/story/champion/aphelios/) establish the strength of the solar establishment and the survival of concealed lunar worship. Rakkor describes a people. It cannot be counted as a third, mutually exclusive religion.

| Proposed law | Consequence |
|---|---|
| The Summit Commission | A commission grants bounded authority. Its holder may speak for a mandate but cannot make it a family inheritance. An Aspect host does not automatically acquire village consent. |
| Temple Nomination, Village Witness or Merit in Service | Who endorses a candidate matters. A keeper can administer a shrine without gaining the right to levy troops. |
| Solar Establishment and Hidden Lunar Rites | The opening recognises unequal public standing. Later distinguish tolerated private worship, guaranteed shrines, public lunar recognition, a negotiated accord or renewed repression. |
| Hearth Terraces and Shared Passes | Separate village holdings, temple stewardship and rights of passage. A pilgrimage tax charges for access. It cannot transfer title to the farms below. |
| Recognition of Earthly Rule | A mortal mandate can preserve shrine protections. A religious government can recognise an external secular authority without accepting its theology. |

**Lock checks.** A generic theocracy can currently buy [Enforced Orthodoxy](../common/ideas/rt_policy_cultural.txt) after State Patronage. Replace that shortcut on TAR. Read [the actual concessions](../events/TAR_unified_events.txt) and [the tolerance choice](../events/Targon_events.txt). TAR_purist_tolerance_agreed, TAR_pledge_worship_kept, TAR_shrines_guaranteed, TAR_accord_ratified and TAR_moon_recognized have different scopes. Block only actions that violate the particular promise. An active but unfulfilled pledge must still be deliverable or explicitly breached. Neither a balance shift nor completion of the hearing is a signed settlement.

The [existing charters](../common/decisions/TAR_dec.txt) cost 40 PP for 180 days. Temple Forge Levy, Hidden Observatory Network and Pass Company Muster keep their own diplomatic links. Use TAR_reopen_charter and the 90-day TAR_charter_review to change course. Do not copy their modifiers or permanently bind worship to an expiring economic charter. A pledge of troops does not by itself recognise lunar worship.

**First case.** A solar prefect demands the keys to a shrine whose access was guaranteed. Protect the guarantee, call a hearing, or knowingly breach it through the existing crisis route where available. Victory in a battle cannot quietly void the pledge.

## What a locked law should say

Show the current rule, who can amend it and the exact way forward. Hide options only when the institution cannot exist for that country. Block both a contradictory replacement and a reset to the neutral default. Recheck on enactment, regime change, civil war, treaty expiry and restoration. Do not automatically replay rewards when reconciling saves.

| Example message | What unlocks it |
|---|---|
| “The Order still controls mage registration.” | Resolve the Mageseeker struggle or the relevant rebel settlement. |
| “This household may still return.” | End abandonment and settle the title claim. |
| “The watch still relies on Breach Guides.” | Retire the dependent law before repealing its accord. |
| “The summit guaranteed access to this shrine.” | Use a lawful review or a scripted breach with consequences. |
| “The charter is under review.” | Let the existing review period expire. |

A restriction needs a reachable exit unless it expresses a permanent route commitment. Prefer a named settlement over a broad ideology. The [ideology definitions](../common/ideologies/000_runeterra-azir-00_ideologies.txt) place Solari, Lunari and Rakkor labels in different groups, while royalist includes several political traditions. Do not let an ideology change alone rewrite local customs.

## Scope of review

Static review of relevant history, state files, idea groups, focus rewards, decisions, events, scripted conditions, English text and the regional design notes. The [Demacia](Lore/Demacia/README.md) and [Icathia](Lore/Icathia/README.md) story inventories are unpopulated. The [Targon government notes](<Lore/Targon/Government and the southern continent.md>) and [completion audit](<Targon Completion Audit.md>) help distinguish live content from earlier drafts. No exhaustive archive, save or native gameplay claim is made. Suggested hearings, titles and prices are game design proposals.

Earlier discussion pointers include [Icathia’s opening](codex://threads/01a1aecd-419c-7b83-b8e5-e855a99f3e42) on keeping the two opening sides and [Targon focus extraction](codex://threads/01a26739-df9d-7651-be8f-020d5bb41103) on distinguishing the earlier unified draft. The local scripts take priority for what happens today.
