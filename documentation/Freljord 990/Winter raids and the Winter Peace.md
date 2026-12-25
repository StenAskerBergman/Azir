# Winter raids and the Winter Peace

## Author decision · 19 December 2026

The author [approved the three systems](codex://threads/01a289a2-9bee-7752-bfa4-6a3e13370a1d) with limited survival raids when the camps genuinely need supplies. [The v2 handoff](<E:/Downloads/Freljord_990_Complete_Production_Handoff_v2.md>) covers WIN_E01_O04 and WIN_E10. [Sejuani’s biography](https://universe.leagueoflegends.com/en_US/story/champion/sejuani/) and [A Death Knot](https://universe.leagueoflegends.com/en_US/story/sejuani-color-story/) ground her duty to bring the warband home. The pact with [Ashe](https://universe.leagueoflegends.com/en_US/story/champion/ashe/) is a player choice. Stated rates and thresholds are campaign rules.

## Local decision

Choose restraint at The Raid That Made Us. Choose raids at Warfare in the Dead of Winter. [Winter Survival](../../common/decisions/FRE_freljord_decisions.txt) offers full raids and, for an intact restraint pledge, limited ones. A full raid requires confirmation under restraint. Cancelling returns 25 PP. The AI preserves its oath. The separate Winterspike expedition remains outside local raiding.

[Eligibility](../../common/scripted_triggers/WIN_local_raids.txt) checks a shared controlled frontier, at least 25 weapons in the target stockpile, diplomatic restrictions including access in either direction and the Winter Peace. Recheck on arrival. The six geographical neighbours are AVA, DAV, ICC, LFR, SWF and VLR. Political ties, access and equipment can narrow this list. No starting stockpiles were added. The host needs at least 1,000 available manpower and 100 spare infantry weapons.

Limited eligibility requires active rationing, Lean Winter, an uncovered hunt failure or a current field army shortfall of at least 250 infantry weapons. A prepared hunt alone cannot justify a raid. Loss of need recalls the party without breaking the oath. [Preparation](../../common/scripted_effects/WIN_raid_equipment.txt) reserves 100 weapons, returning the same count in standard 990 kit. Variant mix can change. [The expedition](../../common/scripted_effects/WIN_local_raids.txt) commits 250 or 500 warriors for 14 days at 15 or 25 PP. All targets share 120 days of recovery from departure. A recall returns warriors, equipment and PP. Time spent and defensive preparation costs remain.

| Outcome | Base weight | Limited / full cap | Casualties | Army XP |
|---|---:|---:|---:|---:|
| Success | 55 | 150 / 300 | 25 | 5 |
| Withdrawal | 30 | 75 / 150 | 75 | 3 |
| Ambush | 15 | 0 / 0 | 150 | 2 |

Winter Warfare and Raidbound Host each multiply success weight by 1.2. The [defender](../../events/WIN_local_raids.txt) can spend 15 PP to halve success weight and double ambush weight, spend 10 PP to halve loot caps rounded down and reduce disruption, or leave supplies exposed. Silence defaults to exposed after 12 days. Loot uses the target’s stockpile. Full raids cost up to two points of stability and 25 opinion. Limited raids cost 10 opinion and no stability. Subject raids notify the overlord.

## The oath

[The Borders We Choose](../../common/national_focus/WIN_freljord_focus.txt) waits for a military policy. Defence satisfies conservation. Raiders must secure supplies via relief, a successful Cauldron expedition, a limited raid bringing back weapons or Feed the Warband. The review waits for a pending confirmation or expedition. It awards 50 PP and The Warmother’s Word once. Launching a full raid or betraying the agreement removes the restraint bonus or earned spirit and applies [A Promise Broken](../../common/ideas/WIN_restraint.txt) for 180 days. A past PP payout is not repeated or clawed back. Other vows keep their original events.

## Treaty and native checks

Either [Ashe](../../events/AVA_freljord_events.txt) or [Sejuani](../../events/WIN_freljord_events.txt) may offer peace for 30 PP. One 21-day offer may be pending. [Signing](../../common/scripted_effects/FRE_winter_peace.txt) recalls an expedition against AVA and gives both sides 30 opinion. One agreement can be signed per campaign. Both [decisions panels](../../common/decisions/FRE_winter_peace.txt) show probation. At 180 uninterrupted days only the proposer earns 50 PP and five points of stability. Both remain protected. Mutual release is immediate on acceptance. Formal notice after probation takes 30 days. [War](../../common/on_actions/FRE_winter_peace.txt) or deliberate betrayal closes the agreement, removes goodwill and costs the aggressor 50 PP, five stability points and 75 opinion. The [victim](../../events/FRE_winter_peace.txt) can rally or reassure the camps. Frostguard reads the cleared or live bilateral flags.

On d0707ea plus shared local changes, run the five Python checks for local raids, equipment, peace, opening and Winterspike. Static checks simulate outcomes, cancellation and repeated settlement and inspect the treaty hooks. The repository validator reported the same 94 existing issues before and after. Native verification pending. Use fresh WIN, then a checkpoint during preparation. Compare both stockpiles, losses, guard choices, expiry, cancellation and a second raid before cooldown. Verify a shortage ending and a mid-raid peace both recall the party. Verify both treaty initiators, refusal, interrupted peace, a single day-180 award, withdrawal, betrayal after the oath award and reloading a pending offer. Check each player's view in multiplayer separately.
