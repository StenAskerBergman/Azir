# Noxus · Focus tree for the 990 campaign

12 December 2026 · Design proposal · [Campaign and event rules](<990 Noxus - The Empty Throne.md>) · [Current tree](../common/national_focus/NOX_noxus_focus.txt) · [Current rewards](../common/ideas/NOX_focus_ideas.txt)

Keep the NOX-specific tree, the author’s existing art and the original 84 keys as migration anchors. Replace the prerequisites, timings and rewards as specified here. Add 85–96. All keys take the prefix NOX_. Proposed titles can change without altering localization keys. A number is a reference in this chapter. A plus joins required groups. A slash means any one inside that group. A dash is a root. J means a live joint dispatch from [the occupation chapter](<990 The Three Ports.md>). Use an availability test rather than a hard prerequisite for 73. Focus 85 needs **two** of the three briefs. The four entry focuses 85, 88, 91 and 94 exclude each other after a successful appointment. A failed hearing must never mark one complete. The two judgments 53 and 54 exclude each other. A permitted route after an emergency expires is specified in the campaign chapter.

Costs are focus units. Keep the existing tree selection and civil war reset policy, but restrict new political resolutions to the recognized original government. PP is political power. Stability and war support are percentage points. XP is experience. M, V and G refer to Might, Vision and Guile. A number after a letter is a gain. Monthly entries are paid by the milestone handler alone. Keep named modifier values from the ideas file, including duration when specified here. Existing completion effects are superseded by each row. Do not retain a hidden second award.

**Placement.** Keep the first 84 node positions unless the changed edges would cross unrelated branches. Place the new government choices in a separate block with entry centers at relative columns 0, 4, 8 and 12 and rows 0, 2 and 4. Anchor the block below the last house focus with two clear rows. Center 64 below it, 65 two rows below 64 and 66–77 in their original relative positions below 65. Use visible prerequisites within each branch and scripted prerequisite tooltips for remote cases. Keep the old graphical council panel inactive in this proposal. Put votes and the expiry date on the decision category and focus previews.

**Site rule.** A held site means owned and controlled, with capacity for the proposed level. Add one shared slot per factory or yard. For generic infrastructure and industrial construction use the named site first, then the lowest numbered eligible held core with capacity, avoiding duplicate sites within a focus when possible. For explicitly local rewards in 2, 3, 61, 79 and 80 never move them to a different region except the named alternative in 79. Give 10 PP per unavailable building, or 10 PP per unavailable ore site, once instead. A site lacking capacity cannot earn both. For 80 put naval base levels on existing port province 5631 in 202. This resolves the current state-scoped placement. No change of owner after completion repeats an award.

**Timing.** Focus 6 opens the case even before the expected plot year. The government routes require a disposition, including a recorded deferral under the exile rule. The hearing, academy routes, contracts and staff appointments below use the additional tests in the campaign chapter. Neither independent action nor an invitation permits an event to complete a second focus silently.

