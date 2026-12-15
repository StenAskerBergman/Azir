# Who can research what on 1 January 990?

12 December 2026 · Design proposal · [Research pages](<990 Research Pages.md>) · [Per-country evidence](<technology-990/990 access evidence.csv>) · [Field care](<990 Field Care.md>) · [Fleet grants](<Lore/Noxus/The missing flagship.md>)

Ionia can organize patrols across nineteen states but has no opening dockyard. Noxus has ten yards and a means of teaching shipbuilding abroad. The colonial government has one yard and six divisions but lacks a general support school. Give the player those differences immediately. A gift of imperial equipment keeps a garrison supplied. An instructor lets it train replacements after the next political rupture.

## What the files establish

The [descriptor](../descriptor.mod) names Runeterra and the Quarior patch. Model those layers in order, then Azir. Include Generic separately for its four reserve candidates. Apply directory replacement and same-name file replacement, ignore comments and blank stubs, and keep differently named histories sharing an ID separate. The result has 313 populated state IDs, 49 literal owner candidates including Kalamanda, and seven additional core-only tags. All 49 listed capitals are among their owners’ states. This revises the [older coverage estimate](<technology-990/World Coverage.md>) for this configuration. State history alone cannot establish day-one control, working industry, engine defaults or actual selection.

The selected launcher configuration inspected on 12 December included Runeterra, Azir and radio content, omitting Quarior and Generic. That model lacks 313 (Vathcaer). Nine IDs have two populated sources. Both versions of 158 say TAR. The other pairs are 23 IXT/MUD, 62 ION/ZHY, 69 NOX/NIO, 99, 101 and 103 NOX/BLZ, 108 SHU/JKL and 139 SHU/XER. BLZ, HAR and MUD also lack their regional registrations there. Do not award extra research for both versions of a state. Use the declared setup for design and report a mismatched playset before comparing results. No launcher change is part of this proposal.

The evidence sheet joins the [country catalog](<Runeterra Character Catalog - country coverage.csv>), older country evidence and regional tag lists. It records literal buildings, the direct order of battle and its division blocks, excluding event spawns and supplementary orders. Blank division counts mean unresolved or absent direct files. RT, QU, AZ and GE identify the four layers above. Earth-only tags are outside this population.

## How to read an opening

A dash means no assignment found. Zero is explicit. Slots show history → proposed initial value. Letters before the slash summarize direct technology grants. The letters after it show what the [startup bridge](../common/on_actions/owb_research_990_on_actions.txt) would add for an active country with that history. It recognizes six old keys. Only infantry_weapons and tech_support occur among those six in this sample.

- **A** gives infantry_weapons. **G** adds infantry_weapons1 and transport to A. **B** adds gw_artillery and tech_trucks to A.
- **L** adds gw_artillery, tech_engineers, tech_recon and tech_support to G. **H** adds early_submarine to L.
- **W** adds early_destroyer, early_heavy_cruiser, early_submarine, early_fighter, cv_early_fighter and interwar_antiair to L. **D** adds basic_train to W. These entries describe country history before startup. Preserve the [opening removal](../common/on_actions/rt_land_doctrine_on_actions.txt) of early_fighter and cv_early_fighter on fresh campaigns. Keep Piltover’s separate airship route. Preserve earned designs on conversion. Retire BLZ’s tech_trucks grant on a fresh game under the [animal transport rule](<990 Armies and Husbandry.md>).

The last column assigns new **eligibility**. Each code grants Local practice. A trailing 2 also grants Training network. Every omitted family starts closed. Individual projects still cost research time except for the explicit [three naval packages](<Lore/Noxus/The missing flagship.md>) and separate authored grants. Keep existing stocks and production lines. Preserve [numbered support art and accepted research artwork](../Planner.md).

The [animal transport chapter](<990 Armies and Husbandry.md>) replaces the earlier V and C allocations. All active countries with a slot can research husbandry. DEM, NOX, WIN, AVA, SHU, CRY, KAL, NAS, RAI and WRL retain the two rider grants on valid activation only. This includes SHU even before its first earned slot. Inactive claimants and Kalmykia receive nothing. See the dedicated grant column in the evidence sheet.

