# Ionia in 990 · Six campaigns

[Open the searchable focus explorer](<990 Ionia - Focus explorer.html>) · Select a government and follow its linked prerequisites. Current script links reflect existing bindings. The proposed council repair is described below.

12 December 2026 · Design for review · [Author decisions](<Ionia Development Ledger.md>) · [Cast](<990 Ionia - Cast index.md>) · [Source register](<Lore/Ionia and Noxus - Source Register.md>)

**Historical AI recommendation.** Irelia calls an assembly. Bahrl keeps the names of its refugees. Shon-Xan can admit grain and refuse troops on the same day. Houhjo sends ferries and Zhyun answers for its prison. Each remains able to withdraw. Noxus keeps its three posts under an imperial administration with reasons to avoid another costly landing. A province can accept aid long before it is willing to surrender its government.

The author delegated the historical preference on 12 December. The [wartime record](<Lore/Ionia and Noxus - Cast and Allegiances.md>) supports Irelia's standing and Darha's willingness to defend communities. The assembly and the relative weights below are design choices. No historical setting predetermines the result of a vote.

## Select a campaign

| Country | Opening and central question | Base including shared entries | New local | New common | Total selectable graph |
|---|---|---:|---:|---:|---:|
| [Navori](<990 Ionia - Navori branches.md>) | Irelia at 85. Can a wartime leader return emergency powers? | 69 | 36 | 28 | 133 |
| [Bahrl](<990 Ionia - Bahrl and Houhjo branches.md>) | Council at 66. Whose names can the army take? | 10 | 34 | 28 | 72 |
| [Shon-Xan](<990 Ionia - Shon-Xan and Zhyun branches.md>) | Moot at 79. Who can promise access through a sanctuary? | 11 | 41 | 28 | 80 |
| [Houhjo](<990 Ionia - Bahrl and Houhjo branches.md>) | Island councils at 59. Which shore receives the first ferry? | 14 | 34 | 28 | 76 |
| [Zhyun](<990 Ionia - Shon-Xan and Zhyun branches.md>) | Council at 60. Who issued the order and who can prove it? | 14 | 41 | 28 | 83 |
| [Noxian Ionia](<990 Ionia - Colonial branches.md>) | Colonial Administration at 69. Who keeps paying the posts if Noxus leaves? | 30 | 55 | 0 | 85 |

Counts include mutually exclusive choices and the additional final rows below. The base column assumes the [council repair](<990 Five Governments.md>) and counts the four existing joint entries on each eligible tree. For a fresh split country the current Navori tree references only the joint root. Restoring access to the council and its five branches is the first implementation dependency. Preserve existing IDs and accepted art. Use a single shared definition for each of the 28 common additions. No portrait, focus icon, starting tag, border or gameplay file changes in this package.

## The first year

- **Navori** opens River Assembly → Convene the Provincial Council → Witnesses of the Placidium → Hear the Provinces in 63 ordinary days. Take the civilian charter and Irelia's Emergency platform. Invite testimony before seeking ratification. Choose Joint Assembly when eligible. Keep the ministers accountable through a second vote.
- **Bahrl** opens shelters and the civilian register. Send totals. Refuse an unconditional copy of the names. Restore a memorial if Master Yi declines. A closed outpost leads to inland relief.
- **Shon-Xan** secures grain and highland relays, hears Darha, offers neutral shelter and seeks voluntary Kinkou cooperation. Ask the Sodjoko separately. The moot holds the wharf keys.
- **Houhjo** restores the ferries and the healing service. Request testimony at 57. On refusal hold the remembrance at home. Respect the separate authorities of the island councils and the actual holder of the site.
- **Zhyun** audits the wardens, prepares the festival and repairs the council. Prefer public accounts. Jhin's custody remains a scenario input. Never presume a release to enable an investigation.
- **NIO** audits payroll, supplies the posts, inspects the island and maintains the existing station. Kalan serves Fae’lor alone. A written imperial warrant and a renewed decision in Noxus are required for an expedition. Peaceful contact remains possible.

Give historical AI weights of 8 for the listed eligible route, 2 for the nearest civilian alternative and 1 for other legal choices. Zero invalid choices before weighting. During a verified landing prioritize the existing emergency reply and local relief above ordinary work. Resume the last eligible civilian objective after the emergency. In nonhistorical games give every eligible constitution and ministry equal base weight. Apply the specific 9 to 1 preference for retaining local government over merger in [Five Governments](<990 Five Governments.md>). Do not let these weights answer human votes.

## The shared focus tree

