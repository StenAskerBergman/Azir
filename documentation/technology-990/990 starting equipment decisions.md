# Starting research and equipment in 990

## Vehicles and light armour, pairs 27–31 · 25 December 2026

The author approved six new illustrations and the following shared production routes. Gold I marks the first model of each design. The existing bicycle, draft wagon and freight wagon retain their roles.

- Mechanical Cycle I uses motorbike_equipment_1. The Vehicles study and the Götterdämmerung engineering project both grant this model. Mounted Constabulary uses 20 cycles, 20 infantry weapons and five support kits. The specialist remains project-gated. No other unit currently requests cycles.
- Armoured Steam Carrier I uses mechanized_equipment_1. The 994 Infantry study and the 997 heavy vehicle study lead to the same protected family. The latter grants the Infantry study. Research on Infantry does not force the heavy branch or lock out light vehicles.
- Armoured Scout Car I and Mechanical Carriage I retain their separate reconnaissance and transport families. La Résistance still controls the scout-car study. The carriage retains its existing general transport stats.
- Light Siege Engine I links the basic light armour study to the first vehicle tank study. No Step Back supplies a standard riveted design with a small cannon and a compact steam engine, retaining the designer. The steam module uses the baseline gasoline module's stats and generic engine graphic. The fixed-equipment route uses light_tank_equipment_1. The separate tank battalion and its template unlock with the first remaining compatible model at vehicle tier II.

Static checks passed for the six illustrations, their generic English labels, linked studies, equipment families and design slots. Run tools/check_rt_vehicle_patterns.py, tools/check_rt_mechanical_cycles.py, tools/check_rt_steam_carrier.py and tools/check_rt_light_siege.py with python -B. The inherited sizes under gfx/interface/technologies are Git-ignored. Preserve these files when reviewing release scope.

Native checks remain on hold. Inspect the vehicle and armour pages, verify one design per country, test recruitment and reinforcement after each route, then save and reload. Check the designer and fixed equipment separately, including the DLC-specific police and scout units.

### Open vehicle access decision

The vehicle knowledge tiers depend on blocked_tech_level. No direct starting or event grants were found. Decide which countries receive Basic and Intermediate access in 990 before changing the opening balance. Scientific access remains a separate decision. The older research routes for armoured cars, police, carriers and light armour have their own conditions. Pairs 32–36 are proposals.

## Field companies and steam transport, pairs 22–26 · 25 December 2026

The author approved Field Herbalists and Quartermasters as the common progressions. Both research pages retain their entry points. The first four tiers grant their counterparts and block simultaneous study. The six-tier Support lines own company unlocks and bonuses. Each opening formation takes 15 Field Support Kits. Draught Teams (III) offers a wagon train with 20 kits and 10 transports. Aid Stations (IV) offers the wagon hospital with 30 kits and 20 transports. Each replaces its foot company in the same slot. Supply wagons require their own production unlock.

Engineers keep their original requirements. Ixtal shares the engineer illustration. Signal Corps I uses horns and flags, costs 20 support kits and requires neither radio nor vehicles. The armored special project remains separate. The Steam-Powered Freight Wagon keeps the existing 992 heavy vehicle research, its light-vehicle exclusion and its original mechanical family. The horse-drawn wagon is unchanged.

All five first-tier illustrations have gold numerals. Check with python -B tools/check_rt_support.py. After playtests resume, check each research page in a fresh campaign, try parallel studies, verify the optional wagon companies and confirm production art and reinforcement. Check saved progress and multiplayer separately. See the later vehicle decisions above.

## Bows and support icons · 20 December 2026

The author selected Infantry Bows for both bow studies. Archer Companies draw 36 items from the common infantry stockpile, including other compatible arms. The separate Field Bow and Arrows model is inactive. Crossbows, Ranged Kits, Longbows, Sapper Kits and Breach Tools remain distinct. The Piltover service rifle replaces the satchel and the field firearm replaces the powder study's doctrine artwork. Both keep their original equipment routes. The approved icons use gold I or II according to tier.

Infantry, support, ranged-company and country-start checks passed. In-game rendering and equipment allocation remain unverified.

## Melee arms and slings · 20 December 2026

The author chose the four melee research pictures with gold numerals I–IV and the Slingshots picture. This supersedes the earlier generic Basic Arms naming and sword presentation. Both sets of studies now unlock infantry_equipment_0 through infantry_equipment_3. These IDs keep starting grants and focus deliveries intact. The implementation uses the research models' stats, resources and costs of 2, 3, 5 and 6.25. Earlier costs were 0.43, 0.50, 3 and 6.25. Opening replacement times need gameplay review.

Both slingshot studies issue owb_infantry_equipment_1. Slinger Companies draw 30 items from the common infantry stockpile, including other compatible arms. The separate Field Sling and Shot line is inactive. Infantry, country-start, ranged-company and support checks passed. Native presentation and reinforcement are unverified.

## Support weapons and transport · 20 December 2026

The author chose Sky Watch Kits, Hunter Kits, Ranged Kits and Siege Catapults. The first three generic icons carry a gold Roman I. Hunter Kits retain the ballista. Inherited air defence, anti-armour and railway gun studies now issue the corresponding Support models. Both sets of units draw from the same families. The final inherited air defence study retains its modifiers and modules without creating a third model. Navori receives no new starting grant.

Piltover P144 and P147 grant 12 and 36 Ranged Kits under the local Lever-Action Rifles name. P125 spends eight. P144's 40% bonus follows ranged support. The horse-drawn supply wagon replaces the generic motorized_equipment_1 presentation. Transport mechanics and the separate Scrap Truck progression remain unchanged.

## Field Support Kits · 20 December 2026

