# Ionia · Calling the watch

Proposed fresh campaign rules for the [five governments](<990 Five Governments.md>). Preserve the author's two local policies, Emergency opening, separate Order agreement and explicit mobilization. A watch is optional. No peace, charter, hearing, school or provincial ending requires raising one.

## The missing orders

The [startup action](../common/on_actions/ION_coastal_watch.txt) puts split ION in the Navori tree and skips the old initializer. The [authority trigger](../common/scripted_triggers/ION_coastal_watch.txt) excludes Navori. The old [volunteer decision](../common/decisions/ION_coastal_watch.txt) requires that authority even with a signed agreement. Removing the exclusion everywhere would also open commands over other governments. Keep the unified path for an intact legacy campaign.

On the split map initialize each roll at its own seat once, even before a council convenes. Preserve existing variables where present. Use separate decision categories for local business and the Order. Scope each locked [template](../common/scripted_effects/ION_coastal_watch.txt) to its own lawful payer. Keep its division cap of one. Never create all three in each capital.

| Seat and location | Who sees the call | Opening values | Formation |
|---|---|---|---|
| 66 · 6860 | BHL | Emergency, loyalty 65, autonomy 75, threat 65 | Bahrl Coastal Watch, 10% experience |
| 79 · 3330 | SXN | Emergency, loyalty 60, autonomy 75, threat 40 | Shon-Xan Coastal Watch, 10% experience |
| 85 · 5247 | ION | No agreement, no pending approval | Order of Shadow Volunteers, 20% experience |

Use the existing ION_bahrl and ION_shon_xan state variable prefixes and ION_zed country prefix. Initialize capacity 6,000, commitment zero and mobilization state zero. Set local policy 1 and the agreement flag. Attach only the matching state modifier, replacing its predecessor on change. Values 0, 1 and 2 mean Local, Emergency and Standing. Keep the Order outside this scale. Show active authorizer, remaining permission days, cost, free stocks, available people and earliest completion date.

## The province votes

