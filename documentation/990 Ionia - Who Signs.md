# Ionia · Who signs for the First Lands?

12 December 2026 · Campaign proposal. [The five governments](<990 Five Governments.md>) supplies the map, opening hearing, league rules and voluntary union. [The three ports](<990 The Three Ports.md>) owns the international timers and transfers. Every route here can reach a domestic settlement with all four neighbors outside the league and the occupation still present.

## What the public sees

A petitioner arrives with a copy of a promise made during the retreat. Her village agreed to house the wounded for one winter. An official has entered every family on a list for service next year. She asks who can strike out a name.

- **Karma** can uphold the promise and make the next request voluntary. If the coast is attacked, Darha must decide whether to risk her own standing to defend a village that refused the levy.
- **Irelia** can summon the official before an assembly. The hearing costs time during reconstruction. The woman may learn that the order was issued by someone who fought beside her.
- **Shaito** can return the list at the end of a tour or retain it by decree. A clerk in a neighboring province can walk out and take the only certified copy home.
- **Xayah** first asks who was living on the proposed route before the village was built. A promise made between two human councils cannot authorize passage through a sanctuary.

This petitioner is an original scene. The question concerns the power conferred by an old promise. The legislation below applies to Navori and consenting signatories. It cannot change a foreign roll.

## The rules common to the four governments

Use [the existing constitution graph](../common/national_focus/ION_provincial_990.txt), [events](../events/ION_constitution.txt), [ideas](../common/ideas/ION_constitution.txt) and [debates](../common/decisions/ION_constitution.txt) with the changes below. Names in the tables are exact IDs. Cost units are seven days at normal focus income. PP means political power. Stability and war support awards are points. Percentages for ideas are factors. Event numbers without a namespace refer to ionia_constitution. Use the proposed namespace ionia_public_record for new events.

**Entry.** ION_terms_of_union (5) follows ION_hear_the_provinces. Require the convened council at an owned, controlled 85, original ION, no capitulation or civil war and a working mages government. At .1 hear the province petitions first (+2 stability), the veterans (+15 army XP) or the groves (+20 PP). Even a vacant provincial delegation leaves civil petitions. This is agenda order. Any levy platform and either local charter can lead to any eligible government. Run the petitioner's opening immediately after .1.

**Ratification.** Choose exactly one of the four ratification focuses. Require a present, available candidate and recheck all conditions before paying. Set ION_constitution_ratified and exactly one constitution flag, remove ION_unhealed_wound, promote the chosen leader and issue that route's first motion once. Keep the existing mages group and spiritualGuidance leadership subtype to preserve the [appointment effects](../common/scripted_effects/ION_campaign_characters.txt). Label the governing institution separately. The [opening history](<../history/countries/ION - Ionia.txt>) registers the four candidates and Zed. Registration alone conveys no command. Separate the automatic commander grants inside the Shaito and Xayah promotion effects from taking office. Keep the separate Xayah command decision with the added requirement of her express field consent. Offer Shaito his existing organizer commission for 25 PP once while he holds the Mandate and is available, using the existing skill values. Existing paid roles persist. Suppress Karma's advisory modifier while she leads and restore an already hired appointment only when eligible again.

**Timing.** The player has 14 days for each domestic motion. Default to the first free eligible civilian alternative specified below. Use a dated pending record and resolve once. Hold the next dependent focus until its motion has resolved. Cancel a ratification in progress if its candidate or seat becomes invalid. A completed ratification survives occupation. Suspend new domestic decisions and foreign signatures during loss of the seat. Outstanding emergency powers expire on schedule. Other pending domestic motions lapse to the stated default without granting a territorial reward. On return resume the same chapter with its paid history.