## Industry and provincial revenue

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 1 | Prime the foundries · ignite_the_war_machine | 5 | — | Two industry discounts and one arms factory at 190. Open procurement outside the capital if the site is lost. |
| 2 | Iron from the Pinnacle · the_ironspike_tithes | 5 | 1 | Add eight iron at 188 and four at 181 independently where held. Open the separate Delverhold hearing. Ore here belongs to NOX. |
| 3 | Rokrund’s petitions · rokrund_saltpetre | 5 | 1 | Open the provincial register at 171. Hold the arms factory pending a settlement. If displaced, take the exile hearing instead. |
| 4 | Survey the provincial roads · warmason_surveys | 5 | 1 | Two infrastructure levels on different cores, 202 then 204. Open the route to the Warmasons even if WAR is independent. |
| 5 | Bastion foundries · the_bastion_foundries | 7 | 2 | Two arms factories, 190 then 188. Teach no equipment design. |
| 6 | The missing orders · break_the_black_powder_plot | 7 | 3 | Replace the automatic plot victory with the Rokrund inquiry. See the case outcomes for the three stability points and the two research awards. |
| 7 | Roads of conquest · roads_of_conquest | 7 | 4 | Three infrastructure levels at 191, 197 and 199. Keep roads_of_conquest_idea. Losing a route does not close the home workshops. |
| 8 | The Zaunite contract · zaunite_chemtech_contracts | 7 | 5 | Offer ZAU terms or take the domestic works. Both count toward the academies. The Singed inquiry survives a refusal. |
| 9 | Provincial accounts · tithes_of_the_provinces | 7 | 6 | Two civilian factories at 162 and 167 on a settled register. With unresolved claims build one at 190 instead. Finish either way. |
| 10 | Routes around Piltover · routes_around_piltover | 7 | 7 | One civilian factory at 197 and routes_around_piltover_idea. No automatic trade concessions from PLT. |
| 11 | The engine of empire · the_engine_of_empire | 7 | 9 | Civilian factories at 190 and 191, an arms factory at 198. Show the planned sites at selection. |
| 12 | The iron academies · the_iron_academies | 10 | 11+8 | One permanent research slot. Admit graduates after either version of the Zaunite contract. Slot milestones fire once. |
| 13 | The great forges · the_great_forges | 10 | 11+10 | Three arms factories at 188, 198 and 199 if the ore pact holds. Otherwise two at 188 and 198. No retrospective third factory. |

## The warhosts

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 14 | Expand the warbands · expand_the_warbands | 5 | — | 10 army XP and monthly M5. Start recording which warhost is sent abroad. |
| 15 | Legion, warhost, warband · legion_warhost_warband | 7 | 14 | Two land command discounts and monthly M5. Choose one of [eleven Army Methods](<990 Army Methods and Magic.md>). |
| 16 | The Warmason corps · the_warmason_corps | 7 | 14 | Keep warmason_corps and one construction discount. WAR may lend a surveyor under the terms below. |
| 17 | Chieftains of the warbands · chieftains_of_the_warbands | 7 | 14 | Keep warband_chieftains. Provincial volunteers count toward the existing manpower pool. No second provincial deployment. |
| 18 | Trifarian doctrine · the_trifarian_doctrine | 7 | 15 | One land command discount, 15 army XP and monthly M5. Military reform remains available under civilian rule. |
| 19 | Siege trains · siege_engines_of_noxus | 7 | 16 | Two support demolitions discounts and 200 legacy artillery items. The DLC-only siege train cannot consume either discount. |
| 20 | Arm the legions · arm_the_legions | 7 | 17 | Two infantry arms discounts and 1,000 legacy infantry items. No free new model or converted stock. |
| 21 | The arcane fist · the_arcane_fist | 7 | 18+19 | Keep arcane_fist for existing artillery users. Add matching eligibility to ordinary sapper formations only after their first project. Never stack both modifiers on the same unit. |
| 22 | Xamari redblades · xamari_redblades | 7 | 19 | Two special forces equipment discounts, 10 army XP and monthly M5. Jonat is a witness at Rokrund only if present. |
| 23 | The first legion · the_first_legion | 7 | 20 | 15 army XP. Kled gains one skill if active and present. Otherwise bank five additional army XP. |
| 24 | Drakkengate aeries · drakkengate_aeries | 5 | 14 | Two air base levels at 199 and 15 air XP. Use an eligible second site if displaced. An airfield gives no A qualification. |
| 25 | Draconic trainers · draconic_trainers | 7 | 24 | Two fighter discounts and 15 air XP. Offer the standard flight school when qualified. No free drake, flight wing or Targon contact. |
| 26 | Wings over Valoran · wings_over_valoran | 7 | 25 | Two close-support flight discounts. Replace the old air doctrine reduction with 15 air XP. Keep aircraft production conditional on research. |
| 27 | The unbroken legions · the_unbroken_legions | 10 | 21+22+23 | 20 army XP and unbroken_legions. The three army branches suffice even if the player avoids flight. |

