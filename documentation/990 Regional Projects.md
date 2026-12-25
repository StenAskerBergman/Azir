# Who keeps the plans when the workshop changes hands?

12 December 2026 · Design proposal for [worldwide research](<990 Worldwide Research Access.md>). [The regional sheet](<technology-990/990 regional projects.csv>) covers 48 local records beyond the imported set and husbandry. It includes Ixtal’s design, also indexed with [Army Methods and Magic](<990 Army Methods and Magic.md>). Each row gives the source, conditions, unlock, model price where defined and the actual technology body. Assignment locations include literal matches, so read the surrounding decision before granting anything.

## Which page the player opens

Use the existing single-row header. Reuse the imported national, flight, construct and doctrine positions for National Projects, Flight, Constructs and Army Methods. Use the retired vehicle, implant and tribal positions for Ranged Arms, Arcane Magic and a read-only account of earned powers and relics. The authored Beast page takes the creature position. Preserve existing individual project icons, frames and valid artwork. Hide empty owner pages and repack visible tabs in source order without gaps. A slotless country can read eligible entries. It cannot queue them.

Keep the player’s knowledge, physical stock, current production rights and campaign agreements as four separate facts. Restore them independently on load. A transfer of territory moves only what the applicable treaty or event specifies. A change of cosmetic name preserves the record. Test both a fresh activation and restoration of a dormant tag. Apply a direct technology reward once without consuming a research slot. Never grant the school associated with its display page automatically.

## National Projects · twelve source records

### Piltover

Four consecutive owner studies cost two research units each. Keep the existing army experience option of 25 for a 0.5 boost on each. Require original PLT with rt_doctrine_show_hextech. The first is immediately available. Field applications give support units five organization at +2% national supply use. Calibrated charges add 5% artillery soft attack. Precision adds 5% support breakthrough and satisfies the research test for the drake trials. Industrial use gives 5% factory output. Apply the [recipient extensions](<technology-990/990 method recipients.csv>) to these particular bonuses.

**Bramble Crawler Engineering** is a fifth, separate purchase at 1.5 in 990. Require Industrial Use, PIL_design_bramble_crawler, current and original PLT and the [workshop test](../common/scripted_triggers/PIL_tikras.txt). A battalion takes 360 people and twelve machines at 8 production cost each, or 96 before modifiers. Supply is 0.32. Preserve the trial batch, template registration and Tikras expedition as separate results. The design alone never starts a war. Actual field presence in 27 or 28 and war with IXT matter to the expedition.

**A workshop under Zaun.** The [takeover](../common/decisions/PIL_tikras.txt) requires current and original ZAU, owning and controlling 51, at least one military factory and either the secured archive or PLT knowledge of the design. Pay 25 political power once. Set the transfer flag, grant the design, register the column and fire PIL_tikras.6. A prior completed design does not confer Piltover’s four previous studies. Show the design on Zaun’s page as an earned entry. It cannot be queued through the PLT-only research test.

The [machine file](../common/units/equipment/PIL_bramble_crawler.txt) currently permits production unconditionally at the equipment predicate. Proposed change for this design only — require the learned design and the existing workshop owner trigger on archetype and model. Keep the explicit licence and lend-lease prohibitions. The transfer flag is durable. A later change of control of 51 does not automatically strip either city of a learned design or a transferred workshop. Both still need operating factories. A third occupier receives nothing.

### Zaun

Keep two independent pairs, each study costing 2 with the same optional experience boost. Use the existing original ZAU Chemtech and Shimmer flags separately. Chemical Warfare gives artillery 5% soft attack at +2% national supply use. Containment reduces attrition by 5% and qualifies the chemical drake trial. Shimmer Assault gives light infantry 5% breakthrough at +3% national supply use. Recovery adds 0.01 reinforcement rate. Taking both initial studies costs five percentage points of supply consumption before other modifiers. Neither opens imported implants.