Use the [local prices and durations](<990 Five Governments.md#who-can-call-the-watch>). A vote authorizes one seven-day call during a 30-day window. A declaration gives Emergency 60 days. Count activation as day zero. Expire before completion on the boundary. Show a warning starting on vote day 23 or declaration day 53. Let the council relinquish its remaining window for free. A new vote costs the usual fee. Relinquishing an emergency leaves its 180-day cooldown intact.

Require an independent, functioning local government owning and controlling its seat and exact assembly province. A confirmed peaceful union substitutes its surviving government at the same local seat. A faction leader, occupier or government holding a core alone has no authority. The council itself takes the vote decision. No other player can approve on its behalf. Do not collect a vote fee if the Emergency charter waiver is available. Consume the waiver on issue. Block policy changes during a call. A completed policy change retires unused votes under the old terms. The 90-day policy cooldown begins on completion, including an accepted free change. Retaining the same policy does not restart it.

At dispatch record exactly one basis. Local uses its vote. Emergency prefers the owner's defensive war, then its declaration, then a vote. Standing uses the policy itself. A volunteer or ally joining a foreign offensive supplies no defensive authority. If the recorded basis ends, cancel the pending call. A new legal basis requires a new click. Canceling releases an unexpired vote for the remainder of its original window. Delivery consumes it.

## A separate signature at the Placidium

**The second seal.** At the end of ION_order_volunteer_terms open the volunteer negotiations already named in the [platform](../common/national_focus/ION_provincial_990.txt). The player sees two blank lines on the document. One permits the Order to offer service. The other calls people into the field. Taking the platform fills neither line.

1. **ION_negotiate_zed_volunteer_authority** costs 50 PP. On the split map require a convened, independent ION holding 85, open negotiations and current public or covert [Shadow service at 83](<990 Ionia - The Spirit Road.md>). Replace the legacy authority-score test for this route. Require the Order to be functioning and Zed able to sign. No appointment, chair, other province's approval or disclosure of witness names is required. Confirm the price and the right to withdraw. On acceptance set ION_zed_volunteer_authority only. Cancel before acceptance for free. A refusal of Shadow service leaves the public repair route available.
2. **ION_call_order_volunteers** costs 10 PP. Require the signed agreement and still-valid terms, 85 and the resources below. Start a seven-day call. Set ION_zed_order_approval_current for this transaction alone. Neither a change of chair nor a declaration of war starts a call. Publishing covert terms without a break in service preserves the signature.
3. **ION_revoke_zed_volunteer_authority** costs 25 PP for voluntary revocation. End the agreement for free on loss of the Order's service, its signatory or ION jurisdiction. Clear pending approval immediately. Reopening public terms restores the opportunity to negotiate. It never restores the old signature or pays the old reward again.
4. **ION_demobilize_order_volunteers** is free. On revocation start the same three-day release automatically for a delivered contingent. Loss of a political chair alone gives no such order. Keep the 50 PP negotiation expense distinct from the refundable call fee.

## What reaches the depot

All three existing templates contain six legacy infantry battalions. Quote 6,000 people and 600 compatible legacy items for each call. Recompute from the effective battalion if definitions change. The two provincial fees are 10 command power apiece. The Order charges political power. Require actual free manpower and stock at dispatch and on the due day. No deductions from deployed divisions. Preserve the independent 600-person Bahrl requisition.

| Government | Opening replacement estimate | Including one watch | Industrial work at 0.43 / 0.50 | Local route |
|---|---:|---:|---:|---|
| BHL | 150 | 750 | 322.5 / 375 | One starting factory in Wuju, state 67. |
| SXN | 250 | 850 | 365.5 / 425 | Zero starting factories. Use practice yards under Command, the [district workshop](<990 Armies and Husbandry.md>) at 79 for 50 PP over 70 days, or compatible imports. |
| ION | 1,350 | 1,950 | 838.5 / 975 | Reserve 600 above current reinforcement commitments if planning the Order call. |

Derived from [direct deployments](<technology-990/990 opening reinforcement demand.csv>) and [base production costs](<990 Production and replacement lines.md>). These examples assume a uniform model, no initial surplus and replacement of every opening deficit first. Actual free stock governs. A new ordinary kit from the separate research family cannot satisfy this demand. Research slots alone cannot fix Shon-Xan's shortfall.

**Worked example.** Shon-Xan opens its workshop on day zero with enough PP. On day 70 it receives a factory and still needs production. Wait until the actual reserve reaches 600. During peace under Emergency, spend 10 PP for a vote and then 10 command power to call. If 599 remain at completion, return the command power and retain the vote until day 30 of that vote. If replenishment reaches 600 by vote day 22, a second call can complete on day 29. On day 23 the old vote cannot carry a new call through day 30. A refusal to send names to Navori changes none of these figures.

**The faster local route.** The [highland relays](../common/national_focus/SXN_provincial_990.txt) supply 200 infantry_equipment under either charter if 78 is available. Assuming no losses or prior replenishment, this leaves 50 items for the existing army and 600 for the watch, costing 279.5 or 325 IC. The grain moots supply 50 support items and reduce neither figure. Under Command, moot → command charter → practice yards takes seven focus units or 49 normal days. Adding the relays takes the sequence to 63 days. A working factory at 79 cancels an unfinished workshop with its prescribed refund. For AI already pursuing the uninterrupted 49-day route, reserve the 50 PP and skip the workshop. Reconsider if that route closes. Under the defensive charter keep the workshop available independently of foreign consent.

## Delivery, return and succession

Use one persistent serial per roll, with payer, authorization, price paid, deadline, receipt and terminal reason. Set pending state 3 on dispatch. Reject a second dispatch. Recheck jurisdiction, civil war, capitulation, exact site and continuing permission daily. Resolve losses first, then expiry, then prior commitments in dispatch order with ties by seat 66, 79, 85. Recheck balances after each payment. Do not postpone a failed call until replacement stocks arrive.

On success move to 4, record the permanent delivery receipt and deploy at full funding once. The combined engine and scripted deduction must equal the quoted amounts. Do not carry over the legacy 80% creation factor. The commitment variable records the original authorized headcount while active. It cannot issue replacement manpower. On failure clear the due day, approval and pending state and return the actual call fee once to its payer. Cancel before a union transfer and include any refund in the payer's closing accounts. Never refund a vote or completed negotiation for a failed call.

After delivery a provincial policy change, peace or loss of the seat ends future authority over the roll without deleting the field unit. A lawful commander may stand it down for free over three days. Use state 5 until release is possible. If fighting or encircled, wait for a permitted ordinary disband or a confirmed loss. Return only surviving personnel and stock through ordinary disband accounting. Clear commitment on release or confirmed destruction. Record state 6 and keep the delivery receipt permanently. The old cooldown must never reset a paid roll. Preserve receipts through liberation and voluntary union. Never search by player-editable division name alone.

**AI.** Keep Emergency by default. During a defensive war call when funded. In peace wait for the full initial deficit to clear, a current local threat and 10 spare command power after the call. Prefer a vote to declaring an emergency solely for one call. Prioritize the SXN workshop before spending on permissions. For ION negotiate only with valid service, a defensive war and at least 60 PP beyond protected expenses. Recheck eligibility before spending the last 10. Do not demobilize during an active defensive war unless terms end.

**Acceptance.** The [406 expected cases](<990 Ionia - Watch calls.csv>) cover each authorization, its boundary days, loss of jurisdiction, rival spending, shortages and repeated delivery. A rival debit means the previous transaction leaves insufficient free stock. Condition day zero tests dispatch. Day seven tests resolution. The table measures call fees alone. Repeat with a save on day six, then a client reconnect and an old delayed callback after resolution. Separately test a union with two local rolls and stock for only one, a published agreement, a revoked agreement during combat, an independent SXN with a closed port, and a legacy unified save. Confirm each stock change, fee, template cap and receipt. These are design expectations. Actual creation, disband and multiplayer behavior remain unverified.
