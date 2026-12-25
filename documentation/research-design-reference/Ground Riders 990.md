# Ground Riders in 990

## Riders page layout · 19 December 2026

The author chose mounted warfare as the primary subject and kept logistics at the bottom of Riders. The live layout places seven supply studies above four infrastructure studies in the lower section. The specialist battalion described below still unlocks under Infantry.

The [earlier preview](<Riders full page preview.png>) is superseded. The author selected the OWB Vehicles layout with four coloured tiers and horizontal rows. The live page uses Vanguard Cavalry from the local SIXMOREVODKA portfolio as its background. The existing twenty technologies retain their requirements and effects. Empty spaces remain for later row decisions. In-game spacing, connectors and scrolling remain unverified.

### Light Cavalry review

[Row concept](<riders/Light Cavalry.png>) · [64 px icons](riders/icons.png) · [Generated source](riders/light-cavalry-source.png)

The author requested original generated art. The first three icons are installed. The other three are proposals. The live Mounted Scouts and Outrider Screens have separate prerequisites.

| Study | Draft description | Gameplay |
|---|---|---|
| Mounted Scouts | Scouts ride ahead to find firm ground and guide the column around obstacles. | Existing. Riding Beasts required. Cavalry category speed +5%. The Infantry study with the same name unlocks specialist riders separately. |
| Outrider Screens | Pairs of outriders watch the flanks. One rides back with news while the other keeps the enemy in sight. | Existing. Mounted Infantry required. Reconnaissance +5%. Mounted Scout Company defence +10% and organisation +5. |
| Light Cavalry | Riders fight from the saddle, striking exposed troops and breaking away before reserves arrive. | Implemented separate mobile line battalion. Requires Riders Mounted Scouts and Outrider Screens. |
| Advance Guard | The first riders through a pass hold the far side until the column catches up. | Proposed breakthrough bonus for light cavalry. |
| Veteran Riders | Experienced riders regroup after a charge and return to the fight in good order. | Proposed organisation bonus for light cavalry. |
| Avarosan Riders | Avarosan outriders guide their elnuks through deep snow to patrol the approaches to camp. | Proposed Avarosan winter mobility benefit. Access and scope open. |

**Author decision, 19 December 2026.** Light Cavalry unlocks a separate line battalion. All mounted battalions require mounts. Both regular and light cavalry draw 100 infantry equipment and 35 riding mounts, so changing the battalion in a template requires no new equipment family. Existing templates retain their battalion IDs. Specialist riders and creature formations keep their own mount types.

| Battalion | Organisation | Training days | Target speed with basic mounts | Breakthrough modifier | Recon |
|---|---:|---:|---:|---:|---:|
| Regular cavalry | 55 | 90 | 6 km/h | +20% | 0 |
| Light cavalry | 65 | 120 | 8 km/h | +35% | 0.5 |

### Opening mounts

Country history gives Beast Domestication and Riding Beasts before the opening order of battle. Mount reserves cover the missing portion of each battalion's equipment, rounded up per battalion. The existing divisions retain their original equipment factors. Stockpile reinforcement may take time. These grants apply to fresh games.

| Country | Divisions with cavalry | Battalions | Full mount demand | Mount reserve |
|---|---:|---:|---:|---:|
| Demacia | 7 | 63 | 2,205 | 252 |
| Crystal Scar | 3 | 6 | 210 | 24 |
| Kalamanda | 2 | 8 | 280 | 32 |
| Nashramae | 2 | 8 | 280 | 32 |
| Raiders (history only) | 3 | 6 | 210 | 24 |
| Warlord (history only) | 1 | 2 | 70 | 12 |

The four opening state owners need 2,975 mounts across 85 battalions. The remaining two army files account for eight more battalions. Run `python -B tools/check_990_mounts.py` to check the definitions and conservative issue calculation. Actual issue, reinforcement and displayed speed await a fresh game.

The initial tuning uses year 993, research cost 1.75, two width, 1,000 manpower, 100 infantry equipment and 35 riding mounts per battalion. It gains 5% attack and 10% movement on plains. Balance and AI recruitment remain unverified.

After the author's screenshot showed offset cards and overlapping upgrades, Riders adopted the original Vehicles left-to-right grid with 70 px slots and separate small-card backgrounds. Mounted Maneuvers still requires Mounted Scouts through a dependency, removing the line across Dismount Drill. Static checks reject explicit grid widths and the oversized fallback background. Check the corrected layout in a fresh Demacia session at 3440 × 1440, including heading clearance, both logistics rows and the Light Cavalry unlock in the division designer.

