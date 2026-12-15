# What can a country put into service in 990?

12 December 2026 · Research overhaul review · Infantry and Support implementation updates below

[49 opening comparisons](<technology-990/990 startup bridge comparison.csv>) · [241 generic titles and effects](<technology-990/990 generic research replacements.csv>) · [Research book](<990 Research Pages.md>) · [Unit requirements](<technology-990/990 unit supply.csv>) · [Model sources](<technology-990/990 production routes.csv>)

## Implemented after the audit · 12 December 2026

**Option A now has one infantry equipment family.** [OWB infantry](../common/units/equipment/owb_inf_infantry_eq.txt) supplies the sole infantry_equipment archetype and 17 models. [The vanilla filename override](../common/units/equipment/infantry.txt) keeps four model IDs for existing armies, stockpiles, production and rewards. The opening pair keeps its original factory costs with lower stats and priorities than the researched line. The later pair uses the imported melee tiers as balance references. These compatibility values need a balance pass. The slingshot model retains its existing owb_infantry_equipment_1 ID. No second archetype remains.

**One ordinary battalion for new research.** Basic Melee Arms and Slingshots now grant the existing infantry battalion alongside militia. The starting battalion keeps its 1,000 people and 100 items. The old owb_infantry ID retains 25 people and 25 items for older formations. This avoids applying a fortyfold manpower increase on load. The seven leg infantry bonuses now explicitly reach ordinary infantry, which lacks the imported category. Heavy infantry, recon and elite armour can draw common arms. Their specialty requirements remain. Harelport and Mudtown now receive infantry_weapons, making 45 Infantry plus Support and four Infantry-only matches. They still need a supply source. Their slot defaults remain unverified.

Ten new generic icons include separate artwork for Piercing Bolts and Heavy Bolts. Fourteen country bindings follow the new pictures. Standard Crossbows keeps the accepted texture. All 17 imported models point to their own research artwork. [Card comparison](<E:/Local Repo/Runeterra-diagnostics/990-armament-review/cards.png>) uses 183 x 84 game backgrounds with approximate text. The first two rows show the prior version.

**Verification.** Run python -B tools/check_rt_infantry_arms.py to check model grants, six units, seven bonuses and ten icons. Run python -B tools/owb_research_ids.py --campaign to check the effective campaign, including 26 template rewards. The separate --integrated comparison against the original import still reports ten differences. Four are renamed studies with checked model grants. Four are disabled Fallout armour grants. The two skating studies are absent and the two ice awards occupy that part of the tree. No native test was performed. The tables and country comparison below record the pre-change baseline.

**Balance still to test.** A full ordinary battalion uses 50 base production cost with Muster Arms and 200 with either first imported model. This fourfold cost increase follows the original OWB model prices applied to 100 items. Compare reinforcement speed and factory allocation before repricing. Imported militia and heavy formations still use OWB personnel counts. Check older formations, AI and doctrine-specific effects separately. This change addresses infantry studies and does not migrate all imported doctrines.

**Fresh Demacia check.** Verify the 10,000 Muster Arms grant before reinforcement, then research Basic Melee Arms, switch a factory to the model and inspect the same infantry template after deliveries. Check an existing shortfall and a fully supplied battalion. Verify the four-battalion Lookout template now requests 100 common arms and 100 heavy items. Check the ranged pictures on Infantry and in Production, then save and reload. Test older saves separately before relying on migration.

## Recommendation

Keep OWB's uneven access by field. Give every starting army a way to replace what it already carries. Make the first research choice about what the player wants to do next. Noxus might choose between sustaining its garrison and expanding its landing capacity. A ship delivered to a colony can patrol tomorrow. A shipwright, a hull design and a working yard let the colony build replacements after independence.

Start by making a single campaign work from research to reinforcement. Defer a worldwide conversion of existing infantry until we can compare equivalent formations.

## What OWB does well

The [frozen OWB 5.1.13 source](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies>), [unit catalogue](<OWB Unit Equipment and Research.md>) and [import record](<OWB Research Copy - Build and Verification.md>) cover 1,095 technologies, 321 equipment definitions, 124 unit definitions and 108 modules. The [990 register](<technology-990/990 research contracts.csv>) covers a different set of 1,081 records, including 83 outside the 18 imported folders. The difference does not establish 14 missing studies. The older 707-node [shared catalogue](<technology-990/Shared Research.md>) remains useful for legacy consumers.

