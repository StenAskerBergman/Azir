# Facilities and inherited research

12 December 2026 · Design proposal · [Research book](<990 Research Pages.md>) · [Country starts](<990 Worldwide Research Access.md>) · [Officer corps](<990 The Officer Corps.md>)

Houhjo starts with an old submarine design. If a facility can turn that into a succession of submarine projects, the province can bypass the new naval schools. Likewise the engineer entry which keeps Navori’s opening army working also satisfies a condition on an inherited land project. A hidden technology tab alone cannot close either route.

## Which files supply the campaign

Combine the base game, Runeterra 3032467701, patch 3297129305 and this checkout, later files winning by matching relative name. Under these four layers all nine additional technology files come from the two dependencies. The [inherited technology register](<technology-990/990 dependency technologies.csv>) completes the **2,018 distinct technology IDs** found in these files. The other 1,656 are in the five local registers. No ID appeared twice after file replacement. This count excludes optional submods, proposals without definitions, facilities and the officer corps.

| Layer | Definitions | Fresh-game treatment |
|---|---:|---|
| Runeterra | 64 land, 45 naval and 40 air doctrine technologies | Keep 149 records hidden. No purchases, AI orders or automatic advances. Prior effects survive. These are separate from the 84 imported Army Methods predecessors and the native officer corps. |
| Patch | 48 armor | Only the [Steel Lions](../common/national_focus/nazumah_focus.txt) can issue gwtank under the named focus without No Step Back. With it use the local gwtank_chassis instead. No ordinary purchase in either case. Preserve 47 other records for saves. |
| Patch | 29 artillery | Preserve the two explicit history grants below and close the remaining 27 to ordinary selection. |
| Patch | 54 MTG naval, 43 MTG support and 33 fixed naval | Keep three fixed hull grants and substitute civilian transport on fresh activation. Close all 126 others to ordinary selection. Retain the DLC logic on existing designs. |
| Patch | 6 special project technologies | Existing receipts only. Keep the IDs for checks by old events and buildings. |

Use same-name overrides for these nine files if changing selection. Keep the original contents and add the closed condition to each legacy research gate, retaining existing DLC and script predicates. Do not blanket-replace the technology directory. Prevent new queues through research links, shortcuts, AI and child unlocks even where a folder is already hidden. A legacy order already active on conversion may finish once. Store its country and ID before applying the gate. Retire that exception on cancellation or completion. A completed prerequisite never opens its old descendants for a new order.

The assignment column lists literal local flat set_technology matches, including test, debug and historical scripts. It does not certify that any caller runs in 990. Preserve existing receipts, exclude debug and test grants from normal progression and keep the Steel Lions exception. No annexation, coastal vote, DLC toggle or province release should run a historical foreign equipment grant.

### The six opening keys

