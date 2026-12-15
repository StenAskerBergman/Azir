# Five governments at the Placidium

12 December 2026 · Design proposal for a fresh 990 start. The [ledger](<Ionia Development Ledger.md>) records the earlier author choices. The [cast](<Lore/Ionia and Noxus - Cast and Allegiances.md>) and [opening offices](<Lore/Ionia and Noxus - Opening appointments.md>) identify who can credibly speak. No focus, flag or province is changed by this document.

**The first playable disagreement.** Navori asks for a list of households willing to move wounded people inland. Bahrl has already promised those families that their names will stay in the halls. Navori can pay for boats without seeing the list. Bahrl can supply numbers alone, disclose names or refuse. If the frontier closes, the same boats have work upriver. This is the first demonstration of what the word “Ionia” means in a treaty.

## At noon on 1 January

Keep the five provincial governments for this proposal. Each opening office below holds its own budget. Preserve national colors, existing portraits, political laws and the [research allocations](<990 Worldwide Research Access.md>). The map assumes the declared layer order there, particularly for 62 and 69.

| Government | Capital and territory | Starting divisions / convoys / slots | Who can promise what |
|---|---|---|---|
| ION · Irelia at the Placidium | 85, owns 57, 71–77 and 80–90 | 23 / 120 / 3 | Can convene a hearing, direct Navori's own forces and petition other governments. Her old wartime command gives no right to their rolls. |
| BHL · Bahrl Provincial Council | 66, owns 65–67 | 3 / 35 / 2 | Holds the Epool record and speaks for Wuju's land. A school still needs a willing teacher. |
| SXN · Shon-Xan Provincial Moot | 79, owns 78–79 | 3 / 30 / 2 | Can receive ships, levy its own watch and deny the use of its wharves. |
| HJO · Local Councils of Houhjo | 59, owns 56, 58 and 59 | 2 / 15 / 2 | Speaks for both ferry terminals and the survivors of Pallas. Jurisdiction over 57 remains with Navori in this version. |
| ZHY · Council of Zhyun | 60, owns 60–64 | 3 / 25 / 2 | Can compel its wardens to account for their records. Cannot compel a Kinkou intervention. |

[The three ports](<990 The Three Ports.md>) remain NIO territory. Taking a local charter, being admitted to a faction, mobilizing, ratifying a constitution and transferring sovereignty require separate acts. Display the current holder beside each request. Preserve the 34 divisions and 225 convoys. Do not initialize a second unified army.

[Who signs for the First Lands?](<990 Ionia - Who Signs.md>) follows the hearing through four ratifications, the confidence vote, the provincial walkout, treaty consent and succession.

## Restoring the missing hearing

[Country history](<../history/countries/ION - Ionia.txt>) sets ION_navori_province. [Startup](../common/on_actions/ION_coastal_watch.txt) reloads ION_navori_focus when that flag is present. The [provincial tree](../common/national_focus/ION_provincial_990.txt) includes the joint root alone. The [legacy council tree](../common/national_focus/ION_provincial_990.txt) excludes that flag. Its hearing is a local focus and all five shared branches hang off that tree. Ownership of 85 currently satisfies the territorial part of [council seated](../common/scripted_triggers/ION_campaign.txt) before anyone has actually met.

**Proposed binding.** Extract the sixteen council focuses once into the shared graph rooted at ION_convene_provincial_council. Reference that root and the five existing shared roots in both trees. Keep the Navori provincial and joint nodes on the split tree only. Put the council block to the right of both, translating its linked branches together. Preserve old IDs, frames and rewards unless specifically amended. No second tree load on ratification. Condition the new council root on completion of river_assembly in the split start only. Test the original tag, civil peace, no capitulation and possession of 85 for convening. Require the convened flag for later council business. Migrate an already completed convening or hearing to that flag on old saves.

**The first 63 days.** Cost units below use seven days at normal focus income. River assembly (2) → convene (2) → witnesses of the Placidium (2) → hear the provinces (3). At witnesses, send each existing independent council a request for testimony. Each has 14 days to send a delegate, send a written statement or withhold both. A delegate costs the sender 5 PP and grants it 1 stability point on admission. A statement is free and records the local position. Default silence leaves an empty chair. On hearing completion read the record, open the Bahrl docket and offer the inland route regardless of attendance. Require no pledge, alliance, loyalty or crossing. Never credit an empty chair as consent. Keep the five entry points available simultaneously.

