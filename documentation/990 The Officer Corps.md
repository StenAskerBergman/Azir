# The officer corps in 990

12 December 2026 · Design proposal · [Army Methods](<990 Army Methods and Magic.md>) · [Provincial schools](<990 Ionia - The Provincial Schools.md>) · [Research book](<990 Research Pages.md>)

The Bahrl player receives 15 army experience at the joint exercises. With another 10 saved, that pays for an Army Methods boost and delays the first specialist doctrine. Even a successful vote to share instructors leaves the choice and the bill with Bahrl.

## What appears in the interface

Correct the earlier shorthand about four independent pages. The [local folder file](../common/doctrines/folders/doctrine_folders.txt) defines four records. The land record is disabled, naval and air are open and special forces depends on DLC. The local land root, track and four branch files contain comments only. Keep those overrides and the separate research pages for Army Methods and Arcane Magic. Keep the imported air, sea and perk technology ledgers hidden.

The [office register](<technology-990/990 doctrine offices.csv>) lists those four folders, ten tracks, eight grand doctrines and 58 subdoctrines. The [reward register](<technology-990/990 doctrine rewards.csv>) puts the five successive rewards for each subdoctrine and 28 grand doctrine milestones in track order. Paths are relative to the installed game or overriding mod. These records are outside the technology count. They describe the files on disk before the changes below. The proposed coastal root and two specialist branches below are additional.

Keep the installed IDs, icons, base costs, immediate modifiers, ordered rewards and milestone effects except where changed here. Preserve every DLC, project and visibility condition. Combine new gates with existing requirements. Keep native purchase, substitution, progress banking and retraining rules. No research slot, political power, extra mastery tick or research speed button on this interface. The installed default in common/defines/00_defines.lua is 100 mastery per reward. The eight older specialist branches each explicitly require 60 per step. Never apply the default a second time.

**Service requirements.** For a new purchase require the relevant equipment type in national service. Count a deployed ship or active national air wing of the specified type. Do not count unbuilt blueprints, a visiting ally or an unaccepted transfer. When a mixed design fits two categories, use the installed track filters for mastery. Show its qualifying types on the selection tooltip. Losing the last qualifying formation blocks new purchases while leaving prior awards and progress intact. Do not impose these deployment checks on the historical records of converted saves.

## The naval school

Retain track order submarines, screens, carriers, capital_ships with mastery multipliers 3, 1, 5 and 2. Completion uses the corresponding position in the chosen root's milestone list. Leave an unavailable position empty. The fleet can earn its screen milestone without a submarine, carrier or capital ship. Ordinary [hull studies](<Lore/Noxus/The missing flagship.md>) give screens and capitals. The medium hull starts as a screen and can acquire capital classification through modules. Check the finished design. The scripted mega-carrier reward supplies no general carrier research path. An opening early_submarine technology is insufficient proof of an active submarine.

| Root | Required service and first benefit | AI |
|---|---|---|
| new_fleet_in_being | Capital ship. +10% capital defense and +15 organization for battleships. | 4 with a capital ship, 8 with two or more. |
| new_convoy_raiding | Screen or submarine. +15% raiding efficiency, with +10 organization and +10% surface detection restricted to submarines. | 3, rising to 8 if operating submarines. |
| new_base_strike | Carrier. +20 carrier organization and +40% port strike. | 8 with an embarked air group, 1 otherwise. |
| rt_coastal_service · Keep the crossings open | Screen. +5% convoy escort efficiency and +5% convoy retreat speed. | 6 with screens, 10 for an island government without a capital ship. |

Each costs 100 navy XP and excludes the other three. For rt_coastal_service reuse the existing naval folder, track order and fleet-in-being icon pending art review. Use four new milestones in that order. Submarines grant +5% naval detection, screens +10% convoy escort efficiency, carriers +5% port strike and capital ships +5% capital defense. Preserve the matching vanilla milestone variable increment exactly once per completion. Give no milestone for merely opening a track.

**From Galrin to the mainland.** HJO fields a light screen, buys Keep the crossings open and spends another 100 navy XP on convoy_escort. Before mastery it has +15% escort efficiency and +15% retreat speed from these two purchases. At the fifth reward it reaches +25% escort efficiency. The five individual bonuses in the register follow their original unit scopes. Any destroyer-only line must name that restriction on the card. Do not promise those bonuses to every screen. For screen-only fleets favor convoy_escort at weight 6 and all other eligible options at 1. With No Compromise, No Surrender and only 50–99 XP after the root, permit patrol_boats at weight 3, with the range penalty visible. It is the lone half-price native naval branch.

The other naval branches cost 100 navy XP each. Keep all four special-project checks in the register. Suppress the coastal_defence_fleet activation grant of coastal_defense_ships on fresh games. It would reopen a retired hull route. Preserve the branch's other benefits and any existing technology. Reserve carrier and submarine tracks for fleets actually operating those types. With no available branch, retain XP and show the missing service or project.

## The air school

All three exclusive roots and all 25 branches cost 100 air XP each. Keep the native sequence and mastery sources.

| Slot | Types | Multiplier |
|---|---|---:|
| fighter_aircraft | fighter, interceptor | 8 |
| strike_aircraft | cas, naval_bomber, suicide | 8 |
| medium_aircraft | tactical_bomber, heavy_fighter, scout_plane | 8 |
| heavy_aircraft | strategic_bomber, maritime_patrol_plane | 6 |

