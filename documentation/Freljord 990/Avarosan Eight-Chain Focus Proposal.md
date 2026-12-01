# Avarosan focus tree proposal

Ashe starts in Rakelstake with a confederation, a shortage and a reputation she still has to earn. The player makes commitments early, delivers them through focuses and decisions, and faces their consequences when choosing how to govern. The campaign can end with a viable Avarosan settlement while the wider Freljord is still divided.

This proposal reconciles the supplied design and Hyara reference with the Freljord branch at `03d9348d9424b77940c7a2553b56f2cab354ec91`. The branch already defines `ava_focus`, recruits `AVA_ashe` and imports the shared Destiny branch. Its 17 private focuses cover Ashe's vision, military, forges and trade, naval development and air. The Azir checkout has a fallback selector and belongs to a different mod stack. Build the expansion into the existing Freljord `ava_focus` and use stock sprites for new nodes. [Regional baseline](README.md) · [Technical handoff](Regional%20Technical%20Handoff.md) · [Prior Avarosa dossier](Avarosa%20design%20and%20lore%20dossier.md)

## The eight chains

| Chain and opening focus | What the player decides now | What pays off later |
| --- | --- | --- |
| The Legacy of Avarosa · **Our Past** | Read Grena's quest as a duty to the living or an injunction to carry the old traditions forward. Decide later whether the bow should be a public sacred symbol or a symbol of service. | The bow stance opens a political legitimacy focus. At the final settlement, public rites and earlier statements determine the terms in which people accept Ashe's rule. |
| The Bloodsworn · **Our Warmother** | Recall Rakelstake and the marriage. Decide if Tryndamere's people retain their own muster or are invited to drill alongside Avarosan hosts. Rival warmothers ask for equal levy terms in either case. | The terms shape the army branch. Local muster helps negotiated levies. Joint drill helps central integration. Treating the clan as a disposable reserve makes later cooperation harder. |
| The Gathering of Tribes · **A Tribe Reborn** | Hear the Ebrataal, Stonepicks, Red Snow and Ice Veins. Promise one priority project in addition to reaffirming Ashe's standing obligation to protect the Ebrataal. | Four different projects compete for time and supplies. Delivering the named project wins that delegation's contribution. A broken promise costs stability and access to its contribution until restitution. |
| The Harder Path · **The Snow Followers' Oath** | At the harvest festival, hear Hildhur and the survivors. Offer a public pardon to rank-and-file followers, order individual trials, or require restitution and a monitored oath. | A funded pardon or completed restitution opens the reconciliation route. Trials support centralized justice or negotiated law. Any later political ending reports the victims' and newcomers' treatment. |
| A Nation Worth Building · **The Fertile South** | Reserve winter supplies for established hearths or share them with new arrivals. Decide how the wealthy hearths contribute and whether to turn tools over to the levies. | Granaries and roads make a supply commitment deliverable. A choice to divert supplies helps the army immediately and can break a pledge. The harvest outcome modifies the final settlement. |
| The Darkin's Shadow · **An Unnatural Fury** | Hear Tryndamere's account and choose between backing an inquiry into the horned swordsman or asking him to remain with threatened hearths. | Pursuit delays his help. Duty and later restraint make his clan's voluntary support available. The route can end with a local hearthguard even if he is absent. |
| Our Estranged Sister · **Our Broken Sisterhood** | Recall why Ashe broke with Sejuani. Offer frontier terms or prepare to hold the border. | Winter's Claw has its own answer. A limited peace can become a later conversation only if both sides uphold it. Refusal or renewed hostilities can unlock military preparation. Wider integration uses the existing regional system. |
| The Forgotten History · **Question the Frostpriests** | Decide whether to open an independent record and fund a search of nearby ruins. | Contradictory accounts justify inquiry. A documented discrepancy can affect local religious policy. Any disclosure of Lissandra's secrets must come through its own Frostguard-controlled response. |