## The government and the Hand

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 28 | The empty throne · a_new_ascension | 5 | — | 50 PP and newAscension. Open the docket, with a choice of first witnesses. No replay of the coup. |
| 29 | Seat the three · convene_the_trifarix | 5 | 28 | Five stability and monthly V10. Confirm existing offices, record abstentions and unlock the first hearing. |
| 30 | The Hand’s brief · focus_on_might | 5 | 29 | M10 and 10 army XP. Open the military petition. The other briefs stay open. |
| 31 | The general’s brief · focus_on_vision | 5 | 29 | V10 and 50 PP. Open inspection of the provincial accounts. |
| 32 | The masked brief · focus_on_guile | 5 | 29 | Create an agency where supported and absent. Award G10 exactly once through the milestone or the direct fallback. No agency requirement for hearings. |
| 33 | The Hand of Noxus · the_hand_of_noxus | 7 | 30 | M5 and the officer review decision. Darius gains one skill when serving, otherwise five army XP. |
| 34 | The Reckoner arenas · the_reckoner_arenas | 7 | 30 | M5. Decide Draven’s terms with the promoters. The crowd can applaud without supplying conscripts. |
| 35 | The Trifarian Legion · the_trifarian_legion | 7 | 33 | Keep trifarian_legion and M5. Promote the assessor to run selection. Existing formations are the cadre. No extra divisions. |
| 36 | Drakehound packs · drakehound_packs | 7 | 34 | Keep drakehound_packs_idea. One scout discount. A contract with a tracker is separate from directing Riven’s pursuit. |
| 37 | Basilisk riders · basilisk_riders | 7 | 35 | M5 and two ground rider discounts. Keep the approved rider eligibility. Do not assign tank production or a free creature school. |
| 38 | Property of Kled · property_of_kled | 7 | 36 | 10 army XP and M5. If Kled serves give one skill. If he has departed, give the veterans five extra XP instead. |
| 39 | The sealed vault · unleash_the_juggernaut | 10 | 37+38 | M5. Ask who may bring Sion back. Replace the unconditional temporary idea with the vault choices below. |

## Vision

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 40 | The general’s design · the_grand_generals_design | 7 | 31 | 75 PP and V5. Open Swain’s warrant or an acting secretariat if absent. |
| 41 | The audience chamber · the_audience_chamber | 7 | 31 | Five stability and monthly V10. Let a province introduce testimony without recognizing its governor. |
| 42 | The ravens’ watch · the_ravens_watch | 7 | 31 | V5. Keep ravens_watch with intelligence features. Otherwise one signals discount replaces its inactive bonuses. |
| 43 | Provincial stewards · stewards_of_the_provinces | 7 | 40 | Keep provincial_stewards and V5. Open direct provincial terms. The stewards cannot spend a foreign government’s resources. |
| 44 | Citizenship through service · citizenship_through_service | 7 | 41 | Keep citizenship_through_service_idea and V5. Give a discharged household a way to challenge its records. |
| 45 | The council of strategists · the_council_of_strategists | 10 | 42 | One permanent research slot. Use the same slot-count milestones as the academies in either order. |
| 46 | Raise the Noxtoraa · raise_the_noxtoraa | 7 | 43 | V5. Choose one held non-core under a documented settlement for ten compliance points. With none, take 20 PP for a domestic hearing. |
| 47 | The lesson of Hvardis · the_lesson_of_hvardis | 7 | 44 | Five stability and three war support. Require a recorded citizenship decision, including a rejected claim. |
| 48 | Strength in many forms · strength_in_many_forms | 7 | 45 | Keep strength_in_many_forms_idea and V5. Offer admission to a civilian school under the same rules as other countries. |