Require fighter or medium service for new_operational_integrity (+20% interception detection, +10% superiority efficiency), strike or fighter service for new_battlefield_support (+15% superiority detection, +20% close support efficiency), heavy service for new_strategic_destruction (+25% escort efficiency, +20% strategic bombing). Permit a branch only in a serviced slot. Carrier Strikes also needs a carrier. Transport alone opens none. A cargo project, mission list and aircraft type are separate facts. For example, [the aircraft definitions](../common/units/equipment/owb_air_cas_eq.txt) include tactical bombers in the same file as close support. Read the actual type of the model.

AI uses weight 5 on Operational Integrity when defending its own airspace, 5 on Battlefield Support with strike service, 5 on Strategic Destruction with strategic bombers and 1 on other valid choices. For a home defense fighter force prefer air_subdoctrine_fighter_homeland_defense at 5. For a tactical air group favor air_subdoctrine_operational_air_support at 5. Remaining eligible branches use 1. Replace inherited historical tag preferences for these campaign countries. Zero weight and no payment when ineligible.

## The specialist school

The four old prerequisites tech_mountaineers, marines, paratroopers and rangers_tech are [preservation records](<technology-990/990 compatibility.csv>). The new [specialist unit](../common/units/owb_doctrine_units.txt) belongs to category_special_forces but to none of their four mastery families. Unlocking the old root alone would strand a new player without a branch.

Keep the existing folder requirement of Arms Against Tyranny or No Compromise, No Surrender. A player with neither still has ordinary F research, equipment, Army Methods and units. For both roots add a fifth alternative to the existing technology test, spec_ops_equipment_tech_1 with a deployed spec_ops battalion. Require at least one visible and qualified branch before the first purchase. Do not make any of the four obsolete studies a prerequisite for the new route.

- **Quantity** costs 60 army XP. Retain +4 percentage points of specialist cap and −20% training time. AI weight 5 when at cap and 1 otherwise.
- **Quality** costs 60 army XP. Retain +10 organization for the special forces category and 24 hours of specialist supply grace. AI weight 4 when below cap and 1 otherwise.
- **First slot.** On qualifying through the new route ensure sf_trees is at least 1. Preserve larger values. The [second slot trigger](../common/scripted_triggers/00_scripted_triggers.txt) requires more than 1. Raise the value to at least 2 after completing the first track with F2 and spec_ops_equipment_tech_3. Recheck on either completion and migration. No additive increments on reload. Prior rights survive.
- **Legacy branches.** Preserve the original paired exclusions, individual unit categories, unlocks and DLC gates for countries with the corresponding older studies. Marines spend navy XP, paratroopers air XP, mountaineers and rangers army XP. Each costs 60. Keep the registered effects, including support unit unlocks. Never grant a legacy battalion merely because an imported specialist trained.

### Two new branches

Each costs 60 army XP and can occupy either specialist slot once. Require the modern root qualification and either qualifying DLC. Use the existing specialist slot presentation. Set the mastery override to sub_units = { spec_ops } and multiplier 6 for both. Apply every unit modifier below to spec_ops alone. The broader grand doctrine effects remain on their original categories. Both branches can coexist after the second slot opens. No duplicate copy in the same army.

| Step | rt_pass_wardens · Pass Wardens | rt_relief_columns · Relief Columns |
|---|---|---|
| Purchase | +2 organization | −2% supply consumption |
| 60 mastery | +5% hills movement | +5% forest movement |
| 120 | +3% defense | +2 organization |
| 180 | +5% mountain movement | +5% hills movement |
| 240 | +2 organization | −3% supply consumption |
| 300 | +5% mountain defense | +5% forest defense |

Set each reward to 60 mastery. The left column shows cumulative requirements. Keep the current slot milestone for the chosen grand doctrine. Prioritize Wardens at AI weight 5 under Stronghold, Columns at 5 under Expeditionary or Irregular, otherwise both at 1. Only consider a second slot after qualifying. Keep the mounted unit outside the new mastery source. A loan of a named champion or the right to cross a pass grants no school.

**Navori and Bahrl.** Navori begins with F. Bahrl holds I and S, can field a division and can buy F for 25 PP over 35 days. Each researches the first specialist equipment study for 2 base units and supplies a battalion with 20 ordinary imported kits and 20 specialist kits under the [army supply proposal](<990 Armies and Husbandry.md>). With 120 army XP, a commander can buy Quality and Wardens now. Spending 25 XP on an Army Methods boost first leaves 95, enough for the root with 35 left. One joint exercise adds 15, leaving a further 10 to earn. Spending XP on the specialist study itself is a separate 35 XP option. Do not show land_doctrine_cost_factor as a discount on these purchases. It belongs to the hidden land folder.

## Acceptance

1. Compare the folder list under neither DLC, either one alone and both. Confirm an empty specialist qualification cannot consume XP. Try to buy a native land root after starting Stronghold. Keep the native land folder hidden.
2. Run the 120 XP comparison with all other gains and discounts excluded. Check that the other province still has its own balance. Put the specialist on exercise, save at 59 mastery and verify only one first reward on crossing 60. A generic infantry unit alone must not advance either new branch.
3. Reverse the order of F2, the third equipment study and first track completion where legal. Confirm only one second slot. Try duplicating Wardens. Check both new tracks with a legacy specialist save and with an old imported command root.
4. Complete screens first on a fleet without the other three types. Confirm the second milestone, no automatic hull grant and no other milestone. Compare a medium screen with its capital conversion. Test a carrier unlock without deploying one.
5. Compare a transport-only wing, fighters and a mixed-role scout. Inspect earned mastery and actual modifier recipients before promising mixed-role credit. Retest on both clients after an integration, release and reload. Keep each country's stored XP, doctrine selections and mastery with that country. Never mint a second reward on restoration.

The registers are a static reading of the installed definitions. They do not prove mastery gain, modifier application to imported models, event delivery or interface behavior in a running campaign.
