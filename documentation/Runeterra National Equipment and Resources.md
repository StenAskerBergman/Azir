# Runeterra national equipment and resources

Proposal, 8 December 2026. Nothing here is implemented. It gives each realm gear that costs the materials its land and lore provide. A shared technology hands every country either the generic version or its realm's own version, and a per-realm company tunes how much it costs.

## The engine rules this relies on

Checked against vanilla HOI4 1.20 files and `documentation/*_documentation.md`:

- An equipment type's `resources = {...}` is the same for every country. No modifier swaps one resource for another.
- **National versions.** A shared technology's `on_research_complete` can run `set_technology = { <hidden tech> = 1 popup = no }`. The hidden tech uses `allow = { always = no }`, as vanilla `NOR_rikstanken_tech` does, and enables the realm's equipment type. That type has the same archetype as the generic version and its own `resources`.
- **Companies (MIOs).** `allowed = {...}` limits a company to chosen countries. Its `production_bonus` can carry `production_cost_factor` and `production_resource_need_factor`, which scale all of a line's resources. Its `equipment_bonus` changes stats. It cannot target one resource.
- **Shared measures.** `country_resource_<Resource>` gives a country a flat amount of a resource, and `add_dynamic_modifier` can drive it from a variable, as vanilla `INS_great_depression` does. `add_to_tech_sharing_group` puts countries in a research-sharing group.

## Resource names

Superseded by [Runeterra Regional Resources](Runeterra%20Regional%20Resources.md) (8 December 2026). That design keeps five renamed vanilla resources plus Advanced Components for everyone, and gives each realm one material from its own lore. The realm mixes in the table below still describe the identity; their materials follow the new doc.

## Balance rule

A national version keeps the generic tier's stats and its total resource units. Only the mix changes. Example: generic `ballistic_equipment_2` costs Iron 3 and Timber 1, four units. A national version also costs four units, in the realm's own materials.

Stat changes belong to companies and to the gated special tiers below, not to the base versions.

## Realms

Tags use `original_tag`, as the Ixtal and Twin Cities packets already do, so released and renamed countries keep their gear.

| Realm | Tags | Gear identity | Mix instead of the generic Iron-heavy recipe | Company | Special tier |
| --- | --- | --- | --- | --- | --- |
| **Ionian provinces** | ION, BHL, SXN, HJO, ZHY; NIO once it leaves Noxian administration | Spirit-crafted, hand-made | Timber and Arcane Reagents, at most 1 Iron | Shared provincial workshop: −15% resource need, −10% production capacity | The Ionian Compact (below) |
| **Shurima** | SHU, NAZ, NAS, GWS, GES, GSD | Sun-forged desert bronze | Iron and Arcane Reagents; Timber almost absent | Sun-forges: steadier production efficiency | **SHU only:** Ascended arms after the Sun Disc is restored; more Arcane Reagents and Crystals, top stats |
| **Shuriman nomads** | SHK, JGL, RAI, WRL | Scavenged and caravan-traded | Shurima's mix at lower cost | Caravan smiths: −10% production cost | None |
| **Xerath's Arcane Order** | XER | Arcane constructs, not forged steel | Arcane Reagents and Azirite, contested with Azir; almost no Iron or Timber | None, because the Order's identity is the material | Arcane constructs on the existing `support_robot_equipment` line |
| **Ixtal** | IXT | Elemental engineering | Timber, Arcane Reagents and Crystals; never Chemtech | The Elemental Engineering Company already decided on 26 November | Belongs inside `IXT Signature Research Packet.md`, not a second system |
| **Freljord base** | AVA, WIN, URS, FRO | Cold-hardened tribal gear | Iron and Timber | One per tribe, below | None |
| **Avarosa** | AVA | Organised tribal muster | Freljord base | Hearth smiths: better production efficiency | None |
| **Winter's Claw** | WIN | Raiders | Mostly Iron, light | Raid salvage: −15% production cost, −reliability | None |
| **Ursine** | URS | Few smiths; strength over steel | Timber-heavy, little Iron | None | Leans on the existing beast and creature lines |
| **Frostguard** | FRO | True Ice | Freljord base; elite gear swaps Iron for Crystals | Ice-sworn artisans | True Ice arms, behind the planned focus *Account for the True Ice* |
| **Targon** | TAR | Mountain warriors | Iron and Crystals (Mountain Gemstones), Timber for the lowlands | Rakkor armourers | Star-touched elite gear after Targon's Aspect milestones |
| **Bilgewater** | BLG | Salvage, shipwood and powder | Iron, Timber and Coal and Powder; Chemtech only by import | Salvage yards: −10% production cost | Powder-heavy artillery and demolitions |
| **Aurma** | AUR | Maritime raiders | Joins the Bilgewater maritime group | Shared with Bilgewater | **Needs your OK:** AUR is marked closed in the Completion Map |
| **Zaun / Undercity** | ZAU; no separate Undercity tag exists | Chemtech | Chemtech and Iron, little Timber | Chem-barons: higher production capacity, lower reliability | **Shimmer:** the Twin Cities Tier 2–3 plan; Shimmer gear costs extra Chemtech and Coal and Powder |
| **Piltover** | PLT | Hextech | Iron and Hexite Crystals | Hextech licensers: higher reliability | **Hexcore:** the Twin Cities Tier 3 milestone; Hexcore gear costs extra Hexite Crystals |