An owner gets I. Prior support training gives S. An industrial or arms workshop gives T, civilian construction gives H and a yard gives N. HJO, BLZ and ION also qualify by coastal practice. Noxus and Bilgewater have eight or more yards and begin at N2. Specialist invitations below are proposed individually, including Piltover’s experimental flight access despite no starting airfield. No country starts with a free advanced institute. The list is fixed at initialization so captured buildings do not recalculate national knowledge.

| Tag and country | Status | States | Old / bridge | Slots | Proposed fields |
|---|---|---:|---|---|---|
| ARB · Arbormark | Owner | 2 | W / IS | 3 → 3 | I S T H |
| AUR · Aurma | Owner | 1 | W / IS | 3 → 3 | I S T H N |
| AVA · Avarosa | Owner | 12 | W / IS | 3 → 3 | I S T H N F |
| BHL · Bahrl | Owner | 3 | L / IS | 2 → 2 | I S T H N |
| BLG · Bilgewater | Owner | 10 | W / IS | 3 → 3 | I S T H N2 |
| BLH · Boleham | Owner | 2 | W / IS | 3 → 3 | I S T H |
| BLZ · Bel'zhun | Owner | 5 | B / I | - → 1 | I T H N |
| CQI · Conquerer Isles | Owner | 3 | W / IS | 3 → 3 | I S T H N |
| CRY · CrystalScar | Owner | 1 | W / IS | 4 → 4 | I S T H |
| DEL · The Delverhold | Owner | 3 | W / IS | 3 → 3 | I S T H X |
| DEM · Demacia | Owner | 25 | D / IS | 3 → 3 | I S T H N F |
| FRO · Frostguard | Owner | 10 | W / IS | 3 → 3 | I S T H N |
| GES · EasternSai | Owner | 3 | W / IS | 2 → 2 | I S T H |
| GWS · WesternSai | Owner | 2 | W / IS | 2 → 2 | I S T H |
| HAR · Harelport | Owner | 1 | — / — | - → 1 | I T H N |
| HJO · Houhjo | Owner | 3 | H / IS | 2 → 2 | I S T H N F |
| HLD · Holdrum | Owner | 4 | W / IS | 3 → 3 | I S T H N |
| ION · Ionia | Owner | 19 | W / IS | 3 → 3 | I S T H N F |
| IXT · Ixtal | Owner | 22 | W / IS | 3 → 3 | I S T H N X F |
| JKL · Jakkel | Owner | 1 | W / IS | 4 → 4 | I S T H |
| KLS · Kalstead | Owner | 2 | W / IS | 3 → 3 | I S T H |
| KUM · Kumangra | Owner | 3 | W / IS | 3 → 3 | I S T H N |
| MUD · Mudtown | Owner | 1 | — / — | - → 1 | I T H |
| NAS · Nashramae | Owner | 1 | W / IS | 4 → 4 | I S T H |
| NAZ · Nazumah | Owner | 7 | W / IS | 2 → 2 | I S T H N X |
| NIO · Noxian Ionia | Owner | 3 | G / I | 2 → 2 | I T N |
| NOC · Nockmirch | Owner | 4 | W / IS | 3 → 3 | I S T H |
| NOX · Noxus | Owner | 41 | W / IS | 3 → 3 | I S T H N2 F |
| PLT · Piltover | Owner | 4 | W / IS | 3 → 3 | I S T H N X F E R A |
| PLY · Palclyff | Owner | 2 | W / IS | 3 → 3 | I S T H N |
| RIJ · Rijenland | Owner | 3 | W / IS | 3 → 3 | I S T H |
| SHI · Shadow Isles | Owner | 10 | W / IS | 3 → 3 | I S T H N |
| SHK · Shakkal | Owner | 8 | W / IS | 2 → 2 | I S T H N F |
| SHU · Shurima | Owner | 9 | W / IS | 0 → 0 | I S T H X |
| SKA · Skaggorn | Owner | 3 | W / IS | 3 → 3 | I S T H |
| STO · Stonewall | Owner | 3 | W / IS | 3 → 3 | I S T H N |
| SXN · Shon-Xan | Owner | 2 | L / IS | 2 → 2 | I S T H N |
| TAR · Targon | Owner | 11 | W / IS | 3 → 3 | I S T H N |
| TGC · The Gray Claw | Owner | 3 | W / IS | 3 → 3 | I S T H |
| TOK · Tokogol | Owner | 5 | W / IS | 3 → 3 | I S T H |
| URS · Ursine | Owner | 6 | W / IS | 3 → 3 | I S T H N |
| VAR · Varju | Owner | 4 | W / IS | 3 → 3 | I S T H |
| VOI · Void / Icathia | Owner | 8 | W / IS | 0 → 0 | I S T H N |
| WAR · Warmasons | Owner | 3 | W / IS | 3 → 3 | I S T H |
| WIN · Winter's Claw | Owner | 17 | W / IS | 3 → 3 | I S T H N F |
| XER · Arcanum | Owner | 8 | W / IS | 4 → 4 | I S T H X |
| ZAU · Zaun | Owner | 4 | W / IS | 3 → 3 | I S T H N X E R |
| ZHY · Zhyun | Owner | 5 | L / IS | 2 → 2 | I S T H N F |
| KAL · Kalamanda (tag conflict) | Repair | 1 | W / IS | 2 → 2 | I S T H X |
| BLI · Blessed Isles | Core | 0 | — / — | - → 1 | I T H N |
| ICA · Icathia | Core | 0 | — / — | - → 1 | I T H |
| MAR · Marai | Core | 0 | — / — | - → 1 | I H N |
| MRE · Mage Rebellion | Core | 0 | W / IS | 3 → 3 | I S T H |
| RAI · Raider | Core | 0 | W / IS | 4 → 4 | I S |
| TRS · Tereshni | Core | 0 | A / I | - → 1 | I N |
| UZR · Urzeris | Core | 0 | A / I | - → 1 | I N |
| GSD · GreatSaiDesert | Reserve | 0 | W / IS | 2 → 2 | I S |
| TRB · Terbisia | Reserve | 0 | W / IS | 3 → 3 | I S T H |
| WRL · Warlord | Reserve | 0 | W / IS | 4 → 4 | I S |
| AGR · Agrivallis | Optional | 0 | — / — | - → 1 | I |
| MRS · Marisumbra | Optional | 0 | — / — | - → 1 | I |
| URT · Urtis | Optional | 0 | — / — | - → 1 | I |
| ICE · Ice Veins | Conflict | 0 | — / — | - → — | — |
| MON · Montis / Mongolia tag conflict | Conflict | 0 | — / — | - → — | — |
| BKT · Broken Tooth | Absent | 0 | — / — | - → — | — |
| DAV · Da'arvong | Absent | 0 | W / IS | - → — | — |
| EBT · Ebrataal | Absent | 0 | W / IS | - → — | — |
| FOC · Frost-Oath | Absent | 0 | — / — | - → — | — |
| FRT · Frost Troll | Absent | 0 | W / IS | - → — | — |
| ICC · Ice Children | Absent | 0 | W / IS | - → — | — |
| LFR · Lokfari | Absent | 0 | — / — | - → — | — |
| MGT · Mother-Garde | Absent | 0 | — / — | - → — | — |
| NBC · Northern Barbarian Clan | Absent | 0 | W / IS | - → — | — |
| NTA · Notai | Absent | 0 | — / — | - → — | — |
| RSW · Red Snow | Absent | 0 | W / IS | - → — | — |
| STP · Stonepicks | Absent | 0 | W / IS | - → — | — |
| STT · Stone Tooth | Absent | 0 | — / — | - → — | — |
| SWF · Snow Followers | Absent | 0 | W / IS | - → — | — |
| VLR · Valar | Absent | 0 | — / — | - → — | — |
| YET · Ramshara (Yeti) | Absent | 0 | — / — | - → — | — |
| JGL · Jakkal | Retired | 0 | — / — | - → — | — |
| TST · Test | Utility | 0 | — / — | - → — | — |
| XYZ · Anarchist Territories | Utility | 0 | — / — | - → — | — |

