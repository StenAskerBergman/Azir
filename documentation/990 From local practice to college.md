# From local practice to college

Proposed progression for [worldwide research](<990 Worldwide Research Access.md>). The [ordered routes](<technology-990/990 school routes.csv>) extend the [project register](<technology-990/990 research contracts.csv>) through the school decisions that permit each purchase. A student can follow a technology line all the way to its next lock and still need a second subject. The progress panel should tell the player which one will help.

## What qualifies

Use the project's proposed minimum to assign credit to exactly one school. A second prerequisite from a different field cannot move that credit. For example, naval_invasion_support_tech_1 requires support_weaponry, but the completed naval project counts for N alone. Support Equipment still counts in S. Count a completed ID once regardless of how many paths lead to it. Never count the free child of a study, a queued item, an imported replacement, a level or a historical compatibility key.

| School | Local projects | Network projects | College projects | Example college purchase |
|---|---:|---:|---:|---|
| I · Infantry | 13 | 12 | 8 | unit_training_tech_7 |
| S · Support | 21 | 37 | 20 | med_company_tech_6 |
| T · Tools | 11 | 9 | 5 | maketool_engineering_6 |
| H · Habitation | 7 | 6 | 6 | construction_industry_tech_5 |
| X · Exploitation | 13 | 8 | 11 | resource_generator_metal_tech_4 |
| F · Special forces | 3 | 4 | 3 | spec_ops_equipment_tech_5 |
| N · Ships with designer | 20 | 28 | 19 | naval_detection_module_tech_4 |
| N · Fixed ships instead | 10 | 12 | 6 | naval_detection_module_tech_4 |
| E · Electronics | 10 | 12 | 8 | communication_engineering_5 |
| R · Constructs | 5 | 13 | 10 | robot_assaultron_equipment_tech_1 |
| A · Flight | 4 | 21 | 15 | aerodynamics_tech_4 |
| P · Protective suits | 4 | 5 | 4 | high_pressure_hydraulics_tech |

These are available alternatives across playthroughs. Exclusive branches cannot all be taken together. With No Step Back disabled, omit the four Siege Engines projects in every mode. Show only the applicable N row. The fixed version replaces 44 designer projects with five visible lookouts. Two free hidden prerequisites provide no credit. The four combinations yield 375 designer targets with Siege Engines, 371 without, 336 fixed targets with Siege Engines and 332 without. Each combination retains at least one route through each of the 33 live levels.

## What the school panel says

Keep the normal research slots visible during instruction. Each school row has a level, a list of credited projects, the next decision and its exact political cost, duration and missing conditions. When several conditions are missing, list all of them. A player with zero slots sees the authored first-slot route before any price. One pending school decision per country includes substitutes and visiting instructors. Ordinary studies may proceed meanwhile.

- At Local practice show the first eligible completed project and any missing institution. For a normal network promotion require one completion and the live entry conditions. The support exception follows below.
- At Training network display distinct completions out of three and the name of a project taken at network level. A fourth introductory project cannot substitute for that missing network project. A national award that directly grants a level can waive the earlier purchase, but contributes zero studies. Return to the ordinary rules for the next level.
- At College retain the list of qualifying work and show the unlocked projects. A later loss of an entry facility prevents new decisions requiring it. Never revoke a completed level or replay its grant. Apply any separate production or deployment restrictions.
- For a target in a mutually exclusive line, disable the rejected sibling and identify the completed choice. For a downstream project with another legal path, recalculate its prerequisites using the remaining branch. The CSV gives one example per target. Never follow it through a branch the country has rejected.

**Support needs two distinct specialties.** Count med_company_tech_1, logistics_company_tech_1, maintenance_company_tech_1, recon_company_tech_1, fireteam_weaponry_tech, demolitions_weaponry_tech, anti_tank_equipment_tech_1 and dog_equipment_tech_1. The last two are the first company unlocks. Their later upgrades cannot count again. With Support Equipment and the first two medical studies, display “One of two specialties. Train another department or arrange an exchange.” Apply [Field care](<990 Field Care.md>) for the accepted exchange or imperial reserve. For S3 require tier IV in any one of the four company rows, even if a different specialty supplied the second vote.

