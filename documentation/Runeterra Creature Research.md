# Runeterra creature research

Completed 9 December 2026. This page is **Beasts & Creatures** (`rt_beasts_research_folder`). The OWB **Creatures** tab (`fallout_tech_creatures_folder`) remains an unchanged import and served as the structural reference. Static checks pass. Native display, production, combat balance, AI use, save/reload and multiplayer are unverified.

Regenerate with `python -B tools/build_rt_creature_research.py` and check with `--check`. The script owns the technologies, equipment, sub-units, unit categories, English text, GFX, icons and the beasts page container in `interface/countrytechtreeview.gui`. `tools/build_rt_capability_pages.py` now delegates that container to it, so rerunning the capability builder keeps this layout.

## Premise

No Runeterra country can research trucks, armoured cars, mechanised infantry or tanks. The vanilla army folders are hidden, and the OWB vehicle tree requires `vehicles_tech_level_*` levels that no Runeterra country has. Creatures take those roles. Each creature family has its own equipment, battalion, speed, protection, supply cost and terrain behaviour. None is a renamed vehicle.

| Conventional role | Runeterra equivalent | Unit / equipment | Strengths | Weaknesses |
|---|---|---|---|---|
| Trucks (logistics, supply hubs) | Pack beasts | Pack Train Company, Pack Beasts (`supply_truck = yes`) | No fuel; logistics-company supply reduction | Walking pace (6–7 km/h); animals must be fed |
| Maintenance company | Beast handlers | Beast Handler Company | Equipment reliability | No combat value |
| Recon company | Mounted scouts | Mounted Scout Company | Cheap recon, cavalry bonuses apply | Fragile |
| Motorised infantry | Fast mounted infantry | Mounted Infantry + Riding Beasts (transport) | 7–8 km/h without fuel | Higher supply use; slow in forest, jungle, marsh and mountains |
| Armoured cars | Protected mounts | Barded Beast Riders + Protected Mounts I–III | Fast; armour 6–12; breakthrough | Low organisation and strength; poor in towns |
| Mechanised infantry | Creature-borne infantry | Beastborne Infantry + Carrier Beasts I–III (half-track → APC → IFV ladder) | Defence 18–26; hardness 0.5–0.6 | 5.5–6.5 km/h; supply 0.12; costly |
| Medium tanks | Monstrous war beasts | War Beast Battalion + War Beasts I–III | Breakthrough 26–38; armour 15–25 | Reliability 0.7–0.8; supply 0.2; poor in towns and on soft ground |
| Heavy tanks | Colossal beasts | Colossal Beast Battalion + Colossal Beasts I–II | Breakthrough 44–52; armour 32–40 | 4 km/h; supply 0.35; very poor in marsh and across rivers |
| (restricted) | Brackern | Brackern Crystal Riders + Brackern I–II | AP 24–30; strongest in hills and mountains | Ixtal or a campaign flag only; small, slow to replace, chromium cost |

Speeds and the tier ladder follow Road to 56's armoured-car and half-track/APC/IFV progression. Road to 56 is not installed locally, so this follows its published structure; no files were copied.

## Lanes

| Lane | Access | Content |
|---|---|---|
| Animal Husbandry | All countries | Domestication, breeding, pack trains, handlers, fodder, veterinary care, caravans |
| Mounted Warfare | All countries; requires Domestication | Riding beasts, scouts, mounted infantry, raiding. The existing **Mounted Practice** tree (`rt_mounted_scouts`, `rt_mounted_maneuvers`, `rt_mounted_pursuit`) sits here unchanged |
| Armored War Beasts | All countries; requires Riding Beasts (carriers also require Mounted Infantry) | Protected mounts I–III, carrier beasts I–III, drills and screening |
| Monstrous Creatures | All countries; requires Selective Breeding | War beasts I–III, colossi I–II, conditioning, frenzy, siege beasts |
| Magical Creatures | Restricted per tree | **Brackern**: `original_tag = IXT`, or the `rt_creature_brackern_access` flag. **Spirit Beasts**: `original_tag = ION`, or `rt_creature_spirit_beast_access`. **Void Hybrids**: the existing `rt_void_hybridization` tree with its unchanged Icathian Resistance condition. Dragons stay on Air Combat behind their named routes |

