# Winter’s Claw · WIN

## Role & Objective

Design Sejuani’s response to a failed hunt in the Freljord branch at `03d9348d`. Let the player put their remaining stores into a mobile war host or into a compact between the winter camps. Both endings keep Sejuani accountable for her people and preserve WIN’s authority.

## Strict Technical Guardrails

Read `Runeterra/history/countries/WIN - Winter's Claw.txt`, `history/units/WIN.txt`, `common/characters/WIN.txt`, `common/national_focus/generic-freljord.txt` and `freljord_shared.txt`. `WIN_sejuani` rules from Ornnkaal (253). WIN starts with 16 divisions using ordinary infantry and cavalry. It holds 255 Yadulsk, leads URS/BKT/FOC and has access with ICC. FOC answers to WIN, BKT to URS. Start the winter decision outside the later Destiny gate. Preserve Sejuani’s historical Gather weight, the existing Council and `MRE_request_help_frejord` with its independent acceptance and transfer chain.

WIN owns `common/decisions/WIN_winter.txt`, `events/WIN_winter.txt`, its English keys and one winter episode. Allow one foreign request at a time. Use a phase, one deadline and idempotent receipts. Faction membership gives no authority over a voluntary answer or relic. [Regional contracts](README.md)

## Lore & Asymmetric Doctrine Constraints

Sejuani’s war leaders value strength and expect their warmother to take the same risks. Her council already has a reason to discuss peace. Kriek’s Cauldron report is a lead, Olaf can join the expedition in the fiction, and Udyr’s intervention belongs to the river pact. Their participation grants no new command role. Bristle and Sejuani’s True Ice flail are personal. [A Death Knot](https://universe.leagueoflegends.com/en_US/story/sejuani-color-story/) · [Dead of Winter](https://universe.leagueoflegends.com/en_US/story/dead-of-winter/) · [Silence for the Damned](https://universe.leagueoflegends.com/en_US/story/silence-for-the-damned/)

## Prefilled Doctrines & Counterfactuals

- **Warmother’s War Host.** At `WIN_call_the_winter_council` choose two provisioned sorties. Bring at least one party home to unlock a seasonal expedition reserve. Committed escorts leave the camps short. Failed sorties still spend stores. The endgame is a mobile host held together by Sejuani’s own example.
- **Camp Oath.** Hold 253 and 255 through a paid 60-day provisioning round. Earn a camp recovery decision and a network of local wardens. Assembling the whole host interrupts the round. The camp route works domestically if all foreign offers fail.
- **Pivot.** Pay 50 PP and stand down for 60 days. Lose the current sortie or camp round. Begin a fresh cycle before enjoying the other policy. MRE wars and shared focus history continue.
- **Sejuani hears the peace speaker.** Credible if she publicly suspends the next expedition and accepts Gunnak’s opposition after a failed hunt. `WIN_seek_winter_terms` gives AVA 30 days to accept or refuse `WIN_winter.10`. `.11` grants one season’s relief. `.12` or expiry leaves the original deadline. Historical AI prefers a provisioned expedition.
- **Sea approach.** `WIN_sound_the_sea_approach` sends `WIN_winter.20` to URS after Kriek’s report and payment for a usable embarked route. Confirm actual port access. The map’s five Ursine straits are domestic. Answer `.21` bars passage, `.22` offers withdrawal. WIN returns `.23` when withdrawing or `.24` when pressing on. Settle within the same 30 days. A safe return, defeat and return empty-handed are distinguishable. Relic custody and relief remain author decisions.
- **Ice-Road Sledge Trains.** An ordinary engineer prerequisite and a funded domestic trial grant `WIN_ice_road_sledge_methods` and enable `WIN_ice_sledge_equipment_1`. Gate research, grant, domestic employment and both equipment levels by exact/current and original WIN. Disable licensing. The timed mobility service consumes a fixed lot shown to the player. Physical captures or legal shipment yield finite stock. Use a verified 2D equipment binding. Preserve knowledge across defeat and policy changes, and revalidate production after annexation or civil war.

## Immediate Execution Task

On authorization, deliver the failed-hunt council and domestic responses first. Then add the WIN-owned offer and withdrawal chains. Test refusal, loss of port access, changing control of 253/255, both orders of two human responses at expiry, and reload before settlement. Test an eligible WIN subject receiving MRE’s independent offer. Keep the WIN reserve separate from MRE’s existing aid flags and territorial payments.
