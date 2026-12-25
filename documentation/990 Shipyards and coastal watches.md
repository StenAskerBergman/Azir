# Shipyards and coastal watches

Proposed rules for 990. [The missing flagship](<Lore/Noxus/The missing flagship.md>) owns starting grants and the imperial bonuses. [Worldwide access](<990 Worldwide Research Access.md>) owns eligibility. The [yard register](<technology-990/990 ship designs.csv>) specifies the free standard design for every ordinary model in both game modes. Free means zero experience to receive the plan. Production still consumes the full listed industrial cost, personnel, resources and dockyard time.

## What appears in Production

| Opening | Standard plans | Industrial cost and equipment manpower | What the player can do |
|---|---|---|---|
| ION | Coastal escort I | 410 and 14 | Review the plan immediately. Secure a working yard through the coastal licenses in 83 or eligible 79, the isolated government fallback in 89, or the returned harbour in 68. Starting lookout knowledge stays with ION through a loss of ports. |
| NIO | Coastal escort I | 410 and 14 | Use the existing yard for an escort or convoys. Inspection at 69 adds capacity. A change of allegiance keeps local plans and work in progress. The imperial catalogue remains separate. |
| NOX | Coastal escort I, Fleet escort I, Capital ship I | 410 and 14, 770 and 27, 1,060 and 53 | One of each costs 2,240 IC and 94 equipment manpower before modifiers. Starting medium knowledge survives the 991 date. A flagship research discount cannot deliver a completed vessel. |
| Other countries | One plan per independently completed ordinary hull | Same register | N alone gives access to Nautics for 1.2 base cost. Each first hull costs 1.5 after Nautics. The three lines are independent. Respect the year penalty. A captured yard alone unlocks none. |

Keep transport and convoy production separate. The first landing study gives no ship plan. Of the 25 [Ships projects](<technology-990/990 research contracts.csv>), 16 award a model, five cover landing and support, Nautics opens the page, and Wonders adds range before the final specialist hull. The two Black Flag projects remain blocked. Heavy IV leads to Wonders and then the 998 N3 specialist. Heavy V is a separate choice. No unique ship is a prerequisite.

## Standard designs

**Supported game version.** Azir targets HOI4 1.20, where the base game includes the ship designer for all players. The live campaign has one ship production route. The fixed-equipment sections below record the earlier design proposal for a separate mod mode, which would require a new decision.

Use Coastal escort I–V, Fleet escort I–V, Capital ship I–V and Grand flagship I in register order. Key the plan by country and exact model ID. Check completed technology after initial grants, on completion and once on migration. Supply a missing standard once. Keep the player's names, obsolete settings, refits and existing queues. A player deleting a plan after receipt does not trigger a daily replacement.

With Man the Guns, set the three slots in the register and clear every other slot on that standard. Set the same baseline on the model defaults so that the first automatic draft is legal. Leave all optional slots available to the designer. Each later model takes the matching engine from its own grant. The light V grant contains two entries and only one matches the engine slot. Inherit from the parent chain, including the medium II communication slot on III–V. Retain all costs for player customization. An Ionian player can improve the first escort with the opening lookout knowledge at the usual designer price.

Without Man the Guns, expose the same model ID as a fixed equipment definition in the mutually exclusive non-designer rules. Keep its archetype and unit need. Omit editable slots and upgrades. Bake the standard's complete unmodified stat block into the fixed model, including resource requirements, speed, range, supply, fuel and reliability. Apply additions, averages and multipliers once using the designer standard as the comparison. Replace base IC and manpower with the totals in the register. Never add those totals to the bare hull. Keep national, doctrine and research modifiers outside that calculation. No alternative production entry for the bare model. Preserve old variants on existing lines. Require the same DLC configuration for continuing a campaign until cross-mode conversion has passed a save test.

## Lookout research


**Open decisions · 15 December 2026.** Confirm whether Electronics advancement should use the proposed study-and-facility schools or named country rewards. The five additional Freljord coastal owners have ports and zero opening dockyards. Decide whether BKT, DAV, LFR, RSW and VLR should start with basic Naval research or earn it through shipbuilding. A separate fixed-ship mode becomes a design choice only if wanted on the 1.20 base game. Naval advancement was decided on 20 December below.