| Root after the hearing | First question | Refusal or interruption |
|---|---|---|
| ION_terms_of_union | Which institution can commit Navori? | Ratification applies within its jurisdiction. Invited councils retain office. |
| ION_letters_across_the_frontier | Who will receive the exchange? | Use 83 if eligible under the port contract. Domestic relief continues. |
| ION_orders_groves_hear_the_orders | Will an order accept public duties? | Ordinary watchers remain. No automatic officer. |
| ION_orders_groves_hear_the_groves | Who has standing to sign for the Hills? | Record a failed approach. Keep the other three constitutions open. |
| ION_spirit_road_open_the_waystations | Who has custody of the sites? | Local witnesses can give evidence even when a site is closed. No site reward. |

### The seven hearing and relief focuses on the split tree

| Existing ID | Cost and entry | Completion |
|---|---|---|
| ION_witnesses_of_placidium | 2 after convening | Keep the local witness choice in ionia_bahrl.1 and send the four invitations. |
| ION_hear_the_provinces | 3 after witnesses | Open correspondence. Replace the unilateral seal event with the two-party offer below. |
| ION_bahrl_open_the_ferry_halls | 3 after hearing and a positive or breached receipt | Enter the result in the docket. The offer already paid the reward. A breach is evidence, never consent. |
| ION_reopen_the_market_roads | 3 after hearing | Improve 85. Artisans give one 35% industry bonus. No foreign construction. |
| ION_bahrl_relay_inland | 3 after hearing | Close any pending transport request. Give 2 stability and 45 support items. Exclusive with the ferry halls on the split tree. A previously received record survives. |
| ION_bahrl_hear_the_quartermasters | 2 after ferry halls | Read the Bahrl record. Remove the ownership test on 66 for this reading only. A copy cannot authorize a second requisition. |
| ION_bahrl_account_for_the_names | 2 after roads and either inland or halls | Report witnesses, receipt, restitution and passage separately in ionia_bahrl.6. If the quartermasters were skipped, include their written response here and close their focus by bypass. |

## Provincial focuses

Each local entry names the exact suffix after the indicated prefix. Arrows mark prerequisites. Alternatives labeled D and C exclude one another. Keep the existing idea definitions and the listed effects. Numbers for stability and war support are percentage points. XP is army experience. A factory includes its extra slot. Require ownership and control before making a physical improvement. At an infrastructure cap substitute 10 PP once. If a noncapital site is lost, allow a 21-day, 15 PP local resettlement decision after the predecessor. It substitutes only for that site in the closing test, gives no building, supplies or research and closes that site's reward for this chapter. A lost capital suspends local business. Cancel unpaid promises on annexation.

### Navori · [ION_navori_](../common/national_focus/ION_provincial_990.txt)

- river_assembly (2) gives 25 PP and infrastructure at 85. The independent council path above opens immediately.
- D provincial_charter (2) gives 4 stability → azure_relief (3) builds a civilian factory at 88. C command_charter (2) gives 20 XP and 3 war support → resistance_armory (3) builds a military factory at 83 and delivers 250 existing infantry items. Both begin after the assembly.
- weh_le_routes (2) follows the assembly, improves 89 and delivers 60 support items. public_budget (3) follows either branch improvement or the routes. Give 30 PP and one 50% industry bonus. Spending the budget before choosing a charter cannot count as a vote.

### Bahrl · [BHL_province_](../common/national_focus/BHL_province_focus.txt)