**Starting grants (author decision, 9 December 2026):** at the 990 start, every `rt_ground_rider_country` (DEM, NOX, WIN, AVA, SHU, CRY, KAL, NAS, RAI, WRL) receives Beast Domestication and Riding Beasts through `on_startup` in `common/on_actions/rt_land_doctrine_on_actions.txt`. Other countries research them. Native confirmation is pending.

A restricted branch also stays visible to a country that has already researched its root, so saves remain valid. No focus or event sets the two new flags yet; they are the hook for a later named route.

The mounted units carry `category_cavalry`, so the existing Mounted Practice nodes and Spirit Beast Pacts apply to them. New unit categories (`category_rt_creatures`, `_husbandry`, `_mounted`, `_armored_beasts`, `_monstrous`, `_magical_creatures`) are in `common/unit_tags/rt_creature_categories.txt`.

Existing creature content is preserved and is not part of this page: OWB `spec_ops_cavalry` / `horse_equipment` on the Infantry page (rider-country gated through `rt_ground_rider_country`), the Shuriman Lion Rider company, Void roster battalions and the OWB Fallout creature tree.

## Technology kinds

Each node is one of three kinds. **Unlock** nodes enable new equipment or units. **Improve** nodes upgrade existing units or equipment. **Capability** nodes add a specialised battlefield effect. Reliability and cost improvements use `add_equipment_bonus` on research completion.