Read the candidate tags in the register against the activation rules. A history file alone does not activate a country. Retain existing starting grants once with the [fresh transport exception](<990 The first research grants.md#the-transport-exception>).

| Key | Candidate histories | Effect to preserve |
|---|---:|---|
| gw_artillery | 59 | artillery_equipment_1 for existing formations and replacements. |
| interwar_antiair | 54 | anti_air_equipment_1. No further artillery study. |
| transport | 59 | Keep the original in converted saves. Substitute civilian transport for 51 eligible histories. Eight absent histories receive nothing. |
| early_destroyer | 54 | Fixed destroyer_1 record. |
| early_heavy_cruiser | 54 | Fixed heavy_cruiser_1 record. |
| early_submarine | 55 | Fixed submarine_1 record. |

**ION** has all six. **HJO** has gw_artillery, transport and early_submarine. **BHL, SXN and ZHY** have gw_artillery and transport. **NIO** has transport alone. A designer start must not issue a designer hull because a fixed key exists. Apply [the three named fleets](<Lore/Noxus/The missing flagship.md>) independently. If a country can produce a retained fixed model, it needs a working yard and must actually deploy a matching vessel to purchase a service doctrine. Never count that old key as a completed N project for school promotion.

## The facility screen

The [54 project records](<technology-990/990 facility projects.csv>) consist of five owner projects, nine other land projects supplied by the Azir override, and 40 from the installed game. The latter comprise 19 naval, eight air, six nuclear, six rocket and one radar project. Use one fresh-campaign rule on all 49 inherited entries. Prevent new selection and AI spending. Keep project IDs, original completion records, parent links and previously earned results. Keep their completion checks honest. A retired project never counts as completed on a fresh start.

- In particular, possession of transport does not qualify Navori for sp_naval_support_ships, nor early_submarine Houhjo for sp_naval_midget_submarine. The four officer branches that require these or the escort carrier remain conditional for converted campaigns. Hide an option whose project is unattainable on this start. Leave ordinary screen doctrine choices intact.
- Keep the existing compatibility treatment of the [older land project results](<990 Regional Projects.md>). An old save in the middle of a project retains the facility, scientist, phase progress, costs paid and the ability to finish that order. On cancellation close its exception. Children require their own surviving order. Suppress fresh-game political decisions whose only route requires a retired project, including the reactor checks in [political actions](../common/decisions/runeterra-political_actions_decisions.txt).
- The [mega-carrier helper](../common/technologies/owb_special_projects_tech.txt) names sp_naval_super_carrier in a tooltip. No such ID occurs among these 54. Remove the unsupported unlock message. Preserve earned equipment and leave the helper outside the ordinary queue. Do not silently substitute another project.
- Suppress AI construction of a facility with no legal future project. Display the five owner projects only with Götterdämmerung and the correct original tag. Keep the city milestone decisions in [Regional projects](<990 Regional Projects.md>) playable under both DLC configurations. They neither require nor duplicate a facility reward.

### How to earn a Land breakthrough

The [121 eligible studies](<technology-990/990 land breakthrough studies.csv>) are the 43 ordinary Infantry studies and 78 ordinary Support studies. None currently declares special_project_specialization. Add specialization_land to that field on each listed definition once, preserving any other membership. Keep the 121 studies available to all qualified countries at their original costs. Show facility progress as a benefit only to an eligible program owner. Suppress facility spending by countries without an eligible program. No scripted point for a completed focus, granted technology, release or imported stock.

Keep the [Land facility](../common/buildings/00_buildings.txt) at 12,000 base construction cost plus 5,000 per controlled building under the existing rule. Respect supply, demilitarization and the one-facility group limit in the state. Use the existing scientist interface. The installed 00_defines.lua sets recruitment at 25, 50, 75 or 100 PP with zero, one, two or more available scientists respectively. Use native basic research during gaps between matching studies.

At the installed unmodified daily rates, 100 qualifying technology-days contribute 12 percentage points. A scientist doing basic research at constant skill two for 100 days contributes 10 more. Use those as isolated comparison values for testing. Skill changes, concurrent work and national modifiers require reading the actual progress bar. No promise of a fixed finish date. One full point buys one prototype order. The prototype times below are iteration values, not total elapsed project durations.

### Owner programs

The [two cities](../common/special_projects/projects/azir_twin_cities.txt) retain tech_engineers in their histories. Preserve the existing access test. On a converted eligible city lacking the key, accept support_weaponry plus maintenance_company_tech_1 as an alternative. Do not grant the legacy engineer unlock in that case. Retain the original-tag check throughout. Each row costs one Land breakthrough, uses small complexity and requires the operating facility and assigned scientist. Follow-ups require their own city’s completed first project.

| Program | Prototype days | Result and production bill |
|---|---:|---|
| PLT · Hexlyene Caliver | 28 | Unlock Warden company and model 1. 300 people, 24 items at 4.8 each, total 115.2 before modifiers. Supply 0.08. Uses the anti_tank support position. |
| PLT · Cube Battery | 21 | Model 2 at 5.2 each, total 124.8. No additional company. |
| ZAU · Hex Carbine | 28 | Unlock Sump Raiders and model 1. 300 people, 30 items at 2.4 each, total 72. Supply 0.045. Uses the engineer position, competing with Sumpworks Recovery. |
| ZAU · Reusable Esophilters | 21 | Model 2 at 2.7 each, total 81. No additional company. |
| XER · Arcane Siege Battery | 28 | Unlock the existing line unit. 500 people, width 3, supply 0.30 and 36 legacy artillery items at 3.5 each, total 126. No separate model grant. |

Keep both city companies at zero width. The [equipment](../common/units/equipment/azir_twin_cities_equipment.txt) and [slot rules](../common/units/azir_twin_cities_support.txt) apply on completion. Preserve the owner production checks and licensing restrictions. Never issue free stock or overwrite existing templates. The [Arcanum project](../common/special_projects/projects/azir_xer_siege_battery.txt) checks XER_xerath_conquest, Xerath in office and control of 139 for visibility. Repeat those checks for purchase. The [unit](../common/units/azir_xer_siege_battery.txt) uses the existing gw_artillery production route. Block starting if that route is unavailable and the country cannot supply a full unit. Preserve completed receipts after a political change.

Use native capture and interruption handling. A captor may gain ordinary progress under engine rules. Recheck the original owner before any unique output. Never transfer a right to manufacture the other city’s models. Leave AI project weight at zero on all five as recorded in [the planner](../Planner.md) until production and matching template logic have been demonstrated. Do not let an AI reserve points or build a dedicated facility for a zero-weight program.

## Acceptance

1. Compare the union of the five local sheets and inherited register against the four-layer technologies. Require zero missing IDs, zero extra IDs and no conflicting live definitions. Count IXT_elemental_engineering_design only once across Army Methods and Regional Projects.
2. Start ION, HJO and NIO with and without Man the Guns. Verify the six-key matrix, the separately promised fleet grants, closed inherited tabs, zero new inherited project starts and a usable screen doctrine after deployment.
3. Start PLT and ZAU with and without facility DLC. Check the first and second study independently, including insufficient points, stock shortages and support slot conflicts. Compare a qualifying course with a nonqualifying course at unchanged scientist skill. Save halfway through one prototype. Compare both clients at completion.
4. Switch control of 139 before and after the XER order. Check visibility and purchase separately. Verify 36 items leave stock only on actual issue. Verify the city equipment cannot be produced as XER.
5. Convert a save with one old order and one old project underway. Finish each once, then inspect children. Repeat with cancellation and release. Keep buildings, issued equipment and earned bonuses. No fresh project, point or duplicate unit appears.

Static counts establish IDs, links and file contents only. Native tooltips, facility availability, capture, day-by-day credit and multiplayer behavior remain unverified.