**Sumpworks Recovery** is a fifth local design. Require current and original ZAU plus ZAU_design_sumpworks_recovery. Spend 1.25 in 990. The company requires 260 people and eight rigs at 5 each, or 40 total, with supply 0.10. Preserve the engineer slot conflict. Its [production predicate](../common/units/equipment/ZAU_sumpworks_recovery.txt) stays with ZAU. It neither needs nor grants the Crawler archive.

### Later city tiers proposed for author review

The [city brief](<Twin Cities Signature Research.md>) leaves defender identities and late effects open. Keep all details below concealed until the corresponding national milestone. These are new choices beyond the twelve existing records. No named character changes office or becomes available solely through research.

| Milestone | Price and conditions | Result |
|---|---|---|
| PLT · Authorize the prototype | Industrial Use, E2, three distinct completed ordinary E or T studies, control and ownership of 51, PIL_ledger. Pay 50 political power for 70 days. | Reveal the supervised matrix. A one-time national milestone supplies the authority. |
| PLT · Supervised matrix | After authorization spend 3 research units, suggested year 996. | A domestic defense decision costs 25 political power for 30 days of +5% local defense in 51 during a defensive war. Cooldown 120 days. Reveal the Portal. |
| PLT · Portal | Completed matrix, T2, controlled 51 and an allied recipient at peace with PLT. Pay 75 political power over 105 days. | Once every 90 days offer 25 existing support_equipment_1 to one ally. No automatic dispatch. |
| PLT · Expanded dispatch | Completed Portal and matrix, E3, year 1000, cost 3. | Choose the existing shipment or 100 infantry_equipment_1 on the same cooldown. Never transfer troops, unique equipment or design rights. |
| ZAU · Industrial filtration | Both Shimmer studies and Containment, year 993, cost 2. | +5% factory repair speed. The earlier laboratory grant alone gives no breakthrough. |
| ZAU · Authorize supervised recovery | Filtration, ZAU_foundries, S2, three distinct ordinary S or T studies and ownership and control of 49. Pay 50 political power for 70 days. | Reveal the recovery ward study. |
| ZAU · Recovery ward | After authorization, year 996, cost 3. | During a defensive war spend 25 political power for 30 days of +5% local recovery in 49. Cooldown 120 days. Reveal the relief network. |
| ZAU · Relief network and extension | With the ward, T2 and controlled 49, pay 75 political power over 105 days. Then S3 and 3 research units in 1000 unlock the extension. | The network permits one additional owned, controlled neighboring state per activation instead of 49. The extension covers both 49 and that state at the same shared price and cooldown. No units or people are created. |

Use the same decisions with and without facility DLC to avoid a second purchase. Ordinary research contributes through the explicit distinct-study counts. Apply the school cancellation and refund rules to timed authorizations and construction. Suspend local effects on loss of control, with the original expiry unchanged. Resolve a Portal offer in fourteen days. Require a living allied country, an owned controlled destination capital, a working origin in 51 and enough stock at acceptance. Allow one outstanding offer. Acceptance rechecks and transfers once on the same tick. Decline, expiry or failed checks move nothing and impose a fourteen-day retry delay. Clear the offer before any follow-up event. AI preserves its reinforcement reserve and offers only to a short ally. Keep the commercial Hexgate schedule independent. Defender appointments remain subject to the existing city decision record.

### Ixtal and Nazumah

**Ixtal.** Use current and original IXT. After IXT_convene_yun_tal complete IXT_qualify_field_crews outside civil war at focus cost 3. The [quarry decision](../common/decisions/IXT_elemental_engineers.txt) costs 25 political power and 45 days, requires the authorization, tech_engineers and ownership and control of 35. Cancel on loss of eligibility. Recheck before qualifying crews. IXT already starts with tech_engineers. Complete IXT_elemental_engineering at focus cost 3 outside civil war. Spend 1 research unit for the design with both flags and tech_engineers. A company needs 250 people and ten field kits at 3 each, supply 0.02 and an unused engineer position. Only current and original IXT may produce kits. Preserve the lending restriction. A change of control after qualification does not disqualify the crews. The later drake pact requires the site again.

