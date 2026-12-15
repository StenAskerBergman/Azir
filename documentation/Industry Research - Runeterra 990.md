# Industry research for Runeterra, 990–999

Design proposal · 13 December 2026 · Static review only. Decisions below cover only their stated scope.

## Industry tier order · 15 December 2026

The author confirmed **Primitive → Basic → Intermediate → Advanced → Sophisticated**. Unique remains a separate category. This order supersedes the three-tier presentation in the earlier previews. Preserve the approved Organisation of Labour start at Basic.

The inherited Industry page uses three shared tier columns. The three Construction access levels currently gate Extraction in pairs. Adding headings alone would leave the underlying access rules unchanged.

**Author decision · 15 December 2026.** Extraction uses ten ranks, two per tier. The author approved the four additions, icons and redistributed bonuses. The five captions apply to the Extraction row. Country-wide access remains tied to existing Construction technology levels.

## Author decision · 14 December 2026

Tool Procurement, option A. Universal Domestic Toolmaking ends with **Interchangeable Tool Sets** in 998. Reserve **Enchanted Tools** and **Hextech Tools** for unique research. Their eligibility, effects and artwork remain open. This records the design decision only. Implementation and in-game verification are pending.

### Industry Planning approval · 14 December 2026

The author approved **Organisation of Labour** (990, Basic) and two mutually exclusive paths. Display **Decentralised Industry** above *Local Workshops* and **Centralised Industry** above *Dedicated Works*. Retain all 15 names and dates in the Organisation table below, OWB costs, progression and mechanics. Keep the approved icon concepts and visual progression, adding I–VII independently on each path. The [final icon brief and bonus tables](<Industry Planning - Final Icon Brief.md>) specify the approved design. **Final balance review required** for the cumulative −21% retention on Dedicated Works. Keep the current values and structure pending that review.

Reserve **Hextech Manufacturing**, **Chemtech Manufactories**, **Automated Labour**, **Elemental Manufacturing**, **Living Workshops**, **Imperial Foundries**, **Petricite Workshops** and **Runic Craftsmanship** as unique research concepts. Review each separately for lore and gameplay before deciding eligibility, dates, art or effects. The universal Toolmaking capstone and both unique tool concepts above remain unchanged.

Design and previews only. No live implementation or native verification. See the separate Extraction implementation entry below. Later branches remain proposals.

## What should the player decide?

Imagine a port with only a few workshops and a steady stream of orders. It can buy tools through merchants and put its best craftspeople on a single contract immediately. A larger territory with unreliable imports might spend years training its own toolmakers while letting village workshops take a wider range of orders. **Where tools come from and how labour is organised are independent choices.** Keep both forks.

| Combination | What the player is betting on | When it hurts |
|---|---|---|
| Procured Tools + Local Workshops | Get several new lines running quickly and leave room to expand | Mature lines have a lower ceiling |
| Procured Tools + Dedicated Works | Fill a large order early with scarce factory space | Changing the order costs efficiency and tool improvements end early |
| Toolmaking + Local Workshops | Build a durable production base while keeping a larger recruitment pool | Takes more research and space to reach comparable output |
| Toolmaking + Dedicated Works | Run a few established lines at high throughput for years | A sudden change of equipment or an early war exposes the investment |

These are strategic tendencies. Procurement spends research time only. It does not impose a trade, currency or import requirement. Keep the two choices visible together, with the last year and access tier of each path on the first choice tooltip.

## What OWB already solved

Compared the frozen [OWB 5.1.13 source](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_industry.txt>) against [Azir Industry](../common/technologies/owb_tech_industry.txt). After shifting the years by 1,285 and translating six resource identifiers, the only remaining differences were two comments. The [folder registry](../common/technology_tags/00_technology.txt) disables the old Industry folder. The [page](../interface/countrytechtreeview.gui) uses fallout_industry_folder with 13 main headings, three ordinary tiers and a Unique section. Its 84 entries include mutually exclusive and blocked branches.

Branch sums below exclude shared roots. They are additive script modifiers, not forecasts of final output.