* **Knowledge by field.** In OWB common/technologies/tech_tech_levels.txt thirteen subjects have three levels apiece. The first dependency leads to blocked_tech_level. A player cannot simply pay the displayed cost to climb out of every lock. In history/countries/ACH - Alamo Chapter.txt the country gets two levels in infantry and naval knowledge, one in robotics and flight, and specific designs separately. Its focus file at lines 1141–45 can raise robotics. A strong seafaring country can be a beginner in the air.
* **A reason to choose.** In Azir, making tools and reclaiming tools exclude each other. The first made tools improve the efficiency ceiling by 7% and efficiency growth by 2.5%. Reclaimed tools give a 9% ceiling bonus and 3% starting efficiency. Both help yards. Explain why a workshop expecting repeated changes might value the latter. Repeating Crossbows address mass infantry and Magical Weapons address armour. Fire Magic and Siege Weapons form a separate choice.
* **Different rewards.** A drill changes existing units. A pattern opens production. A unit grant opens a designer entry. A template saves a layout. A delivery adds stock. None implies all the others. Preserve dates, experience boosts, paths, explicit dependencies, mutual exclusions, visibility and conditional completion effects.
* **A route out of a lock.** Pilot the [eleven-field proposal](<990 From local practice to college.md>) as Local practice → Network → College. Vehicles give way to the authored beasts page with its own rules. A country develops particular subjects through demonstrated practice or instruction. Show the next qualifying project and cost on the lock. Prototype one promotion before adding every proposed decision. Avoid a second research queue or recurring world scan.

## Earlier discussions

I searched recent and archived Codex inventory, sampled relevant turns and checked the project records. Some imported sessions expose only a short prompt, a follow-up or an import marker. Those outcomes below come from the files. Dates identify the exchanges reviewed. No chats were contacted.