Grena's death, the finding of the bow, the Ebrataal rescue and the Bloodsworn bond are opening memories under the supplied campaign premise. The player determines what those events require of Ashe in 990. Exact dates for the harvest festival and Darkin developments remain open. Treat the festival route as the campaign's adaptation of *The Harder Path* and check whether prior shared gameplay has already settled relations with the Snow Followers before presenting their appeal. The three political institutions and the precise tribal demands are campaign proposals. [Ashe biography](https://therune.lol/lore/champions/ashe/) · [Riot's Warmother comic](https://universe.leagueoflegends.com/en_US/comic/ashewarmother/issue-1/) · [Tryndamere biography](https://therune.lol/lore/champions/tryndamere/) · [The Harder Path](https://therune.lol/lore/stories/ashe-color-story/)

## Tree layout for approval

Each suffix below takes the prefix `AVA_story_`. Coordinates are absolute. Entries marked `existing` reuse their current node. Parentheses with an OR give alternative prerequisites. Multiple prerequisites joined by + are all required. New focuses use `cost = 5` unless marked 14 or 70 days. The five-focus spine takes 126 days at the normal rate and side branches can begin after the fourth node. Names and first-pass rewards are specified here for review and balance testing.

| ID suffix · title | Grid | Prerequisite | Reward and any additional gate |
| --- | --- | --- | --- |
| `our_past` · Our Past | 30,1 | — | 14d. Grena's Dream records hearth or warrior commemoration. |
| `our_origins` · Our Origins | 30,2 | our_past | 14d. Recall Maalcrom and the bow, then choose a public statement of duty or inheritance. +10 PP. |
| `our_warmother` · Our Warmother | 30,3 | our_origins | 28d. Rakelstake and the Bloodsworn muster agreement. |
| `tribe_reborn` · A Tribe Reborn | 30,4 | our_warmother | 35d. Open tribal petitions and the work that can fulfill them. |
| `dream` · The Dream of Avarosa | 30,5 | tribe_reborn | 35d. +3% stability. Unlock the domestic political fork once its conditions are met. |
| `burden` · The Burden of Leadership | 25,5 | tribe_reborn | +20 PP. Present the warmothers' expectations. |
| `bow` · The Bow of Avarosa | 25,6 | burden | The Reincarnation Question records present stance. |
| `first_equals` · The First Among Equals | 25,7 | bow | +3% stability after staking Ashe's authority in front of the delegates. |
| `woman` · A Woman, Not a Goddess | 24,8 | first_equals | Requires service stance. +4% stability. |
| `chosen` · Avarosa's Chosen | 26,8 | first_equals | Requires public sacred stance. +25 PP and +2% stability. |
| `bloodsworn` · The Bloodsworn Marriage | 35,5 | tribe_reborn | +15 PP. Reaffirm the bargain and address rival tribal claims. |
| `last_people` · The Last of His People | 35,6 | bloodsworn | +15 army XP if allied NBC participates, +15 PP for a local memorial otherwise. |
| `challengers` · Challengers to the Warmother | 35,7 | last_people | +3% war support after handling a challenge over the levy obligation. |
| `fury` · An Unnatural Fury | 35,8 | challengers | Opens the Darkin inquiry or duty choice if Tryndamere can take part. Otherwise recognize his absence and open the local defense fallback. |
| `temper` · Temper the Rage | 35,9 | fury | Resolve duty or the expedition's return. Never changes NBC command or transfers Tryndamere. |
| `champion` · The Warmother's Champion | 35,10 | temper | Loyal warband cooperation gives +25 army XP. Local hearthguards give +15 army XP if cooperation is unavailable. |
| `gathering` · The Gathering of Tribes | 20,5 | tribe_reborn | Opens fulfillment decisions and displays the recorded promises. |
| `ebrataal` · Honor the Ebrataal | 14,6 | gathering | Enable Ebrataal legal protection decision. |
| `ice_veins` · Walk with the Ice Veins | 18,6 | gathering | Enable winter access agreement. |
| `red_snow` · Remember the Red Snow | 22,6 | gathering | Enable coastal escort contribution. |
| `stonepicks` · Stonepicks' Craftsmanship | 20,6 | gathering | Enable public workshop contribution. |
| `snow_oath` · The Snow Followers' Oath | 20,7 | gathering | Festival appeal or a hearing on terms already agreed. |
| `justice` · Justice or Mercy | 20,8 | snow_oath | Choose pardon, individual trials or restitution with an oath. |
| `one_people` · One People | 20,9 | justice | Final tribal report. +3% stability if a priority promise is kept and Ebrataal protection is in force. |
| `fertile_south` · The Fertile South | 9,5 | tribe_reborn | Choose winter supply allocation. |
| `granaries` · Winter Granaries | 9,6 | fertile_south | Unlock civil winter provisioning. |
| `displaced` · Shelter the Displaced | 7,7 | granaries | Admit additional households as a pledge or retain the existing allocation. |
| `hearths` · The Hearths of Avarosa | 7,8 | displaced | +1 infrastructure in an eligible owned, controlled AVA core with capacity, else +15 PP. |
| `workshops` · Permanent Workshops | 13,7 | granaries | +1 civilian factory with a slot in an eligible core, else +20 PP. A separate authorization fulfills any Stonepicks promise. |
| `roads` · Roads Through the Snow | 9,7 | granaries | +1 infrastructure in an eligible core with capacity, else +15 PP. Enables joint supply delivery. |
| `markets` · Open the Tribal Markets | 12,8 | workshops + roads | +25 PP. Negotiate voluntary provisioning payments. |
| `bread` · Bread Before Blood | 9,8 | roads | Choose whether to reserve supplies or transfer them to the levy. |
| `feed` · Feed the Confederation | 9,9 | bread + (hearths OR markets) | Settle the food promise and award an outcome spirit. The existing shortage swap retains its branch gate. |
| `levies` · Rally the Tribal Levies | 40,5 | tribe_reborn | +20 army XP. Choose local and joint readiness terms consistent with any Bloodsworn pledge. |
| `guard` · Avarosan Hearthguard | 40,6 | levies | Add a defensive home guard spirit. |
| `bowmen` · Train the Tribal Bowmen | 38,7 | guard + existing `AVA_frost_archers` | +15 army XP for integration into the hearthguard. Existing archery reward still comes from Frost Archers. |
| `winter_training` · Winter Survival Training | 40,7 | guard | Infantry gain a small winter readiness benefit. An Ice Veins pact makes the bonus stronger. |
| `protect_hearthlands` · Protect the Hearthlands | 40,8 | winter_training | Train settlement patrols and resolve any available Ursine warning. |
| `shield` · The Shield of Avarosa | 40,9 | protect_hearthlands | Improve defensive preparation. A kept Red Snow pledge can contribute coastal escorts. |
| `united_force` · A United Fighting Force | 40,10 | shield + bowmen | +25 army XP. An honored Bloodsworn muster earns an additional +10 XP. |
| `sisterhood` · Our Broken Sisterhood | 44,5 | tribe_reborn | Open the WIN frontier chain and show the current state of talks. |
| `truce` · Offer a Winter Truce | 43,6 | sisterhood | Offer only under the agreed WIN interface. Local frontier investment is available when no offer can be sent. |
| `tribal_war` · Prepare for the Tribal War | 45,6 | sisterhood | Requires hard-line opening posture, refusal, invalidation, or active war. A pending offer or operative truce keeps it unavailable. +25 army XP. Existing regional systems govern claims and war goals. |
| `frostpriests` · Question the Frostpriests | 48,5 | tribe_reborn | Hear the inherited account and start an oral history inquiry. |
| `frozen_north` · Investigate the Frozen North | 48,6 | frostpriests | Fund an inquiry on AVA-held ground or collect witness accounts from home. |
| `bear` · Resist the Bear's Influence | 46,7 | protect_hearthlands | Set rules against coercion and protect vulnerable hearths. Handle Hyara's warning only if received. |
| `shelter` · Offer Avarosan Shelter | 44,7 | sisterhood + displaced | Invest in shelters. A Notai guarantee requires the separate NTA request and consent. |
| `imperial` · Resist Imperial Expansion | 48,8 | shield | +3% war support. Check for an actual relevant foreign threat before naming an invader. |
| `harder_path` · The Harder Path | 25,11 | dream + justice | Requires pardon or restitution. Exclusive with authority and summon. |
| `forgive` · Forgive the Snow Followers | 25,12 | harder_path | Certify that the settlement or its first restitution payment has taken effect. |
| `end_feuds` · End the Blood Feuds | 25,13 | forgive | +3% stability after compensation hearings. |
| `wanderers` · Welcome the Wanderers | 25,14 | end_feuds | Fund domestic waystations and confirm shelter terms. |
| `peoples` · A Confederation of Peoples | 25,15 | wanderers | Establish the protection charter. Keep a funded appeal available for broken obligations. |
| `dream_fulfilled` · Avarosa's Dream Fulfilled | 25,16 | peoples | 70d. Protection ending. Strong version requires protected Ebrataal and a kept or repaired priority promise. |
| `authority` · Authority of the Warmother | 30,11 | dream + justice | Exclusive with harder_path and summon. |
| `one_law` · One Law | 30,12 | authority | Establish common courts. A broken protective pledge is heard under the new law. |
| `centralize_warbands` · Centralize the Warbands | 30,13 | one_law | Reorganize AVA forces. Honor a local muster deal by seeking revised terms or record the breach. |
| `challenge_elders` · Challenge the Tribal Elders | 30,14 | centralize_warbands | Open public accountability or fast-track emergency orders at a stability cost. |
| `administration` · Avarosan Administration | 30,15 | challenge_elders | Establish a permanent supply and levy administration. |
| `united_kingdom` · A United Avarosan Government | 30,16 | administration | 70d. Central government ending. Present a kingdom only when the shared Ice Crown has actually been achieved. |
| `summon` · Summon the Warmothers | 35,11 | dream + gathering | Exclusive with harder_path and authority. |
| `customs` · Guarantee Tribal Customs | 35,12 | summon | Protect local customs under public limits on coercion. |
| `shared_levies` · Shared Levies | 35,13 | customs | A negotiated levy draws a greater contribution from the priorities honored earlier. |
| `assembly` · The Tribal Assembly | 35,14 | shared_levies | Establish local voting and a procedure to amend or make restitution on pledges. |
| `warmothers` · A Confederation of Warmothers | 35,15 | assembly | Establish obligations by consent. |
| `one_north` · One North, Many Peoples | 35,16 | warmothers | 70d. Assembly ending. Report regional union only if separately established. |

The five-focus spine uses free cells immediately beneath the existing political root. It runs alongside `AVA_ashe_vision`, which keeps its present reward and remains the shared Destiny gate. The placeholder families are generic political pressure, civilian construction, army doctrine and alliance. Final domestic focuses use their route's icon family and a subtitle or tooltip that explains the actual level of unity.

## Promise rules

**Opening safety.** The prologue is available to sovereign AVA while Ashe rules. NBC retains Tryndamere and its scripted personal union or puppet relationship until existing gameplay changes it. Character events check NBC, its relationship and his availability when they fire. If he is unavailable, the branch resolves through local levies and the clan's prior contribution to the confederation. No bonus is tied solely to a portrait or to control of a foreign state.

**Public obligations.** At the Gathering, keep the standing Ebrataal protection obligation and select one priority petition. Each petition is shown as open, pledged, kept, broken or repaired. Unpromised projects remain available as investments. Deliver a pledged project through its decision, after its matching focus is complete. Delivering one project never settles another.

| Beneficiary | Obligation | Delivery | Consequence |
| --- | --- | --- | --- |
| Ebrataal | Protect Warmblood households under the same laws | 25 PP after Honor the Ebrataal | +3% stability. If still open at the settlement, the unity claim is limited and the epilogue explains why. |
| Ice Veins | Protect winter paths and retain access for their herds | 25 PP after Walk with the Ice Veins | Better winter training and a local guide contribution. |
| Red Snow | Assign supplies to coastal escorts | 20 support equipment after Remember the Red Snow | They contribute escorts to the Shield focus. No fleet, country or coastal state changes owner. |
| Stonepicks | Fund public workshops | 35 PP after Stonepicks' Craftsmanship and Permanent Workshops | They contribute to settlement construction. The civilian factory follows its own eligible state and slot checks. |
| Displaced families | Issue winter supplies to households the hearths have accepted | 20 support equipment during Feed the Confederation, after granaries and roads | Winter relief spirit. A public diversion to the levies gives short-term army XP and breaks the shelter pledge if Ashe made it. |
| Bloodsworn households | Uphold local muster or hold a joint drill by consent | Confirm during Rally the Tribal Levies or Centralize the Warbands | The matching levy benefit applies after successful cooperation. A conflicting compulsory muster must be made explicit before the player chooses it. |

**Accountability.** Show the cost, beneficiary and consequence before the player commits. Before closing a charter, resolve any open priority petition through fulfillment, consensual amendment or default. An amendment costs 25 PP and records the substitute obligation openly. Default costs 3% stability once and withholds the delegation's future contribution. The charter can wait while the player secures the resources. Restitution can restore support for 15 additional PP on top of the original cost. The epilogue still records the default. A previously paid project cannot be paid again, and completed downstream rewards are never replayed. Use country flags for finite outcomes and existing currencies for payments. Derive overall cohesion from stability and the current record.

**Route payoffs.** The protection charter awards 5% stability and a modest construction benefit for sheltered communities if its promises are in good standing. A weaker settlement still gives 2% stability. The central government grants 25 army XP and a modest mobilization benefit. It collects obligations faster but pays for uncompensated requisitions in stability. The Assembly grants 25 PP and slightly improves local winter logistics. Extra levies or supply contributions come from the signatories who actually agreed and received their promised consideration. Check existing ideas when selecting modifiers and values so the new rewards complement the 17 original focuses.

**AI and timing.** Historical AI favors the Harder Path if eligible, funds a pledged obligation when affordable, and uses the Assembly fallback when the reconciliation terms never take effect. Permission to select Assembly remains available regardless of the Snow Followers' outcome. Human focus tooltips identify why a route is locked. Use explicit focus/decision/event effects and bounded deadlines, with no recurring region-wide scan.

## People and borders

| Participant | What they can do in this tree | Conditions and fallback |
| --- | --- | --- |
| Ashe | Interpret the bow, take public responsibility for provisions and settle the country's constitution. | Decisions concern public authority. A sacred stance records how she governs around the belief in reincarnation. |
| Grena and Maalcrom | Appear in recollection. Grena's ambition and Maalcrom's betrayal shape what Ashe is prepared to risk for evidence. | Maalcrom's actions give Ashe grounds for suspicion. The records recovered later determine what she can responsibly allege. |
| Tryndamere and Braum | Braum's intervention belongs in the Rakelstake account. Tryndamere may choose service or pursue a lead while his clan weighs what it owes Ashe. | A venture can investigate an attacker with a living sword. Revealing Aatrox by name requires evidence presented in the chain. No character recruitment comes from a memoir. |
| Revna and the Ice Veins | A lorekeeper can preserve a version of the tale and winter guides can verify what scouts saw. | Revna's appearance is optional where her availability can be established. An unnamed local keeper can carry the same inquiry. |
| Sejuani and WIN | Weigh a frontier offer against the need to feed the Claw and retain its autonomy. | Use the reviewed recipient interface. A refusal, expiry, or missing WIN leaves border defense reachable. Deal terms must be stated independently of any later political reconciliation. [WIN review](AVA%20WIN%20Interface%20Review.md) |
| Hyara Allseer and URS | Hyara may relay an omen seen through her hawks and eagles as a WIN-origin warning. Ashe can order patrols or shelter preparations and seek independent confirmation before acting against coercion. | The report is optional and remains a warning even where it arrives. Without it, the focus follows settlement reports. Respect peaceful rites and keep the Ursine's response and Sejuani's control of WIN on their own sides. [Freljord character index](https://wiki.leagueoflegends.com/en-us/Universe%3AMinor_Characters/Freljord#Hyara_Allseer) |
| Lissandra and FRO | Challenge Ashe's interpretation of published evidence, suppress access on Frostguard territory, or confirm a limited fact under a reciprocal contract. | Separate local evidence of inconsistent accounts from any later truth about the Watchers. If no FRO reply exists, the AVA inquiry concludes with the evidence it actually collected. |
| NTA | Ask for shelter on its own terms and accept or decline any external guarantee. | Domestic waystations remain a valid outcome without a Notai agreement. [NTA review](AVA%20NTA%20Shelter%20Interface%20Review.md) |
| FRT | Decide independently whether northern security talks offer a benefit worth accepting. | Until a reciprocal instrument is agreed, AVA can prepare warnings, shelters and watchposts on its own territory. Existing FRT relationships remain relevant to any later negotiation. |

The other supplied people and creatures can inform setting details where they fit a specific scene. Era and Steffen inform why the frontier sees raids, Chuluun and Hyara inform how Winter's Claw treats spiritual authority, and Layka's story informs how refuge could matter to the Notai. Frey, Kindra, Boadir, Bjerg, Tarkaz and Uzgar do not need jobs in Ashe's government for their lore to matter. The supplied images are references for people and places. The implementation would use the requested stock placeholders for all new focus icons.

## Acceptance

- Fresh 990 branch build as AVA selects the existing tree and shows Ashe, the opening spine and the live regional branches. Check node alignment, connectors and tooltips at normal zoom.
- Start from the same 990 setup, record a tribal pledge and run once each for payment, default and restitution. Check no fees or bonuses duplicate across reload. Confirm that the corresponding contribution and epilogue text change.
- Reach all three political endings separately. Check mutually exclusive roots, the trial outcome that closes the Harder Path, domestic recovery with a broken pledge, and different text when regional unification has or has not happened.
- Verify the Snow Followers after a prior shared settlement, the Bloodsworn branch with NBC unavailable, construction with no eligible state, a dropped WIN offer and the history chain without a Frostguard response.
- Run one reciprocal test per agreed foreign interface with both sides human-controlled where possible. Verify refusal and late replies leave the same save state after reload, then confirm a two-player run on the same package.

## Approval and implementation record

On 28 November 2026 the author approved this design for the existing Freljord branch and requested new artwork inspired by Shurima. The local `freljord` working checkout now contains the 66-node extension to `ava_focus`, 30 reachable AVA events, the promise decisions and English localization, and eleven original focus icons. The seventeen pre-existing private focuses and regional import were preserved. The new assets use the Shuriman relief and metalwork as a style reference and have Avarosan silhouettes, subjects and colors.

The Snow Followers' restitution payment is a separate 25 PP decision after Forgive the Snow Followers. This keeps the player able to pay when PP becomes available. On the frontier, the new chain can acknowledge a real non-aggression pact agreed through HOI4 diplomacy. If talks fail to produce a pact, the player can end them after 30 days and proceed with military preparation. The local inquiry can demonstrate discrepancies and let Ashe publish or archive their evidence. The AVA script has no receiving counterpart on this branch for the custom WIN offer, FRO disclosure, Hyara warning, NTA shelter request or FRT security agreement. Domestic outcomes remain reachable.

The targeted static check found all 66 focuses and all 30 event paths, valid English keys and icon bindings, and a distinct destination for each mutually exclusive political route. The checkout's focus/localization validator returned the same 489 findings on the clean baseline and the modified branch. Native campaign, rendering, AI balance, save/reload and multiplayer checks are pending.

**Playtest request prepared.** Fresh standalone 990 campaign as AVA with the local Freljord working changes and the matching branch descriptor. Record the actual HOI4 version and DLC. Confirm Ashe's tree selects at startup, the icons and connections render, and paying or breaching one pledged tribal project changes its contribution. Take the Harder Path on the normal entry path and save/reload before Snow Followers restitution. Verify the exact charge, the route unlock and the resulting epilogue. Check the other two paths and WIN diplomacy in separate runs if the first run passes.