## Countries entering later

Use [the first research grants](<990 The first research grants.md>) and [exact activation IDs](<technology-990/990 activation grants.csv>) to translate the history packages into fresh grants, including the civilian transport substitution.

**Core, Reserve and Optional** describe activation packages only. Require a valid regional registration, an active country with an owned, controlled capital and the specific release or formation effect. Optional also requires Generic. Apply the row on first activation only. For a successor with explicit authored inheritance preserve higher earned access and slot rewards. Never copy a conqueror’s technologies just because it administered the capital. An absent tag has no automatic grant, even when a history survives. JGL is retired in favor of JKL. Utility tags cannot commission projects. Targon receives only its ordinary world allocation.

**Repair and Conflict.** KAL owns 114 and has a Kalamanda history but only a Kalmykia registration. Bind KAL to Kalamanda once and suppress its Earth registration before activating the proposed row. MON has Mongolia and Montis bindings. Exclude both from automatic allocation until a single Montis binding is present, then give Montis one slot and I on formation. ICE resolves to Iceland. Grant nothing to that registration. A distinct Ice Veins registration would get one slot and I on formation. BLZ, HAR, BLI, KUM, KAL and MON have multiple candidate history filenames. The Earth alternatives are blank after comments in this sample. Keep the populated regional history and verify effective registration separately.

