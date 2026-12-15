# Ionia 990 · The Price of Peace

13 December 2026 · Campaign design for review · Eight political movements across five provincial governments and Noxian Ionia

**What did we promise when we fought together?** At Epool a ferryman agreed to carry the wounded for one winter. At the Placidium someone has copied his daughter's name onto a permanent service roll. In the Hills a road marked for the returning families runs through a sanctuary. Its keepers have a copy of an older promise.

Play the daughter, the veteran who needs her boats, or the people who can close the road. Six months later the same families will remember who kept their word.

This is an original campaign proposal. Existing focus IDs identify where a scene belongs. Titles in bold below describe proposed focuses, decisions or endings. All new effects, dates relative to play and political settlements are provisional. The opening offices, map and game files stay as they are.

## Choose a campaign

| I want to… | Start here | The decisive choice | What changes for the rest of play |
|---|---|---|---|
| [Preserve local independence](#1-the-provincial-traditionalists) | Shon-Xan or Karma's Compact | Who can pledge help next winter? | Local refusal or a funded mutual obligation |
| [Unite the resistance under civil law](#2-the-resistance) | Irelia at the Placidium | Who can dismiss a victorious commander? | Recallable delegates or an elected national executive |
| [Finish the Brotherhood's project](#3-the-navori-brotherhood) | Navori veterans and Shaito | Who owns the service rolls after victory? | National service by statute, compulsory rule or a patron's regime |
| [Entrust the country to Zed](#4-the-yánléi) | Navori's Order platform | Who can send the Order home? | Revocable protection or a Shadow executive |
| [Restore the Kinkou](#5-the-kinkou) | Shon-Xan and Zhyun | Who hears an appeal against the guardians? | Independent sanctuaries or public jurisdiction |
| [Lead or settle a Vastayan revolution](#6-the-vastayan-revolution) | Navori, with a second perspective in Shon-Xan | Who holds the keys and who governs? | Tribal sovereignty, a shared government, enforceable reform or resistance |
| [Build a new commercial power](#7-the-enterprising-classes) | Zhyun, Houhjo or Navori | Who can inspect the contracts? | Public guilds or private concessions |
| [Make peace across the occupation line](#8-the-reconciliation-movement) | Bahrl or Noxian Ionia | How much can families secure before a border settlement? | Protected visits or a contested civil settlement |

## How the tree works

Three questions recur. **Who governs here?** **Which promises bind them?** **Which other governments join?** A player can answer each differently. A nationalist assembly can return land. A revolutionary government can stay out of a league. A province can help defend its neighbours and still reject a merger.

1. **Government.** Keep Navori's four mutually exclusive ratifications under `ION_terms_of_union`. Karma chairs the Compact, Irelia the Assembly, Shaito the Mandate and Xayah the Covenant. Other provincial governments use their own trees. Zed's commission operates inside the Mandate. The commercial and reconciliation movements are proposed coalitions of interests. Neither has a canonical party headquarters.
2. **Policy.** Each chapter begins with an existing hearing or focus. Offer two or three short commitments. Only choices over the same power exclude one another. A choice to protect witnesses never prevents the player from opening a market. The chapters below can reuse existing nodes as entry points and add a decision beneath them instead of duplicating a scene.
3. **Territory.** A compact governs its signatories. A league makes joint projects possible. Federation shares institutions. A merger ends a country's independence. The settlement screen must name the surviving tag before anyone accepts. Occupation and conquest confer no signatures.

**Reading the branches.** Arrows mean successive focuses. A fork marked **choose one** closes its siblings for that campaign. Decisions in between are actions the player takes on the map or in a hearing. Proposed durations are 21 days for a hearing, 35 for a commitment and 49 for an institutional settlement unless specified. Existing durations stand. PP means political power. Stability changes below are percentage points. All illustrative modifiers replace earlier stages of the same reward.

**What the player sees before clicking.** Show the affected place, person answering, cost, right being surrendered, rival focus being closed and fallback on refusal. On a contested focus, completion earns the right to make an offer. The reward for acceptance appears separately. Use the existing Balance proposal for public attitudes if adopted. Count actual agreements, appointments and breaches for eligibility. No additional influence bars are needed.

## 1. The provincial traditionalists

**Darha's dilemma.** A village refused the watch. Now its ferry is bringing families fleeing the coast. At the Lasting Altar, Darha remembers the voices she lost when she intervened against Noxus. A Shon-Xan elder asks whether help today gives the Placidium a claim on their children tomorrow.

**Entry** · Karma's `ION_ratify_provincial_compact` or Shon-Xan's `SXN_darha_letter` for the local version. Use the existing Darha hearing once. Lee Sin's followers can tend the displaced. The village retains its vote.

**A bowl at every door → The villages that refused → choose one**

| Final focus | Action and price | What lasts |
|---|---|---|
| **Let the bells fall silent** | Return the reserve to the villages. Recover 2 stability and give up automatic access to the common stores. | **The Open Moot.** Each future request needs a local vote. Gain 5% local recovery in participating home states. |
| **Keep a place by the fire** | Commit 15 PP and reserve a civilian workshop for 35 days to maintain shelters. | **The Hospitable Provinces.** Once per coastal emergency dispatch relief to a willing partner without a new funding vote. The partner may decline. |

**Decision · Answer the village.** Darha can shelter families immediately and face a public hearing over the expense, or await a vote for 14 days. The first costs 15 PP and prevents disruption. The second keeps the money but delays the next ferry project by 14 days. A refusal of service never bars a household from relief.

**Across the water.** Bahrl can release boats without names. Houhjo may supply healers in exchange for return passage. A refusal leaves a local shelter in operation. Shon-Xan can uphold the agreement even when another person governs Navori.

## 2. The resistance

**Irelia's dilemma.** The captain who used her seal once carried her wounded friends. He also enrolled a child who came to the Placidium to learn the dance. Publishing his order could break the only veterans' association keeping the roads open.

**Entry** · `ION_ratify_joint_assembly`. Read the existing borrowed boats hearing and any result of `ION_voice_step`. A clerk can bring the record if Irelia was absent from that earlier scene. The Assembly still requires its eligible chair.

**They fight in my name → Call the captains to account → choose one**

| Final focus | Decision | Settlement |
|---|---|---|
| **Send the seal home** | Return each company's list to its village and discharge unconfirmed volunteers. Lose the common staffing advantage. | **A chair with a term.** Local delegates can recall officials. Gain 3 stability and one free appeal per emergency. A federation can retain this model. |
| **One law for every province** | Spend 35 PP to convene a constituent assembly. Publish the names of responsible officers, keep households private and submit the executive to a confidence vote. | **The Ionian Republic.** A paid central staff grants 5% planning speed while confidence holds. Every acceding province obtains representation and the right to challenge an order. |

**Decision · What becomes of the captain?** Offer restitution and retain his experience if he returns the list, or remove him and let the families testify without him. Restitution costs 20 PP. Removal forfeits the veteran instructor bonus for 90 days. If he refuses restitution, the hearing can proceed to removal without a second fee.

**The peaceful nationalist campaign.** Take over the Brotherhood's district offices only after the captains surrender their registers. Retain the couriers and depots. Publish accounts for Zhyun's auditors and offer Bahrl a written guarantee that carriers remain civilians. Every merger still needs its own vote. If nobody joins, the new law governs Navori and the ending reads **The Republic at the Placidium**. Irelia can finish teaching the dance even if she loses a later confidence vote.

## 3. The Navori Brotherhood

**The veterans' dilemma.** A captain asks why the provinces that promised help at the Placidium can refuse it now. A stretcher bearer asks why carrying the wounded made her a soldier for life. Shaito has enough clerks to administer a national government. His first test is whether those clerks will obey a court.

**Entry** · `ION_navori_unified_command` → `ION_voice_levy` → existing fork **Break with the Cell** or **Turn on the Dancer**. To govern through this branch also ratify `ION_ratify_national_mandate`. Preserve the existing exclusion with Irelia's and Darha's personal scenes. A different earlier platform can still reach the ordinary Mandate under its own rules.

| Route | Focus sequence | Decisive act and consequence |
|---|---|---|
| Break with the cell | **Dismiss the highwaymen → A term of service → A national statute** | Return unauthorized copies and pay 25 PP for a public register. Keep shared depots and gain 5% organization recovery during a declared emergency. On expiry return the rolls. **The National Commonwealth** offers one state with statutory local exemptions. |
| Protect the cell | **Confirm the captains → Keep the registers → One command** | Retain compulsory claims through the existing coercion procedure. Lose 3 stability at the first enforcement and face local appeals. **The Directorate** keeps its common staff after an emergency. Irelia withdraws public endorsement and neighbouring councils see who signed the order. |
| Protect the cell and uncover a patron | **Follow the second signature → choose one** | **Open the archive** removes patronage, costs the clandestine network and returns the Directorate to civilian review. **Let the patron govern** replaces the Directorate ending with **Government by Fear**. Gain one emergency decree without a cabinet vote. Lose independent witness cooperation and trigger a confidence crisis when corroborated records surface. |

**Hidden branch.** A discrepancy in Tuula is grounds for inquiry. Only a second independent source plus an admitted Kusho survival chronology can identify him. If those conditions fail, the player can still expose anonymous patronage. No automatic release of Jhin, no resurrection and no secret disclosed in an unavailable tooltip. The patron's personal rule is a speculative ending.

**Decision · An ultimatum from the Placidium.** A Directorate can demand common command from a named neighbour. The recipient can delegate for the emergency, counteroffer stores only, or refuse. Refusal permits withdrawal of the demand at a prestige cost or an explicit escalation through a separately previewed conflict decision. No response counts as refusal. A defeated government leaves an occupation dispute. Compliance, unrest and local claims survive the change of flag.

**Who can stop it?** Bahrl's sealed copies can disprove a captain's claim. Zhyun can publish corroboration. Shon-Xan can shelter dissenting clerks. On the existing constitutional crisis path, restoring the rolls and dismissing the cell can avert a split. Persisting after a public finding risks civil war. Display the last safe concession in advance.

## 4. The Yánléi

**Zed's dilemma.** A village asked the Order to bring missing children home. The children have returned. Kayn wants to keep a permanent presence at the ferry. The families want their keys back. Zed knows what waiting cost at Thanze and what unquestioned obedience cost at Thanjuul.

**Entry** · `ION_orders_groves_shadow_terms` and the existing Before Morning scene where available. Shon-Xan plays the receiving side through `SXN_shadow_offer`. Reuse the witnessed and sealed patrol terms.

**The village gave us a key → Read the patrol books → choose one**

| Final focus | Required choice | Outcome |
|---|---|---|
| **Leave before sunrise** | Accept recall by the village. Return household copies. | **The Independent Order.** Keep the agreed patrol benefit only while invited. Shen can consider the Unlit Council. Permanent executive rule closes. |
| **The unseen government** | Requires the Mandate, Zed's own platform, his valid service agreement and the existing 35 PP executive appointment. Extend the appointment through the political crisis. | **The Shadow State.** Retain the intelligence network and executive control beyond the ordinary emergency. Lose the joint oversight arrangement. Withdrawal of the underlying agreement still recalls Zed and restores the lawful successor. |

**Decision · Ysdra's account.** Where the keepers permit collection, reserve the slow supply of Tears for experienced acolytes or suspend collection to restore the current. The first sustains the existing Order readiness benefit. The second gives up that benefit for one season and makes restitution possible. A seized key remains a breach. Neither stock nor policy creates, replenishes or removes a formation.

**Decision · The student returns.** Kayn can be considered for succession only if his existing crisis outcome leaves him available. Naming an heir secures continuity within the Order. Appointing a council of keepers gives Shi and Ysdra custody during an absence. Neither choice transfers Navori's executive office or resolves Rhaast.

**Provincial consequences.** Zhyun can demand the Jagged Knife accounts. Shon-Xan may reject secret warrants. At Wuju, Bahrl decides whether to admit an inquiry into Ysdra's vision. A refusal leaves Zed with a domestic review. It cannot establish that the school concealed anything.

## 5. The Kinkou

**Shen's dilemma.** A grieving family wants a public judgment. The witness who identified the disturbance came under a promise of sanctuary. Kennen must explain a finding to the family without exposing the witness. Akali believes another household will suffer before the elders decide.

**Entry** · Shon-Xan's `SXN_xuanain_path` and `SXN_guardian_terms`. Zhyun can start its own hearing through `ZHY_kinkou_request`. Navori's independent wards can support either. Each government rules on its own evidence.

**Watching the Stars → Coursing the Sun → choose one**

| Final focus | What the guardians do | Result |
|---|---|---|
| **Keep the masks** | Shen seals the testimony. Kennen delivers the finding in person. | **The Sanctuary.** Open confidential shelter across accepting temples. Preserve witnesses but forgo using the sealed testimony in a public prosecution. |
| **Let the village appeal** | A village advocate receives an anonymized account and a right of challenge. The accused gets a hearing. | **The Open Judgment.** Spend 20 PP and wait 21 days. Public findings can support a second inquiry. A protected name still requires permission. |

**Decision · Pruning the Tree.** When a vacancy is established, Mayym can supervise a new training term, Faey can undertake a trial if willing, or Akali can be invited back after a demonstrated right of intervention. A refusal leaves the seat vacant and permits an independent escort. Kennen continues as Heart. Yunara's ancient service alone provides no present candidate.

**Test of the accord.** A reported breach of the Tuonn and Vettan boundaries lets Shen seek restitution through Kennen or suspend cooperation with Zed. Check the target when the relevant order is issued. A suspension closes the joint exercise until a witnessed settlement. The two orders can still investigate Jhin separately. Hayda can keep Raishai open to displaced families even if the inquiry fails.

## 6. The Vastayan revolution

**The split at Puboe.** Coll goes north to mourn Jurelv and organize resistance. Akunir goes south to seek judgment from the Kinkou. Xayah sees another broken promise. Rakan sees two people who loved one another leave the same clearing in opposite directions. The player chooses whose proposal gets a hearing. The other party remembers being passed over.

Use the [Puboe account](<990 Ionia - Two Roads from Puboe.md>) as testimony if the rescue has already happened. Otherwise present it once when chronology allows. The independent starting dispute is a sanctuary road in the Hills. It can proceed without dating the prison break.

**Entry** · `ION_orders_groves_hear_the_groves` → `ION_orders_groves_first_quinlon`. Show the difference between passage, joint custody and a disputed site at 77. Shon-Xan can take evidence through `SXN_puboe_accounts` and offer a market agreement through `SXN_vlonqo_treaty`. Qaelin, the Hills and Nature's Retreat each speak for themselves.

### Choose one political response

~~~text
Hills hearing completed
  ├─ Stand with Xayah ─────── Two signatures ── Transfer power ─┬─ Tribal sovereignty
  │                       └─ One signature ─── Local sanctuary  └─ Two chambers
  ├─ Reopen the treaties ──── Custody + representation + closure → Local truce
  │                       └─ Partial delivery → Ceasefire or opposition
  └─ Keep the keys ────────── Stoppage ─┬─ Retain council control
                                        └─ Return keys and pay redress
~~~

The three responses appear after the Hills reply. Keep the existing peaceful Covenant offer available until the player commits. A direct, peaceful ratification settles the leadership question and goes straight to the choice of settlement after the grove assembly. If the incumbent has already ratified another constitution, show only reform and refusal. If the Hills agreement is disputed, always show the recovery decision before a commitment that needs custody.

| Focus | Who gains authority | What it closes |
|---|---|---|
| **Stand with Xayah** | A meeting of willing communities claims power to replace the council. The player follows the movement. | Reform under the incumbent and permanent council control. Requires an open constitutional choice and an available Xayah. |
| **Reopen the treaties** | The incumbent accepts enforceable limits. Available to the Compact, Assembly and a Mandate willing to return disputed keys. | Xayah's takeover and unilateral requisition while the settlement holds. |
| **Keep the keys** | The government reserves final authority over the disputed ward. | The Covenant and voluntary guide service at that site. A later retreat requires restitution and leaves a recorded breach. |

### A playable revolution

1. **Songs our fathers taught us** (21 days). Rakan gathers Lhotlan testimony at Vlonqo. Choose an open performance with human witnesses or a private gathering protecting the names. The first eases talks with displaced families. The second preserves access to wary elders. Neither counts as a tribal signature.
2. **Give Coll the floor** (35 days). Invite two distinct delegations. At the Hills, surrender the council's unilateral key. At Qaelin, recognize a boundary and forgo one planned development. Nature's Retreat can substitute through its own agreement. Record each actual signature. Two local signatures suffice without an outside country. One permits a local sanctuary campaign.
3. **The day the gates opened** (35 days). Let Rakan arrange housing before restoring the current, or act immediately and accept a displacement crisis. Show families affected and the cost of the detour. The first spends 25 PP over 28 days. The second suspends the local market benefit until housing is secured. A keeper can still refuse changes at their site.
4. **Who holds the Placidium?** (49 days). With two delegations, Xayah's explicit consent and valid Hills custody, use `ION_ratify_vastayan_covenant` for the transfer of office. A conceding council hands over peacefully. If it resists, preview a civil conflict and explicitly offer **Continue as the revolution** or **Hold the sanctuary** before any split. In a split the player retains the revolutionary side, Xayah and pledged sites only. Resolve the rival council and recheck the Placidium before ratification. Never duplicate her across tags.
5. **Choose one settlement** after `ION_an_assembly_at_the_grove`. The two options below change the rule for future roads. Both feed `ION_a_covenant_among_peers` with different rights intact.

| Final focus | Settlement and benefit | Cost visible on the next project |
|---|---|---|
| **The First Lands Were Ours** | **The Vastayan Confederation.** Each tribal assembly has sole closure authority on its recognized sanctuary. Restore one consenting current per season. Coll oversees restitution if willing. | The council must fund a detour or await tribal reopening. Settlements negotiate residence separately. A community that abstained remains outside Xayah's mandate. |
| **Two peoples at the crossing** | **The Covenant of the First Lands.** Rakan secures a second chamber for resident households. A joint route grants access to the market and guides while both parties agree. | Either chamber can halt development. Mediation takes 21 days. Failure leaves the existing road closed and preserves housing. |

**A revolution can lose.** With fewer than two signatures, establish **The Free Groves of Qaelin** if Qaelin signed, otherwise name the actual participating sanctuary. It can protect its land and petition neighbours without claiming Navori. With no signatures, preserve an opposition movement and reopen the constitutional choice after the movement withdraws. Defeat in civil conflict ends that bid for office. The surviving government inherits displaced households and outstanding land claims. A human player's loss of country must be disclosed before escalation.

### A negotiated peace with Xayah

**Return the stolen ground → A hearing in Baraashi → The right to close the road.** Each focus checks a deed. A player can meet Xayah's demands while retaining a different government.

| Deed | Decision and cost | Who responds |
|---|---|---|
| Restore custody | Replace access-only terms with joint custody, or use the existing redress process after a breach. Give up the exclusive collection right. | Local keepers authorize a trial. The Order loses access to this source unless separately invited. |
| Recognize representation | Fund interpreters and seat the juloah's chosen delegates for 15 PP. Release eligible detainees or admit an independent review when custody is disputed. | Akunir can reopen talks. Coll reserves judgment pending restitution. |
| Demonstrate enforcement | Honour a real closure for 60 days or pay for agreed relocation through the existing housing proposal. | Rakan brings families back to report whether the bargain was kept. Xayah judges the outcome. |

**The reply.** All three deeds and no unresolved breach earn a durable local truce. Xayah remains an independent advocate. Two earn a 90-day ceasefire with the outstanding demand displayed. One or fewer leaves organized opposition. A fresh breach suspends guides and requires restitution. A player can repair a treaty without erasing its history. A local truce leaves other tribes free to pursue their own claims.

### A government that refuses

**Secure the ward → Answer the petition → choose one.** **Council supremacy** retains the site's development benefit and replaces guides with a costly state service. Every emergency closure can provoke a stoppage. **Return the keys under protest** forfeits that advantage and opens redress, with a surviving opposition seat. A hardliner cannot collect the voluntary treaty bonuses by merely changing the law. Shon-Xan may grant asylum. Houhjo can refuse cargo whose owners lost their land. Bahrl can keep medical ferries open to both sides.

## 7. The enterprising classes

**The price of the next ferry.** Sett offers the proceeds of a season in the pits to restore the route to Weh'le. The public accounts will name a respectable promoter. The dock clerks know who owns the debt. In Zhyun a similar offer arrives from a Kashuri supplier. In Houhjo it comes from the merchants who kept Sudaro fed.

**Entry** · Navori's fighting pits and `ION_navori_public_budget`, Zhyun's `ZHY_supplier_audit`, or Houhjo's `HJO_harbor_compact`. Each government may act independently. Sett's connection to a particular Navori venue is an authored possibility. His mother is a private person. Paying her bills gives the player no claim on his loyalty.

**Follow the purse → The names behind the licence → choose one**

| Final focus | Terms and immediate return | Later test |
|---|---|---|
| **Open the books** | Pay 25 PP for public guilds. After 35 days unlock one civilian research bonus for workshop tools, ferries or ink production, chosen locally. | Publish a supplier's conflict of interest or lose the guilds' endorsement. A second province may recognize the audit and gain a smaller research bonus once. |
| **Give them the concession** | A private syndicate completes one eligible local improvement immediately. It claims the next 90 days of port income, represented by reduced political power gain. | A market closure forces a choice between compensating workers for 20 PP and suspending the owner's privilege. Suspension ends the income penalty and costs access to private credit. |

**Three local decisions.** Navori can license the pits with pay guarantees or close them and fund other work for veterans. Sett may accept an inspection to protect profits or walk away. Zhyun can separate civilian workshop orders from restricted Kashuri commissions. Hwei can submit testimony about a visiting artist if the Koyehn account is available. His grief proves no supplier's guilt. Houhjo can reserve ferry space for Sudaro during a shortage, forfeiting the next export payment.

**Across the water.** A Raikkon supplier and a Vlonqo ink maker can sell together while retaining separate recipes and marks. Shon-Xan may veto the use of a sacred design. A private concession cannot reopen a closed grove, even if the contract predates the closure. The owner then pays for the detour or loses that shipment. On refusal the guilds can hold a local fair.

## 8. The reconciliation movement

**Two letters from the same house.** A Bahrl family wants to visit a relative living under the garrison. Another family wants the name of the officer who took their home. Both claims are genuine. The clerk at Bahrli Outpost will accept only one packet today.

**Entry** · Bahrl's `BHL_outpost_petition`, Navori's `ION_letters_across_the_frontier`, or the colony's `NIO_guarantee_households`. Use the existing frontier case and the current authority for each port. Kalan acts within his Fae'lor remit. A peace offer to the outpost does not grant him control over the entire coast.

**Letters through the post → What the survivors remember → choose one**

| Final focus | First beneficiary | Durable result |
|---|---|---|
| **A family crossing** | Send the visit request. Spend 15 PP on a civilian manifest with a willing counterpart. | **An open crossing.** One household exchange per season while passage holds. Claimants keep their files but receive no common tribunal. Exposure of a passenger list suspends access. |
| **A court on both banks** | File the property claim first. Reserve two clerks for 35 days and accept an inquiry into both administrations. | **The settlement commission.** Corroborated claims can restore one displaced household district per hearing. Opening visits takes longer. Refused findings become public grievances. |

**Decision · Testimony without pardon.** If Riven is present and willing, the Konte family can request that the court hear her account. Yasuo's evidence can correct the record of Souma's death if established. A clerical ruling clears a particular accusation. Survivors retain their claims over the invasion. With Riven absent, use local testimony and leave her personal case unresolved. Yone's appearance cannot substitute for a witness.

**The other player.** NIO chooses supervised access, a sealed exchange of letters or refusal. A sealed exchange returns news and no passenger benefit. Refusal sends Bahrl's ferries inland through `BHL_inland_route`. The colonial player can preserve an imperial charter, pursue local government or separately propose reunion where the political tree permits. A family crossing never changes sovereignty. If war closes the route, return civilian passengers before suspending future trips.

## The provinces answer back

Use these as playable replies on the receiving country's decision screen. The first column identifies the authority that can say yes. The final column gives it a campaign when every other government refuses.

| Government | Offer it can initiate | Demand it can make of another movement | A complete local victory |
|---|---|---|---|
| **Navori · ION** | Convene the congress and publish the terms of office | Ask Zhyun to corroborate a patron's signature. Accept a public finding without the witness list. | Ratify a government, resolve its first broken promise and survive the first ordinary year. |
| **Bahrl · BHL** | Offer boats, a school exchange or testimony from Epool | Ask Shaito to strike carriers off the permanent rolls before any service agreement. | Open the inland road and restore Wuju with a willing teacher, or preserve the memorial and village schools. |
| **Shon-Xan · SXN** | Convene a hearing at Xuanain, offer asylum or host a treaty market | Ask Xayah and the local custodians for separate access decisions at Vlonqo. | Keep the three constituencies in the moot and resolve the water dispute locally. |
| **Houhjo · HJO** | Offer island relief and a ferry compact | Require a passenger guarantee from commercial partners and privacy for Pallas witnesses. | Maintain island crossings and a home for the displaced even if access to Nistaram fails. |
| **Zhyun · ZHY** | Convene a public inquiry, protect evidence or recognize a guild | Ask Zed for his own records and let independent investigators corroborate them. | Sustain a functioning council and reach a defensible public or sealed finding at Tuula. |
| **Noxian Ionia · NIO** | Open a crossing or propose a colonial settlement | Require the other bank to return household records after an exchange. | Settle the garrison payroll and a lawful local arrangement under its own political route. |

### The same emergency under eight movements

Use one incident to make earlier choices visible. A new coastal warning arrives while the market route is closed for the season. The normal inland detour takes 28 days. Each government chooses **one** response for that convoy from the powers it has earned. If no power applies, the detour remains available. A faster response never overrides a sanctuary closure.

| Authority earned | Action available now | The consequence at the next hearing |
|---|---|---|
| Karma's shelters | Receive families locally today | The reserved workshop stays occupied for another 14 days. |
| Irelia's Assembly | Hear a request for paid carriers in seven days | Publish the cost and invite a challenge from the home village. |
| Shaito's Directorate | Requisition public depots on the inland route, reducing transit to 14 days | A compulsory claim triggers the next appeal. Calling up people still requires the separate levy action. |
| Zed's patrols | Use a surveyed alternate crossing in 14 days if its village consents | Return the keys or suspend service there. |
| Kinkou sanctuary | Shelter anonymous arrivals now | They cannot be named in the public case without permission. |
| Xayah's settlement | Invite the actual custodians to open a temporary path | They may refuse. If opened, close it on the promised date or face a breach. |
| Merchant concession | Hire a ferry in seven days if the harbour is open | Pay the concession holder or cancel the next commercial shipment. |
| Civilian crossing | Ask the other bank to receive separated families | Only a current reciprocal permit admits them. The garrison receives no new access. |

## Unity on different terms

The congress is where a provincial promise becomes an international offer. The five free provinces can pursue the common branches under existing eligibility rules. Navori's constitution determines what its delegation offers. Another province can convene, host and survive a voluntary union through its own government. It never inherits Navori's leader merely by hosting.

| Settlement | What the player selects | What the other country retains |
|---|---|---|
| **The First Lands** | `ION_reg_own_seal`. Keep agreements local. | Every government, including a friendly outsider, keeps its independence. |
| **Ionian Concord** | `ION_reg_league` authorizes invitations. Accepted compatible members can work together. | Its own tree, levy policy, budget and right to refuse later offers. |
| **United Provinces** | `ION_reg_federation` after the joint exercises and current eligibility. Ask each member to delegate one field. | Its territory and government. A member can withdraw a delegation, ending its benefit. |
| **One state** | `ION_reg_union_vote` followed by a named petition or invitation under the Accords. | Before acceptance, full right of refusal. After acceptance, the named survivor takes the territory, cores and troops. The former country's independent campaign ends. |
| **Forced unity** | Escalate a refused ultimatum through a separate political and war path. | The defeated community keeps its claims. Occupied land supplies no consent bonuses. A peace settlement determines actual ownership. |

**The distinction players should feel.** With the same five provinces on the map, Karma can keep a permanent relief league, Irelia can win successive votes for a republic, Shaito can negotiate a statutory commonwealth or enforce a directorate, Zed can exercise the Mandate under an Order commission, and Xayah can federate recognized sanctuaries. A spiritual concord is a league of consenting temple hosts. The Old Ways is a viable independent ending. The unification title should list missing provinces and the status of the occupied coast. Never proclaim a recovered coast on the strength of five signatures.

### Shared work and the next invasion

Keep the common `shared_focus` opening individually completed. Reserve `joint_focus` for eligible faction partners completing a real common undertaking. Continue the existing watchposts, roads and field exercises. Proposed follow-ups let a participating country sponsor a project. Broadcast who is undertaking it. Each eligible participant gets the shared effect once. The sponsor's larger benefit requires an actual local contribution.

| Project | Host contribution | Shared benefit | Host benefit |
|---|---|---|---|
| **The winter ferry timetable** | Bahrl or Houhjo commits a working ferry | Participating provinces may request one civilian return voyage | Restore one interrupted market connection |
| **A hearing in every tongue** | Shon-Xan or a treaty host funds interpreters | One free translation for a provincial hearing | Host the next appeal and gain 10 PP on resolution |
| **The public register** | Zhyun or a consenting assembly publishes an audit | One verified supplier report per participating council | One workshop research bonus, replacing any duplicate guild reward |

A new invasion can prompt an emergency front across political divisions. Follow [Four replies to the war](<990 Ionia - Four replies to the war.md>) for each neighbour's response. Civilian relief, access, league admission and actual entry into war have separate effects. Existing enemies cannot be enrolled by an event. At peace each participant chooses withdrawal, continued cooperation or a fresh congress. The wartime chair cannot convert wartime assistance into a merger.

## People whose stories cross several branches

Keep these encounters short. Each resolves once in the responsible province. Later visitors hear the result. A character's birthplace, current location, political mandate and willingness to serve are four separate facts.

| Encounter | The choice | Where the result returns |
|---|---|---|
| **The class after the last master** · Master Yi and Wukong | Bahrl invites Yi through `BHL_teacher_invitation`. Preserve a small school or let willing pupils teach displaced villages. Wukong may carry the tradition if entrusted. | The next provincial exchange offers an instructor or a travelling class. A memorial is possible without a teacher. |
| **The dreams people bring home** · Ivern and Lillia | Leave a damaged grove quiet for a season or invite dreamers back under the keepers' supervision. | Weh'le can host a smaller memorial while the grove recovers. No one can order the blossoms to return. |
| **The price of forgetting** · Ahri | A witness wants relief from a memory. Preserve a voluntary account first or respect silence. | The inquiry receives a limited statement or loses a lead. Ahri can leave. Her presence grants no access to the garden. |
| **A name on the wind** · Yasuo, Yone and Riven | Publish a corrected record or let the family deliver it privately. | A public hearing can counter rumours. A private account can preserve trust. The brothers' encounter follows its own chronology. |
| **An empty tower** · Syndra and Sirik | Verify the condition of Fae'lor before funding relief or a search. | Use the existing Pool outcome. If Syndra has departed, aid survivors. An empty prison cannot release her again. |
| **Three voices at Pallas** · Valmar, Kai and Varus | Houhjo shelters kin or sends a consented account to the Spirit Road. | Another province can learn what the survivors heard. It acquires no command over Varus. Pallas access must follow the actual controller of state 57. |
| **The bell above Koeshin** · Yunara and the keepers | Preserve a vigil or open an inquiry when the Spirit Road supplies evidence. | A discovery can change the Kinkou debate. A present-day return requires its own resolved chronology. |
| **The island that remembers** · Hwei and Jhin | Zhyun funds a survivor's studio or asks willing witnesses for testimony. | The next festival gains a public exhibition or the inquiry gains a lead. Koyehn's precise map location remains open. |
| **An answer from Demacia** · Xin Zhao and Sona | Request help tracing a displaced household or a cultural exchange through willing intermediaries. | A reply may establish a family connection. Neither visitor abandons foreign obligations. No reply leaves the local archive open. |

## What must remain exclusive

| Conflict | Rule for the designer |
|---|---|
| Xayah leads versus Xayah negotiates | Reserve the Covenant ratification for her government. The revolution adds an accession story. Keep the existing peaceful Covenant offer as a direct path to office. Reform keeps another incumbent. A player choosing reform before ratification must choose a compatible incumbent first. |
| Revolution and the two keys | The Hills retain joint custody through ratification. Transfer sole closure authority only after a sovereign settlement. Ratification needs the existing Hills agreement and the stronger, proposed consent test in [Who Signs](<990 Ionia - Who Signs.md>). Losing the Hills suspends accession. |
| Brotherhood versus Shadow platform | `ION_navori_unified_command` and `ION_zed_order_compact` exclude each other. Both can culminate in the Mandate. Each has its own branch. Never require the Brotherhood's personal scene to install Zed. |
| Zed's public or secret remit | Tie the independent settlement to `ION_voice_consent` and the executive bid to `ION_voice_network`. Preserve `ION_roster_install_zed` eligibility and recall. Public oversight cannot coexist with an unreviewable network. |
| Conflicting mandates | A court can request records. A sanctuary can refuse. A commercial contract cannot void either. Apply the specific site's current custody to passage, its government's law to spending and the recipient's reply to participation. |
| League versus permanent merger | Keep the existing congress and Accords checks. A flag, cosmetic name or joint exercise cannot substitute for the target's acceptance. Warn human players explicitly before surrendering their tag. |
| Civil disorder versus civil war | A lost appeal produces discontent. Civil war requires a viable faction, territory, a displayed final concession and a separate escalation. Reuse an existing crisis where possible. Suppress overlapping civil conflicts. |

## Delivery and review

**A small first playable chapter.** Prototype the Hills hearing, the three responses, the road closure and one Shon-Xan reply. Put the three responses side by side beneath the grove hearing. Display the incumbent, Xayah's actual demands, custody at 77 and the next family affected. Use the existing peaceful ratification in the first prototype. Preview armed escalation only after the player-side transition is proven. The success test is three recognizable outcomes from one opening save.

**Then build the national alternatives.** Demonstrate Irelia, Shaito and Zed receiving the same Bahrl counteroffer. Add the Kinkou and Compact responses to the same emergency. Bring Zhyun's audit, Houhjo's passage and NIO's civilian reply into that case before adding another region-wide crisis.

**Player feedback.** Put committed costs and locked choices in the focus tooltip. Use the decision panel for named respondents, remaining days and outstanding deeds. Put the consequence on the affected province's screen too. At the end of the first ordinary year show who governs, which agreements survived, who was displaced and which provinces still stand outside. Each line should refer to a decision the player remembers.

**AI and multiplayer.** Default to local recovery and lawful continuation. Increase willingness after fulfilled reciprocal promises. Weight separatism after a recorded breach and centralization after a failed common response. A human player's refusal never becomes acceptance by timeout. For new offers use a 21-day reply unless an existing timer applies. On loss of the relevant site or signatory, cancel undelivered work and refund only reserved costs once. Keep completed testimony. Recheck consent at delivery. Update on focus, decision and event resolution. Avoid daily scans.

### Acceptance cases for future implementation

| Start and action | Evidence of success |
|---|---|
| Navori backs Xayah with two domestic delegations and no league | The Covenant can be won peacefully. Xayah chairs. No foreign state changes owner. Each revolutionary ending produces a different response to the next road. |
| Irelia delivers all three treaty deeds | Xayah accepts a local truce. Irelia retains office. A later breach removes the actual guide benefit. |
| Navori takes the keys, Shon-Xan shelters witnesses | The state retains its project, pays the service cost and sees opposition. The moot can reject a request for names. |
| Shaito breaks with the cell and Bahrl refuses union | The statutory Mandate survives. Bahrl retains its country, troops and rolls. No Shadow-only prerequisite appears. |
| Zed takes office and the service agreement lapses | Existing succession runs once. No new formation appears, no duplicate heir is installed and the Brotherhood platform stays closed. |
| Zhyun seals evidence while a patron inquiry is open | A sealed name never appears in the public finding. Another source can advance the inquiry. A disputed chronology never reveals a dead or absent patron. |
| All neighbours refuse, or a proposed partner disappears during a saved offer | Each province still reaches a local ending. Reloading preserves the prior reply, expenses and site custody without duplicating rewards. |
| Two people play rival provinces and complete a joint project | Only eligible members receive it. Withdrawal, later war and peace do not repeat it or imply accession. Verify the sponsor's reward separately. |

### Evidence and open design boundaries

The current [Navori tree](../common/national_focus/ION_provincial_990.txt), [Bahrl](../common/national_focus/BHL_province_focus.txt), [Shon-Xan](../common/national_focus/SXN_provincial_990.txt), [Houhjo](../common/national_focus/HJO_provincial_990.txt), [Zhyun](../common/national_focus/ZHY_provincial_990.txt) and [Noxian Ionia](../common/national_focus/NIO_politics.txt) supply the entry points. [League replies](../events/ION_provincial_joint_events.txt), [union replies](../events/ION_champion_accords.txt) and [executive appointments](../common/decisions/ION_campaign_characters.txt) govern distinct actions. The [ledger](<Ionia Development Ledger.md>) records prior decisions.

Read alongside [Five Governments](<990 Five Governments.md>), [Who Signs](<990 Ionia - Who Signs.md>), [The Songs of Qaelin](<990 Ionia - The Songs of Qaelin.md>), [Calling the Watch](<990 Ionia - Calling the Watch.md>) and [The Three Ports](<990 The Three Ports.md>). Their proposed scenes are reused once. For characterization see [the cast](<Lore/Ionia and Noxus - Cast and Allegiances.md>), [the groves](<Lore/Ionia/Who speaks for the groves.md>), [Kusho](<Lore/Ionia/The price of Kusho's secret.md>), [Pallas](<Lore/Ionia/Pallas and the survivor.md>), [the Pool](<Lore/Ionia/Fae'lor and the Dreaming Pool.md>) and [returning veterans](<Lore/Ionia/Riven and the returning veterans.md>).

**Open for design review.** Scope the revolutionary civil conflict to Navori first. Treat foreign uprisings as separate local choices. Keep coercive unification as a disclosed alternative to accession, with no automatic claims. The power transfer, host bonuses and armed outcomes require implementation and native verification. The chronology of Kusho, Syndra, Jhin, the Darkin and Yunara remains subject to the existing story decisions. None is required for a domestic settlement.