## Guile

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 49 | The Faceless seat · the_faceless_seat | 5 | 32 | 50 PP and G5. Enable political favors only under active institutions. Keep the guilds’ delegate anonymous. |
| 50 | The house and the state · bind_house_du_couteau | 10 | 32 | G5. Invite Marcus or retain a civil liaison under the succession rules. The house contract is the only route to the private mission. |
| 51 | The Black Rose question · the_black_rose_question | 7 | 49 | 50 PP. Open the inquiry and apply corruptingInf until judgment. Admit evidence without granting LeBlanc a council seat. |
| 52 | Whispers in foreign courts · whispers_in_foreign_courts | 10 | 50 | Keep whispers_abroad with agency support or 35 PP and one 25% logistics discount without it. Monthly G5. Requires no successful foreign mission. |
| 53 | Break the patronage · purge_the_black_rose | 7 | 51 | Exclude 54. Remove corruptingInf. Apply the_great_purge for 180 days, V10 and −5 Guile. Open a public reckoning. |
| 54 | Pay the intermediaries · bargain_with_the_black_rose | 7 | 51 | Exclude 53. Replace corruptingInf with black_rose_compact. G10 and −5 Vision. Record the private debt. |
| 55 | Expose the accounts · expose_the_cabal | 7 | 53 | End any outstanding purge penalty. Five stability and V5. Show which offices are proven compromised. LeBlanc may remain at large. |
| 56 | The Crimson Circle · the_crimson_circle | 7 | 54 | G5. Offer Vladimir a private retainer or decline. Only signed terms grant crimson_circle. A refusal still clears this branch. |
| 57 | The silken dance · the_silken_danse | 7 | 52 | 75 PP and G5. Recover the visitors’ book. Preserve Elise’s dealings as testimony with a named source. |
| 58 | The unseen hand · the_unseen_hand | 10 | 57+55/56 | G5. Keep unseen_hand with intelligence features, otherwise one signals discount. Accept either completed Rose judgment. |

## Houses and imperial policy

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 59 | The great houses · the_great_houses | 5 | 28 | 50 PP and monthly G5. Open patronage bids and the house registry. |
| 60 | Darkwill’s clients · settle_the_darkwill_loyalists | 7 | 59 | M5. Give five stability for reviewed service, or 50 PP and one coercion record for confiscating the estates. |
| 61 | House Medarda · court_house_medarda | 7 | 59 | V5. Build one civilian factory at 171 only with local control and a settled register. Otherwise issue one industry discount. No automatic return of Mel. |
| 62 | The minotaur clans · the_minotaur_clans | 7 | 59 | Five army XP. Obtain volunteers through Aurok’s public compact or requisition them at a political cost. See the arena hearing. |
| 63 | Oaths of the great houses · oaths_of_the_great_houses | 7 | 60+61+62 | 75 PP, 15 army XP and three stability. A signed oath records its conditions. It cannot retroactively release an imperial subject. |
| 64 | What holds the empire together · focus_on_unity | 10 | 87/90/93/96 | Replace the three compulsory branch ends with the mandate test in the campaign chapter. Exchange newAscension for noxianStrength. Give five in each active principle once. |
| 65 | Noxus will rise · noxus_will_rise | 10 | 64 | Ten war support and M5. Open one foreign policy docket. No territorial demand follows automatically. |
| 66 | The Noxian federation · the_noxian_federation | 10 | 65 | V5. Retain the faction template. Invite each eligible partner individually. A refusal never causes automatic membership. |