| OWB path | Nodes | What the full path adds |
|---|---:|---|
| Scavenging | 3 | +24% efficiency cap, +9% starting efficiency, +7.5% dockyard output. All Basic, finished by research year 992 |
| Making tools | 6 | +37% cap, +15% efficiency gain, +12% dockyard output. Ends in 998 at Sophisticated |
| Generalized | 7 | +84% building slots, +51% factory output, +21% dockyard output, +14% recruitable population factor |
| Specialized | 7 | +70% slots, +72% factory output, +28% dockyard output, −21% production efficiency retention |

The short path is a real economic strategy. At Basic access, toolmakers only get two steps. The extra slots on the generalized path have value only if a country can actually build in them. Compare both forks at the country's accessible tier before balancing the endgame.

### Public works

- **Construction** is the spine. The foundation grants 5% construction speed and repair, the first step adds 10% of each. Extraction and habitation branch off that step and later ranks require corresponding construction knowledge. Keep this dependency. A country can concentrate on building faster, extracting more or protecting what it has.
- **Extraction** improves existing deposits and speeds construction of resource buildings. **Resource production** unlocks buildings and then raises their yield. A rich territory benefits from the former. A resource-poor port can spend construction capacity on the latter.
- **Habitation** cuts factory conversion costs and air damage, expands fuel storage and affects migration. Call it **Settlement Planning** and show storage, separated work yards and protected districts. A nicer house alone would poorly explain those effects.
- **Agriculture** grants growth and migration appeal plus 250 manpower at the root and 500 at each of seven steps. The 3,750 total can dominate a small country's opening. Check that against starting manpower and any startup compensation before retaining the numbers. Frame the immediate gain as freeing labour through more reliable provisions.
- **Recycling** improves conversion, fuel yield and automatic repairs, with retention on later steps. Use **Recovery & Reuse**. Check which equipment can actually convert and which fuel and migration systems are active before promising those benefits.

### The resource problem

The [building definitions](../common/buildings/owb_research_generators.txt) and [building names](../localisation/english/owb_research_buildings_l_english.yml) currently tell different stories. The intended names below follow the regional English production file in the installed Quarior patch. A second vanilla replacement file also exists, so check the final labels in the trade screen.

| OWB line | Azir key | Proposed building | Base → fully improved per level |
|---|---|---|---:|
| Metal | steel | Iron Foundry | 5 → 13 Iron |
| Water | rubber | Stone Quarry | 5 → 13 Stone |
| Power | coal | Coal Mine | 3 → 11 Coal |
| Circuitry | aluminium | Rune Workshop | 3 → 7 Runes |

First research enables up to level three. Later research improves existing buildings. OWB splits circuitry off Power III in 994. Coal mining is a poor explanation for rune work. **Proposed mechanical exception** — branch rune processing from precision craftsmanship or a separate materials prerequisite. Establish what the trade resource represents first. Ordinary workshops should never imply mass production of World Runes. If the resource is meant to be inherently scarce, hold the branch for a source requirement instead. Test whether three levels of domestic production erase incentives to trade.

## How regions can feel different on one page