- council (2) gives 35 PP and infrastructure at 66 → open_shelters (3) builds a civilian factory there → civilian_register (2) opens the shelter network and [passage petition](../common/decisions/BHL_province.txt).
- D defensive_charter (3) gives 4 stability and 2 war support. C command_charter (3) gives 20 command power and 12 XP. Either → keep_the_halls_open (4) for 30 PP and 3 stability, plus 10 PP if the register was never taken. Block while a breach remains. No crossing prerequisite.
- **Two copies of the same names.** Once both the hearing and register exist, Navori may offer 15 PP for transport. Pay on dispatch. Bahrl has 14 days. Send aggregate numbers for 2 stability in Bahrl and 10 support items in Navori, or take the register under the command charter for the existing 600 manpower, 10 command power and −4 stability in Bahrl alone. Refusal or expiry sends the boats inland for 1 stability in Navori. Only the local requisition can consume this roll. If already taken, report the breach instead of offering a second seizure. Use one transaction shared by both interfaces. In a unified legacy save retain the [original undertaking](<ION Bahrl Opening.md>) alone.
- Replace the split ferry-hall focus reward with the aggregate receipt or a documented breach. A refusal opens relay_inland. Quartermasters must explain a breach. The roads and the account of names accept the inland outcome. Restitution costs Bahrl 30 PP over ten days, restores the network and 2 stability, preserves the historical breach and refunds once on interruption. Reopening a ledger cannot produce another reserve. If Bahrl never opens the register, take the inland route directly.
- **The empty school** follows the local closing. With 67 held, offer a 20 PP, 35-day restoration to the community. Without a teacher, finish as a memorial for 2 stability. With Master Yi's agreement, reopen instruction for 10 XP instead. Wukong requires separate consent. Reserve a single teaching assignment across countries. Navori can sponsor the school by invitation without owning 67. The landholder decides. A later teacher may convert the memorial for 15 PP, replacing the stability benefit with the XP once. This is a proposed answer to the ledger's Wuju question.

### Shon-Xan · [SXN_province_](../common/national_focus/SXN_provincial_990.txt)

The optional [local hearing and three-party ink order](<990 Ionia - Darha and the Shon-Xan Moot.md>) preserve independent wharf decisions and local trade rewards.

- provincial_moot (2) gives 25 PP and infrastructure at 79. D provincial_charter (2) gives 4 stability → grain_moots (3) builds a civilian factory at 78 and delivers 50 support items. C command_charter (2) gives 15 command power and 4 war support → practice_yards (3) builds a military factory at 79 and gives 15 XP.
- highland_relays (2) follows the moot, improves 78 and delivers 200 infantry items. settlement_review (3) follows either branch improvement or the relays. Give a single 50% industry bonus, 2 stability and 20 PP.
- **The clerk keeps the keys.** A village council that stored grain can still deny a foreign landing. Route the wharf response exclusively through [the Shon-Xan clerk](<990 The Three Ports.md>) procedure. Record whether the first cargo landed locally, went to 83 or stayed at sea. After review when no ship came, spend 10 PP over 14 days to distribute the reserve locally for 2 stability once. An earlier shipment can never be paid again.

### Houhjo · [HJO_province_](../common/national_focus/HJO_provincial_990.txt)

- houhjo_council (2) gives 25 PP and infrastructure at 59. D defensive_charter (2) gives 4 stability → serpentleaf_healers (3) grants poultices → rebuild_sudaro (3) builds a civilian factory at 56. C command_charter (2) gives 15 command power and 4 war support → remember_pallas (3) grants veterans and 10 XP → nistaram_hunters (3) builds a military factory at 59.
- sudaro_ferries (3) follows council, improves 56 and grants ferries → ghetu_caravans (3) improves 58 and gives one 50% industry bonus. houhjo_accord (4) needs caravans and either branch improvement. Replace Two Island Councils with the Accord and give 2 stability.
- **The names from Pallas.** After ferries, ask whoever owns and controls 57 for testimony. A consenting ION spends 10 PP to admit the delegation within 21 days. Both receive the [survivors’ account](<Lore/Ionia/Pallas and the survivor.md>) and 1 stability each. Silence, foreign occupation or refusal lets Houhjo record the survivors at 59 for 1 stability alone. A visit grants neither control of the site nor command of Varus. A home memorial cannot complete the physical Spirit Road visit. Poultices alone do not complete [field care](<990 Field Care.md>).

### Zhyun · [ZHY_province_](../common/national_focus/ZHY_provincial_990.txt)

