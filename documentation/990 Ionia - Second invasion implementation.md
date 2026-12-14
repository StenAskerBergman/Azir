# The second invasion in the 990 campaign

14 December 2026 • Implementation and static test record

The [evidence review](<990 Ionia - Second invasion evidence.md>) separates published scenes from campaign inventions. The triggers here follow the map and diplomacy. There is no scheduled 997 declaration.

## How to exercise the campaign

Run a fresh 990 game with Runeterra, Quarior and Azir. The launch preview for ION resolves to a fresh debug start. Use separate saves for the variants below. Native tests remain outstanding.

1. Complete NOX_return_to_ionia as Noxus. While its war goal remains valid, open Decisions → The Second Invasion in one of the five seated provinces. A guest register costs 10 political power and seven days. The weekly NIO hearing requires the colony to hold Fae’lor and remain able to talk to Ionia. A returned Fae’lor must suppress the hearing.
2. Declare against ION. Noxus chooses whether to fund provisions. Charging the colony requires an actual co-belligerent subject controlling its own Fae’lor. Its council can spare the ferries at a political cost. These are one-time imperial and colonial scenes. A separate colonial war can trigger local relief without the imperial expedition.
3. As ION, BHL, SXN, HJO or ZHY, enter a conflict with NOX or NIO. Verify a seated government receives one choice of village recruitment, common command or monastery sanctuary. A second opponent should leave that choice intact. The government’s charter and previous commitments affect AI preferences. An outsider can give shelter without declaring war.
4. Occupy a previously held coast for one daily check and return it. No report should be confirmed. Repeat with the same opponent for two observations. Check the counter, save after the first observation and reload. The same coast counts once. The original three colony states require actual provincial ownership and control when tracking begins.
5. Offer civilian rooms from another seated province. Bahrl needs its civilian register and restitution for a breach, Shon-Xan its moot, Houhjo its ferries and Zhyun its council. Check two simultaneous offers and a seat loss during the seven days. Interrupted preparations return 10 political power. The first completed offer reserves the hearing. The recipient may refuse after the cost has been incurred. A confirmed placement gives both governments a temporary spirit.
6. Make peace with one opponent, then the other. Only the last peace removes the wartime spirit. Test a restored coast and a ceded one. A later restoration should still be recognised. Choose local discharge, harbour cooperation or a revenge movement where eligible. The common granary opens bilateral charters, which the partner may decline. These choices do not transfer land, levy powers or command of an alliance.
7. For multiplayer, use the same build and game rules. Compare both clients after a save during the placement, a refusal, a second front and the last peace. Record the checksum and daily simulation speed.

## Boundaries and decisions

The first daily wartime observation supplies the baseline, including on an old save. An earlier loss cannot be inferred. The guest register and hearing are simplified from the design studies. Neutral hospitality is a targeted decision. A charter shares temporary modifiers. The existing constitutional walkout, civil war, negotiated union and colonial settlements keep their own gates. No character is moved or granted a role. The [Sion account](https://universe.leagueoflegends.com/en_US/champion/sion/) and NOX_unleash_the_juggernaut support news of his release. With the 365-day spirit active, a confirmed Noxian occupation during an imperial offensive triggers a dispute about recruitment in ION. The spirit provides no destination, so the hearing leaves his location unconfirmed. The five individual responses, a confirmed Sion landing, equipment reserve, delayed reconstruction and inheritance across a change of tag remain outside this implementation.

**ION-06 and ION-06a remain open.** The opening status of Tuula, Nanthee and Syndra was put to the author on 14 December. The war system makes no assumptions about them. ION-07 and the current roster remain intact.

**Currency release default remains open.** The economy branch is already an ancestor of main. The separately registered Azir - OWB Economy Preview goes after Runeterra - Azir, without the old research preview. The rule under Gameplay is Treasury and Trade Economy. Test Enabled and Disabled in separate fresh starts. Check Ionian Provincial Coin for all five governments, Noxian Marks for NIO and NOX, then compare monthly upkeep, trade, quarterly processing and reload. Run the same tests without the overlay to check the baseline. The active playset was left unchanged.

The optional build now derives its infantry archetype from the loaded model. This keeps the old identifier on the earlier research baseline and the consolidated identifier in the shared checkout. The generator and checker use the same mapping. A permanent host import needs the author's release choice. Keep the host descriptor, preserve local changes to the twelve overlapping runtime files, and carry the generated graphics in the deployment package. The generated graphics are ignored by Git. Never run the overlay alongside a folded copy.

## Static evidence

- python -B tools/check_ionia_second_invasion.py checks references, matching coastal IDs, hooks, spirits, refund sites, focus availability and localisation.
- The general validator reported the same 261 issues on the c93be93 focus and localisation baseline and the candidate. It does not simulate events.
- The economy checker regenerated 225 files with 13 currencies and 33 equipment targets. The refreshed preview matched those bytes. The playset was inspected without launching HOI4.