- [Shurima](https://universe.leagueoflegends.com/en_US/region/shurima/) supports oasis outposts, scavenging and expeditions into ruins. A caravan settlement can recover tools, organise stores and protect work yards. A long-term reconstruction campaign can favour trained toolmakers, masonry and irrigation. Neither route presumes a restored empire in 990.
- [Piltover](https://universe.leagueoflegends.com/en_US/region/piltover/) connects sea trade, merchant funding and craftsmanship. Merchant procurement and precision toolmaking should both tempt the same player. A production contract can favour Dedicated Works while a city constantly introducing new designs may prefer Local Workshops. No universal Hextech date is needed.
- [Zaun](https://universe.leagueoflegends.com/en_US/region/zaun/) gives recovery and ventilation a distinct urban setting. Give the player a reason to protect existing workshops and repair them rapidly. Treat industrial ventilation as a potential local specialty, without implying that research eliminates pollution.

These are proposed applications of regional themes. No fixed faction choices, start levels or chronology follow from the region pages.

### Unique research

OWB has two blocked roots, each with three follow-ups requiring Sophisticated Industry. Vault infrastructure gives factory and dockyard output. Underground expansion gives 25% slots at a 10% coring cost increase. Keep the idea that a local advantage can carry a cost. Hold these eight slots outside the shared progression.

One possible pair is **restoring a specific ancient civic complex** and **expanding an existing lower city**. The first would need a secured site and a restoration decision. The second would need an existing deep urban district. For the latter, replace the nationwide coring surcharge with a local construction cost if feasible. Review the inherited core combat bonus separately. These are possible adaptations, not grants to every Shuriman or Zaunese government.

## First check before implementation

The [startup bridge](../common/on_actions/owb_research_990_on_actions.txt) looks for basic_machine_tools, construction1 and excavation1 to grant Basic Industry, Construction and Exploitation respectively. No matching grants appeared in Azir country histories. In the two installed dependency history folders only SMI matched the first two. The [level definitions](../common/technologies/owb_tech_tech_levels.txt) also reference blocked levels. This is a credible access risk, not proof of the loaded state.

For a first pilot, check Piltover in a fresh 990 start. Confirm all three intended opening access flags, both pairs of alternatives and the source of later tiers. Then compare a stable order and a production switch in 992 and 998 under equal factory counts. Check the resource tooltip against actual trade output before and after each building upgrade. Keep the current costs, dates and effects as a comparison baseline until those tests justify adjustments.

## Node-by-node working names

Rows follow definition order. Years are nominal research years. Names describe proposed practices, not invented dates of discovery. The last eight entries are conditional concepts. Their original effects still need individual review.

### Tools

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Tool Procurement | Tool Supply | `tool_engineering` |
| 990 | Improvised Tools | Local Toolsmiths | `maketool_engineering_1` |
| 992 | Basic Tools | Tempered Tools | `maketool_engineering_2` |
| 993 | Standardised Tools | Standard Gauges | `maketool_engineering_3` |
| 994 | Refined Tools | Precision Lathes | `maketool_engineering_4` |
| 995 | Advanced Tools | Master Dies | `maketool_engineering_5` |
| 998 | Pre-war Tools | Interchangeable Tool Sets | `maketool_engineering_6` |
| 990 | Scavenged Tools | Reclaimed Tools | `scavtool_engineering_1` |
| 991 | Tracking Dogs | Merchant Tool Orders | `scavtool_engineering_2` |
| 992 | Quadrant Searching | Regional Supply Depots | `scavtool_engineering_3` |

### Organisation

| Year | OWB | Approved | Script ID |
|---|---|---|---|
| 990 | Industry Planning | Organisation of Labour | `basic_industry_tech` |
| 990 | Work as Needed | Household Crafts | `generalized_industry_tech_1` |
| 992 | Local Workspaces | Village Workshops | `generalized_industry_tech_2` |
| 993 | Public Projects | Shared Work Yards | `generalized_industry_tech_3` |
| 994 | Backyard Workshops | Travelling Artisans | `generalized_industry_tech_4` |
| 995 | Rapid Prototyping | Common Patterns | `generalized_industry_tech_5` |
| 997 | Three Dimensional Printers | Regional Workshop Networks | `generalized_industry_tech_6` |
| 999 | Replicators | Coordinated Guild Orders | `generalized_industry_tech_7` |
| 990 | Work Assignments | Assigned Trades | `specialized_industry_tech_1` |
| 992 | Dedicated Workshops | Dedicated Workshops | `specialized_industry_tech_2` |
| 993 | Artisan Guilds | Guild Apprenticeships | `specialized_industry_tech_3` |
| 994 | Dedicated Factories | Contract Manufactories | `specialized_industry_tech_4` |
| 995 | Assembly Lines | Division of Labour | `specialized_industry_tech_5` |
| 997 | Robotic Workers | Purpose-Built Machinery | `specialized_industry_tech_6` |
| 999 | Standard Technology Construct | Integrated Production Halls | `specialized_industry_tech_7` |

### Extraction

#### Installed ten-rank chain · 15 December 2026

[Installed assets](../diagnostics/industry-990/extraction/ten-installed.png) · [Numbered preview](../diagnostics/industry-990/extraction/ten-ranks.png) · [Four approved additions](../diagnostics/industry-990/extraction/four-additions.png)

| Tier | First technology | Second technology |
|---|---|---|
| Primitive | I **Surface Gathering** · new | II **River Panning** · new |
| Basic | III Surveyed Deposits | IV Quarry Crews |
| Intermediate | V Hoists and Pulleys | VI Drainage Pumps |
| Advanced | VII **Mine Ventilation** · new | VIII Deep Shafts |
| Sophisticated | IX **Mechanised Haulage** · new | X Industrial Excavation |

The ore basket represents collecting exposed minerals. The pan separates heavy minerals from river gravel without creating a gold resource. A timber-framed fan brings fresh air to longer galleries before deeper shafts open. A cable winch and ore cart move material fast enough to support the final excavation crane.

Each rank costs 1.5 base research and adds 3% construction speed to each of four resource buildings. Each Primitive rank adds 6% local resources, each Basic through Advanced rank 7% and each Sophisticated rank 9%. Totals are 15 base research, +30% building speed and +72% local resources. The inherited 0.8 path coefficients still affect research pacing.

The independent Extraction row uses IDs with suffixes 7, 8, 1, 2, 3, 4, 9, 5, 10 and 6 in order. All six old IDs keep their dates. Surface Gathering and River Panning start in 990 without a Construction gate. The remaining ranks require Construction I, II, III, IV, IV, V, V and VI respectively, in addition to the preceding rank. Mine Ventilation starts in 996 and Mechanised Haulage in 998. The row has its own five labels. The global Industry headers and the three inherited Construction access levels are unchanged. Static checks only. Check a fresh campaign for shared column alignment, access and tooltips.

[Deep Shafts comparison](../diagnostics/industry-990/extraction/shaft-comparison.png) · [Orthographic mountain concept](../diagnostics/industry-990/extraction/mountain-cutaway.png). The mountain is an alternative pending review. The approved shaft remains installed.

#### Historical six-rank baseline · superseded on 15 December

Implementation · 14 December 2026. Applied the recommended option B, Industrial Excavation, with a mechanical crane at VI. [Installed asset preview](../diagnostics/industry-990/extraction/implemented.png). The earlier [comparison](../diagnostics/industry-990/extraction/comparison.png) and [concept sheet](../diagnostics/industry-990/extraction/concepts.png) show the superseded cart option. English text and six numbered icons installed. Native verification pending. Retain the single chain. Construction I opens Extraction I, then each further step requires the corresponding Construction rank and the preceding Extraction technology. Use Basic, Intermediate and Sophisticated Construction access for two ranks each. The Construction names in the comparison are provisional.

At 2.5 research cost per rank, retain +12% local resources and +5% construction speed for each of the four resource buildings per rank. Six ranks total +72% and +30% respectively. Extraction improves yields and building speed. The separate Resource Works line unlocks the buildings. The proposed sequence follows a deposit from survey and initial quarrying through lifting, drainage, deeper access and large-scale excavation.

| Year | OWB | Installed | Script ID |
|---|---|---|---|
| 990 | Work Camps | Surveyed Deposits | `extraction_industry_tech_1` |
| 992 | Dedicated Equipment | Quarry Crews | `extraction_industry_tech_2` |
| 993 | Steam Powered Extraction | Hoists and Pulleys | `extraction_industry_tech_3` |
| 995 | Electrical Extraction | Drainage Pumps | `extraction_industry_tech_4` |
| 997 | Robotic Extraction | Deep Shafts | `extraction_industry_tech_5` |
| 999 | Strip Mining | Industrial Excavation | `extraction_industry_tech_6` |

### Construction

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Construction Basics | Surveying and Foundations | `pre_construction_industry_tech` |
| 990 | Woodworking | Timber Framing | `construction_industry_tech_1` |
| 992 | Clayworking | Fired Clay | `construction_industry_tech_2` |
| 993 | Metalworking | Iron Fittings | `construction_industry_tech_3` |
| 995 | Bricks | Standard Brickwork | `construction_industry_tech_4` |
| 997 | Cement and Concrete | Hydraulic Mortar | `construction_industry_tech_5` |
| 999 | Composites | Reinforced Structures | `construction_industry_tech_6` |

### Settlement planning

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Tribal Huts | Planned Settlements | `habitation_industry_tech_1` |
| 992 | Adobe Housing | Communal Storehouses | `habitation_industry_tech_2` |
| 993 | Scrap Shacks | Separated Work Yards | `habitation_industry_tech_3` |
| 995 | Brick Housing | Firebreaks | `habitation_industry_tech_4` |
| 997 | Pre-War Housing | Protected Warehouses | `habitation_industry_tech_5` |
| 999 | Home of the Future | Sheltered Production Districts | `habitation_industry_tech_6` |

### Provisioning

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Organised Agriculture | Organised Provisioning | `pre_agriculture_industry_tech` |
| 991 | Seed Selection | Seed Selection | `agriculture_industry_tech_1` |
| 992 | Plant Cultivation | Nursery Beds | `agriculture_industry_tech_2` |
| 993 | Crop Rotation | Crop Rotation | `agriculture_industry_tech_3` |
| 994 | Irrigation | Irrigation Channels | `agriculture_industry_tech_4` |
| 995 | Industrial Fertilizer | Soil Enrichment | `agriculture_industry_tech_5` |
| 996 | Automated Harvesting | Mechanical Reapers | `agriculture_industry_tech_6` |
| 998 | Genecrops | Regional Seed Banks | `agriculture_industry_tech_7` |

### Recovery and reuse

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Multipurpose Equipment | Salvage Crews | `pre_recycling_industry_tech` |
| 991 | Flexible Designs | Reusable Fittings | `recycling_industry_tech_1` |
| 992 | Part Standardisation | Standard Spare Parts | `recycling_industry_tech_2` |
| 993 | Recycling | Material Sorting | `recycling_industry_tech_3` |
| 996 | Advanced Recycling | Reclamation Works | `recycling_industry_tech_4` |

### Resource works

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Resource Production | Resource Works | `resource_generator_tech` |
| 990 | Basic Smeltery | Bloomery Furnaces | `resource_generator_metal_tech_1` |
| 992 | Advanced Smeltery | Improved Bellows | `resource_generator_metal_tech_2` |
| 994 | Basic Foundry | Blast Furnaces | `resource_generator_metal_tech_3` |
| 996 | Advanced Foundry | Foundry Casting | `resource_generator_metal_tech_4` |
| 998 | Autonomous Foundry | Continuous Smelting | `resource_generator_metal_tech_5` |
| 990 | Basic Well Pumps | Open Quarries | `resource_generator_water_tech_1` |
| 992 | Advanced Well Pumps | Splitting Wedges | `resource_generator_water_tech_2` |
| 994 | Basic Aquifer | Quarry Derricks | `resource_generator_water_tech_3` |
| 996 | Advanced Aquifer | Stonecutting Mills | `resource_generator_water_tech_4` |
| 998 | Purified Aquifer | Mechanised Quarries | `resource_generator_water_tech_5` |
| 990 | Basic Generator | Surface Coal Pits | `resource_generator_power_tech_1` |
| 992 | Advanced Generator | Timbered Galleries | `resource_generator_power_tech_2` |
| 994 | Basic Power Plant | Mine Drainage | `resource_generator_power_tech_3` |
| 996 | Advanced Power Plant | Ventilated Shafts | `resource_generator_power_tech_4` |
| 998 | Nuclear Reactor | Deep Coal Works | `resource_generator_power_tech_5` |
| 994 | Fabrication Laboratory | Rune Workshops | `resource_generator_circuitry_tech_1` |
| 996 | Compression Chambers | Precision Inscription | `resource_generator_circuitry_tech_2` |
| 998 | Etching Solutions | Calibrated Engraving | `resource_generator_circuitry_tech_3` |

### Unique site restoration

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Vault-Tec Infrastructure | Restored Civic Works | `vault_industry_tech` |
| 990 | Vault Healthcare | Public Baths and Cisterns | `vault_medical_tech` |
| 992 | Vault Manufacturing Equipment | Recovered Artisan Halls | `vault_manufacturing_tech` |
| 994 | Vault Recyling Methods | Repaired Supply Channels | `vault_efficiency_tech` |

### Unique lower city

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Underground Expansion | Lower City Expansion | `underground_industry_tech` |
| 990 | Underground Hydroponics | Underground Grow Beds | `underground_hydroponics_tech` |
| 992 | HEPA 20 Cartridge Filter | Ventilation Galleries | `underground_ventilation_tech` |
| 994 | Advanced Lockdown Protocols | District Shelters | `underground_security_tech` |