**Nazumah.** The [Steel Lions focus](../common/national_focus/nazumah_focus.txt) already grants a DLC-specific vehicle key, a three-battalion template and an equipped brigade. Preserve this named formation as a scripted exception to the general vehicle closure. Do not open the vehicle tree. After NAZ_metal_beasts and NAZ_the_steel_lions, original NAZ can spend 1 in 990 on Desert Armour. Its existing reliability bonus targets light_tank_chassis. Give the same +10% reliability to the fixed light model without No Step Back, exactly once. Keep production restricted to the initial Steel Lions replacement model. Suppress further generic chassis research. This exception needs author review in light of [the animal transport premise](<Runeterra Creature Research.md>).

Keep improved_dozer_blade_tech, both sp_land_large_caliber_kinetic_energy_sabot result keys and sp_advance_sabot_shells in compatibility only. Preserve existing project receipts and dependencies in old saves. No ordinary purchase behind the hidden armour, support or artillery folders.

## Common and restricted equipment

**Ranged Arms.** Three independent 990 studies require I and a slot. The [companies](../common/units/rt_ranged_companies.txt) share one position. Each takes 300 people. A player can research more than one kit but may field only one type in a template. These support kits and ordinary line equipment cannot substitute for one another.

| Study | Research | Items × cost | Full cost | Supply |
|---|---:|---|---:|---:|
| Sling Drills | 0.75 | 30 × 0.30 | 9 | 0.025 |
| Bow Workshops | 1 | 36 × 0.60 | 21.6 | 0.040 |
| Powder Armories | 1.5 | 36 × 1.25 | 45 | 0.075 |

Preserve [powder permission](../common/scripted_triggers/rt_ranged_arms.txt) for original BLG, PLT, ZAU or an explicit armory flag at both study and production. ION, NIO and NOX qualify for the first two. Capturing a powder shipment grants neither the study nor its production right. AI prefers slings during deficits, bows once domestic replacements are secure and powder only when qualified and supplied.

**Constructs.** Keep rt_robotic_support and rt_robotic_fieldwork as a separate pair on this page. Require R and rt_doctrine_show_robotics, initially PLT. Each costs 2 with the same optional experience boost. Grant 5% support reliability then 10% faster entrenchment. Neither creates a machine template. ZAU’s ordinary R grant alone cannot reach this pair.

**Sixteen awards.** Use the exact non-debug callers in the sheet. Retain the individual decision costs, rosters and conditions at those locations. The knowledge record may show a completed award once. It has no research button. SHU has one Lion Rider company, VOI has twelve records including separate Rek’Sai formations, and XER has two. [The repair hook](../common/on_actions/shu_on_actions.txt) restores XER awards from completed focuses without replaying the muster. Preserve the required legacy stores on these routes. The two special Void companies require twenty containment kits at 2 or ten seismic kits at 4 plus twenty ordinary legacy items respectively. Do not award extra stock on a repeated knowledge repair.

FRO owns the sixteenth award. [Equip Iceborn Retainers](../common/decisions/FRE_freljord_decisions.txt) costs 45 political power after the harvest focus, during a harvest with seal integrity above 45. Spend ten integrity, update the seal and issue 24 items exactly once. They fill one 300-person company. The [item](../common/units/equipment/rt_mythic_relics.txt) has nominal cost 4 but cannot be manufactured. Separately, FRO_harvest_the_true_ice issues True Ice access. FRO_the_edge_of_oblivion ensures True Ice before issuing Dark Ice. Preserve [both flags, technologies and one-division caps](../common/scripted_effects/rt_freljord_unique_ice_effects.txt). A cap grants no fielded troops.

## Flight · eleven additional records

Place the two ground studies first. No flying school required. Skyward Watch costs 1.5 in 990 and Layered Air Screens costs 1.5 in 993 after Watch. Keep each +5% air attack on the three current recipients and extend both to anti_air_support, the new support study’s unit. The second also gives −2% air damage factor. Do not grant flight or a flying school. Show these two even in landlocked countries.

