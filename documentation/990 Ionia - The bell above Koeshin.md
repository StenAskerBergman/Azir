# Ionia · The bell above Koeshin

Evidence and conditional design for [ION-07](<Ionia Development Ledger.md#decision-register>). The starting date remains open. This chapter supplies alternatives for the author. No implementation or character removal is authorized.

## Who hears it

I read the complete **Story** section of [The Battle of Koeshin dialogue transcript](https://wiki.leagueoflegends.com/en-us/Universe%3AThe_Battle_of_Koeshin). The separate Courtyard section has a player narrator and optional conversations. I read all four conversations and their alternate replies. [Stories at the shrine](<990 Ionia - Stories at the shrine.md>) records the accounts and all four flat comics. I did not play the client event. [Riot's patch notes](https://www.leagueoflegends.com/en-us/news/game-updates/patch-25-14-notes/) establish the release context.

- Kennen recognizes a danger while speaking with Xin Zhao. He sets out to consult Shen and Mayym. Xin Zhao volunteers to help below. Kennen offers guidance and directs him toward the local spirits. Nothing in that exchange puts a Demacian army under Kinkou orders.
- Yunara first wants access to Kennen. Their shared acquaintance gives her a reason to trust Xin Zhao. He asks for his own reason to trust her. By the time the immediate danger passes, his link to his king has cost him something tangible. The encounter ends with Yunara still concerned about what has happened elsewhere.
- Kennen recognizes Yunara and is surprised by the state of her watch. She wants answers from the current Eye. The alarm reveals a violation of the hidden sanctuary. The written scene ends with the journey onward. It does not show the final choice of host.
- The courtyard guide describes a traveller helping the settlement while the player makes offerings. The Ready Hand, Branchwarden, First Spirit and Burning Shade belong to that optional framing. Do not recruit four national officers or infer that Xin Zhao personally made every offering.

The [Mayym entry](https://wiki.leagueoflegends.com/en-us/Universe%3AMayym) describes her transition into teaching. Her continued consultation fits the [earlier account of her family and students](<Lore/Ionia and Noxus - Cast and Allegiances.md#the-succession-mayym-once-expected>). A master's advice supplies no evidence that she reclaimed Akali's former office. Kennen says he has spoken to Shen. The available exchange does not give Mayym a recorded vote or put either master at the village.

## Evidence surrounding the alarm

| Material examined | Consequence for the record |
|---|---|
| [Pilgrimage](https://wiki.leagueoflegends.com/en-us/Universe%3APilgrimage) synopsis and production notes | Xin Zhao and Kennen narrate. All 11 flat screens read. Kennen names Raikkon and Xin Zhao describes the royal ship. |
| [Beginning of the End](https://wiki.leagueoflegends.com/en-us/Universe%3ABeginning_of_the_End) synopsis and selected notes | The Demacian catastrophe is presented as a vision. It cannot change the active king or Demacian roster. |
| [The Truth](https://wiki.leagueoflegends.com/en-us/Universe%3AThe_Truth) introductory recap and all 17 flat screens | The foreign sapling prompts the inquiry. Kennen invited the visitor. The village danger, the alarm and the visions occur in sequence. The recap gives no absolute year. |
| [The Warning](https://wiki.leagueoflegends.com/en-us/Universe%3AThe_Warning) introductory recap and all 14 flat screens | The village incident diverted attention. Kennen explains Yunara's responsibility for Zaahen. Xin Zhao pledges assistance and enters an ordeal separated from her. The return to the Viscero belongs to that ordeal. |
| [Bo Yang](https://wiki.leagueoflegends.com/en-us/Universe%3ABo_Yang) individual entry | The former shipmate and arena companion died at Kalstead according to this account. His appearance in the ordeal gives Xin Zhao a personal reason to hesitate. Keep Bo Yang out of the living roster. |
| [Twilight's End](https://wiki.leagueoflegends.com/en-us/Universe%3ATwilight%27s_End) synopsis and notes | The summary describes the sacrifice and the Rose's discovery. The film remains unviewed. A reference to Swain and Raum is insufficient to establish a subsequent attack. |

Keep the [Demacian chronology conflict](<Lore/Ionia/Two crossings to Demacia.md>) visible. The relative order is useful even if the approximate 989 dating changes. The consultation, village relief, discovery of the breach and host outcome are four separate facts.

## The report on the council table

For fresh campaigns replace the guest decision's fire_only_once restriction with a persistent requested flag and a request number. Freeze that number on the DEM reply and the delayed .6 timeout. Only a matching pending request may settle. Clear the requested flag solely on the refunded interruption below. Retain the completed or refused receipt on conversion. A stale timeout cannot cancel a later request.

Use one written record for the [Spirit Road hearing](<990 Ionia - The Spirit Road.md>) and the [visiting instructor](../common/decisions/ION_visiting_champions.txt). Preserve the distinction between the game's Kinkou jurisdiction at 87, the site of the village emergency and the hidden temple. Do not assign new map coordinates from this transcript. The hearing uses 87 for access to witnesses.

| Established condition | What Ionia hears | Demacian and imperial consequences |
|---|---|---|
| Living seneschal, no established crisis | The wardens can certify their current watch. No firsthand village report yet. | Keep the current DEM office and ordinary guest request. A paid lesson cannot advance the pilgrimage. No Rose discovery. |
| Village emergency actually recorded | Families can tell the council about the two defenders. Kennen's report records whom he consulted. | Retain DEM registration. Suspend new invitations while Xin Zhao is away. Neither country receives an extra commander. |
| Alarm confirmed, outcome unknown | Yunara has returned. A second witness can confirm the alarm without knowing the name of the prisoner. | Suspend instruction and hold the final account open. Keep the vision out of Demacia's war ledger. No automatic release on a timer. |
| Sacrifice established before the opening or by an authorized later outcome | The council considers the abandoned responsibility and the surviving families. A local witness cannot offer custody of an absent prisoner. | Suppress living appointment and guest service. Preserve testimony, historic service and prior costs. Record the Rose finding only where the matching encounter is established. No automatic imperial research or invasion. |
| Converted save without reliable evidence | Mark the outcome unresolved. Present testimony that can be independently established. | Preserve existing offices pending reconciliation. Block a second assignment where host and seneschal records disagree. Never infer death from an expired visit. |

**ionia_koeshin.1 · A request for a witness.** After the existing gate hearing, offer a local account for free where the village incident is known. Allow 14 days to request Kennen's corroboration, requiring his availability and consent. Silence leaves the village account intact. If a valid account already exists, append only the newly learned fact. This supplies wording for the existing hearing. No repeated stability, manpower, appointment or second temple modifier.

**ionia_koeshin.2 · The empty place.** On a confirmed change of status, update all affected offices before resolving pending visits. Retain the [25 PP request](../common/decisions/ION_visiting_champions.txt), 45-day response and [120-day instruction](../events/ION_visiting_champions.txt) on the living route. Add availability to [the existing terms](../common/scripted_triggers/ION_visiting_champions.txt) at request, reply and delivery. A crisis interrupting an unanswered request closes it with a single 25 PP refund and restores eligibility only after a verified living return. A normal refusal remains spent. End teaching already begun without a refund. Keep previously earned instructor history. Do not refund an old high-command appointment. A living return never resets a completed visit.

**ionia_koeshin.3 · What the survivor knew.** On a confirmed post-crisis account, let ION retain a sealed witness statement or publish a short account of civilian relief within 14 days. Default to sealed. Both choices close the local question for the Spirit Road. Only publication adds the village to the public settlement account. Neither reveals the sanctuary, advances the Rose's knowledge or changes a foreign government. AI prefers the sealed account three to one. The local account remains optional for every constitution.

**Checks.** Test each opening separately. In the living branch let DEM accept on the same day the alarm arrives. Invalidation takes priority. Expect one refund, no teaching and no duplicate on reload. Repeat after successful instruction has begun and expect no refund. In the completed branch verify no living high-command option and no new guest request even with joint custody. In the unresolved branch confirm that declining testimony cannot kill a character. A late report never resets the original hearing or awards its effects a second time.
