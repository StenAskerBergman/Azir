# Proposal: Replacing HOI4 research with Runeterra-themed research

Status: proposal only. Nothing has been changed. 1 December 2026.

## 1. What research is today

The research screen is still vanilla HOI4. Nobody in the Runeterra mod chain has themed it. The tech IDs, names, icons and tree layout are 1936-era (machine tools, radar, interwar fighters, cavity magnetrons). Only the dates have been moved to the 972–998 calendar.

The effective tree has about **1,260 techs in 16 files**, owned by three mods:

| File | Techs (approx.) | Effective owner |
| --- | --- | --- |
| infantry.txt | 113 | **Azir** (full override) |
| industry.txt | 89 | **Azir** |
| electronic_mechanical_engineering.txt | 80 | **Azir** |
| support.txt | 79 | **Azir** |
| NSB_armor.txt | 57 | **Azir** |
| armor.txt, artillery.txt | 70 / 55 | Quarior patch |
| air_techs.txt, bba_air_techs.txt | 73 / 75 | Quarior patch |
| naval.txt, MTG_naval.txt, MTG_naval_Support.txt | 68 / 91 / 99 | Quarior patch |
| special_projects_tech.txt | 2 | Quarior patch |
| land_doctrine.txt, naval_doctrine.txt, air_doctrine.txt | 125 / 89 / 97 | Runeterra base (old pre-1.16 doctrine format) |

Azir also has a few small themed tech files: `azir_runeterra_theme_replacements.txt` (19 faction techs such as NAZ Steel Lions and PIL Bramble Crawler), `IXT_elemental_engineers.txt` and `azir_sabot_shells.txt`. These already show the pattern this proposal builds on: a faction-only tech inside an existing folder, gated by `allow_branch`.

The tree layout comes from Quarior's `interface/countrytechtreeview.gui`, with folders `infantry_folder`, `support_folder`, `armour_folder`, `nsb_armour_folder`, `artillery_folder`, `naval_folder`, `air_techs_folder`, `bba_air_techs_folder`, `electronics_folder` and `industry_folder`. Tech localisation is almost entirely vanilla. Azir's `_tech_l_english.yml` holds only 2 keys.

### How tightly content depends on vanilla tech IDs

| Coupling | Count in Azir alone |
| --- | --- |
| `has_tech = <vanilla id>` checks (focuses, events, decisions, AI) | **388** (top: `basic_medium_tank_chassis` 26, `antiair2` 24, `improved_heavy_armor_scheme` 21, `cavity_magnatron` 20) |
| `add_tech_bonus` rewards (by category: industry, electronics, infantry_weapons, armor, excavation_tech …) | **197** |
| History files with `set_technology` start techs | **48** |
| Sibling submods (Freljord, Generic, Piltovan Reich) referencing tech IDs | 21 files |

Other things that also hang off tech IDs and categories: equipment and sub-unit unlocks (`enable_equipments` / `enable_subunits`), MIOs, special projects, AI templates and strategies, `technology_sharing` groups, and the doctrine system.

## 2. The core decision: reskin or replace

### Option A: Reskin. Keep the IDs, change everything the player sees. **(Recommended)**

Keep every tech ID, category and folder ID. Replace the **names, descriptions, icons, folder tab names and equipment names** with Runeterra/LoR equivalents.

- **What breaks:** nothing. The 388 `has_tech` checks, 197 tech bonuses, 48 history setups, sibling submods, AI and MIOs all keep working.
- **Multiplayer and checksum:** localisation and art don't affect the checksum. The only script edits are optional (icon or `show_equipment_icon` tweaks).
- **Fits the author constraints in Planner.md:** it reuses the existing system, adds no duplicate authority and changes no balance.
- **Limitation:** the tree *shape* stays HOI4's. There are still 1918 → 1936 → 1940 tiers, just renamed. For example "Infantry Equipment III" becomes "Noxian Legion Steel".

### Option B: Option A plus Runeterra-only branches. **(Recommended as phase 2)**

Add extra techs that only fit Runeterra, slotted into existing folders the same way `azir_runeterra_theme_replacements.txt` already does. Gate them with `allow_branch` per region or route, or add them as a new category so focuses can target them with `add_tech_bonus`. Examples:

