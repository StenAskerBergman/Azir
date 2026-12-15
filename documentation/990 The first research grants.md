# The first research grants

Proposed fresh 990 rules. [Activation grants](<technology-990/990 activation grants.csv>) gives each country's exact slot count, technology IDs, history exclusions and direct equipment coverage. [Access evidence](<technology-990/990 access evidence.csv>) preserves the observed history before those changes. Read the two by tag. These are country packages, separate from a player's later purchases.

## What the player sees

**Shon-Xan.** Two slots. Infantry, support, tools, habitation and naval studies are open at Local practice. The first legacy models remain available. No standard escort is known. Its first 250 missing infantry items can be supplied through [the highland relays and local production](<990 Ionia - Calling the Watch.md>). Having a transport tradition does not complete the first naval study.

**Fae’lor.** Two slots. Infantry, tools and naval practice, plus the four named fleet projects. No support school. The colony can replace its 600 missing legacy items locally or accept the single expeditionary shipment. The first hull design remains after independence. The political agreement for instructors, an actual study and a stocked medical unit remain three separate milestones.

**Navori and the empire.** Both have three slots and five shared fields plus special forces. NOX alone of the pair has the second naval level, medium and heavy opening plans and the first landing study. ION instead has the first paid lookout step. NOX also knows domestication and riding. Navori keeps its own physicians, industry and armed forces after an unsuccessful exchange. Neither government copies the other's levels through a treaty.

## Applying the register

| Activation | Rows | Cumulative level IDs | Additional project grants | Civil transport substitutions | Direct formation demand present |
|---|---:|---:|---:|---:|---:|
| Regional owners | 48 | 240 | 31 | 45 | 45 |
| Kalamanda upon registration repair | 1 | 5 | 2 | 1 | 1 |
| Core releases | 7 | 20 | 2 | 2 | 0 |
| Reserved formations | 3 | 8 | 2 | 3 | 0 |
| Optional Generic formations | 3 | 3 | 0 | 0 | 0 |
| Other catalogue entries | 21 | 0 | 0 | 0 | 0 |

Counts are assignments across tags. Only the first row is unconditional on the declared registered opening. The final row covers two conflicting registrations, sixteen absent countries, one retired tag and two utilities. The conditional remedies for ICE and MON in [worldwide access](<990 Worldwide Research Access.md>) require distinct valid identities first. A blank assignment never removes earned knowledge.

1. Resolve original identity, active registration, scenario and capital. For the three Generic rows require the optional registration. Apply the package at first valid creation, before the first AI research selection. An inactive history cannot claim a package on behalf of its occupier. A cosmetic name change cannot trigger another grant.
2. On a new game omit the designated history keys before their effects run. Use the retained list, including infantry_weapons for HAR and MUD. Apply explicit slots once, including zero for SHU and VOI. Preserve their authored slot rewards and existing replacements. No free slot on a reload or a change of government.
3. Grant each level from left to right with lower levels first. Replace the unrestricted recurring [six-key bridge](../common/on_actions/owb_research_990_on_actions.txt) with this country package for fresh campaigns. The current histories supply just two of the six possible bridge inputs. A later captured design or inherited facility award cannot independently promote a school. Use the ordinary qualification decisions afterward.
4. Apply the additional projects after levels. Preserve the [rider entitlement](../common/on_actions/rt_land_doctrine_on_actions.txt) and Piltover's [two permission flags](../common/scripted_effects/rt_airship_route.txt) alongside its design. Do not start a wing. Keep the two XER training repairs conditional on their completed focuses. Build [standard ship plans](<990 Shipyards and coastal watches.md>) after all applicable naval grants. The two hidden fittings prerequisites in fixed mode still count as zero promotions.
5. Record a country receipt and a campaign version after grant completion. Resume interrupted initialization using missing IDs only. Never replay a focus reward, transfer, variant, stock grant or slot change. Persist a prior receipt through dissolution and reformation. A new successor's authorized inheritance takes precedence over a lower initial value.

## The transport exception

The installed Quarior naval.txt gives transport five scalar changes. Its capacity contribution of 100 exceeds the four new landing studies' combined contribution of eight. Each new study also has its own planning effects. Keeping both sets in a fresh game would leave history, rather than research, responsible for most of the capacity difference.

For the 51 eligible present or future recipients in the register, substitute **rt_990_civil_transport** for transport on fresh activation. This proposed hidden compatibility technology retains only transport_capacity = −0.33. Give it no folder, queue route, AI weight, categories, experience purchase, child projects, equipment or promotion credit. Do not transfer the old naval_invasion_capacity, naval_invasion_prep_days, naval_invasion_division_cap or naval_invasion_plan_cap fields. Keep the original transport definition for saves. Preserve convoy_1 availability independently. Neither the old nor substitute grant qualifies for an expedition warrant, a naval facility project or a school promotion.

| Comparison at opening | Civil transport field | Landing capacity contribution from these two lines | First landing study |
|---|---:|---:|---|
| ION, NIO, BHL, SXN, HJO, ZHY | −0.33 | 0 | Available after Nautics at N |
| NOX | −0.33 | 2 | Already complete |
| BLZ, HAR, MUD | No contribution | 0 | Gain N where missing and study Nautics first |
| Converted country with transport already known | Preserve original | 100 plus previously earned studies | Preserve existing progress |

This is a balance proposal. The values above are contributions to game statistics. Engine defaults, caps and effects from other sources can change the displayed result. Compare ordinary transport, supply and trade with the old opening in both DLC modes. If native ordinary transport depends on the literal old ID, retain that ID for those recipients and isolate its four excess contributions with a fresh-only compensating country modifier after verifying the affected fields. Never grant both approaches.

## What the depot can replace

The sheet's demand column selects one directly granted model for each family used by an opening division. It tests the [recorded demand](<technology-990/990 opening reinforcement demand.csv>) against enable_equipments in the layered definitions. The last column also lists extra models granted by the keys, before DLC filtering. It excludes automatically active models, starting stock, future focus rewards and undeployed template needs.

- All 45 registered owners with direct formations have a matching legacy infantry grant after the two repairs. DEM also needs artillery_equipment_1 and support_equipment_1 for the deployed Elites. Retain all three lines. A new support kit cannot replace the old engineer stores.
- GES, GWS and JKL show no direct deployment demand in this sample. Do not infer an empty campaign army from that observation. Apply the [district workshop](<990 Armies and Husbandry.md>) where eligible. Check factories, available resources and actual stock before placing replacement orders.
- BLI, ICA, MAR, AGR, MRS and URT have no listed legacy project on activation. Each receives infantry Local practice and a slot. The 990 melee_weaponry_tech_1 costs 1.8 and opens the ordinary new equipment family and its units. If a release event supplies a legacy formation, inspect its real demand before issuing it. Preserve its compatible stores and authorize infantry_weapons once for that formation only if missing. A release without that formation receives no extra grant.

**Acceptance.** Compare all rows after the first daily update and again after a reload. Initial slot counts must survive repeat startup without replacing earned increases. Verify that NOX has one completed landing study, BLG has N2 without the imperial studies, and a liberated NIO keeps its own package. Remove tech_trucks from BLZ on fresh creation only. Confirm that a converted BLZ retains existing equipment. Check that the retained tech_recon entry cannot complete any new support specialty or generate a compatible imported kit. Test an inactive DAV history, a duplicate KAL registration, a delayed MRE release and an optional AGR with and without Generic. The static register establishes declared grants and model coverage. Runtime production and DLC behavior remain unverified.