Use prefix ION_reg_ for every row in this section. All five independent provincial tags can begin after their own opening council or river assembly. Require control of their seat. No league is required to send a letter. Durations use 7 days per cost unit. A plus joins required conditions. A slash denotes alternatives. A recorded refusal completes the correspondence, leaving the benefit of the proposed agreement locked. An unanswered letter closes after 14 days with the same result. Preserve the existing 16-day league invitation, 30-day merger and other specific deadlines where applicable.

| ID and title | After | Days | Effect |
|---|---|---:|---|
| `first_letters` · Correspond with the Provinces | local opening | 14 | Ask one other free province for a named clerk. With no target open a local correspondence desk. Grant 10 PP. |
| `terms` · What We Can Promise | first_letters | 14 | Publish three independent permissions covering trade, relief and observer access. Default each to withheld. Grant 1 stability. |
| `delegates` · A Place for Visitors | terms | 21 | A reciprocal clerk gives 10 PP to the initiator. Otherwise train interpreters for 5 PP. |
| `empty_chairs` · Read the Empty Chairs | delegates | 14 | List every missing answer. Permit a single no-fee retry after 45 days. |
| `roads` · Roads to the Next Market | terms | 21 | Improve the capital road once, with the cap substitute below. |
| `scales` · Agree on Measures | roads | 21 | Offer a trade convention. Mutual acceptance activates Common Measures for both. |
| `warehouses` · The Warehouse Keys | scales | 28 | Add one building slot at the seat. No transfer of workshops. |
| `barges` · The Returning Barges | roads | 21 | With a controlled naval base give 4 convoys. Otherwise 30 support items. |
| `market` · A Market Across the Water | warehouses + barges | 28 | Upgrade active Common Measures to Open Markets for the completing holder. Otherwise one 25% industry research bonus. |
| `boats` · Boats for the Wounded | terms | 14 | Record available carriers and open the relief permission. No creation of a fleet. |
| `wards` · Two Houses of Recovery | boats | 21 | Pay 20 support items for a domestic ward giving −2% attrition. No items means wait. |
| `evacuation` · Receive the First Families | wards | 21 | With mutual relief rights offer 20 support items from stock. Acceptance transfers once and gives sender 2 stability. Otherwise spend locally for 1 stability. |
| `missing` · Letters to the Missing | boats | 21 | Acknowledge one local petition. Give 10 PP. Preserve the confidentiality of the shelter register. |
| `homecoming` · Journeys Home | evacuation + missing | 28 | Upgrade domestic ward to −3% attrition and +2% recovery. A present occupation leaves frontier claims open. |
| `observers` · A Seat for the Watch | delegates | 14 | Ask for mutual observers. Never issue a levy order. |
| `signals` · Agree on Warning Signals | observers | 21 | Reciprocal observers receive the same dated coastal warning. The initiating side gains 5 command power. |
| `muster` · The Limits of a Muster | signals | 21 | Publicly record local policy and the officer who may request a vote. Gain 5 army XP. |
| `alarm` · A Day of Bells | muster | 21 | Run a local drill for 5 XP or a consenting exercise for 8 XP to the initiator. Spend no live warning. |
| `stand_down` · Return the Bells | alarm | 14 | Gain 2 stability. Report the expiry of real mandates separately. |
| `grove_map` · Draw the Detours | terms | 21 | A local sanctuary may identify a forbidden crossing. Mark the detour for 5 PP without revealing its interior. |
| `keepers` · Hear the Keepers | grove_map | 21 | Request a consensual local stewardship agreement. Record refusal without assigning hostility. |
| `water` · The Cost Downstream | keepers | 28 | Spend 10 PP on household relief for 2 stability. Read any verified quinlon disruption. Do not trigger a new one. |
| `seasons` · When the Blossoms Return | water | 21 | With local consent gain Seasonal Access. Otherwise a private festival gives 1 stability. |
| `congress` · The Ionian Congress | empty_chairs + any one of market, homecoming, stand_down, seasons | 35 | Convene willing delegates or publish an independent account. Give 15 PP. Attendance carries no votes for absent parties. |
| `own_seal` · Our Own Seal | congress | 21 | Record a preference for autonomous cooperation. Enable the existing local account if eligible. |
| `league` · A League of Provinces | congress | 21 | Enable the existing invitation shortcut for 20 PP. Failure leaves a domestic report and 5 PP. |
| `federation` · Many Provinces, One Homeland | league + completed joint exercises | 35 | Offer a federal council to league members. Activate only for consenting members when two sign. |
| `union_vote` · A Vote on Union | league + completed joint exercises | 35 | Open the existing two-party merger vote. A failed vote leaves membership unchanged. |