## Four worked orders

**An independent NIO.** Start with N and the four naval grants. The naval support study still requires S, Support Equipment, landing I and II and N2. With one deployed division and the seat held, train a quartermaster for 25 PP over 35 days. Use the existing operating yard and Nautics to pay 50 PP over 70 days for N2. Either school can come first. Research Support Equipment, the two landing studies and the support project for 5.15 base units in total. The two school decisions take 105 days in sequence. Follow the project years in the register. If the island instead received an imperial instructor before independence, subtract 25 PP and 35 days. No training mission grants the study itself.

**A one-slot medical school.** Starting without S but with a division, learn Support Equipment, Field Herbalists, the second medical study and the first logistics study. Take S2, complete medical III through V, then pay the long apprenticeship for S3 and take medical VI. The eight studies cost 10.8 base units. The school decisions cost 175 PP over 245 days. Two or more active slots reduce those decisions to 150 PP over 210 days. With no division use civilian stewards for entry, adding 25 PP and 35 days to either total. Do not spend a research slot on the apprenticeship.

**The Ionian coast.** ION begins with N, Nautics, both prerequisites and lookout II. A licensed yard can grant N2 directly. At the working yard learn naval_detection_tech_1 and lookout III. In fixed mode Nautics, lookout II and the 991 project already meet the three-project test including a network completion. After N3, study lookout IV. The three remaining studies cost 3.75 base units and the ordinary College decision costs 75 PP over 105 days. Yard construction and the political license remain separate. Without the direct N2 award add 50 PP and 70 days once the yard is operating.

**A country with no technical schools.** For protective suits establish I and S, qualify F, complete the first F project and purchase F2. Establish T, complete basic_industry_tech and purchase T2. Establish H, then E. Now open P. The route through high_pressure_hydraulics_tech in the sheet uses 12 studies at 23.6 base cost and 400 PP over 560 school days with two slots. A one-slot country pays 425 PP over 595 school days. These totals assume an existing division, operating factory and valid capital. A country that lacks them must fund the relevant substitutes. The suit does not confer any owner's national pattern.

## How to read and test the orders

A school prefix in the CSV marks a decision. A hidden prefix marks an automatic fixed-mode prerequisite. All other entries use the installed project IDs. Prices start from zero levels with an owned, controlled capital, the required physical facilities and a deployed division. H uses T for its sample entry. The separate civilian-factory route can reduce that total. The days column sums school time only. Research costs exclude boosts, year penalties and national modifiers. Apply [existing grants](<990 The first research grants.md>) first, remove already satisfied steps and skip supporting studies whose sole purpose was a promotion already granted. Count actual completed choices before inserting alternatives.

For AI, remove ineligible modes and rejected alternatives first. Prefer a legal missing prerequisite for a selected target. Where a promotion lacks credit, choose an available compatible project of the missing tier, preferring the earliest study year, lower base cost and then ID. Keep the second support specialty distinct. If a necessary facility is absent, surface construction or the applicable substitute. An inland government cannot spend PP on naval promotion merely because it inherited a design. Preserve a human's chosen research queue on every promotion.

Static review checked 711 orders against the installed project costs, incoming links, ordinary dependencies, exclusivity and proposed school requirements. The four Siege Engines orders in each system require No Step Back. Test a one-slot and two-slot buyer immediately before College, a canceled visiting instructor, a school granted by a focus during training, a blocked sibling after loading, a missing dockyard and the fixed-mode hidden grants after reconnect. Verify matching cost, deadline, credit list and refund on both peers. A structural route supplies no evidence of real-time affordability or native UI behavior.