**Continuity.** If the incumbent leaves after ratification, first apply the Zed and Xayah rules below. Otherwise use the sitting institution as an acting council with a generic portrait, no personal traits or automatic commander. It can finish domestic legislation, answer a warning and sign a temporary standstill. It cannot accept a province, initiate liberation or dispose of territory. After 30 days in possession of the seat, spend 15 PP to reconfirm a returning eligible incumbent or 25 PP to elect a permanent collective chair of the same institution. Only the latter grants ordinary signing rights without the named leader. An acting council has a free collective confirmation after 90 days if neither option was taken. Keep a single institution and one effective signature at all times. A civil-war splinter receives neither the parent's mandates nor its paid claims.

## Karma · The right to say no

[The letter from home](<990 Ionia - The Empty Cup.md>) gives Shon-Xan a direct hearing with Darha before or after constitutional settlement. Keep its relief roll separate from every grant of levy authority.

[Darha's decision at sea and the silence of Jakgri](<Lore/Ionia and Noxus - Cast and Allegiances.md>) leave room for both intervention and mediation. The monks cannot promise that a past incarnation will answer. Karma accepts the chair on condition that the council publish what every community actually promised.

| Focus | Cost | Result |
|---|---:|---|
| ION_ratify_provincial_compact | 5 | Compact gives +6% stability factor and −8% recruitable population factor. Event .2 chooses ward pacts or mediating circles. |
| ION_put_the_compact_to_work | 5 | After ratification and .2 give 30 PP. Add 4 stability if the shelter record is presently consensual. Ward pacts add 12 XP. Open the local petition. |
| ION_compact_moots | 7 | After the petition and the preceding focus establish the enduring compact. Give one 50% industry bonus and 2 stability. Improve infrastructure once at a legally held 79, otherwise at 89, otherwise use the 10 PP cap substitute. |

**.2 Ward pacts** give +6% core defence and −5% PP gain. On an active invasion warning, once per warrant, spend 15 PP to offer shelter to one participating province. On consent within 14 days transfer 30 unreserved support items from ION to it. Require the stock at dispatch and delivery. Refusal or expiry costs only the delegation fee. **Mediating circles**, the default, give +10% PP gain and +2.5% stability factor. Once per warning they waive the 15 PP public hearing charge. No hearing compels a province to mobilize.

**ionia_public_record.1 · The unfilled column.** Remove the household names, default, for 2 stability and a permanent restriction on repurposing this list. Alternatively pay 20 PP for a fresh call for paid carriers. After 21 days gain 40 support items once from local workshops and no stability. The new volunteers do not enter a provincial roll. No named family can be counted twice. The petition is settled when the response is recorded.

**Ending · The open moot.** The annual record names every province that declined. A compact with no signatories governs Navori alone. With a league it publishes a schedule of voluntary contributions. If a promised shelter list was breached and never repaired, publish the objection and withhold the consent bonus. A united state keeps the separate levy votes. A foreign withdrawal does not dissolve the moots.

## Irelia · A chair with a term

[Irelia's wartime leadership and the families who refused her consolation](<Lore/Ionia and Noxus - Cast and Allegiances.md>) support an assembly in which veterans can lose a vote. Her confrontation with Duqal belongs to the past. Her first opponent here is a minister who claims her name authorized a requisition.

| Focus | Cost | Result |
|---|---:|---|
| ION_ratify_joint_assembly | 5 | Keep Irelia. +8% PP gain and +4% construction speed. At .3 choose procurement or inspection. |
| ION_publish_the_ministers_acts | 5 | After .3 give 25 PP. Procurement gives one 50% industry bonus. Inspection gives 4.5 stability. Open the minister's hearing. |
| ION_a_second_confidence_vote | 7 | After publication and the hearing, .7 settles the term. A failed vote changes who signs. It does not erase the assembly. |

**.3 Reconstruction**, default, gives +8% civilian factory construction and +2.5% consumer goods factor. **Inquiry** gives +4% stability factor and +10% enemy spy negative status factor. Without the intelligence system retain the stability and use 5 command power once in place of the spy modifier.

**ionia_public_record.2 · The minister's copy.** The original order mentions lodging alone. Publish the correction immediately, default, losing 10 command power down to zero and earning the households' confidence. Or leave the official in place for 20 XP and record the uncorrected list. Inspection also exposes the missing signature. Procurement can establish the same evidence by paying 15 PP for a 14-day audit before the vote. The audit never erases an uncorrected order. A free retraction before the vote removes that order and costs the 20 XP award back, requiring the XP to be available.

**.7 The count.** Each of three domestic benches has one vote. Households support a corrected register. Artisans support procurement or a completed reconstruction budget. Veterans support a published inspection, a completed audit or a defensive war in progress. Display the three reasons before starting and recalculate at completion. No foreign abstention lowers this total. With two votes, regular session, default, gives 4.5 stability and 30 PP. With at least two votes and a live warning or a defensive war, extend the emergency for 90 days instead for 25 XP and 2.5 war support. Once during that term waive the domestic emergency declaration fee for an ION-administered roll only. Expiry returns to ordinary sittings without the regular-session award.

With fewer than two votes, Irelia relinquishes the chair and may retain her existing military commission. The Assembly Presidium acts immediately. Lose 3 stability. After 30 days spend 20 PP to correct the order and hold a new count once. Success restores Irelia without replaying .7. Otherwise the collective chair can be confirmed under the continuity rules. Both results satisfy the vote focus. Do not initialize Irelia again on reload over a recorded loss.

**Ending · The minutes are public.** A returned Irelia reads out the rejected order. A permanent presidium prints the tally alongside the name of the minister. In an ongoing emergency the report states the actual expiry day. Neither the coast nor the standing army votes on behalf of independent provinces.

## Shaito and Zed · The custody of the rolls

Shaito's authority is a political invention of this campaign. The [record of the resistance](<Lore/Ionia and Noxus - Cast and Allegiances.md>) does not establish him as its historical commander. A successful Mandate puts a civilian registrar at the head of a national supply office. A later transfer to Zed makes the distinction between military command and access to names the central conflict.

| Focus | Cost | Result |
|---|---:|---|
| ION_ratify_national_mandate | 5 | Seat Shaito. +15% mobilization speed, +5.5% war support factor, −6% PP gain. At .4 choose rotation or requisition. |
| ION_a_regular_supply_command | 5 | After .4 give 30 XP. Rotation adds 2.5 stability. Requisition adds 650 legacy infantry items once. Issue a written receipt even if no province provided a list. |
| ION_the_return_of_the_rolls | 7 | After supply command, .8 discharges or extends authority. Resolve any resulting walkout before the final national report. |

**.4 Rotation**, default, gives +5.5% army recovery and −3.5% training time. **Requisition** gives +12% arms factory construction, +12% mobilization speed and −6.5% stability factor. Its initial enactment also gives 4 war support and costs 4 stability. The petitioner's lodging list is marked for reuse. A provincial government still has to surrender its own names separately.

**.8 Return**, default, removes requisition, applies rotation, records discharge and gives 4 stability. **Extend** replaces rotation with requisition for 120 days, adds 4.5 war support and costs 2.5 stability. Clear the active sunset flag and preserve the original vote in history. At expiry end requisition, restore rotation and close domestic emergency access. Award no second discharge. A protest already filed remains on the docket. Requisition chosen at .4 also has a 180-day maximum from enactment if the player avoids .8. The focus still reads the original supply choice and can pay its equipment award once. Record initial policy separately from current policy.

**The walkout.** In the live decision, only an ION holding 79 can hear this dispute and the player must invite the penalty. Replace that test. On extension with an outstanding Bahrl breach in an ION-held or shared record, or when such a breach enters the record during extension, open ION_resolve_a_provincial_walkout automatically once. Run .11 and apply ION_unresolved_rolls (−13% PP gain and −6.5% stability factor). An independent SXN may withdraw its delegation. Its territory never becomes the site of an ION civil war through this event.

- **Mediate.** ION_mediate_the_walkout costs 25 PP after restitution. Remove the penalty, end requisition and restore rotation, give 3 stability. Bahrl's local [ten-day process](<990 Five Governments.md>) controls its own breach. If Bahrl refuses or disappears, spend 20 PP over 21 days to destroy Navori's copy. This satisfies mediation locally and leaves the foreign grievance intact.
- **Compel a sitting.** Retain ION_force_the_delegations_to_answer for 25 PP only at peace under mages with unresolved breach, a legally integrated and controlled 79, no independent SXN and no current civil war. Show the risk and require affirmative confirmation. Preserve the existing 22% chiefdom revolt originating in 79. Remove the walkout modifier and suspend constitutional signatures until the conflict ends. Never hand a clone of a champion to both claimants. The victorious parent resumes its chapter. A victorious breakaway closes the old mandate with a dissolution report and keeps its actual territory, technology and treaty liabilities. AI weight zero.
- **Publish the dissent.** After 60 days without resolution the chair can concede the register for free, default on day 90. Remove the penalty, cancel requisition, restore rotation and lose 4 stability. Preserve the breach and deny the discharge XP. Do not wait on a foreign player. Cancel pending local destruction work on settlement, refunding an unfinished project once.

**Zed's executive.** Require the Zed levy platform, Mandate, present mages government, effective Shadow service at 83 and a separate commission. Keep [25 PP for the command and 35 for installation](../common/decisions/ION_campaign_characters.txt). A public or covert agreement qualifies for service. Only a public agreement can support the joint watch with Shen at 87. The [Kusho record](<Lore/Ionia/The price of Kusho's secret.md>) explains why cooperation on witnesses does not reveal the whole case. On installation choose to lodge the list with the public clerk for 15 PP or seal it within the Order for free. A sealed list counts as a contested domestic register for the same walkout on extension. Mediation requires every contested copy to be returned or destroyed. Coercion still requires a genuine Bahrl breach. Surrender the sealed copy through the destruction remedy. Free recall or loss of the agreement, the seat or 83 returns office to eligible Shaito, otherwise the acting council. Recheck before any signature and on load. During loss of 85 record the successor immediately but suspend signatures until the seat returns. Returning to office never restores a destroyed copy. Keep the separate volunteer agreement independent.

**Ending · The empty registry or the sealed archive.** Print the acting signatory, the office that holds the last copy, the number of provincial rolls actually administered and the end date of any emergency. Discharge, recorded dissent and a surviving directorate each close the book differently. Conquest cannot turn an inherited breach into consent.

## Xayah · Who may close the road?

[Puboe, Houth and Kouln](<Lore/Ionia/Who speaks for the groves.md>) establish three different problems. A delegation can split, restoring magic can cost a family its home and a ward maintained for protection can become a drain. The Hills and Nature's Retreat are separate mod sites. Their stewards are original offices. Xayah can agree to chair a treaty council with the power to halt incursions. She cannot accept a human appointment to rule every tribe.

**A route to office without foreign help.** After the hearing, take [ION_orders_groves_hear_the_groves and ION_orders_groves_first_quinlon](../common/national_focus/ION_provincial_990.txt), four units each. Keep state 77 owned and controlled. At [the grove hearing .10](../events/ION_orders_groves.txt) fund representation for 25 PP or take 10 PP and hear the ordinary petition. After 14 days from the first quinlon, .11 can grant joint custody with funding or active wards at a held 87. The 35 PP access alternative grants passage alone. A dispute pays 15 PP once and closes the site until redress. Require funds before every paid choice. With no valid site suspend talks without a payment. Preserve [45 PP redress](../common/decisions/ION_orders_groves.txt) for a disputed or suspended site and .12 joint custody on a valid return. Extend that decision to replace an access-only contract, surrendering its modifier on successful replacement.

**ionia_public_record.3 · The two keys.** With joint custody and the terms focus complete, offer a right of closure and a public register of displaced households. Pay 20 PP for a 14-day consultation. Require both undertakings, Xayah's availability, the functioning council and joint custody throughout. She accepts these specific terms on success. Decline either for free to retain joint custody alone. Retry after 30 days. Cancellation from site loss or absent candidate refunds the paid consultation once. No faction or second tribe is required. Access-only, a disputed ward, a registered character or an army appointment cannot substitute for her agreement. Record consent separately and recheck at ratification. The funded domestic route costs 45 PP before any offset from the agenda.

| Focus | Cost | Result |
|---|---:|---|
| ION_ratify_vastayan_covenant | 5 | Following ionia_public_record.3 and the two commitments, Xayah chairs. Give +5% core defence, +4.5% stability factor and −6% civilian factory construction. Constitution event .5 selects guides or sanctuary patrols. |
| ION_an_assembly_at_the_grove | 5 | After .5 give 2.5 stability. With guides and active passage improve 77 once. With patrols give 20 XP. During suspension sit at 85 and withhold the physical reward. |
| ION_a_covenant_among_peers | 7 | After the assembly and the petition ruling give 45 PP and 3 stability once. Record participants and whether the Hills’ chair remains in office. |

**.5 Treaty roads** give −6% supply consumption while the guides serve. **Sanctuary patrols**, default, give +7.5% core defence and +2.5% training time while the agreement holds. The patrols can defend a closed road. The optional second quinlon at 73 requires the Hills agreement, four focus units and a separate 21-day answer. Accept the Retreat's right to shut its own route or lose that community's guides. Never backdate a signature to the first quinlon.

**ionia_public_record.4 · The house on the old road.** After the grove assembly let the stewards close the crossing for 60 days, default. Suspend guide benefits and keep the family housed. Alternatively pay 25 PP for relocation over 28 days, requiring consent from the household and stewards represented by the two-key agreement. Keep the route closed until completion. Award 2 stability and reopen only with current permission. If the agreement fails, refund an unfinished relocation and keep the crossing closed. An acting council can record the closure. No choice assigns a fate to the survivors of Houth.

**Breach and occupation.** If the state seizes the keys, clear Xayah's political consent, remove the active service modifier, record a breach and seat the acting treaty council. Loss of 77 suspends her commission and site effects without blaming the community. Respect the [live reconciliation of the Hills and Retreat](../common/scripted_effects/ION_orders_groves.txt). Renewal requires valid joint custody and a new consultation. While still under a caretaker, her successful consultation also counts as the 15 PP confirmation, with no second charge. After permanent collective confirmation, renewed consent restores the service only. Her personal field role follows its own agreement. Never recreate the founding award or the infrastructure. A collective chair cannot appropriate the keys.

**Ending · Two seals on the map.** Identify which roads are open and who has authority to shut them. A suspended treaty ends with an empty seat named in the final report. A restored forest, a safe settlement and renewed fertility are separate claims. No focus guarantees all three.

## What every government must build

The middle focus on each political route opens the budget. Its closing focus can proceed in parallel with reconstruction through independent prerequisites. A country still uses its ordinary single national focus queue.

| Focus | Cost | Prerequisite and effect |
|---|---:|---|
| ION_a_reconstruction_budget | 5 | Any middle focus. Give 30 PP and infrastructure at 85, substituting 10 PP if capped. |
| ION_finance_the_guilds | 6 | Budget. Exclusive with national yards. Give cooperative workshops (+6.5% factory output and +6% civilian construction) and a slot with civilian factory at 83. If lost, use 88 then 85. |
| ION_commission_national_yards | 6 | Budget. Exclusive with guilds. Give directed yards (+9.5% factory output and +4% consumer goods factor), a slot with military factory at 85 and −1.5 stability. No dockyard or naval qualification. |
| ION_exchange_school_instructors | 5 | Either investment. Give 30 XP and one 50% research bonus using rt_provincial_infantry for the [18 eligible infantry studies](<990 Ionia - The Provincial Schools.md>). Retire the infantry_weapons category reference here. |
| ION_the_common_services | 5 | Instructors. At .9 choose service in common (+8% planning speed and +4% army organization) or civil supply (default, −4% supply consumption and +14% infrastructure construction). |
| ION_after_the_emergency | 7 | Services resolved and the political closing focus completed. Require any walkout to be closed. Set ION_ordinary_year_reached once and deliver .10 even during war. Title it **The annual account** if a war or temporary emergency remains. End no war through this focus. |

**A classroom can survive a closed frontier.** A compact that uses the guilds can commission instructors at home after the ferry refuses to sail. The 50% bonus applies to one eligible infantry study. It does not purchase a support qualification. Follow [Field Care](<990 Field Care.md>) to learn support_weaponry, produce the new kits and equip the first medical company. Neither the old support items from Weh'le nor the construction of a military factory grants the new kit design. The [coastal license](<990 The Three Ports.md>) still needs a domestic port and its own focus. Losing a foreign agreement suspends the local service it paid for and leaves completed studies intact.

**The shelter test.** On a unified save use the existing valid local consent trigger. On the split map use a genuinely delivered aggregate or an explicitly restored and reauthorized shared record. After local restitution allow Bahrl to send that reaffirmation for free once within 30 days of a renewed ION request, without stock or PP rewards. Refusal preserves the grievance history. A local register that never left the halls, a seized copy, a destroyed copy or a blank chair gives no consent bonus. A later breach revokes the live test without reclaiming a reward paid in good faith.

**.10 Final account.** Give 35 PP, plus 3.5 stability for valid current shelter consent, 15 PP for documented restitution of a shared breach and 15 XP for actual discharge without forced expiration or defaulted dissent. Count each historical act once even if two tags recorded it. Use the actual leader and four council replies. Show the signatory for each of 68, 69 and 70, any outstanding return offer, the status of the ward, emergency expiry and any unresolved obligation. A government with no agreements receives a full domestic ending. Further diplomacy remains playable.

**ION_review_contributions** remains available every 270 days after ratification at 30 PP for 2 stability. Compact refunds 10 PP, Assembly gives 10 XP, Covenant gives 10 command power, Mandate gets the standard stability alone. This review cannot reinstate a chair, reset the vote or lift a walkout.

## When the empire sends a warrant

Use the [shared coastal events](<990 The Three Ports.md>) exactly once. Print the actual issuer from [the Noxian government](<990 Noxus - The Empty Throne.md>) and distinguish a colonial petition from an imperial warrant. A displaced administrator cannot promise a post it no longer holds.

| Signatory | Preferred reply to an expedition | What can outlive a change of office |
|---|---|---|
| Karma | Request a standstill. If rejected, offer shelter or a mediated hearing under .2. | Existing wards retain their actual dates. A standstill binds the next chair. |
| Irelia or the Presidium | Convene the hearing. Put an emergency renewal to .7 only when it is still pending. | The published record survives a failed vote. An expired term cannot be reopened by a second warning. |
| Shaito or Zed | Keep mobilization local. Invite explicit provincial petitions. | The seal and the requisition deadline survive a recall. Neither chair can use the order's volunteers without agreement. |
| Xayah or the treaty council | Request a standstill and preserve every community's road closure. | Route rights follow the signatories. Recovered territory conveys no permission to reopen a ward. |

An eligible permanent government retains all three warning replies. Acting councils can make the hearing, standstill or local response under existing authority. For offensive recovery keep the shared 35 PP decision and its live holder checks. For peaceful co-existence retain the separate 25 PP acceptance of an independent NIO compact. The Provincial Compact is a domestic constitution. It never sets the coastal compact flag. Revalidate pending voluntary union and territorial decisions after a change of signatory. Cancel an unsigned territorial proposal on succession without changing a signed treaty. A prior warning, hearing waiver or paid invitation cannot be claimed again by a successor.

## AI, migration and checks

Use relative ratification weights 3 compact, 3 assembly, 2 mandate, 2 covenant. Double the matching named levy choice for Karma, Irelia and Shaito. Quarter compact weight in war, quadruple mandate under defensive attack and triple covenant after a groves-first agenda with valid consent. Set ineligible weights to zero. A groves-first AI with a held 77 and enough PP funds the hearing and attempts consultation once before comparing routes. After refusal or 60 days without funds choose among eligible alternatives. Preserve the existing .2–.5 weights, excluding unaffordable choices. Prefer correction 4 to 1, ordinary sessions and discharge 4 to 2, reversing the last two during a defensive war if eligible. Choose closure over relocation 3 to 1 below 50 PP, reverse otherwise. Prioritize mediation over coercion. No AI action counts as another human's vote.

For an old ratified save prefer one completed ratification, then one unambiguous active constitution flag. Preserve the incumbent, previous payments, existing leader commissions and any recorded consent. An access-only legacy Xayah remains in office provisionally with a free 30-day consultation window. Require explicit acceptance of both commitments for future signing. Silence moves the office to the acting council. An undated active extension receives a single 30-day review window on conversion. For contradictory constitutions preserve the current office, freeze new signatures and offer an explicit choice among the recorded routes with no rewards. Store the result and retire incompatible active modifiers. No perpetual extension on reload.

Use a unique motion number per country and docket. Save outstanding payments, policy history, incumbent, current right of signature and absolute expiry. Process loss of site or office, then expiry, then a valid reply, then rewards. A late reply cannot resolve a successor's motion. Use the earliest accepted proposal for a disputed asset and reject stale transfers. Recovery from the same save must not reissue kits, factories, authority, votes or units.

### Structural comparison against the live files

[64 domestic routes](<990 Ionia - Domestic Routes.csv>) cover two local charters × four paired levy choices × four ratifications × two investments. Each order includes both focuses of the chosen levy platform. All nineteen constitution IDs and their cost values match the current file. The examples respect declared prerequisite groups and exclusions and include the proposed hearing connection. All nineteen appear across the routes. The three routes without a Hills requirement take 67–69 focus units in these examples. The Covenant takes 75–77 before the separate consultation waits. These are sample paths across the two currently separate trees. The check does not evaluate event availability, funds, competing character roles, timing, site access or the live selection of a single tree.

### Acceptance cases

1. On the split start refuse all invitations and preserve 85. Reach each ending via guilds and again via national yards with each of four levy choices. Use the funded Hills route where needed. Verify zero automatic provincial calls and zero compulsory transfers.
2. With the Compact and no access to 79, finish the moots at 89. Breach the register after the middle focus. Confirm the final report withholds the later bonus. Reauthorize after restitution and check the initial bonus never repeats.
3. Under procurement leave the order uncorrected, decline audit and stay at peace. Expect a single artisan vote and a caretaker. Repeat with inspection and correction. Expect at least two votes. Reload on the last day of a renewed term.
4. Extend the Mandate with Bahrl and Shon-Xan outside the league. Lodge the breach on day 119. Expiry ends the economic privilege but the hearing continues. Destroy the copy and mediate. Confirm no revolt in a foreign 79. Repeat with integrated 79 and explicit coercion.
5. Hire Zed under covert terms. Confirm that his executive appointment cannot convene a joint Kinkou patrol. Lose 83 during a territorial offer. Check succession, the unchanged discharge deadline and cancellation of the unsigned offer.
6. Buy access alone at 77. Verify the covenant is unavailable. Convert to joint custody, consult, ratify and lose 77 during relocation. Refund once. Restore the site and renew the agreement while the acting chair serves. Verify no second appointment fee.
7. Save before .10 with one returned post, one foreign holder and one active negotiating counterpart. Compare both multiplayer clients after a change of government. Confirm the same historical grievance, actual border, unexpired treaty, PP and study progress.

These are design acceptance cases. Static graph checks cannot establish runtime focus selection, character promotion, synchronization or the visual result.