**Settlement.** Own Seal and League are alternative first instructions. After 90 days pay 15 PP to reopen the other instruction via decision, bypassing its focus without awarding another reward. Federal membership preserves independence and can precede a later merger. Every league founder must meet the existing charter and faction tests. The vote focus may invite negotiations once. Apply the existing costs only at actual confirmation, then the 90-day merger interval. Use a single record for the focus and decision. A congress can coexist with the Navori assembly. Their chairs have different jurisdictions.

**Recurring effects.** Common Measures gives +5% trade opinion, Open Markets +10% trade opinion and −1% consumer goods factor. Seasonal Access gives +2% stability with consent. A federal signatory gets +3% planning speed and +3% PP gain while at least two members remain. A union of all five replaces the federal bonus with +5% PP gain and +3% stability for the surviving government. Suspend each bilateral right upon war, withdrawal or loss of the relevant seat. Retain the local ward. Do not add a per-partner copy. Replace a capped slot or road reward with 10 PP once.

## What changes in play

| Regional question | Source of truth | Visible consequence |
|---|---|---|
| Provincial cooperation | Bilateral permissions, charter and actual votes | Show the current signatories and the reason a clerk refuses. Trade can continue after a levy refusal. |
| Spirit balance | [Spirit Road](<990 Ionia - The Spirit Road.md>) and [Two Crises](<990 Ionia - Two Crises.md>) | Report each grove and the pool separately. A restored sanctuary cannot close a different breach. |
| Vastayan relations | [Puboe](<990 Ionia - Two Roads from Puboe.md>) and [Qaelin](<990 Ionia - The Songs of Qaelin.md>) | Report Coll's and Akunir's answers separately. A route opens only with its keeper's permission. |
| Imperial pressure | [Three Ports](<990 The Three Ports.md>) and [Watch](<990 Ionia - Calling the Watch.md>) | Distinguish an imperial petition, a signed warrant, a warning and an actual landing. |
| War losses | Family receipt, register breach, restitution and camp status | Display missing people and protected households without inventing their fate. |

Use those records in the decisions panel. Avoid a second numerical score that can contradict actual consent. Keep Emergency as the opening levy policy for each relevant province, with separate local votes, Zed's agreement and explicit mobilization. Preserve every paid formation across government changes.

## Political endings and port settlements

The rows below are additional **local** focuses. Each takes 28 days. Within each provincial tag the listed political endings exclude one another. Keep the underlying civic, investigative and economic work available. The final political spirit replaces any previous ending in that group. Where a foreign signature lapses, remove its benefit and use the ordinary local council until a new agreement. No row creates a new playable country or transfers a champion.

| ID and choice | Required local work | Effect |
|---|---|---|
| `BHL_elders_seal` · The Elders of Bahrl | moot_review | +3% PP gain and +2% stability. Keep shelter names local. |
| `BHL_school_seal` · The Wuju Restoration | wuju_legacy and active school | +4% officer experience gain while a willing teacher remains. |
| `BHL_epool_seal` · The Epool Resistance | border_settlement | +4% core defence while 68 is foreign. On return replace with +3% reconstruction speed for 180 days. |
| `BHL_covenant_seal` · Join the Covenant | covenant_review and actual membership | +3% planning speed during joint defence. |
| `HJO_island_seal` · The Island Accord | public_accord | +3% political power gain and +2% stability. |
| `HJO_merchant_seal` · The Maritime League | maritime_league | +4% dockyard output with a controlled port. |
| `HJO_guardian_seal` · Guardians of Pallas | guardian_training | +4% core defence. Keeps the site owner's veto. |
| `HJO_covenant_seal` · Greater Ionian Covenant | covenant_review and actual membership | +3% naval organization during joint defence. |
| `SXN_moot_seal` · Mountain Moot | local_charter | +3% PP gain. A fully independent ending. |
| `SXN_darha_seal` · The Sacred Mandate | hands_not_votes and Darha's consent | +3% stability. Her advice leaves the moot in office. |
| `SXN_refuge_seal` · Guardians of Balance | ward_routes and active cooperation | +3% recovery while consent persists. |
| `SXN_shadow_seal` · The Shadow Accord | no_secret_warrants and public agreement | +3% planning speed while public oversight persists. |
| `SXN_vlonqo_seal` · The Treaty of Vlonqo | vlonqo_consent and actual treaty | +2% stability and +5% trade opinion. |
| `ZHY_public_seal` · Restored Council | close_docket | +3% PP gain. Withhold unresolved names. |
| `ZHY_kashuri_seal` · Kashuri Directorate | workshop_tools and existing armories | +5% military output and −2% stability. |
| `ZHY_patron_seal` · Shadow Council | patron_inquiry and an accepted clandestine offer | +5% PP gain and −3% stability. Keep the patron unnamed unless independently verified. |
| `ZHY_inquiry_seal` · Kinkou Settlement | investigator_report and consenting witnesses | +3% stability. Preserve the order's independent jurisdiction. |
| `ZHY_yanlei_seal` · The Yánléi Revolution | young_recruits and a signed Order pact | +5% mobilization speed and −2% stability. No assumption of national command. |

