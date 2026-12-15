# From the research queue to the depot

12 December 2026 · Worldwide proposal · [Production register](<technology-990/990 production routes.csv>) · [Opening armies](<990 Armies and Husbandry.md>) · [Facility rules](<990 Facilities and inherited research.md>) · [Country entitlements](<990 Worldwide Research Access.md>)

## The first orders

For Bahrl, Shon-Xan and Navori, [the watch accounts](<990 Ionia - Calling the Watch.md#what-reaches-the-depot>) add the optional six-battalion calls to each opening deficit.

A quartermaster in Navori has two requests. The existing divisions need roughly 1,350 replacement items before accounting for reserves. A proposed new heavy battalion needs 25 ordinary kits and 25 heavy kits. Learning the heavy study leaves the first request untouched and fills only half the second list of models.

Use the [opening demand](<technology-990/990 opening reinforcement demand.csv>) and [unit requirements](<technology-990/990 unit supply.csv>) to quote the following orders in base industrial cost. The numbers assume no reserves, imports, captures or losses during production. They measure work before efficiency and production modifiers. Never convert these totals straight into days.

| Buyer and commitment | Required model or family | Base cost |
|---|---|---:|
| ION · replenish existing divisions | 1,350 infantry_equipment_0 at 0.43 or infantry_equipment_1 at 0.50 | 580.5 or 675 |
| NOX · replenish the home army | 3,500 of the same legacy family | 1,505 or 1,750 |
| NIO · replenish the island army | 600 of the same legacy family | 258 or 300 |
| Any eligible buyer · one new heavy battalion | 25 melee_equipment_1 or owb_infantry_equipment_1 at 2, plus 25 heavy_infantry_equipment_1 at 4.5 | 162.5 |
| Four new medical companies | 60 owb_support_equipment_1 at 5 | 300 |
| A working shipyard · one replacement convoy | convoy_1 at 200 | 200 naval |

**Navori.** Keep a legacy line operating until the actual equipment deficit is covered. For the new battalion take heavy_infantry_tech_1 and either melee_weaponry_tech_1 or slingshot_weaponry_tech. Both ordinary models feed owb_infantry_equipment. The first uses one steel coefficient, the second two. Preserve the active localization of internal resources. Opening the template before completing the second study displays the unmet family. A stored template does not generate an immediate replacement order. One heavy battalion plus one medical company adds 237.5 base work. With the less expensive legacy order this example totals 818.

**Empire and island.** The joint expedition’s 600-item transfer comes out of compatible free stock. In the zero-reserve example NOX would need 4,100 legacy items to fill both deficits, costing 1,763 or 2,050 for a uniform model. Delivering 600 moves the corresponding work between buyers. It cannot remove a single item from deployed units. NIO deducts actual compatible arrivals from its current request. A late shipment after local replenishment remains a reserve. An independent island keeps the stock without inheriting the supplier’s research. The [warrant receipt](<990 The Three Ports.md>) prevents a second transfer on reauthorization. Do not equate 600 newly researched ordinary kits with 600 legacy items.

**Medical reserve.** Four companies in the field and the [imperial teaching reserve](<990 Field Care.md>) at the same time require 120 new support kits, costing 600 before modifiers. With only 60, choose between deployment and instruction. Return the reserved 60 exactly once when the comparison ends or cancels. A stored design, an inbound order and a promised delivery cannot count as available inventory.

## What appears in the production menu

Apply these rules to the [model rows](<technology-990/990 production routes.csv>). They cover the declared base game, Runeterra, Quarior patch and Azir file order. The register records explicit technology and facility equipment grants. Equipment modules, designer variants saved by players, off-map stocks, event deliveries and unit unlocks have their own rules. A model reference alone establishes none of them.

1. **Look up the record.** The 746 declarations consist of 144 archetypes, 34 duplicate archetype definitions and 568 explicit models. The register adds 99 derived references from technology blocks. The latter pair each declared duplicate family with the matching numbered base model. The inherited x_plane_airframes and x_tank_chassis files provide the duplicate declarations. Keep the 45 aircraft and 54 chassis references for compatibility. Never manufacture a second model definition from the spreadsheet.
2. **Find a valid source.** Across 2,018 technologies there are 622 direct equipment mentions covering 615 model IDs. The 54 facility projects name 49 distinct IDs, ten also covered by technologies. The union is 654 model IDs. Of the 667 explicit or derived model rows, thirteen have neither kind of direct grant. Their handling is specified below. Multiple sources for one model give one entitlement and zero free stock.
3. **Check the campaign rule.** Use the [technology contract](<990 Research Pages.md>) or [facility result](<technology-990/990 facility projects.csv>) for the named ID. Core and Common require completed research. Child requires its actual parent and any inherited condition. Regional, Flight, Owner, National projects, Ranged Arms and Owner project require their named route. Gate and Script are closed unless a specific active grant authorizes them. Starting, focus, history and award labels permit only the recorded grants. A saved line cannot teach its operator an archived technology.
4. **Apply the exact conditions.** Check DLC, original tag, owner restrictions, source conditions, model buildability, design availability, licensing and factory type. An archetype marked unbuildable can still group valid models. An explicit unbuildable model stays out of normal production even after a grant. For example rt_true_ice_armament_1 remains an award. Keep the [regional restrictions](<990 Regional Projects.md>) on production and transfer. Use the designer’s final cost for a finished variant.
5. **Show the shortfall.** Group demand by actual equipment family and accepted models. Deduct available compatible free stock first. List confirmed incoming deliveries separately and subtract them only from the planning estimate. Reserve each shipment against a single destination. Do not decrement physical stock until dispatch. Update on template changes, deployment, cancellation, capture, receipt and loss of production rights. Existing lines and stocks follow the migration rules below.

The cost and resource columns give the first explicit value or block from the listed source chain. Blank means no explicit field was located, never an inferred zero. The active and buildable columns show direct fields only. Production gates preserve the text of the relevant predicates. Conditional columns include nested limits inside equipment grants. Other enclosing conditions remain in the cited parent project. The table gives no reason to bypass a prerequisite simply because its equipment is visible elsewhere.

## Exceptions that need explicit handling

**Convoys.** [The convoy file](../common/units/equipment/convoys.txt) gives the archetype and convoy_1 the imported year 2250 while explicitly activating the model. In a fresh campaign display 990 for both and retain the active model, its 200 cost and two steel coefficient. Keep existing convoys. A country without a yard can use its existing pool but cannot build replacements domestically. A first operational yard permits ordinary convoy replacement without a warship design, naval school promotion or expedition authorization. Test Navori before and after the first domestic yard and NIO after losing its only yard. Naval readiness still checks free convoys.

**Two inherited active families.** [The imported equipment file](../common/units/equipment/owb_doctrine_equipment.txt) sets both drug_equipment_coffee and drug_equipment_coffee2 to active and buildable. Their numbered models point to archived projects. For fresh games suppress independent production of both families and both numbered models. Keep existing stock and lines on conversion. Check the production list with archived research hidden and no earned result. This is a source-level exposure risk. Actual menu visibility has not been observed.

**The other twelve models without a direct source.** Two are explicitly unbuildable and stay internal. The ten marked No new line receive no new production entitlement through this design. Preserve existing saved variants and supplies. A scripted stock issue may fulfill demand without opening production. If a surviving approved order explicitly supplies a production entitlement, honor only that named recipient and model. A matching parent, script enum, shared icon or translated name cannot supply the missing authorization.

**Overlapping grants.** Preserve the ten overlapping inherited models for earned use only. In particular, mega_ship_hull_carrier cannot bypass the archived sp_naval_ice_carrier through the script category. Seven IDs have two technology sources each. Keep the DLC alternatives for the three transport aircraft, two later interceptor models and floating harbor distinct. The two Leshy grants can independently satisfy the same model check. Neither pays twice. For all five conditional interceptor grants retain the original absence-of-By-Blood-Alone test on the equipment branch. Do not apply it to unrelated outputs of those studies.

## AI, existing saves and acceptance

Each daily allocation pass considers actual shortages once. Continue existing compatible lines before opening a parallel model. Prioritize deployed replacement demand, committed civilian shipping, signed deliveries and funded training reserves, then expansion. If an obligation lacks unreserved inventory, defer the associated payment or dispatch. Keep ordinary military and naval work in separate queues. Countries with no arms factory use the district workshop rule if eligible. A refusal to share a design cannot force a foreign line or generate a duplicate school.

On conversion retain existing production, earned models, variants and efficiency. Distinguish an earned design from a historical line whose source has since closed. Permit the latter to finish or continue unchanged under its existing owner. Changing model or reopening a closed line requires a fresh entitlement. Recheck continuing owner restrictions immediately. Suspend any prohibited order and retain its stock. Record grandfathered lines by producing country and line identity. If the engine cannot distinguish those lines reliably, use the [compatibility register](<technology-990/990 compatibility.csv>) to retain the earned production entitlement for that country alone. Never infer ownership from captured stock.

| Test | Required outcome |
|---|---|
| Give ION 25 heavy kits and 1,350 legacy replacements. Add the new heavy battalion. | Legacy shortage clears. The new battalion still lacks 25 ordinary kits. Either first ordinary model fills that request. |
| NOX has 599 free compatible items and 600 ordinary imported kits. | Reject the joint delivery. Add one compatible item and repeat. On success, reload before the next dispatch and observe only one transfer. |
| A medical reserve and deployment both claim the same 60 kits. | One reservation wins. The second request stays unmet. Cancel and reload on two clients. The released stock totals 60. |
| NIO transfers its last yard while a convoy order is active. | No free replacement or duplicated work. Keep the existing pool and model. Recheck output on recovery. |
| Compare designer and non-designer saves with inherited models. | Exactly the eligible branch survives. A mirrored reference creates no duplicate line or facility award. |
| Capture a city’s stocks while the original owner retains its project. | Stock and manufacturing rights remain separate. The original owner’s restriction survives. |

Static checks matched direct equipment IDs in the ordinary, compatibility, inherited and animal registers against the source blocks, including nested equipment conditions. Every model row has a source cost somewhere in its chain. Every named family in the [unit demand sheet](<technology-990/990 unit supply.csv>) resolves to an archetype. None of those checks proves final designer cost, actual deployment, menu visibility or multiplayer behavior.