The author selected picture B and one Field Support Kits model. Both tech_support and support_weaponry unlock owb_support_equipment_1. It keeps the research model's cost of 5 and its resources. Existing company requirements and family awards use support_equipment. The former starter model remains inactive for old references. Piltover and Zaun retain their regional mask names and artwork. No country gains follow-on research from this change.

Static support checks passed. In-game production display and reinforcement remain unverified.

## Author decisions · 13 December 2026

The [requesting thread](codex://threads/01a28969-c4bd-7c62-b323-a206ea6d69c9) approved keeping the five Ionian provinces’ infantry and support issue, removing Navori’s inherited anti-air grant, then retiring Towed Artillery worldwide. No late national exception is approved. The generic name for infantry_equipment_1 is Basic Arms. Common Infantry Arms and regional names remain separate. This supersedes the towed gun retention proposal in [Facilities and inherited research](../990%20Facilities%20and%20inherited%20research.md). Earlier activation and reinforcement sheets are historical inputs.

## Current implementation

[Country register](990%20country%20starting%20equipment.csv) records the local histories, the research bridge, naval and electronics packages, riding traditions and Piltover’s airship. History-only rows do not receive hypothetical startup grants. The model column shows direct unlocks before designer or DLC filters. A superseded parent is a known predecessor. The game controls obsolete visibility. Full division demand counts deployed divisions at full strength before reserves and initial supply factors. Template needs also include empty formations.

* All 62 owners know Common Infantry Arms. All except BLZ, HAR and MUD also know Basic Arms. Support Equipment remains available to 58. The existing grant also opens the basic siege tier. Nine company routes remain open to ordinary research. The separate 991 siege train still requires No Step Back.
* ION has 9 direct grants and 8 startup additions including its escort and lookout. HJO has 7 and 3. BHL, SXN and ZHY each have 6 and 3. Their opening divisions require respectively 23,000, 2,000, 3,000, 3,000 and 3,000 infantry items at full strength. None needs anti-air, towed guns or Ranged Kits. The naval plan uses command, engine and battery fittings independent of the retired gun modules.
* Removed the two inherited fighter grants from the 54 opening histories that still gave them before startup revoked them. The 990 guard remains. Named aviation and fleet programs, rider traditions, Demacia’s workshops and Twin Cities electronics and robotics remain as authored.
* 30 owners specify three slots, ten specify two, four specify four, and SHU and VOI intentionally start with zero. Sixteen omit an explicit count. No invented slot levels or free factories. Three owners have no direct OOB. The register also covers 11 non-owner histories with research or orders.

## Replacement and balance

DEM, SHU, MRE and XER receive Field Support Kits and Ranged Support for local replacement production. These grants also expose the existing sibling units and models of those studies. Other countries can research them. Nazumah receives both at Warfare from Afar and Noxus when it receives 200 kits. The three scripted Demacian and rebel deliveries still give 500 items apiece. The supporting army spirit, rebel discount, AI stockpile and template choices and applicable research bonuses follow the new supply line.

| Formation | People | Width | Ranged Kits |
| --- | ---: | ---: | ---: |
| Volley Company | 300 | 0 | 12 |
| Volley Battalion | 500 | 3 | 24 |
| Arcane Siege Battery | 500 | 3 | 36 |

Demacia’s six Elite divisions use 288 kits at full strength. Shurima’s locked infantry template is empty at opening. It and three champion templates use a Volley Company. Xerath’s project and fort attack role remain. Workshops check for 12 kits, crew training needs 48 and spends 36. Equipping an additional battery still costs 36. The separate project and DLC requirements remain.

The replacements preserve formation sizes, terrain and supply. Base model cost rises from 3.5 to 5.5 per item. Full Elite kit cost rises from 1,008 to 1,584 before modifiers. Base soft attack falls from 26 to 7, while defense rises from 8 to 15. Kit upgrades and fireteam modifiers now apply. This is a balance change. No global kit repricing or additional stocks were introduced.

The old equipment and unit identifiers remain disabled for reference. Fresh histories, current templates, research, active rewards and debug routes cannot issue towed guns. Historical Earth scripts and archive references are outside the 990 scenario. Existing saves are not migrated. Separate Demacian monster, Galio and Shyvana scripts use armored, motorized or rocket equipment outside the towed family and require separate supply review.

## Graphics and checks

Basic Arms uses the existing sword in production and the legacy technology sprite. The latter is a same-path override of the vanilla rifle. The visible melee study retains its own research effect. Generic Ranged Kits use a bow and quiver. The new unit counters reuse the existing ranged support and line symbols, including their firearm silhouettes. Piltover's separate Lever-Action Rifles override currently shows a satchel.

Run `python -B tools/check_990_country_starts.py` from the checkout. Use `--write` after reviewing deliberate changes to regenerate the register. Also run `check_shuriman_champion_training.py`, `check_990_naval_start.py`, `check_rt_support.py` and `check_rt_infantry_arms.py` under tools. Static verification covers the base game, Workshop 3032467701 and local Azir. It cannot confirm production filtering, actual deliveries, reinforcement speed, AI purchases or save behavior.

For manual review in a fresh 990 start, inspect Navori’s land Production list with obsolete equipment shown. Expect Basic Arms and Support Equipment, no Towed Artillery and no inherited anti-air gun. In Demacia inspect Elites in the division designer and check the Ranged Kits production line. In Shurima inspect Shuriman Infantry. Ranged Support should show the two volley formations.

## Open decision

Whether to retire inherited fixed submarines (55 owners), destroyers and heavy cruisers (54 each) while retaining the approved ship plans and transport is pending. Other countries’ anti-air grants remain unchanged.