| Exchange and search text | What to keep or correct |
|---|---|
| [Narrative fit](codex://threads/01a21498-be50-72d1-9696-bc1fecfeb5e8), 26 Nov, “default generic options” and [division variety](codex://threads/01a21ea7-2c38-77c1-9273-003783eae7bc), 28 Nov, “separate AI and production rules” | The author asked for common designs first. Share a family when equipment is interchangeable. Reserve a new family for an actual supply, role or access difference. |
| [Restore the OWB page](codex://threads/01a23dc7-6172-7930-bb7c-080cf348373d), 5 Dec, “x-for-row” and [research and units](codex://threads/01a2455f-195f-79f1-b62d-f2f6dcc00ee5), 5–6 Dec, “regions of color” and “Fireteam draft” | The import gave us a reference but hid authored pages. Later changes obscured tier colours and different labels survived in production. Preserve the corrected coordinates and review name, description and effect together before art. [Latest accent work](codex://threads/01a26914-3cb7-7a41-bbd6-a0ddd151b85c) remains separate. |
| [Infantry Support](codex://threads/01a26739-de0a-7903-abf0-9e65f2468da8), 8 Dec, “counter-based” | [Planner](../Planner.md) records a strong conversion. The choices still matter and equipment art follows the unlock. Keep the dog photos and numbered icons. |
| [Starting tech](codex://threads/01a26739-df9c-7e72-927b-b0c5f7ea0919), 8 Dec, “flagged for each country” | The startup bridge exists. Checking all six inputs against histories finds only two that match this opening population. |
| [Creature research](codex://threads/01a26739-ddfd-7cd2-ade2-da50de945f5b), 9 Dec, “Grant domestication and riding beasts” | The author requested those grants. Ten tags are in the rider trigger. The page generator passes but availability still blocks normal navigation. |
| [Worldwide access](<990 Worldwide Research Access.md>) and [first grants](<990 The first research grants.md>), 12 Dec | Detailed proposals exist for openings, schools, fleets and resupply. Neither those numbers nor the archive decisions are treated here as author approval. |

## Repair order

### 1. Restore the path to the page

[Folder registry](../common/technology_tags/00_technology.txt#L433) disables rt_beasts_research_folder with always = no. The imported fallout_tech_creatures_folder at line 294 has no equivalent block. The [GUI](../interface/countrytechtreeview.gui#L10512) puts the latter at x 386 and the authored button at x 1387. [The import builder](../tools/build_owb_creature_research.py#L205) deliberately hides host folders in its comparison layout. Keep that behavior confined to the comparison build.

For the campaign, put Beasts & Creatures in the existing creature slot, enable the authored folder and preserve imported IDs for callers and saves. Check the visibility list, both button frames, tutorial glows, keyboard navigation and generator output together. Do not normalize the entire live strip against the old vanilla columns. The [creature check](../tools/build_rt_creature_research.py) passes 36 new studies, seven equipment families, 19 models and nine units. The [full authored register](<technology-990/990 beasts and creatures.csv>) has 41 records including existing work. The separate tab validator fails its layout normalization assertion. Neither result proves the player can click the right page.

### 2. Supply the starting army and open the right subjects

The [startup bridge](../common/on_actions/owb_research_990_on_actions.txt) looks for infantry_weapons, tech_support, basic_machine_tools, construction1, excavation1 and electronic_mechanical_engineering. I compared those inputs with uncommented assignments in the 49 local histories selected by the [territorial register](<technology-990/990 access evidence.csv>). The comparison CSV uses its division and industry counts and takes proposed levels and slots from the [activation sheet](<technology-990/990 activation grants.csv>). It measures direct matches, not all scripted effects or runtime defaults.

* **45** match Infantry and Support, including disputed KAL. **BLZ and NIO** match Infantry alone. **HAR and MUD** match neither. BLZ, HAR and MUD lack an explicit slot count. SHU and VOI explicitly have zero. Preserve their earned progression.
* **Zero** match the four civilian inputs. **26** have yards in the register but the bridge contains no naval grant. The six basic grants are the only literal positive level assignments found outside technologies in Azir's common, history and events search. The imported blocked level and absence of ordinary promotion grants make renaming advanced nodes insufficient.
* Each of HAR and MUD fields four legacy infantry battalions at 90%. Each needs 400 items at full strength, leaving an estimated 40 before stocks. Neither has a recorded arms factory. Test a starting model, a slot and a credible supplier or workshop together. CRY, NAS, SXN and conditional KAL also have troops but no recorded arms factory. Keep KAL held until Kalamanda and Kalmykia are disambiguated. Never award permanent knowledge merely for occupying a factory.
* **Pilot openings from the proposal.** NOX gets naval level two and selected designs. ION can know fleet lookouts despite zero yards. NIO can replace arms without inheriting every imperial subject. PLT can study flight but starts with no registered airfield. An aircraft design is only useful once basing and production are possible.

### 3. Make the first unlock honest

The [opening register](<technology-990/990 opening reinforcement demand.csv>) sums to 414 divisions and 409,460 legacy infantry items at full strength. These are requirements before reserves. The [army proposal](<990 Armies and Husbandry.md>) counts 3,992 infantry and 85 cavalry battalions, plus Demacian artillery and engineers. Preserve their lines.

| Player action | Actual result and missing link | Narrow repair |
|---|---|---|
| Research [Lookout](../common/technologies/owb_tech_infantry.txt#L440) first | Enables heavy_infantry and heavy_infantry_equipment_1. The ordinary [Rioters layout](../history/units/unlock_heavy_infantry.txt) has four battalions. Each [needs](../common/units/owb_doctrine_units.txt#L870) 25 heavy and 25 owb_infantry_equipment. The layout therefore needs 100 of each. The old infantry stock cannot fill the second request. | Keep the accepted Lookout hierarchy. Tell the player to obtain Basic Melee Arms or Slingshots for the missing line. Preserve imports as an alternative. Reconcile Lookout Gear, Enforcers and the template name without changing the saved lookup. |
| Research Field Support Kits then Scout Companies | Recon uses 15 shared support items and eight shared infantry items. Quartermasters use 15 support items. | Check both stores in the designer. Compare a country with existing infantry equipment to one without it. |
| Research Pack Trains or Mounted Infantry | [Pack trains](../common/units/rt_creature_units.txt) need 20 pack beasts and ten legacy support items. Mounted infantry need 35 riding beasts and 100 legacy infantry items. The two rider grants do not unlock that battalion. | Keep legacy production accessible. Test NIO or BLZ with no starting support key. Check that the missing support supply has an obtainable source. Verify hub supply separately from company recruitment. |
| Adopt a new infantry pattern | Vanilla infantry uses 1,000 people and 100 legacy items at width two. Imported owb_infantry uses 25 people and 25 imported items at width two. Ten battalions change from 10,000 people to 250 at equal width. | Compare cost, strength, losses, reinforcement, experience, supply and AI choices before permitting wholesale conversion. A 40-fold manpower difference says nothing by itself about relative combat power. |
| Research a construct | Workshop Constructs opens support_robot and scrap equipment. Heavy Labour Construct opens combat_robot. The first command model serves cnc_robot. Higher command units depend on doctrine. | Verify 25 support models, 25 combat models or 15 command models per respective unit. Check conditional HQ separately. Preserve a replacement route for advanced_cnc_focus_doctrine_2 and _3 before retiring imported doctrines. |
| Open Seafaring | [nautics_tech_1](../common/technologies/owb_tech_naval.txt#L38) requires Man the Guns for the branch and grants fittings. It does not award a hull. | Verify the proposed fixed-design route without the DLC. With it, follow light hull → legal design → yard → launched ship. Check the separate landing capacity effect. |
| Open Flight | glider_tech opens owb_fighter_equipment_1 and applies tech_air_production_nerf_idea. The first aerodynamics study changes fighter speed and agility. | Keep the cost warning. Test a real wing and mission, then the upgrade. A generic craft must not confer a regional drake or an exclusive Hextech design. |

Check the one-sided exclusion between energy_weaponry_tech_1 and warrior_equipment in both research orders before revising it. Bow and second melee already declare reciprocal exclusions. Test cancellation and migrated saves. A one-sided declaration alone does not establish an engine exploit.

### 4. Unified infantry equipment

**Author decision · 12 December 2026 · Option A.** Existing infantry divisions should receive improved infantry equipment through HOI4's normal reinforcement and upgrade system without changing templates. Use one compatible infantry equipment family. This supersedes the earlier recommendation to keep two separate ordinary supply lines and the hybrid suggestion in chat. The separate requirements above describe the original audit.

**Native verification pending.** Research unlocks a model. Production or deliveries provide the items. Trace both archetypes, model priorities, equipment restrictions, existing stocks, production lines, captures, aid, creature units, national armour and saves. Test an unchanged starting template with a shortfall and a fully equipped one with older gear. Confirm the new model can reinforce the first and upgrade the second. Manpower balance remains a separate issue.

## Replacing the generic placeholders

The attached title sheet covers the proposed ordinary and designer rows for Workshops and Towns (76), Signals (30), Constructs (28), Flight (40), Ships (23) and Ship Fittings (44). I checked each ID at its recorded live source line and matched it to imported English text. Effects and paths are excerpts from the contract sheet, including lower-case construct exclusions. Consult the live block for nested conditions. No claim is made about final localisation precedence or country overrides.

| Earlier name | Proposed player wording | What the player receives |
|---|---|---|
| Ohm's Law | Common Measures | Shared measures let workshops compare trials. Research speed rises 2%. Check the inherited exodus modifier separately. |
| Combat Language | Field Signals | Units coordinate and reinforce more readily. The script also changes diplomatic distance. |
| Radio Detection | Watch Posts | Allows the first observation building level. The next five studies expand it through High Watch Service. Match the construction name and map tooltip. |
| Work as Needed / Work Assignments | Village Workshops / Dedicated Trades | The first offers more building space and recruitment. The second offers more factory and yard output with a changeover trade-off. |
| Fission Batteries | Efficient Drive Cores | Existing constructs gain 5% defence and use 5% less supply. No new model. |
| Commercial Protectron / Mr Handy | Walking Attendant / Hovering Attendant | Alternative support chassis. Verify mobility, production cost and protection before promising which performs better. |
| Motorized Flight | Interceptor Handling | Existing fighters gain 2% speed and agility. No new engine model. |
| Assault Canoe | Shore Landings | Increases planning capacity and changes preparation and landing modifiers. No new ship. |

Keep Infantry and Support's authored passes. Use the existing creature programme for land mobility. Move unique rewards behind their actual owners. Treat hiding vehicles, implants, tribal bonuses and duplicate doctrine ledgers as proposals requiring a caller audit. A generic title describes a repeatable capability. It does not mean every country starts with it. [Piltover lore](https://wiki.leagueoflegends.com/en-us/Piltover) supports a distinction between skilled bespoke work and mass issue. Keep [Twin Cities signature research](<Twin Cities Signature Research.md>) separate.

**Resource correction.** The [generator buildings](../common/buildings/owb_research_generators.txt) actually yield steel 5, rubber 5, coal 3 and aluminium 3 respectively for metal, water, power and circuitry. Later studies modify those keys. The draft uses Foundry, Quarry, Coal Works and Rune Workshop following the [shared resource plan](<Runeterra Regional Resources.md>). Quarior supplies competing English replacements. Verify the production and trade views before final naming. Update building, output tooltip and upgrade descriptions together.

## Downloads and League Universe evidence

The filename scan saw six files under the profile Downloads, 71,656 under E:/Downloads outside League Universe and 8,544 in [League Universe](<E:/Downloads/League Universe>). This is a directory inventory with targeted content checks. Archives were not unpacked. No standalone OWB package was identified by name there. The unpacked diagnostics baseline provided the actual scripts.

* [Naval invasion guide](<E:/Downloads/naval_invasion_tech_trees_and_equipment.pdf>), eight pages, groups research order, support and equipment. [RT56 guide](<E:/Downloads/RT56 - extended_additions_tech_trees_and_guide.pdf>), four pages, links logistics, buildings and companies. Use their organization as a checklist. Their WWII dates and tracked vehicles do not define Runeterra. Division.pdf and LandUnitsHoi4.pdf had no extracted page text and were excluded from numerical evidence.
* I visually sampled twelve local references. [Piltover workshops](<E:/Downloads/League Universe/Runeterra World Art/Zaun x Piltover/Piltover_Workshops.webp>) shows large machinery beside workers. [Horological Institute](<E:/Downloads/League Universe/Runeterra World Art/Zaun x Piltover/Piltover_Workshop_Of_The_Horological_Institute.webp>) shows the bench and instruments. Use a gauge for research speed and a broad workshop floor for capacity. The [Shuriman market](<E:/Downloads/League Universe/Runeterra World Art/Shurima/Shurima_Market_Of_Illumination.webp>) suggests stores and trade. Keep the Sun Disc out of a generic icon.
* In the [31-card reference folder](<E:/Downloads/League Universe/Legends of Runeterra/Card Art/2026-12-03 Runeterra mod references>), compare 01DE020, 01NX016 and 01IO017 for guard, formation and scout silhouettes. 01FR048 shows a laden traveller. The pack load reads better for logistics than a charging mount. 04PZ012 and 04SH034 distinguish a workshop experiment from an extraordinary construct. 02BW002 and [the Noxian warship](<E:/Downloads/League Universe/Runeterra Loading Screens/NoxianLoadingScreenWarship.webp>) are distinct vessels. Use an unmarked hull section for the common ship line. Others/Blacksmith_01.webp is a portrait, a weak fit for the tool itself.
* These are visual references. No asset was installed or approved. The sample gives stronger guidance for workshops, guards and ships than for generic advanced flight. Treat the latter titles as role proposals pending silhouette and plausibility review.

## Verification boundary

At inspection dlc_load.json listed Runeterra 3032467701, Quarior 3297129305, Azir and Radio. The launcher database had no active playset row. This differs from an earlier recorded setup. Verify the actual load before attributing results. No launch, input, edits to gameplay, staging or changes to the launcher were performed.

After implementation, test fresh NOX for rider access, a ship and a complete heavy template, MUD for basic replacement, NIO for pack support, PLT for constructs and flight, then SHU and VOI for earned slots. Check both ship configurations, AI production and recruitment, save/reload with old and new templates, and multiplayer synchronization. Static availability, actual display, production and AI deployment are separate acceptance checks.

## Support and research tabs, 12 December 2026

[All 80 OWB counterparts, with model and unit grants](<technology-990/990 support counterparts.csv>)

[Universal Support](<990 Universal Support.md>) supersedes the earlier magic and repeater choices. Every country can research the nine companies from Field Support Kits. The 74 ordinary studies retain their paths and exclusions. Only the separate siege train uses Support access tiers. Two masterwork rewards remain outside ordinary research.

Field Support Kits and the existing starter model now supply the same support equipment family. Existing templates keep their quantities. The 29 unlocks reference the corresponding research art. Six hound pictures and 18 numbered company icons were retained. The other 56 studies have new art.

Run python -B tools/check_rt_support.py and python -B tools/validate_rt_research_tabs.py for static checks. For a fresh FRO game, open Research and select the pack. Check the joined top edge, scroll across the strip and compare the Field Support Kits picture with Production after unlocking it. Verify the first row stays clickable on narrow screens. Native rendering and old-save stockpiles remain unverified.