Same pattern, if wanted later:
- **Demacia** (DEM, MRE): Petricite and Iron, the canonical petricite realm.
- **Noxus** (NOX and its colonies): Iron-heavy, mass-produced, with a cheap company.
- **Shadow Isles** (SHI): almost no material cost and a manpower-like cost instead, which needs its own design.

Zaun and Piltover already have national lines (`azir_zau_carbine_equipment`, `azir_plt_caliver_equipment`). This scheme extends them; it does not replace them.

## The Ionian solution

Ionia's provinces are many small countries with little heavy industry, recovering from the Noxian occupation. Individually none can feed a modern army. Three parts, all shared:

1. **One Ionian line for every province.** The flag `azir_gear_ionian`, set from `original_tag`, gives each province the same spirit-crafted versions. NIO uses the Noxian line until it leaves Noxian administration. It then switches, never holding both.
2. **The Ionian Compact pools materials.** Each member gets a dynamic modifier: +1 Timber and +1 Arcane Reagents per other member, capped at +6 each. It is recalculated when a province joins, leaves, or is occupied. Two provinces alone gain little; the whole Compact can equip a real army. Leaving costs every remaining member. NIO's existing decision *Propose an Ionian Compact* is the natural entry point.
3. **Shared research.** Compact members join one tech-sharing group (`add_to_tech_sharing_group = azir_ionian_compact`). A small province that falls behind on research is not locked out of its own gear.

The shared workshop company trades production capacity for material efficiency, so Ionia stays an artisan economy rather than an industrial one.

## How it would be built

- **Generator.** `tools/build_national_gear.py` reads a table, `tools/national_gear.json`, of realm, flag, tags and recipes per tier. It writes:
  - `common/units/equipment/azir_national_gear.txt`;
  - the hidden techs in `common/technologies/azir_national_gear.txt`;
  - a scripted effect `azir_grant_national_gear` (it sets the realm flag at start and grants the right version);
  - localisation, and icon bindings that reuse the generic icons until art exists.
- **Shared techs.** The generator adds one `on_research_complete` call to each generic tech that unlocks a nationalised line. Countries with a national version do not get the generic one, so they never see two rifles.
- **Upgrades.** Each national version gets `can_convert_from` its generic tier, so starting stockpiles convert.
- **AI.** National versions share the archetype, so templates keep working. AI production weights are then checked per realm in a test game.
- **Multiplayer and performance.** Costs remain fixed per equipment type and the scripts run only on research and at start, so neither changes.

## Decisions for you

1. The seven resource names, including "Crystals" for `chromium`.
2. Which realms get versions in the first pass. I suggest Ionia, Piltover, Zaun and Shurima, because their identities are strongest and two of them already have lines.
3. The Ionian Compact numbers: +1 per member, capped at +6.
4. Whether Aurma may join the Bilgewater maritime group despite being closed.
5. Whether the Shadow Isles should get a non-material cost.