**Slot exceptions.** Explicitly give BLZ, HAR and MUD one research slot where the files omit it. HAR and MUD also need the legacy infantry_weapons key on new starts for compatibility. Keep SHU and VOI at zero with no generic bypass. [Land Prospect](../common/national_focus/shurima_focus.txt) and the [branch-specific Void slot rewards](../common/national_focus/void_focus.txt) retain their timing. Display the applicable route above an empty queue. The access page is readable at zero slots. A player can still field existing formations. No qualification starts before the first slot.

## Eleven schools and two retired rows

[From local practice to college](<990 From local practice to college.md>) gives the exact credit rules, one-slot costs and [ordered school decisions and studies](<technology-990/990 school routes.csv>) in both naval modes.

Use the [existing 39 level keys](../common/technologies/owb_tech_tech_levels.txt). Append _tech_level_tribal, _tech_level_settler and _tech_level_scientific to each stem for Local practice, Training network and College. The 33 live levels are decision or named grant rewards. The six vehicle and imported creature levels are retained only for save interpretation. Lock direct research of levels. Display current level, next price, remaining time and every unmet condition. Support follows the exact alternatives in [Field care](<990 Field Care.md>). For other fields apply the following rules.

**Local practice** costs 25 political power over 35 days with the entry condition below. **Training network** costs 50 over 70 days, requires Local practice and one completed ordinary project in that field. **College** costs 75 over 105 days, requires the network and three distinct ordinary projects in that field, at least one requiring the network. A one-slot country pays 100 over 140 days for College. Count completed nodes with the field’s own access gate, once per ID. Exclude levels, hidden variants, mutually exclusive duplicates, doctrines and national rewards. Allow the naval starting projects to count. Recheck the entry condition for promotions. Use the field-specific exceptions below where indicated.

