# Industry research for Runeterra, 990–999

Design proposal · 13 December 2026 · Static review only. Decisions below cover only their stated scope.

## Industry tier order · 15 December 2026

The author confirmed **Primitive → Basic → Intermediate → Advanced → Sophisticated**. Unique remains a separate category. This order supersedes the three-tier presentation in the earlier previews. Preserve the approved Organisation of Labour start at Basic.

Construction and Extraction have five row headings. The shared Industry columns are inherited. See the Construction entry for access in the current checkout.

**Author decision · 15 December 2026.** Extraction uses ten ranks, two per tier. The author approved the four additions, icons and redistributed bonuses. The five captions apply to the Extraction row. Country-wide access remains tied to existing Construction technology levels.

## Author decision · 14 December 2026

Tool Procurement, option A. Universal Domestic Toolmaking ends with **Interchangeable Tool Sets** in 998. Reserve **Enchanted Tools** and **Hextech Tools** for unique research. Their eligibility, effects and artwork remain open. The English names, descriptions and icons are installed locally. Native verification is pending.

### Industry Planning approval · 14 December 2026

The author approved **Organisation of Labour** (990, Basic) and two mutually exclusive paths. Display **Decentralised Industry** above *Local Workshops* and **Centralised Industry** above *Dedicated Works*. Retain all 15 names and dates in the Organisation table below, OWB costs, progression and mechanics. Keep the approved icon concepts and visual progression, adding I–VII independently on each path. The [final icon brief and bonus tables](<Industry Planning - Final Icon Brief.md>) specify the approved design. **Final balance review required** for the cumulative −21% retention on Dedicated Works. Keep the current values and structure pending that review.

Reserve **Hextech Manufacturing**, **Chemtech Manufactories**, **Automated Labour**, **Elemental Manufacturing**, **Living Workshops**, **Imperial Foundries**, **Petricite Workshops** and **Runic Craftsmanship** as unique research concepts. Review each separately for lore and gameplay before deciding eligibility, dates, art or effects. The universal Toolmaking capstone and both unique tool concepts above remain unchanged.