Use [the existing route register](<Runeterra Air Creature Routes.md>) for roles and [the reward effects](../common/scripted_effects/rt_drake_air_routes.txt) for roosts. A direct award includes the technology and permission only as specified. The project price shown in the source is never charged a second time.

| Sponsor | Exact gate | Result and replacement cost |
|---|---|---|
| PLT | Startup airship knowledge and production flags | Skycruiser design, 38 per transport, no starting wing. With knowledge and first design study Long Range in 994 for 2.5, 46 per transport. Production still requires the separate production flag. |
| NAZ | NAZ_the_capital_city_airport instead of natural harbors | Two capital airfield levels. Receive ten first-model airships only if PLT exists, knows the design and is not at war with NAZ. This is a scripted import with PLT producer attribution. No local plans or generic A. |
| DEM route | DEM_raptor_training then DEM_silverwing_bonding, cost 8 | Swiftwing design, 25 air experience and existing doctrine discounts. The focus is also the production test. Replacement cost 30. |
| DEM and MRE · author decision 20 December 2026 | Raptor Training gives one 50% bonus for Swiftwing Combat Drills after Silverwing Bonding. | Implemented for the shared route. The 991 project adds 5% air attack and 5% agility to Swiftwing Riders. Develop a Stockpile supplies one wing of 50. Native verification pending. |
| IXT | IXT_quarry_crews_at_the_front then IXT_negotiate_the_drake_pact, cost 8. Hold and control 35 outside civil war. | [One choice](../events/rt_drake_pact.txt). Cloud fighter 70, Infernal close support 90, Mountain close support 95 or Ocean naval strike 90. Keep AI weights 35, 20, 30 and 15. |
| PLT | PIL_ledger plus either PIL_open_patents or PIL_ferros, Precision, existing IXT at peace with PLT, PIL_hextech_drake_field_trials cost 10 | Hextech fighter at 130. The industrial milestone is unnecessary. |
| ZAU | ZAU_foundries and ZAU_lift, Containment, existing IXT at peace with ZAU, ZAU_chemtech_drake_field_trials cost 10 | Chemtech close support at 110. Shimmer Recovery cannot substitute. |

Recheck both city trial conditions through completion. Keep each drake route flag distinct. The grant prepares one capital airfield level only when owned, controlled and missing. An existing field gets no bonus level. No automatic wing, second elemental choice or Elder Dragon production. A later war with IXT does not erase the learned technology. Preserve the actual production flag test. Prioritize a working base before AI recruitment.

The country sheet records zero opening airfields for PLT, DEM, IXT, NAZ and ZAU. For a country with a learned aircraft model or stock and no operating base, offer **Prepare a landing ground** at an owned, controlled capital with no airfield, 35 political power and 70 days, once per site and owner. Supply one airfield level. Use the school cancellation rules. If a roost or construction provides a base during the decision, refund once. Never infer a new design from the building.

## Acceptance checks

1. Transfer 51 before PLT research, after research and after archival recovery. Repeat with no military factory. Compare decision visibility, cost, column count, production and absence of Hextech inheritance. Repeat as a third country.
2. Interrupt Ixtal’s quarry work on day 44. Capture the site after qualification instead. Only the first case cancels the training. Confirm the later pact still needs control. Try all four choices on independent saves.
3. Compare FRO at integrity 45 and 46 during harvest. The latter ends at 36 with 24 items. Reload and verify no new items or repeated charge. Confirm the separate division caps.
4. Run both air DLC variants and both armour variants. Verify Swiftwing and drake production, the conditional NAZ import, airfield refunds and the Steel Lions exception. Check no generic vehicle school appears.
5. Offer a Portal shipment, spend down stock before acceptance, then repeat with sufficient stock and simultaneous reload. Verify zero or exactly one debit and matching credit. Check secrecy before milestones on every visible tab, search, prerequisites and AI tooltip.

These rules describe a proposed design. The source checks do not establish native availability, balance or approval.
