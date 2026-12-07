# Runeterra doctrine presentation after the OWB land research reference

Implemented 2 December 2026 in the local Azir checkout. The author-provided OWB screenshots show illustrated 480-pixel doctrine columns with a premise, node graph and labeled choices. The installed OWB mod at `E:/SteamLibrary/steamapps/workshop/content/394360/2265420196` confirms 460 × 1406 DDS backgrounds in the research GUI. This adaptation uses the visual and branching structure with Runeterra research, artwork and effects. No Fallout textures, text, modifiers or IDs were imported.

## Illustrated columns and new pages

The original art ledger below records the first fifteen-panel pass. The current Army Methods page shows eleven mutually exclusive army columns plus Elite Guard and operational schools. Arcane Magic has its own full-page wallpaper; Chemical Arts, Hextech, Robotics, and Beasts & Creatures use separate full-page wallpapers. The old Arcane column and Signature Arms panel are no longer displayed on Army Methods. The former Arcane ID remains save-stable, now displayed as Organized Magic on the Arcane Magic page.

| Runeterra path | Content shown behind the nodes | Archived source image |
| --- | --- | --- |
| Elite Units, stable `rt_elite_army` ID | A Demacian command figure; steel-blue border | `E:/Downloads/League Universe/Runeterra World Art/Demacia/Xin_Zhao_What_Once_Sailed_Free.webp` |
| Grand Army | A Noxian host beneath a fortress; red border | `E:/Downloads/League Universe/Runeterra World Art/Noxus/Noxus_The_Armies_Of_Noxus.webp` |
| Engineered Warfare | Piltover workshops and machines; teal border | `E:/Downloads/League Universe/Runeterra World Art/Zaun x Piltover/Piltover_Workshops.webp` |
| Arcane Cadres | Ixtali elemental teaching; violet border | `E:/Downloads/League Universe/Runeterra World Art/Ixtal/Ixtal_The_Axiomata_02.jpg` |
| Void Swarm | Rek'Sai as a Voidborn war creature; purple border | `E:/Downloads/League Universe/Champions/Rek'Sai/LoL - RekSai - Base Splash.jpg` |
| Irregular Warfare | Sivir as a Shuriman raider example | `E:/Downloads/League Universe/Champions/Sivir/LoL - Sivir - Base Splash.jpg` |
| Warband Command | Noxian field art | `E:/Downloads/League Universe/Runeterra World Art/Noxus/Noxus_LoR_Concept_07.webp` |
| Mobile Maneuver | Noxian basilisks | `E:/Downloads/League Universe/Runeterra World Art/Noxus/Noxus_Basilisks.webp` |
| Stronghold Warfare | Braum's shield | `E:/Downloads/League Universe/Champions/Braum/LoL - Braum - Base Splash.jpg` |
| Siege Warfare | Ziggs's explosives | `E:/Downloads/League Universe/Champions/Ziggs/LoL - Ziggs - Base Splash.jpg` |
| Expeditionary Warfare | Taliyah crossing Shurima | `E:/Downloads/League Universe/Champions/Taliyah/LoL - Taliyah - Base Splash.jpg` |
| Integrated Host | Swain's Noxian command | `E:/Downloads/League Universe/Champions/Swain/LoL - Swain - Base Splash.jpg` |
| Field Specializations | Targonian warriors | `E:/Downloads/League Universe/Runeterra World Art/Targonia/1280px-Targon_The_Warriors.jpg` |
| Signature Arms | Piltover and Zaun | `E:/Downloads/League Universe/Runeterra World Art/Zaun x Piltover/Piltover_Zaun_Connected_Cities.webp` |
| Operational Schools | A Noxian crisis | `E:/Downloads/League Universe/Runeterra World Art/Noxus/Noxus_Their_Darkest_Hour.jpg` |

The images illustrate a method or capability; a panel does not grant the pictured champion, region or weapon. Sources are cropped, desaturated and darkened for legibility. `tools/build_rt_doctrine_backgrounds.py` still produces the original fifteen 460 × 1406 DXT5 art assets, but two are unused after the page split. `tools/build_rt_capability_pages.py` produces the four new page wallpapers and tabs from archived Runeterra imagery and League icons. The 64 × 64 node icons remain separate. All 70 original IDs are stable; seven new army roots add 77 nodes, and the 27 specialization nodes are distributed across five pages.

## Choices shown on the page

The original five trees retain their prior internal topology. Each of the seven new army roots has eleven nodes with two XOR forks. Eleven army roots are mutually exclusive; the original fourteen Arcane Magic nodes can be researched alongside one army root. Elite Guard and the four exclusive operational schools remain on Army Methods. Chemtech, Shimmer, Hextech, robotics, mounted practice, and Void hybridization are on their themed pages. The [original effect inventory](Runeterra%20Doctrine%20Effect%20Inventory.md) and [expansion effect inventory](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md) give exact values.

| Path | First XOR choice | Second XOR choice |
| --- | --- | --- |
| Elite Units | Vanguard Assault / Fortified Discipline | Legendary Companies / Integrated Arms |
| Grand Army | Levy Offensive / Defence in Depth | Artillery Host / Local Resistance |
| Engineered Warfare | Mobile Spearhead / Precision Fire | Mechanised Assault / Sentinel Network |
| Arcane Magic (separate page) | Spellfire Offensive / Warding Circles | Storm Workings / Spirit Pacts |
| Void Swarm | Devouring Swarm / Living Bulwarks | Void Storm / Void Onslaught |
| Irregular Warfare | Predatory raids / Territorial resistance | Ambush warfare / Popular defense |
| Warband Command | Coordinated host / Autonomous captains | Champion vanguard / Flexible bands |
| Mobile Maneuver | Screen and harass / Shock pursuit | Wide envelopment / Rapid exploitation |
| Stronghold Warfare | Deep defense / Fortress counterstroke | Protected approaches / Reserve bastions |
| Siege Warfare | Sapper breach / Sustained bombardment | Assault parties / Encirclement works |
| Expeditionary Warfare | Guarded supply lines / Local sustainment | Transport columns / Forward depots |
| Integrated Host | Combined formations / Support network | Field coordination / Resilient reserves |

The `rt_arcane_ascendant_magi` technology keeps its save-stable ID, but its displayed name is now **Master Magi**. This avoids implying that ordinary battle-mages become Shuriman Ascended God-Warriors. The Void header no longer says the swarm cannot plan, since its Hive Mind node gives planning speed.

Five original node images use League item art: Shurelya's Battlesong, Hextech Rocketbelt, Banshee's Veil, Redemption and Jak'Sho. The 104 new nodes use League passive and ability images. The [original icon register](Runeterra%20Doctrine%20Icon%20Register.md) and [expansion icon register](Runeterra%20Doctrine%20Expansion%20Icon%20Register.md) record source URLs and output. These images do not imply equipment is unlocked.

The new graph, localization keys, GFX bindings and DDS headers were checked statically. Native research-screen appearance, text wrapping, choice behavior, balance, save/reload, multiplayer and artwork redistribution suitability remain open checks.

## Raider doctrine design resolution

On 2 December 2026 the author selected the expanded archetype set for implementation. [The catalogue](Runeterra%20Doctrine%20Archetype%20Catalogue.md) distinguishes generic army methods from equipment access. GES, GWS and JGL receive an Irregular Warfare AI preference; SHK's preference is unchanged. The Void selector shows the Void root after Embrace the Void or an explicit foreign route flag. The Icathian hybridization pair requires the authored Resist the Void focus and excludes the embraced route.