## The frontiers

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 67 | Return to Ionia · return_to_ionia | 10 | 65 | Ten army XP and a permanent staff option. Both ways to launch use the same warrant in The Three Ports. |
| 68 | Demacia’s frontier · the_demacian_reckoning | 10 | 65 | Ten army XP. Offer a border commission or seek an imperial claim under the external policy rules. Do not preempt the royal succession. |
| 69 | Return to the north · return_to_the_freljord | 10 | 65 | Ten army XP. Offer a road pact or seek an imperial claim against WIN. Check actual ownership of Winterspike separately. |
| 70 | The Serpent Isles · the_serpent_isles | 10 | 65 | Ten navy XP. Offer restitution talks over shipping or seek an imperial claim against BLG. No proof of the Leviathan’s present location is required. |
| 71 | The Shuriman frontier · the_shuriman_frontier | 10 | 65 | Ten army XP. Offer a frontier compact or seek an imperial claim against an existing SHU. Do not infer the empire’s restoration. |
| 72 | The City of Progress · the_city_of_progress | 7 | 65 | Two signals discounts and one industry discount on exchange, or the domestic fallback. Monthly V5 only on a real exchange. |
| 73 | Remember the Placidium · avenge_the_placidium | 7 | 67/J | Require an actual war with ION and either 67 or joint dispatch. Keep avenge_the_placidium_idea for up to 180 days, ending at peace. |
| 74 | The Argent Mountains · ambush_in_the_argent_mountains | 7 | 68 | G5 on a resolved border case. Apply the old five-point stability and war support losses to DEM only on an actual wartime reversal. Peace gives each signatory 15 PP instead. |
| 75 | The Winterspike road · lessons_of_the_freljord | 7 | 69 | Keep lessons_of_the_freljord_idea after a funded road survey or northern campaign. Zalt’s loss requires the actual expedition. |
| 76 | Noxtoraa on the frontier · the_noxtoraa_over_shurima | 7 | 71 | Ten army XP. Apply ten compliance points once to one eligible formerly Shuriman state. With a peaceful treaty instead return 25 PP to each signatory. |
| 77 | Remembered forever · remembered_forever | 10 | 65 | Replace the compulsory territorial threshold with the four endings in the campaign chapter. Swap noxianStrength for exactly one ending idea. Five in each active principle once. |

## The sea

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 78 | After Dalu Bay · after_dalu_bay | 5 | — | 15 navy XP plus another ten in place of the old doctrine discount. Record ship losses without manufacturing a flagship. |
| 79 | The Immortal Harbor · the_immortal_harbor | 7 | 78 | Add two yards and two slots at 191. If displaced, build one at held 197 or use the domestic fallback. |
| 80 | Basilich shipwrights · basilich_shipwrights | 7 | 78 | One yard and one slot plus two naval base levels at 202. An exemption from the levy still allows this. No asset on lost territory. |
| 81 | The Leviathan program · the_leviathan_program | 10 | 79 | One heavy and one medium hull discount. Preserve the program even if the namesake is missing. |
| 82 | Wolves of the Conqueror’s Sea · wolves_of_the_conquerors_sea | 10 | 80 | One light hull discount and one lookout discount under both ship systems. |
| 83 | The Noxian Admiralty · the_noxian_admiralty | 7 | 81+82 | Keep noxian_admiralty. Replace the old doctrine reduction with 15 navy XP. |
| 84 | The Ionian crossing · the_ionian_crossing | 10 | 83 | Keep ionian_crossing. Requires neither a colony nor a war. No authorization follows from technical capacity. |

## Who governs after the hearing

| No. | Focus and script key | Cost | Requires | Result |
|---:|---|---:|---|---|
| 85 | Hear the three reports · hear_reports | 5 | 29+6+30/31/32 | After the inquiry and any two briefs, hear the vote on the powers of the council. Record all individual votes. |
| 86 | Publish the dissents · publish_dissents | 5 | 85 | The council retains both winning and losing opinions. Pay 25 PP for three stability and clear one outstanding civilian grievance through a named hearing. |
| 87 | The seal at the Bastion · bastion_seal | 5 | 86 | Ratify the council mandate. Unlock the first rotating hearing and the council ending. |
| 88 | Ask the Hand to serve · call_the_hand | 5 | 29+6+33 | On an eligible emergency obtain a lawful commission for Darius from the sitting council. Begin the 180-day emergency. |
| 89 | Account for the missing standards · missing_standards | 5 | 88 | Commit a domestic reserve for 35 days or abandon a foreign campaign in preparation. Restore five stability if the reserve remains available throughout. |
| 90 | The Hand returns the keys · return_the_keys | 5 | 89 | Choose civil restoration or a limited military protectorate before expiry. Record the terms and the offices that consented. |
| 91 | Call the provincial benches · provincial_benches | 5 | 29+6+63+41 | After the houses’ oaths and an admissible provincial petition, summon delegates. Record their exemptions in a public roll. |
| 92 | The generals’ oath · generals_oath | 5 | 91 | Bind the new chamber to merit promotion. Fund the transition for 50 PP or record military opposition. |
| 93 | The compact of stewards · stewards_compact | 5 | 92 | Ratify a provincial government. No hereditary command and no automatic liberation or annexation of a subject. |
| 94 | Two sets of minutes · double_minutes | 5 | 29+6+54+59 | After a private bargain secure the appointments office and a revenue intermediary. Identify both in the private record. |
| 95 | Pay the warhosts · pay_the_warhosts | 5 | 94 | Fund a public payroll independent of the private backers. Pay 60 PP. The Legion retains its officers and normal recruitment. |
| 96 | Ministers behind the curtain · shadow_ministers | 5 | 95 | Seat the public cabinet, record the private debt and open demands from the patrons. Do not identify the Faceless. |

