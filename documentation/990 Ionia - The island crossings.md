# Ionia · The island crossings

Opening map for the [linked campaign](<990 The First Lands and the Empire.md>). Keep the existing borders and the [75 direct deployments](<990 Ionia - Opening deployments.csv>). The disconnected possessions explain why a local council can offer a berth while refusing to speak for people across the water.

## Which history supplies the map?

The [descriptor](../descriptor.mod) names Runeterra and the Quarior patch. In that order the patch replaces the entire state history directory, then Azir overrides files by name. This leaves 313 populated IDs with one history each. At 62 the active [Zhyun's Pass](<../history/states/62-Zhyun_s Pass.txt>) is ZHY. At 69 [Fae’lor](../history/states/69-Fae_lor.txt) is NIO. The earlier warning about competing owners applies to the [configuration omitting the patch](<990 Worldwide Research Access.md#what-the-files-establish>). Runeterra uses apostrophes in those two filenames where the patch and Azir use underscores. Without directory replacement the two spellings coexist. Never settle that conflict by assuming whichever file happens to be enumerated first wins.

For a fresh campaign require a unique history per ID and the declared ownership table. Report a configuration mismatch before using a conflicting setup as opening evidence. Do not repair it with day-one transfers, duplicate cores, a second colonial startup or a new provincial release. On a continued save respect actual titles, including direct imperial ownership where present.

## What connects the islands

[Connected areas](<990 Ionia - Connected areas.csv>) counts contiguous provinces of the same starting owner, adding only listed sea crossings with both endpoints under that owner. Area numbers rank these sets by size and serve only as reference labels. The calculation uses shared pixel edges from Runeterra's provinces.bmp, Quarior's definition.csv and adjacencies.csv, and the declared state histories. It excludes diagonal contact and listed impassable pairs. An entry can touch part of a state. Count each province once. A crossing shows geographic connectivity, without establishing current access, supply, naval conditions or an operating ferry.

| Government | Areas before / after internal straits | Opening result |
|---|---:|---|
| ION | 10 / 4 | 17 divisions in the capital area, three across 71–74, two on 75–76 and one in Nistaram 57. |
| BHL | 2 / 1 | The Epool and Bahrl crossings are internal. All three divisions remain in the same connected area without passing through 68. |
| SXN | 2 / 2 | Two divisions in 79. One in 78. The southern state touches 77 and has two crossings to 62. Neither gives the moot domestic passage to 79. |
| HJO | 2 / 1 | Sudaro joins Galrin by a strait. Nistaram shares a boundary with 58 but remains under ION. |
| ZHY | 2 / 1 | Two internal crossings at 60. The two crossings to 78 involve another government. |
| NIO | 3 / 3 | Each post contains two divisions and one port. None has a direct internal connection to either other post. |
| NOX | 24 / 3 | All 35 direct divisions and both proposed imperial departure ports lie in the capital area. The other two areas have no direct deployment. |

The [35-state register](<990 Ionia - Coastal States.csv>) agrees with the effective histories on every listed owner and port. All 30 regional port provinces and both imperial departure port provinces touch sea pixels. Five regional states have no port, including the coastal capital state 85. Every division location exists in the bitmap and falls within its own government's state. These checks cover initial history alone.

## What a clerk can promise

**The Epool petition.** Keep passage through 68 a Bahrl question. State 68 touches Epool 65 and Wuju 67. Weh’le at 89 has a separate listed crossing with 68. A signature at that crossing cannot stand in for the Epool seal. Retain the 14-day passage and the inland alternative when consent lapses. An approved land passage requires no port lease.

**Shon-Xan's two harbours.** Use 4947 in state 79 for the [wharf agreement](<990 The Three Ports.md>). Use 272 in state 78 for [Vlonqo's ink](<990 Ionia - Darha and the Shon-Xan Moot.md>). Closing one never closes the other by itself. A moot still sitting at 79 can answer for its own wharf after losing the southern cliffs. A producer retaining 78 cannot lend 79. A recorded change of government or loss of the authority required for a particular transaction still ends that transaction.

**The island letters.** Keep 6978 in 69, 1215 in 68 and 7103 in 70 as distinct harbour records. For the prisoner exchange verify the sender's working port in 70 and the nominated receiver on acceptance. For the harbour contract verify 68 and the receiver. The [island-only letter](<990 Ionia - Council to coast.md>) remains a civilian message after both mainland posts pass out of NIO hands. Do not require a mainland office to forward it. Returning a mainland post never implies that its two original units remain there. Read current unit ownership and follow the transfer agreement without recreating a garrison.

**Named receiver.** Resolve the selected site to 79/4947, 83/6584 or the permitted fallback 89/6933. For each physical shipment store the exact state, province, operator and authority used. Require control of both the state and the actual port province, a positive usable naval base level after damage, and a valid title or applicable civilian lease. On loss, follow the original agreement's cancellation and refund terms. No automatic redirection. If no port qualifies, display the unavailable endpoint and retain domestic work. A letter, a hearing or a private memorial requires no physical delivery unless its own terms say so.

**No fictitious transit.** A visit from Houhjo to 57 requires permission even though 58 is adjacent. The home account at 59 remains possible in isolation. Keep Qaelin's local spring and village choices at 75. A party at 85 cannot claim a physical visit by virtue of both sites having the same owner. Use local stewards for reports and record a character journey only when the relevant story authorizes one. Hold the [watch call](<990 Ionia - Calling the Watch.md>) at the named seat even if an isolated port has a larger garrison. Stock checks remain national under the existing proposal.

## Acceptance

1. On the declared start compare every division row against its province and template. Check the two NIO divisions per post and the SXN division at 1471 in state 78. Confirm that 62 and 69 each resolve once. Repeat the history check without the patch and expect a mismatch report.
2. With the moot and both states held, disable 272 alone during the paid ink order. Refund the undelivered deposit once. Keep the 4947 lease. Reverse the outage during an exchange and expect only the exchange to lapse. Keep completed charter rewards in both cases.
3. Leave the state controller unchanged but lose control of the nominated port province. Load on the reply day. Neither client can redirect the order or pay an arrival bonus. Reopen that port and require a new order under the ordinary cooldown.
4. Close 6978 while 68 and 70 remain held and the island administration remains in office. Suspend island shipping as applicable. Keep the Epool land hearing available. Next occupy the capital and check the separate government restriction.
5. Reject Houhjo's request at 57, complete the Galrin testimony, and compare the public account with an admitted visit. Confirm that the HJO charter still closes without transferring Nistaram.