After patron_inquiry let the council invite a private sponsor for 15 PP. The offer requires an active interested patron in the scenario. After young_recruits allow a public petition to the Order for 15 PP if it exists. In each case use a 14-day response, refusal on silence, a 45-day retry and the local council fallback. Historical AI refuses secret sponsorship. These arrangements confer no authority over Jhin. The additional five NIO rows are independent of one another except as stated below.

| ID and choice | Required local work | Effect |
|---|---|---|
| `NIO_crossing_list` · The Epool Crossing | claims_clerks and 68 | Ask Bahrl for household totals. On consent open a civilian crossing. Refusal permits a local claims desk for 10 PP gained. |
| `NIO_missing_sailors` · Letters from the Boundary | claims_clerks and 70 | Send a prisoner inquiry to the other shore. Mutual contact grants 1 stability to each once. Silence preserves the list. |
| `NIO_family_quarters` · Winter Quarters | family_correspondence | Spend 20 support items for 2 stability in any held post. |
| `NIO_vigil_letters` · Letters Never Sent | guardian_census and ongoing vigil at 69 | Record Kalan's reasons privately for 10 PP. No reunion and no new appointment. |
| `NIO_final_pay` · The Last Imperial Pay | port_accounts and an agreed handover or actual separation | Settle unpaid local wages for 20 PP and 3 stability once before the last transfer. If already settled give a report alone. |

## Integration decisions

- Use the existing Wuju restoration purchase and Pallas testimony as single transactions. The Bahrl focus chain supplies the memorial and invitation. Charge 20 PP once for active restoration through either interface, or the existing 15 PP conversion for a paid memorial. Never pay both. Replace the memorial's 2 stability once when instruction begins. A refusal keeps the memorial and permits the local ending. One Pallas reply can award 1 stability per eligible signatory through one interface only.
- Leave the proposed emergency breakaways and supernatural questions outside the starting map. The six playable governments suffice for these branches. Syndra's release, Jhin's chronology and the appointment of a host for Zaahen remain separate from focus completion.
- A funded focus checks resources at start and completion. Reserve the cost once. Cancel on loss of required territory or authority, releasing unused reservations. For an optional inaccessible physical site use the 21-day, 15 PP local resettlement substitute in Five Governments. It satisfies local completion only. It cannot grant an office, a signature or a building.
- Decide conflicts in the order of invalidation, existing treaty obligations, dated answers then new requests. Break equal requests for one office by earliest invitation and then stable tag order. Store the parties, due date, costs and result. Reopening the interface or loading a save cannot resolve it twice.

## Acceptance

1. Start each country separately. Verify its seated government, actual starting spirits and local root. Verify split Navori sees the council. Preserve the old unified tree on converted saves.
2. Refuse all foreign letters. Each province can complete congress and its civilian ending. NIO can retain an imperial station without a new war. No unpaid road, school or meeting appears.
3. Have Shon-Xan accept only trade. Withdraw before the delivery date. Check one refund, preserved contact history and no change of levy policy.
4. Sign a federation with two members. Disconnect the surrendering player during a subsequent vote. Both governments survive. Reconnect and confirm voluntarily. Verify one stock transfer and loss of the redundant federal benefit.
5. Attempt to progress through shadow and civilian endings simultaneously. Verify exclusions, actual patron consent, expiring commissions and a public fallback. Verify Pallas and Wuju on both interfaces in the opposite order.
6. Lose each occupied port during work and interrupt the final payroll. Recheck all receipts on reload. Confirm the loss of Fae’lor alone cannot cause a scripted awakening.

These are proposed tests. The Markdown inventory can establish row counts and links. Only a scripted build can establish availability, balance, presentation, AI behavior and multiplayer outcomes.
