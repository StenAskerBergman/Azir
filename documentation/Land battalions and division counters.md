# Land battalions and division counters

## Men-At-Arms in Azir

Both Slingshots and Basic Melee Arms in `common/technologies/owb_tech_infantry.txt` unlock `infantry` and `owb_militia`. The Kinkou template in `history/units/ION_provincial_990.txt` uses `infantry`. Named divisions keep their names.

| Internal ID | English label | Symbol |
| --- | --- | --- |
| infantry | Men-At-Arms | Sword |
| owb_infantry | Men-At-Arms Platoon | Sword |
| owb_militia | Militia Platoon | Spear |
| heavy_infantry | Enforcers | Hooked pike |
| spec_ops | Special Ops Platoon | Bow and arrow |
| power_armour | Armored Battalion | Flanged mace |
| power_armour_support | Armored Support Company | Flanged mace and support cross |

The English override lives in `localisation/english/replace/rt_men_at_arms_l_english.yml`. The two sword units have separate definitions. The game supplies the 1,000-person battalion in `common/units/infantry.txt`. Azir supplies the 25-person platoon in `common/units/owb_doctrine_units.txt`. The symbols identify roles. They do not impose new equipment requirements.

## Choosing the scope of a change

* **Rename an existing battalion.** Keep the ID and update its localisation key and corresponding description. Use a UTF-8 BOM, the language header and a unique filename ending in `_l_english.yml`. Check for conflicts in the replace folder. Avoid broad substitutions across categories, equipment and named divisions.
* **Change art.** Trace the medium and medium_white names in the game's `interface/subuniticons.gfx` and the small name in `interface/texticons.gfx`. Inspect every user of a texture before overriding its relative path. The stock infantry graphic also serves the infantry group and HQ. Azir binds imported units in `interface/owb_doctrine_counters.gfx` and `interface/owb_support_counters.gfx`. Run `python -B tools/build_rt_infantry_icons.py` with Pillow, NumPy, SciPy and the local game installed. The builder samples stock shading and retains alternate frames. Check `diagnostics/infantry-preview.png`.
* **Change mechanics in place.** Find the loaded definition under `common/units`. Edit the owning mod file. When overriding a base file at the identical relative path, preserve its other definitions and check for upstream changes on updates. Avoid replacing the entire units directory for one battalion. Check manpower, width, organisation, strength, supply, training, terrain, equipment needs, categories, AI priority and any technology modifiers.
* **Add a new type.** Create a unique entry under `sub_units` in a new file using a comparable unit as a reference. Set group, type, categories, sprite, map icon category, priority, stats and equipment needs. For a research unlock use `active = no` and add the ID to the intended technology's `enable_subunits`. Check equipment archetypes and production access separately. Register medium, medium_white and small sprites for the new ID. Add localisation. Test in the designer before introducing the unit to starting templates, AI designs or scripted reinforcements.
* **Retire an ID.** Inventory references in division templates, country history, technologies, doctrines, effects, triggers, decisions, events, AI and graphics. Migrate each intended reference. A template's regiments and support blocks use battalion IDs. A deployed division refers to its template by name. Verify fresh starts separately from old saves.

## Native check

Fresh ION, automatic icons, NATO symbols disabled. Check Kinkou in recruitment and the army list. Open Slingshots and Basic Melee Arms and compare both unlock rows. Check Lookout Gear, Scout Kit and Leather Armor. Check the map at small scale, then toggle NATO symbols for units with alternate frames. Explicit template icon choices can override automatic display.

## Reading

The installed game files and `documentation/effects_documentation.md` provide current examples. These HOI4 wiki mirror chapters cover [units](https://github.com/thelight0211/hoi4-wiki/blob/main/Unit%20modding%20-%20Hearts%20of%20Iron%204%20Wiki.md), [division templates](https://github.com/thelight0211/hoi4-wiki/blob/main/Division%20modding%20-%20Hearts%20of%20Iron%204%20Wiki.md), [equipment](https://github.com/thelight0211/hoi4-wiki/blob/main/Equipment%20modding%20-%20Hearts%20of%20Iron%204%20Wiki.md) and [localisation](https://github.com/thelight0211/hoi4-wiki/blob/main/Localisation%20-%20Hearts%20of%20Iron%204%20Wiki.md). Check examples against the active version.