Mounted Scouts opens a special-forces battalion of riders. Each battalion uses 25 riding mounts and 25 infantry equipment. The tech can grant the existing five-battalion Riders template. Its equipment upgrades are Trained Mounts and Campaign Mounts. Existing combat, manpower, production values, research costs and technology years carry forward.

The branch appears only for eligible countries. Mounted Scouts requires regular infantry arms. Shurima also needs the existing Lion Riders muster. Regular cavalry already placed in country history, Shurima's Lion Rider support company, Demacia's Silverwing route and Kled's personal formation remain separate parts of the campaign.

| Country | 990 access and mount evidence |
|---|---|
| Demacia | Eligible. Demacian Cavalry fields nine cavalry battalions per template in the opening order of battle. Vanguard Cavalry supplies a Runeterra example of horse cavalry. [Opening OOB](../../history/units/DEM.txt) · [Vanguard Cavalry art](https://dd.b.pvp.net/latest/set1/en_us/img/cards/01DE028-full.png) |
| Noxus | Eligible. Noxus fields basilisk riders in published Runeterra material. Azir separately gives Kled his own cavalry muster. Shared rider equipment displays basilisk mounts for Noxus. [Noxus regional lore](https://universe.leagueoflegends.com/en_US/region/noxus/?mv=image-gallery-1) · [Kled's existing muster](../../common/decisions/NOX_kled_champion_units.txt) |
| Winter's Claw | Eligible. Riot gives the Winter's Claw drüvask war mounts in Sejuani's story. Shared rider equipment displays drüvask mounts for the Claw. [Sejuani](https://universe.leagueoflegends.com/en_US/champion/sejuani/) |
| Avarosa | Eligible. Avarosan Outriders field mounts in the Legends of Runeterra illustration. Shared rider equipment displays outrider elnuks, based on the shaggy horned mounts in the art. [Avarosan Outriders art](https://dd.b.pvp.net/latest/set1/en_us/img/cards/01FR037-full.png) |
| Shurima | Eligible after the Lion Riders muster. The authored mod grants a Lion Rider support company through this existing route. That training now also qualifies Shurima to research the ground rider battalion. Shared rider equipment displays lion mounts. [990 research record](../technology-990/Shurima.md) · [Muster decision](../../common/decisions/SHU_dec.txt) |
| Crystal Scar | Eligible on the authored 990 premise. The Crystal Scar Garrison fields cavalry. [Opening OOB](../../history/units/CRY.txt) |
| Kalamanda | Eligible on the authored 990 premise. The Vanguard and Scouts Brigade include cavalry. [Opening OOB](../../history/units/KAL.txt) |
| Nashramae | Eligible on the authored 990 premise. The Vanguard and Scouts Brigade include cavalry. [Opening OOB](../../history/units/NAS.txt) |
| Raiders | Eligible on the authored 990 premise. The Raider Legion fields cavalry. [Opening OOB](../../history/units/RAI.txt) |
| Warlord | Eligible on the authored 990 premise. The Slaver Legion fields cavalry. [Opening OOB](../../history/units/WRL.txt) |

Other countries remain ineligible for these shared ground riders. A transport animal, solitary champion mount, aerial creature or breed found somewhere in the region is insufficient evidence of an institution that fields these battalions in 990. Eligible countries share one battalion definition and template. Equipment names distinguish mount traditions. Specialized 3D rider models are outside this research integration.

## Research art

Three original 60 px research icons are installed. Mounted Scouts shows saddle and bridle, Trained Mounts shows fitted tack, and Campaign Mounts shows packed saddle bags. The same icons serve the three production equipment tiers. [Native-size previews](<elite-armour/Elite and rider icons 60px.png>)

[Country gates](../../common/scripted_triggers/rt_ground_rider_triggers.txt) · [Tech source](../../common/technologies/owb_tech_infantry.txt) · [Existing division template](../../history/units/unlock_spec_ops_cavalry.txt)

## Verification

Source checks cover the full researched progression, country gates, named equipment, battalion and template definitions, and the original Shuriman muster. Game rendering, template grant behavior and reinforcement through production await a manual run.