- council_of_zhyun (2) gives 25 PP and infrastructure at 60. D defensive_charter (2) gives 4 stability → spirit_blossom (3) grants the festival → xaolan_groves (3) builds a civilian factory at 61. C command_charter (2) gives 15 command power and 4 war support → tuula_wardens (3) grants the wardens and 10 XP → kashuri_armories (3) builds a military factory at 60.
- raikkon_berry_trade (3) follows council, improves 63 and opens the ink trade → rebuild_kotha_nanthee (3) gives a single 50% industry bonus, 3 stability and 20 PP. council_restored (4) requires that work and either branch improvement. Replace the opening penalty with the council idea, gain 2 stability. A restored council does not settle [Kusho’s secret](<Lore/Ionia/The price of Kusho's secret.md>).
- **The warden's return.** Keep ION-06a open. With Jhin confined, the wardens certify custody, the works restore Kotha and Nanthee receives a prevention grant. With an earlier escape, the register has a missing signature and the same two public works apply. With both disasters past, use two reconstruction grants and a survivors' deposition. Each version spends the same single focus reward. Neither charter causes an escape. The ink trade cannot establish who commissioned a performance.

## Who can call the watch

[Calling the watch](<990 Ionia - Calling the Watch.md>) specifies the split opening, the separate Order signature, vote deadlines, depot costs, demobilization and succession.

Keep separate policies for 66 and 79. [The existing authority check](../common/scripted_triggers/ION_coastal_watch.txt) excludes split Navori entirely. Preserve that exclusion for direct command. On a fresh split add a local authority check for independent BHL at 66 or SXN at 79, each owning and controlling its own seat. Initialize each state once to Emergency. The local government owns the current policy and the sole call-up decision. Retain the old unified script for an unsplit save. A peaceful union passes the existing roll, policy and cooldown to ION intact. A military occupation suspends the roll.

Each council can change policy for 20 PP over 14 days with a 90-day cooldown. Local requires one fresh council vote for every call. Emergency permits action during the owner's defensive war or a locally declared emergency, otherwise use the same vote. Standing permits a call at peace. In all three cases mobilization is a separate action. A council vote costs 10 PP and lasts 30 days. A local emergency costs 25 PP and 2 stability for 60 days with a 180-day cooldown. A Noxian warrant can justify a debate and cannot declare another country's emergency.

On a split start use one local reserve per roll. Pay 10 command power. Use the existing [six-battalion watch templates](../common/scripted_effects/ION_coastal_watch.txt) with their one-formation cap. Require 6,000 available manpower and 600 legacy infantry items at both dispatch and completion under the installed base infantry costs. Use six times the effective battalion cost if a layer overrides infantry. After seven days debit the full cost once and deliver the funded formation at the seat with 10% experience. Replace the old 80% equipment spawn for these paid calls. Compare the actual net stock and manpower deltas to avoid double charging. The province commands it. Disbandment and losses do not reopen the initial grant. Cancel and refund the 10 command power once if authority, the required resources, a required vote or the site is lost. Never create an underfunded formation. Keep the 600-man requisition independent and subject to normal manpower use. No automatic transfer to ION.

After convening choose one ION platform. All four can coexist with either local charter and any later constitution. Apply territory-based loyalty or policy effects only to rolls ION legally administers. For a separate council, send a written offer once after the second focus. Allow 14 days to accept. Refusal preserves local rules and domestic focus rewards.

| Platform → follow-up | Domestic effect | Consenting external council |
|---|---|---|
| karma_provincial_charter (3) → secure_local_muster_rolls (3) | 20 PP then 2 stability | Adopt Local free, receive the existing +10 loyalty and +5 autonomy from the follow-up once within caps. |
| irelia_emergency_charter (3) → prepare_defensive_callups (4) | 25 PP then 10 command power | Retain or adopt Emergency free and waive the next council vote fee. |
| navori_unified_command (4) → authority_of_the_brotherhood (4) | 40 PP then 10 XP | Adopt Standing free for −2 stability with explicit confirmation. No army transfer. |
| zed_order_compact (4) → order_volunteer_terms (4) | 25 PP then open separate volunteer talks | Accept an observer for 5 XP. No policy change or bargain on Zed’s behalf. |

## A league that can survive a refusal

Keep the [invitation](../common/decisions/ION_provincial_joint_decisions.txt) at 20 PP with a 45-day retry. Require two different independent, uncapitulated governments at their seats, free of civil war and hostility, each with exactly one matching charter. Use the [existing faction restrictions](../common/scripted_triggers/ION_provincial_joint_triggers.txt). A free founder or current provincial faction leader can invite an unaffiliated target. One pending invitation per party. On day 16 clear it before replies. Recheck both parties on acceptance. Failure costs the invitation fee alone. Found the faction only on acceptance, mark both admitted and show any existing wars before consent. No automatic offensive war call.

Keep the [four joint focuses](../common/national_focus/ION_provincial_990.txt). ION_provinces_joint_root (4) gives the initiating government 40 PP and 3 stability once. Bypass for later partners without payment. ION_pj_connect_the_watchposts (3) gives the eligible members a 180-day network. ION_pj_open_the_provincial_roads (3) improves each eligible capital once. Both → ION_pj_joint_field_exercises (4) gives 15 XP and 10 command power per eligible member. Use a single initiator per project and participating faction. Record eligible members at start, require both original and current eligibility at completion. Cancel if the initiator leaves or fewer than two original participants remain. Late members may sign up for future work. Mark earlier projects satisfied for prerequisites only. Leaving suspends the network until its original expiry. Buildings and spent experience stay. Rejoining never duplicates a reward. When a founder leaves, transfer founding responsibility to a remaining eligible provincial faction leader. Otherwise suspend new work.

**Three provincial endings.** After a local closing, a free council can publish its accounts for 15 PP and gain 2 stability once, even in isolation. After exercises, a member may instead sign the league settlement for 20 PP, receiving 10 command power and a guarantee that its own vote controls future levy changes. These two reports exclude one another. Later constitutional negotiations remain possible. A third outcome, a single state, requires a new vote. For a union involving ION, require ratification. At peace and in the same league after exercises, each independent council may petition for union after its own closing. Require both parties to have closed locally, with public_budget as the Navori closing. Both capitals must be held. Show the proposed leader, laws, outstanding obligations and the end of separate play before acceptance. Require two explicit yes votes within 30 days, then reconfirm the surrendering player's choice. Default to continued membership. AI prefers continued membership 9 to 1. In multiplayer an occupied human seat or disconnected player cannot consent by timeout.

For a Navori-led union charge ION 50 PP and the applicant 25 PP at final confirmation. The [Champion Accords](<990 Ionia - The Spirit Road.md#service-across-a-provincial-border>) describe the same vote with another survivor. In that case read every reference to ION in the rest of this paragraph as the actual survivor. Recheck peace, government, membership and funds. Transfer owned land, existing formations, stock and convoys exactly once. Preserve local claims, breach records and the paid watch. No duplication of research, slots, champions, levies, buildings or school grants. Cancel pending local transactions before transfer. Keep ION's research plus its own earned rights alone. Store the provincial record for release. Integrate one province at a time with a 90-day pause. Leave the faction intact for other participants. Unanimity is required only to claim a union of all five. A port settlement remains separate. Never count annexation by force as an affirmative vote.

**AI and multiplayer.** Historical opening weights D to C are 3 to 2 for Navori, 4 to 1 for Bahrl and Houhjo, 2 to 3 for Shon-Xan and Zhyun. Double C under attack. Choose a statement over silence 4 to 1 and double delegation weight from 1 to 2 at 50 PP. Prefer compatible admission 3 to 1, reverse under an unresolved breach. Finish the local closing when isolated. Serialize simultaneous invitations by acceptance time, then tag order BHL, HJO, ION, SXN, ZHY. Persist participants, deadlines, payments and receipts. Resolve invalidation before expiry, expiry before replies and replies before payouts.

## Checks for the opening

1. Fresh ION with every neighbor silent reaches the hearing in nine focus units. Check each of the five shared roots, inland route, market roads, designation of 83 and peaceful sea ending. Repeat on a unified legacy save without requiring river_assembly.
2. Run opposite charters in BHL and SXN. Both can finish locally. Join HJO to BHL while ION stands apart. Remove the founder during roads. Check cancellation, succession and no duplicate construction.
3. Choose all four platforms against both charters. A policy offer and a refused vote spawn nothing. Mobilize concurrently from 66 and 79. Lose control on day six. Recover, retry and reload after delivery.
4. Trigger requisition from both interfaces on the same day. Expect 600 once. Interrupt restitution, verify a single refund and retry. The account must name the breach even after restitution.
5. Keep 57 with ION and deny access. HJO completes the Accord. Withhold Master Yi and keep 67 with BHL. The memorial remains possible. Verify every Jhin variant separately after the opening decision.
6. Refuse union at the last confirmation, then test consent, release and readmission. Compare all stocks, provincial ledgers, watch units and research before and after each transition. Repeat with a disconnected player.

**Static comparison.** Five local trees contain 40 focuses. The joint file adds four and the legacy council adds sixteen. Of 32 complete charter assignments, two leave Navori alone against four compatible neighbors. Across all assignments 160 of 320 unordered pairs match by charter alone. Every assignment has a potential pair somewhere. Actual admission still depends on consent and diplomatic eligibility.

These are proposed gameplay checks. No native launch or author approval is claimed.