| Technology | Kind | Icon source (Riot Data Dragon 16.23.1) |
|---|---|---|
| `rt_creature_domestication` | unlock | [Ivern P: Friend of the Forest](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/IvernP.png) |
| `rt_creature_selective_breeding` | improve | [Ivern R: Daisy!](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/IvernR.png) |
| `rt_creature_pack_trains` | unlock | [Nunu P: Call of the Freljord](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/NunuPassive.png) |
| `rt_creature_hardy_pack_strains` | unlock | [Nunu Q: Consume](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/NunuQ.png) |
| `rt_creature_beast_handlers` | unlock | [Ivern Q: Rootcaller](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/IvernQ.png) |
| `rt_creature_fodder_and_forage` | capability | [Ivern W: Brushmaker](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/IvernW.png) |
| `rt_creature_veterinary_practice` | improve | [Ivern E: Triggerseed](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/IvernE.png) |
| `rt_creature_great_caravans` | unlock | [Nunu W: Biggest Snowball Ever!](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/NunuW.png) |
| `rt_creature_riding_beasts` | unlock | [Rell E: Full Tilt](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/RellE.png) |
| `rt_creature_mounted_infantry` | unlock | [Rell W: Ferromancy: Crash Down](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/RellW_Dismount.png) |
| `rt_creature_outrider_screens` | capability | [Nidalee P: Prowl](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Nidalee_Passive.png) |
| `rt_creature_riding_strains_2` | unlock | [Rell Q: Shattering Strike](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/RellQ.png) |
| `rt_creature_mounted_raiding` | capability | [Nidalee W: Bushwhack / Pounce](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/Bushwhack.png) |
| `rt_creature_riding_strains_3` | unlock | [Rell R: Magnet Storm](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/RellR.png) |
| `rt_creature_mounted_drill` | improve | [Rell P: Break the Mold](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/RellP.png) |
| `rt_creature_barded_mounts` | unlock | [Sejuani Q: Arctic Assault](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/SejuaniQ.png) |
| `rt_creature_plated_mounts` | unlock | [Sejuani P: Fury of the North](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Sejuani_passive.png) |
| `rt_creature_howdah_carriers` | unlock | [Rammus Q: Powerball](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/PowerBall.png) |
| `rt_creature_lamellar_mounts` | unlock | [Sejuani E: Permafrost](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/SejuaniE.png) |
| `rt_creature_plated_carriers` | unlock | [Rammus P: Spiked Shell](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Armordillo_ScavengeArmor.png) |
| `rt_creature_dismount_drills` | improve | [Rammus E: Frenzying Taunt](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/PuncturingTaunt.png) |
| `rt_creature_fortress_carriers` | unlock | [Rammus W: Defensive Ball Curl](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/DefensiveBallCurl.png) |
| `rt_creature_screening_tactics` | capability | [Sejuani W: Winter's Wrath](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/SejuaniW.png) |
| `rt_creature_monster_taming` | unlock | [Gnar P: Rage Gene](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Gnar_Passive.png) |
| `rt_creature_war_beast_strains_2` | unlock | [Gnar R: GNAR!](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/GnarR.png) |
| `rt_creature_war_beast_conditioning` | improve | [Volibear P: The Relentless Storm](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Volibear_Icon_P.png) |
| `rt_creature_war_beast_strains_3` | unlock | [Gnar E: Hop / Crunch](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/GnarE.png) |
| `rt_creature_colossal_beasts` | unlock | [Volibear R: Stormbringer](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/VolibearR.png) |
| `rt_creature_frenzy_handling` | capability | [Volibear W: Frenzied Maul](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/VolibearW.png) |
| `rt_creature_elder_colossi` | unlock | [Gnar W: Hyper / Wallop](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/GnarW.png) |
| `rt_creature_siege_beasts` | capability | [Volibear Q: Thundering Smash](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/VolibearQ.png) |
| `rt_creature_brackern_bond` | unlock | [Skarner P: Threads of Vibration](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Skarner_Passive.png) |
| `rt_creature_brackern_elders` | unlock | [Skarner W: Seismic Bastion](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/SkarnerW.png) |
| `rt_creature_brackern_resonance` | capability | [Skarner R: Impale](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/SkarnerR.png) |
| `rt_creature_spirit_beast_pacts` | capability | [Udyr P: Bridge Between](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/passive/Udyr_P.png) |
| `rt_creature_spirit_guided_hunts` | capability | [Udyr E: Blazing Stampede](https://ddragon.leagueoflegends.com/cdn/16.23.1/img/spell/UdyrE.png) |

Icons are 64×64 DXT5 DDS files in `gfx/interface/technologies/rt_creatures/` (git-ignored art, like the other rt_ icons). Equipment pictures reuse the unlocking technology's icon, as Swiftwings do. Unit counters reuse vanilla camelry, cavalry, recon, mechanised, medium, heavy and super-heavy armour icons. The icons are visual metaphors, not a claim about the pictured champion. Distribution suitability is unverified.

## Verification status

- `python -B tools/build_rt_creature_research.py --check` passes. It checks unique IDs, every reference, that each node belongs to exactly one gridbox tree, unique grid cells, that each equipment model and sub-unit is unlocked exactly once, unit equipment targets, every vanilla icon texture path, brace balance, that generated files are current, gridbox presence and that no other file defines these IDs.
- `validate_rt_doctrine_expansion.py` and `validate_rt_research_tabs.py` still stop at the same `Research tab layout is not normalized` assertion as before this work. The four mismatched lines are tab-strip buttons near GUI line 10,500, not the beasts container.
- Not yet observed in game: page rendering and line drawing, `supply_truck` pack beasts motorising supply hubs alongside OWB horses, division designer stats, AI research and template use, balance against Runeterra infantry, save/reload and multiplayer.

## Open author decisions

1. Named campaign routes for `rt_creature_brackern_access` (for example Shurima's Brackern lore) and `rt_creature_spirit_beast_access`.
2. Division templates or AI templates for the new battalions (OWB grants templates through `load_oob`; none are granted here).
3. Dedicated creature art for unit counters and equipment pictures.