**Naval progression decision · 20 December 2026.** The author chose shipbuilding schools and dockyards for higher naval knowledge, with the 15/25/35 dockyard thresholds applying only to heavy ships and flagships. The implementation uses the existing school proposal's prices, durations and study credits. The proposed mapping is applied to Heavy IV, Heavy V and the grand flagship respectively. The school levels are retained after a yard is lost; the three hull research gates check current dockyard capacity. The engine's handling of controlled, idle and damaged yards, decision cancellation, saved games, and multiplayer still need native verification. No focus or event bypass has been introduced.

**Existing saves.** The current award uses a per-hull country receipt. It can suppress repeat awards for plans created by the new script. Older plans have no receipt. The documented `create_equipment_variant` effect creates a new variant, and the stockpile trigger does not establish whether a naval variant exists. Keep automatic backfill pending a verified variant lookup or an approved migration rule that may issue a duplicate standard to a pre-change save.



With the designer, retain all 44 fitting projects. For countries outside the three packages, the module root and support successor each cost 0.5 after Nautics. These studies are optional for building the standard. Without the designer, close the fitting page and silently grant those two prerequisites on learning Nautics. Count neither hidden grant toward promotion. Move just these five projects in order to a row below landing support on Ships. Each costs 1.25, takes the preceding step and accepts the same naval bonus and 25 naval XP boost at 30%. Preserve the project IDs.

| Project | Year | Minimum | Designer result |
|---|---|---|---|
| naval_detection_module_tech_2 | 990 | N | Lookout II |
| naval_detection_tech_1 | 991 | N2 | 5% surface detection for all four ship units |
| naval_detection_module_tech_3 | 994 | N2 | Lookout III |
| naval_detection_module_tech_4 | 995 | N3 | Lookout IV |
| naval_detection_module_tech_5 | 996 | N3 | Lookout V |

In fixed mode each step grants one percentage point of convoy retreat speed instead of its designer result, including the 991 step. ION starts at one point. Cap the line at five. NIO's conditional patrol spirit contributes its own ten points while eligible. Losing 69 removes only that contribution. Award the effect from known technology, so loading a save cannot add it again.

## AI, multiplayer and acceptance

Use the host's designer setting for all countries. Check the same completed projects for humans and AI. While a controlled owned coast and working yard exist, prefer replacing a convoy shortage first, then a standard escort during blockade or patrol duty. Without a legal plan research Nautics and light I first. Permit larger imperial orders once the convoy deficit clears. An interrupted expedition removes the landing research preference. Leave production choices and knowledge intact. No random variant names, fleet spawns or repeated focus rewards.

Static check against the [hull grants](../common/technologies/owb_tech_naval.txt), [module grants](../common/technologies/owb_tech_naval_modules.txt), [equipment and modules](../common/units/equipment/) and [ship units](../common/units/) found four active unit needs. All 48 required slot assignments match their categories and occur on the indicated minimum routes. Twelve model defaults mention fittings outside those routes. The register lists those references for comparison. This finding alone cannot establish what the engine permits in the production window.

1. In both modes compare all 16 plans with only their route completed. Require exactly one standard per model, matching unmodified stats and the listed cost before bonuses. Test medium I without light I and the specialist without heavy V.
2. Start ION with no yard. Verify zero output until a yard opens. Queue one escort and compare with NIO before its patrol modifier. Confirm the three NOX plans and no starting specialist. Complete a vessel and verify that it enters the correct unit family.
3. At N2 finish the 991 lookout. Fixed mode must show two cumulative points and no extra detection. Designer mode must show the unit modifier. Neither mode may unlock step IV before N3.
4. Save during NIO production with 69 held, change control, reload and reconnect a client. Compare completed IDs, queue progress, remaining bonus uses and patrol modifier. Restore control twice. No duplicated plan, free vessel, convoy grant or lookout bonus.