- **Shurima:** Sun Disc Ascension Rites, Ascended Honour Guard (Azir's Sand Soldiers), Emperor's Sandstorm Logistics
- **Void / Icathia:** Xer'Sai Burrow Tunnels, Void-Touched Carapace
- **Targon:** Aspect Communion (Solari/Lunari), Mountain Pilgrim Corps
- **Xerath / Nazumah:** Arcane Sigil Batteries, Desert Raider Cavalry (the Steel Lions already exist)
- **Piltover/Zaun (already partly present):** Hextech Crystal Refinement, Chem-Tech Plating

Cost is moderate. Every new tech needs an icon, localisation, a folder position that doesn't overlap, and an AI weight. The existing faction techs show the recipe.

### Option C: Full replacement with new IDs, categories, folders and GUI. **(Not recommended in Azir)**

Delete or `replace_path` the tech folder and write a new Runeterra tree from scratch, with new categories (`hextech`, `arcana`, `siegecraft` …) and a new `countrytechtreeview.gui`.

What you'd have to do:
1. Write about 1,200 new techs, or a smaller tree plus rebalance. That includes `enable_equipments`, sub-unit unlocks, modifiers and `folder` positions for each.
2. Rewrite all **388 `has_tech`** checks, **197 `add_tech_bonus`** categories and **48 history start-tech blocks**.
3. Redo equipment archetypes and their unlock chains, MIO trait requirements, special projects, `technology_sharing`, AI templates and strategies, and the doctrine files.
4. Write a new tree GUI and folder art, plus about 1,200 icons.
5. **Handle the ecosystem.** Freljord, Generic, Piltovan Reich and Amandine all load beside Azir and reference vanilla IDs. A replacement in Azir would break their focuses or make them throw errors, unless every one of them is patched. Base Runeterra and Quarior would also need to agree, or Azir ends up owning the whole tree forever.

This is effectively a new total-conversion layer. If it's ever wanted, it belongs in the base Runeterra mod or the Quarior patch, not in a country submod.

## 3. Theme map for the reskin (draft for the author)

| Current folder | Runeterra tab name | Flavour source |
| --- | --- | --- |
| infantry_folder | **Arms & Warbands** | Noxian legions, Demacian steel, Shuriman spears |
| support_folder | **Auxiliaries** | Scouts, field healers, Yordle sappers |
| armour_folder / nsb_armour_folder | **War Engines** | Hextech walkers, Zaunite chem-crawlers, Bramble Crawler |
| artillery_folder | **Siegecraft** | Noxian siege engines, Piltover hex-cannons |
| naval_folder (+ MTG) | **Fleets** | Bilgewater reavers, Freljord longships |
| air_techs_folder / bba | **Skyfleet** | Piltover airships, Bandle gliders, drakes |
| electronics_folder | **Hextech & Arcana** | Hex crystals, Targonian astronomy, Icathian rune-lore |
| industry_folder | **Workshops & Excavation** | Shuriman excavation (`excavation_tech` already exists), Zaun foundries |
| doctrines | **Ways of War** | Noxian Might, Demacian Discipline, Ionian Balance, Freljord Raiding |

Example renames (the ID stays the same):

| Tech ID (unchanged) | Vanilla name | Runeterra name |
| --- | --- | --- |
| `infantry_weapons1` | Infantry Equipment I | Legion Arms |
| `support_weapons` | Support Weapons | Warband Crossbows |
| `basic_medium_tank_chassis` | Basic Medium Tank | Hextech Strider Frame |
| `cavity_magnatron` | Cavity Magnetron | Resonant Hex-Crystal |
| `antiair2` | Improved AA | Skyward Ballistae |
| `basic_machine_tools` | Basic Machine Tools | Piltover Precision Tools |
| `radio` | Radio | Speaking Stones |

*On "Legends of Runeterra" specifically:* if the goal is the card game's look, a natural fit is to name techs after LoR cards and crop card art for the icons. The mod already does this for Xerath (`interface/azir_xer_card_art.gfx`). Under Planner.md's art rules, cropping card art doesn't by itself establish permission to distribute it. Riot's fan-content policy needs checking before a Workshop release.

## 4. Implementation plan (Options A + B)

**Phase 0: Decisions** (author)
- Choose A, A+B or C. Choose the naming source: generic Runeterra, LoR card names, or per-region.
- Confirm Azir may own tech localisation for the whole tree, including the Quarior and base files. Localisation for techs Azir doesn't define can still be overridden through `localisation/english/replace/`.

**Phase 1: Localisation reskin** (no script changes)
- Add `localisation/english/replace/azir_research_runeterra_l_english.yml` with name and `_desc` keys for every tech. That is about 2,500 strings, which can be done folder by folder starting with the Azir-owned files.
- Rename folder tabs (the folder name loc keys) and the equipment names shown in the production and design screens, so the units match the techs.
- Verify that the raw vanilla names are gone in-game, folder by folder.

**Phase 2: Icons**
- Add `interface/azir_research_icons.gfx` that rebinds `GFX_<tech_id>_medium` sprites to new `.dds` files under `gfx/interface/technologies/`. Prioritise the roughly 150 most-seen techs. Vanilla icons can stay where no art exists yet.

**Phase 3: Runeterra-only branches** (Option B)
- Add new techs in a new `common/technologies/azir_runeterra_<region>.txt` per region, following the `azir_runeterra_theme_replacements.txt` pattern (`allow_branch`, `folder` + `position`, `categories`, `ai_will_do`).
- Hook them into existing focuses only where the author's design already promises them. Several descriptions were reworded during the October review because they promised "technology" that didn't exist (Planner.md, Xerath 762 and the HEXT/HEXF/FIRE entries). Those are the natural candidates.

**Phase 4: Verification** (per the Planner.md sequence)
- `python -B tools/validate_hoi4_mod.py` plus a localisation-key coverage check for every tech ID in the effective tree.
- Native launch with debug logging: no missing loc or texture errors, and the research screen renders without folder overlap.
- Multiplayer checksum check, needed only once Phase 3 adds script.

## 5. Risks

- **Load order.** Quarior or base updates that add techs will show vanilla names until the loc file is refreshed. The key-coverage check catches this.
- **Doctrines.** The base mod still ships pre-1.16 doctrine *techs*, while Azir has a `common/doctrines/subdoctrines/land` folder. Doctrines should be scoped as a separate step after confirming which system is live.
- **Sibling submods.** Freljord and the other submods reuse the same tech IDs. A reskin themes their research too. That is usually desirable, but it should be mentioned to their authors.
- **Art distribution rights** for any LoR card art (see section 3).

## 6. Open questions for the author

1. Is the goal how it *reads* (Option A), new *gameplay* (B), or a new tree *structure* (C)?
2. Should names be generic Runeterra, Legends of Runeterra card names, or regional flavour per country?
3. Should Azir own this, or should it be offered upstream to Quarior or the base Runeterra mod so every submod shares one themed tree?
4. Should doctrines be in scope now or later?