## Research and stock obligations

Each unnamed percentage discount is one use of 50% per stated count. The following category bindings replace old category strings on new completions only. Retain the former name keys for localization. [Project contracts](<technology-990/990 research contracts.csv>) govern prerequisites, ownership, years, costs and unlocks. A bonus never authorizes a school. Keep it until a valid study starts. If the branch is exhausted award five XP of the matching service per unusable charge, or 10 PP for civil studies. The household exceptions override this fallback.

| Focus numbers and line | Eligible projects |
|---|---|
| 1, 61, 72 · industry | industry within the ordinary industry page. Exclude reward-only roots and specialized underground branches. |
| 6, 19 · sapper studies | support_demolitions_tech_category. Include either surviving specialization. Exclude the scripted elite project. |
| 6, 20 · infantry arms | infantry_weapons_tech_category. Retain the 200 artillery and 1,000 infantry legacy items only on their own stock focuses. |
| 15, 18 · command | Add rt_principal_army_method to the 133 nodes descended from or including the eleven principal roots. Exclude Arcane, Guard and operations. Use cat_land_doctrine only for an existing imported command save. Consume no separate doctrine-currency discount. |
| 16 · construction | construction_category. The political agreement with WAR has a separate effect. |
| 22 · special forces | spec_force_equipment_tech_category. Keep the F gate. |
| 25, 26 · flight | fighter_tech_category and cas_bomber_tech_category respectively on ordinary aircraft. Existing shadow variants follow their parents without an extra charge. |
| 36, 50, 52 · scouts and logistics | support_recon_tech_category on 36 and the fallback in 50. support_logistics_tech_category on the fallback in 52. Keep the [household prices and exhausted-row alternatives](<Lore/Noxus/The Du Couteau succession.md>). |
| 37 · riding mounts | Add rt_ground_mounts to spec_ops_horses_tech, its _2 and _3 successors only. Keep the [ground rider owner checks](../common/scripted_triggers/rt_ground_rider_triggers.txt). |
| 42, 58, 72 · signals | electronics on the Signals page. No city-exclusive research from a foreign contract. |
| 81 and 82 · vessels and fittings | Use the [four naval categories and fixed-hull rules](<Lore/Noxus/The missing flagship.md>). |

A converted save retains earned slots and existing stocks. Preserve unspent old bonuses by adding their category aliases to the corresponding eligible projects if individual uses cannot be migrated safely. Never grant a new replacement charge merely because a focus is already complete.

**Worked example.** With I, S, T, H, N2, F and the two rider grants at the start, an empire that pursues 14 → 16 → 19 can simultaneously study Support Equipment. Its sappers can spend the two discounts on the common entry and their first chosen specialization, subject to the actual school gate. The 200 legacy artillery pieces remain available to old formations. A government following 30 → 34 → 36 instead can discount Scout Companies. War hounds and ordinary scout studies use S. Mounted scouts instead come from Riding Beasts. NIO receives none of these studies through its subject relationship. Its instructors and inventory remain separate under [Field care](<990 Field Care.md>).