| Code and stem | Local qualification and domestic alternative | Limits on what can be learned |
|---|---|---|
| I · infantry | Muster a division or train a militia cadre at the capital for 50 over 70 days. | Ordinary equipment branches only. National armour retains its owner lock. |
| S · support | Train a quartermaster or civilian stewards. | The two-specialty test, exchange and imperial instructor rules replace generic promotion and entry where applicable. |
| T · tools | Operate a civilian or military factory. Without one fund a hand workshop for 50 over 70 days. Retain the workshop as proof. | Opens production methods. Grants no factory. |
| H · habitation | Hold T or control a civilian factory. | Construction and storage only. A territory transfer cannot award a building twice. |
| X · exploitation | Hold T and H. Survey a controlled owned state as the entry project. | Tie output to existing deposits. A survey creates no new resource. |
| F · special_forces | Hold I and S and field one division. A civilian academy may replace the division for 50 over 70 days. | Keep formation caps. No automatic champion, order membership or elite regiment. |
| V · vehicles | No new grants or progression. | Archive the imported study line and use pack and riding animals. |
| N · naval | Control an owned coast. For network and College require a working dockyard too. | The two ION yard rewards grant N2 directly once. Loss of 69 suspends local benefits only. Inland countries keep prior designs. |
| E · electronics | Hold T and H. | Signals and instruments. No city-exclusive research by implication. |
| R · robotics | Hold E and T2. Piltover and Zaun start with all three regular tiers by author decision on 13 December 2026. | Mechanical constructs. The six Unique flags remain separate. A city’s signature program remains separate. |
| A · air | Hold E and T2. Require an operating airfield for promotion. | Piltover may study the first prototype immediately. Deployment still requires facilities. |
| C · imported creatures | No new grants or progression. | Keep the Runeterra husbandry page independent of beast_tech_access_tech. Warhound support still uses S. |
| P · power_armour | Hold F2, T2 and E. | Heavy protective equipment. Keep faction armour, named relics and unique suits separate. |

For a promotion accept a previously paid civilian substitute in place of its original requirement. Initial grants waive entry only at the granted levels. If T or I is already held, allow the substitute school to be established at the same substitute price without granting another level. Apply the same rule to F. Specify one active school project per country. The normal research queue remains available. A country may research its last unlocked project while training instructors.

**National continuity.** Apply [regional project and transfer rules](<990 Regional Projects.md>) and [Army Methods and Magic](<990 Army Methods and Magic.md>) alongside this table. Preserve [Piltover and Zaun’s foundations](<Twin Cities Signature Research.md>) as immediately selectable in 990. Place each owner’s existing chain on the national page and remove its duplicate hidden-folder assignment. Keep the Hexcore Portal separate and concealed before its reveal. Move [Ixtal’s elemental design](../common/technologies/IXT_elemental_engineers.txt) there with its owner test, tech_engineers, qualified crews and authorization intact. The reward remains the field kit and company. A generic school cannot satisfy any of those flags.

## Persistence and checks

Use a versioned initialization flag per country. On a new game apply the row after history once. Gate the old bridge to unconverted histories. On migration keep the union of earned levels, fill lower levels, preserve live slot counts, stocks, queued work and completed focuses. Give no retroactive fleet or political power. On release restore the stored country record before considering a first activation. A changed cosmetic tag keeps its record.

Pay on start. Check the capital, required site, existence, entry conditions and partner daily and at completion. On loss cancel, return the recorded payment and reserved equipment once and impose a 14-day retry delay. Clear the transaction before issuing either result. Annexation closes the project without a payment to the annexer. If an event awards the target level mid-project, close and refund the redundant project once. Evaluate daily cancellations before completions. A late reply cannot revive a closed transaction.

AI keeps 25 political power in reserve. Prioritize a missing I, then S for deployed armies, then T and H, then a field blocking a current-year queued objective. Break ties in table order. Ignore fleets without a coast, flying programs without an airfield and unavailable species. Prefer existing national routes when already in progress. Never queue a level as ordinary research.

1. Compare 49 candidate capitals and all slot counts against the sheet on the declared stack. Before KAL repair expect a registration diagnostic. Confirm no second MON, Iceland recipient, or reserve with a starting queue.
2. Check BLZ, HAR and MUD with one slot each. In HAR commission a school without a support grant. In MUD complete a civilian substitute with no yard. Verify SHU and VOI still require their own first-slot rewards on every route.
3. Release TRS from 101 and UZR from 103. Each starts with one slot, I and N. Reannex and release with a completed support project. Neither loses the qualification nor earns another slot.
4. Save on the final day of a school, lose its site and reload on two peers. Compare payment, cooldown, stock and level on each. Repeat with a simultaneous focus reward and a successful completion. Exactly one grant survives.
5. Compare a PLT and ZAU opening against NIO. Only the two owners can begin their foundations. IXT must first qualify and authorize its crews. Repeat without the ship designer using the naval compatibility rules.

This is a proposed allocation and a static file comparison. No launch, gameplay change or design approval is recorded here.