**15 December 2026.** Tools and Organisation are installed locally. Both paths retain the existing technology scripts. See [static verification and access evidence for #43](<Industry Tools and Organisation - Verification.md>). Native verification remains open.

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
- **Habitation** develops population growth, settlement capacity and protection against bombing. See the 18 December implementation below.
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

[Deep Shafts comparison](../diagnostics/industry-990/extraction/shaft-comparison.png) · [Orthographic mountain concept](../diagnostics/industry-990/extraction/mountain-cutaway.png). **15 December 2026.** The author approved the mountain cutaway. Installed it for Deep Shafts VIII using the existing extraction_industry_tech_5 sprite. The comparison above is historical. The installed preview now shows the mountain.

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

#### Approved and installed · 15 December 2026

[Installed asset preview](../diagnostics/industry-990/construction/installed.png) · [Regional Construction icons](../diagnostics/industry-990/construction/regional.png) · [Riot regional reference gallery](../diagnostics/industry-990/regional-architecture.html)

The author approved the ten names, icon subjects and redistributed bonuses, then requested regional architecture. The installed icons retain those subjects. Their regional interpretations are new and await visual review. The previous comparison below records the original proposal.

The research is universal. The images use Freljord camp markers, Shuriman foundations, Ionian timber ribs, a desert kiln, Bilgewater dock fittings, Noxian masonry, a Demacian arch, Ixtali waterworks, a Piltovan truss and a Zaunite braced workshop. These are illustrated examples, with no grants of regional magic, materials or building types.

[Compare the seven existing sprites and ten proposed icons](../diagnostics/industry-990/construction/comparison.png) · [Full-size artwork](../diagnostics/industry-990/construction/concepts.png)

Each rank adds the listed percentage to both construction speed and repair speed. The three bold entries are new. The new IDs are rt_site_clearing, rt_load_bearing_arches and rt_long_span_roof_trusses.

| Tier | Rank | Year | Technology | Icon | Each bonus | Base cost |
|---|---|---|---|---|---:|---:|
| Primitive | I | 990 | **Site Clearing** | Uprooted stump and spade | +5% | 1.25 |
| Primitive | II | 990 | Surveying and Foundations | Strings, stakes and stone footings | +5% | 1.25 |
| Basic | III | 990 | Timber Framing | Exposed timber house frame | +6% | 1.50 |
| Basic | IV | 992 | Fired Clay | Lit kiln and curved tiles | +6% | 1.50 |
| Intermediate | V | 993 | Iron Fittings | Iron bracket joining two beams | +6% | 1.50 |
| Intermediate | VI | 995 | Standard Brickwork | Staggered brick courses and trowel | +7% | 1.75 |
| Advanced | VII | 996 | **Load-Bearing Arches** | Frontal arch with a prominent keystone | +7% | 1.75 |
| Advanced | VIII | 997 | Hydraulic Mortar | Pier with sealed joints at the waterline | +7% | 1.75 |
| Sophisticated | IX | 998 | **Long-Span Roof Trusses** | Braced triangle with metal joint plates | +8% | 2.00 |
| Sophisticated | X | 999 | Reinforced Structures | Cutaway hall with iron cross-bracing | +8% | 2.00 |

The seven inherited IDs and years remain in place. The new steps move from preparing ground to spanning gateways and roofing large halls. The tiers represent adoption at scale. The two Primitive steps precede Basic access. The six existing links to Habitation and the Construction dependencies in Extraction are preserved. Base cost stays at 16.25 and both bonuses total 65%. Check pacing at the shared prerequisites before final balance. Timber Framing requires three selections costing 4.00 instead of two costing 3.75.

Static checks cover the ten ranks, costs, text, sprites and cross-branch requirements. The working checkout uses the concurrent habitation_tech_level_advanced definition at VII and VIII. The staged snapshot omits those separate tech-level changes and inherits habitation_tech_level_scientific for both ranks. Keep the two changes coordinated before release. In-game placement, prerequisites and AI timing remain unverified.

#### Existing ID mapping

| Year | OWB | Proposed | Script ID |
|---|---|---|---|
| 990 | Construction Basics | Surveying and Foundations | `pre_construction_industry_tech` |
| 990 | Woodworking | Timber Framing | `construction_industry_tech_1` |
| 992 | Clayworking | Fired Clay | `construction_industry_tech_2` |
| 993 | Metalworking | Iron Fittings | `construction_industry_tech_3` |
| 995 | Bricks | Standard Brickwork | `construction_industry_tech_4` |
| 997 | Cement and Concrete | Hydraulic Mortar | `construction_industry_tech_5` |
| 999 | Composites | Reinforced Structures | `construction_industry_tech_6` |

### Habitation · approved and installed 18 December 2026

[Compare the original OWB icons and the approved artwork](../diagnostics/industry-990/habitation/comparison.png) · [Full size](../diagnostics/industry-990/habitation/concepts.png) · [52 regional references](../diagnostics/industry-990/regional-architecture.html)

Use the architecture to show how people live together. Tier order describes the scale of the project, without ranking the cultures. The same technologies remain available across regions. [Installed icons at game size](../diagnostics/industry-990/habitation/installed.png)

| Tier | First | Second |
|---|---|---|
| Primitive | I Seasonal Camps · Freljord hide shelter with curved spars | II Travelling Homes · Shuriman dormun platform and hanging baskets |
| Basic | III Planned Settlements · Nazumah homes around shared water | IV Communal Storehouses · Bilgewater waterfront shed on piles |
| Intermediate | V Separated Work Yards · Ionian workshops around a living tree | VI Firebreaks · Demacian stone street between buildings |
| Advanced | VII Cliff Dwellings · Rakkor galleries inside the mountainside | VIII Protected Warehouses · Noxian masonry around a recessed loading bay |
| Sophisticated | IX Stacked Tenements · Zaunite homes joined by stairs and pipes | X Sheltered Production Districts · Piltovan roofed workshop courts |

The author approved the ten ranks, artwork and redesigned bonuses on 18 December. Each rank costs 0.60 base research, requires the corresponding Construction technology and uses its access tier. Protected Warehouses follows Advanced Construction VIII. Country starting grants are unchanged. The six existing IDs remain in place. Factory conversion discounts and nomadicity were removed. Population growth stacks with Agriculture.

| Rank | Year | Technology | Modifiers |
|---|---|---|---|
| 1 | 990 | Seasonal Camps | -5% winter attrition, +5% monthly population growth |
| 2 | 990 | Travelling Homes | -2% supply consumption, +5% monthly population growth |
| 3 | 990 | Planned Settlements | +10% monthly population growth, +5% infrastructure construction speed |
| 4 | 992 | Communal Storehouses | -3% supply consumption, +10% fuel capacity |
| 5 | 993 | Separated Work Yards | +5% building slots, -5% industrial bombing damage |
| 6 | 995 | Firebreaks | -10% industrial bombing damage, +5% repair speed |
| 7 | 996 | Cliff Dwellings | +5% building slots, +10% monthly population growth |
| 8 | 997 | Protected Warehouses | +15% fuel capacity, -5% industrial bombing damage |
| 9 | 998 | Stacked Tenements | +10% building slots, +15% monthly population growth |
| 10 | 999 | Sheltered Production Districts | -10% industrial bombing damage, +10% repair speed |

Static checks passed for positions, paths, costs, modifiers, localisation and textures. Native layout, effective research times, AI timing and balance remain unverified.

#### Reference notes

The gallery links to Riot Universe art. Supplementary review used local Legends of Runeterra full art and the Nazumah studies in Runeterra World Art. Use the gallery titles to locate the references.

| Region | Art reviewed | Design observation |
|---|---|---|
| [Freljord](https://universe.leagueoflegends.com/en_US/region/freljord/) | Seasonal Settlements, A Tribe on the Move | Hide panels and tall forked poles carry a camp silhouette. |
| [Shurima](https://universe.leagueoflegends.com/en_US/region/shurima/) | Atop the Dormun, Marrowmark Market | Ropes and layered awnings distinguish moving households from permanent masonry. |
| Nazumah | ja_nazumah_studies_final_WEB and Nazumah_Concept_01 | Tapered towers, projecting roof edges and a shared water frontage. |
| [Bilgewater](https://universe.leagueoflegends.com/en_US/region/bilgewater/) | Life On The Water, High And Dry, Slaughter Sheds | Shoreline platforms, marine salvage and hanging gear. |
| [Ionia](https://universe.leagueoflegends.com/en_US/region/ionia/) | Home Interior, Built Into Nature, Village Market | Curved supports and fabric stalls share a living canopy. |
| [Demacia](https://universe.leagueoflegends.com/en_US/region/demacia/) | High Silvermere, The Grand Plaza | Pale stone, open space and rising buttresses. |
| [Targon](https://universe.leagueoflegends.com/en_US/region/mount-targon/) | Home of the Rakkor, Carved into the Mountain | Rooms and paths follow the rock face. |
| [Noxus](https://universe.leagueoflegends.com/en_US/region/noxus/) | Oppressive and Defensible, Layers of History | Heavy walls frame narrow entrances. |
| [Zaun](https://universe.leagueoflegends.com/en_US/region/zaun/) | City of Iron and Glass, Entresol Level | Different heights, exposed utilities and bridges. |
| [Piltover](https://universe.leagueoflegends.com/en_US/region/piltover/) | Bluewind Court, Workshops, Structures of Wonder | Ridged glazing, metal latticework and connected workshops. |
| [Ixtal](https://universe.leagueoflegends.com/en_US/region/ixtal/) | Ixaocan, Mastery Over the Material Realm | Stepped surfaces above water inform Hydraulic Mortar. |
| [Shadow Isles](https://universe.leagueoflegends.com/en_US/region/shadow-isles/) | Flooded Cities, The Library | Ruins and drowned streets are poor evidence for occupied houses. |
| [Bandle City](https://universe.leagueoflegends.com/en_US/region/bandle-city/) | The Bandle Tree, Deep in the Bandlewood | Spiral tree thresholds suit regional art. |
| [Void](https://universe.leagueoflegends.com/en_US/region/void/) | The Fall of Icathia, The Rupture | Destruction and intrusion provide no ordinary housing model. |

#### Retained Habitation IDs

| Year | OWB | Installed | Script ID |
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

## 15 December 2026 · Vertical layout and remaining decisions

On 15 December the tree had 91 technologies, nine GUI roots and 95 distinct internal prerequisite edges. Static checks found unique positions, localised names and descriptions, existing sprite bindings, an acyclic graph and no internal prerequisite dated later than its dependent technology. The ordinary branches total 83 nodes and the two inherited Unique branches total eight. The 18 December Habitation update brings the tree to 95 technologies and 87 ordinary nodes.

Resource Production now labels its four paths Iron, Stone, Coal and Runes in English. Its building names and technology descriptions follow the actual resource outputs. The four initial technologies still unlock three building levels each. The approved pump, powerhouse and engraved-plate illustrations remain visible, including ten Stone and Coal icons whose subjects reflect the inherited labels. The existing Power III to Circuitry I link remains in effect as Coal III to Runes I.

Agriculture and Recovery & Reuse use descriptions grounded in the depicted processes. Agriculture's final three names now describe soil enrichment, mechanical harvesting and selected crop varieties. Costs, effects, tier gates, artwork and all prerequisite links are preserved.

| Decision | Options and consequences | Recommendation |
|---|---|---|
| Dedicated Works | Keep −3 points of retention per rank or reduce the penalty. The current path ends at −21 points on its own and −16 after the shared +5. Reducing the penalty improves its ability to change production lines and narrows the tradeoff against Local Workshops. | Keep current values for a regular line-switch and a stable-line test at equal accessible ranks. |
| Resource art and Rune prerequisite | Keep the installed art and Coal III link or approve illustrations for the ten Stone and Coal technologies and choose a different prerequisite for Runes I. A new prerequisite changes which branch countries must research first. | Approve quarry and mine illustrations. Keep the link until the author defines what the trade resource Runes represents and how widely it should be producible. |
| Inherited Unique, eight nodes | Retain the Vault and Underground lines or approve site restoration and lower-city replacements with defined eligibility. | Keep current gates and review both lines alongside the ten reserved concepts. |
| Agriculture population and migration | Keep the 3,750 cumulative manpower and +0.39 national appeal or rebalance for smaller tags after playtesting. Migration and nomadicity need runtime evidence. | Preserve values and measure the small-country opening first. |
| Recovery conversion and fuel bonuses | Keep existing bonuses or revise once the eligible equipment and actual conversion use are confirmed. | Preserve script and verify a production line with eligible equipment. |

Country grants and shared level access belong to Starting Technology. Native verification uses Fresh Icathia in the live Azir plus Workshop Runeterra playset. Open Research → Industry and scroll to each corner. Check all headings, no clipped nodes or arrows, reciprocal exclusions on both forks, resource names at building unlocks, and whether the bottom Unique row is reachable by scrolling. Collect overlapping captures at fixed zoom for the composite.

### Resource and modifier checks

The four resource chains apply 14 output increases to the matching building and resource keys. Each increase is +2 per building level. The ordinary branches alone reach 13 Iron, 13 Stone, 11 Coal and 7 Runes per level before other modifiers. Specialised Casting retains its Purchase Better Drills decision link. English technology category labels now match the corresponding building names.

Agriculture grants 250 manpower at the root and 500 at each of seven subsequent ranks. The eight national-appeal values sum to +0.39. The six former Habitation nomadicity values totalled −0.52 before removal. Both modifiers are declared in the local modifier definitions, and neither has an identified script reader in local scripted effects, scripted triggers, on-actions or events. National appeal also appears on a coring modifier and a decision. Those writers do not establish a gameplay consumer. Runtime evidence is still required before redistributing either modifier.

### Access audit by script gate

Of the 83 ordinary technologies, four Primitive Construction and Extraction nodes have no shared level dependency. Basic gates cover 30 nodes, Intermediate 22, Advanced five and Sophisticated 22. These counts describe the gates written on each node. A country must also satisfy the node's research links and any cross-branch dependencies.

The five nodes at Advanced use Tools or Habitation access. Agriculture VI, Advanced Recycling, and rank IV of Iron, Stone and Coal are all dated 996 but require Sophisticated Exploitation. The shared Exploitation track has no Advanced key. The 18 December Habitation update aligned Protected Warehouses with Advanced Construction VIII. Preserve the other five gates unless the author approves moving those nodes, since doing so changes what countries can research. A separate Advanced Exploitation gate and its distribution belong to Starting Technology.

### Dedicated Works comparison at equal access

The table shows additive branch contributions in percentage points, before the shared Organisation root. Compare the last available rank at each access tier. The efficiency column is the Dedicated Works line efficiency, expressed as a fraction of the Local Workshops line efficiency, needed to tie factory output with equal factories and zero other factory-output modifiers. It follows directly from (1 + Local output bonus) ÷ (1 + Dedicated output bonus). It does not predict the actual efficiency after a switch.

| Access and rank | Local / Dedicated factory output bonus | Local / Dedicated slot bonus | Local / Dedicated dockyard bonus | Dedicated retention penalty | Efficiency needed to tie |
|---|---:|---:|---:|---:|---:|
| Basic II | 18 / 24 | 24 / 20 | 6 / 8 | −6 | 95.2% |
| Intermediate V | 39 / 54 | 60 / 50 | 15 / 20 | −15 | 90.3% |
| Sophisticated VII | 51 / 72 | 84 / 70 | 21 / 28 | −21 | 87.8% |

For live comparison, use rank V first so the test does not depend on resolving Sophisticated Tools grants. Use the same equipment, factory count and starting efficiency. Compare daily production before the switch, immediately after switching both branches to the same replacement model, and the cumulative output during recovery. The Local path also has +10 percentage points of recruitable population factor at V and +14 at VII, so judge the factory comparison alongside slots and recruitment.

## Industry screen · 18 December 2026

[Full static preview](../diagnostics/industry-990/industry-layout.png) of the restored vertical layout with all ten Habitation ranks. The preview illustrates the headings, tier bands, connectors and years. Native rendering remains unverified.
