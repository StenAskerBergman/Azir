# Runeterra air creature routes

Design and source register, 2 December 2026. A creature route is a **reward from a named focus, event, decision or project**. It may grant a one-off ally, recruitable creatures, or knowledge to build equipment. These are separate outcomes. No country starts with a drake wing because a species appears in a region or in Summoner's Rift.

## Reward contract

1. The source focus or event records a specific `rt_air_route_*` country flag. A country tag can determine which route is shown, as requested by the author; a transfer or alliance can set the same selector later.
2. The reward states whether it grants **access**, **a finite creature**, **a reproducible wing**, or **a buff**. A Drake icon or Dragon Soul reward never silently creates an air wing.
3. If the reward is a wing, its technology unlocks the correct equipment or recruitment pool in both classic and BBA air playsets. A wing needs replacement access, production/recruitment cost, basing, AI use and save compatibility.
4. A focus that grants a unique being can use a capped unit, decision, event or country modifier without forcing that being into a 100-plane HOI4 wing.
5. Each route keeps a separate icon and descriptive effect. The six ordinary drake head portraits supplied by the author are bound to their research nodes. The seven drake-themed insignias are retained as sources, not used as proof of recruitment or a Dragon Soul.

## Drake candidates

| Route selector | Possible named reward | Military niche if fieldable | Source boundary and limiting cost |
| --- | --- | --- | --- |
| `rt_air_route_cloud` | Pact with or recruitment of Cloud Drakes | Fast interception, scouting and retreat coverage | Cloud is an elemental type, not a generic speed buff for any nation. Need a habitat, handler/pact and replacement source; low staying power. |
| `rt_air_route_infernal` | Infernal brood or one allied drake | Close air support and strikes on exposed forces | Fire attack should have a counter in ground air defence and high recovery/upkeep cost. A lone dragon is a unique asset. |
| `rt_air_route_mountain` | Mountain Drake alliance | Armored close support and defended approaches | Tougher but slower and less useful for interception; terrain relationship needs a focus source. |
| `rt_air_route_ocean` | Ocean Drake alliance | Maritime reconnaissance, coastal support and recovery | Do not copy the Rift's team-wide healing mechanically; adapt as recovery/support only if a fielded relationship exists. |
| `rt_air_route_chemtech` | Chemically altered drake project | Durable but hazardous assault or area denial | Require a documented alteration project and Chemtech supply; ZAU is a candidate route owner, not an automatic starting owner. Production has containment and attrition costs. |
| `rt_air_route_hextech` | Hextech-altered drake project | Precision disruption and interception | Require an actual Hextech project and creature source; PLT's starting Hextech flag alone does not grant a dragon. Expensive crystals and upkeep constrain scale. |
| `rt_air_route_elder_dragon` | Exceptional alliance or failed taming quest | Unique strategic intervention, not repeatable production | The Elder Dragon is presented as independent. A costly narrative chain may earn temporary or limited aid; never a normal technology tier or factory model. |

The seven names are supported as distinct dragons by [Dragon pit](https://wiki.leagueoflegends.com/en-us/Dragon_pit). Its spawn rules, Dragon Slayer stacks and Dragon Souls are **Summoner's Rift mechanics**; they do not prove military recruitment in Runeterra. The [Universe dragon classification](https://wiki.leagueoflegends.com/en-us/Universe:Dragon) treats Chemtech and Hextech drakes as possible tech-altered dragons and distinguishes elemental and other dragons. The [Elder Dragon's Universe entry](https://wiki.leagueoflegends.com/en-us/Universe:Elder_Dragon) describes an independent being and an uncertain attempt at taming. The military niches above are design inferences from type/effects, not quoted canon.

## Other flying candidates from the supplied list

| Candidate | Treatment | Reason |
| --- | --- | --- |
| Demacian Swiftwing Flight / Silverwings | Plausible repeatable fighter/recon route after a named Demacian focus and bird-handling evidence | [LoR's Elite list](https://wiki.leagueoflegends.com/en-us/LoR:Elite) contains multiple bird units. Check the 990 roster and production/recruitment source before enabling a wing. |
| Corki's Screaming Yipsnakes | Bandle City flying squadron route; Piltover can own a transfer or workshop route if authored | [Corki's official biography](https://universe.leagueoflegends.com/en_US/story/champion/corki/) names the copter and Bandle City Expeditionary Force. It is not evidence that PLT fields the squadron in 990. |
| Ionian wind mages | Unique support/recon or a limited air route after a specific practice is shown | Spell-assisted movement is not automatically a pilotable squadron. Verify the LoR card before binding it as an aircraft. |
| Shyvana, Anivia, Elder Dragon | Unique character/spirit/creature effects | Do not convert a single named being into a mass wing. Demacia already has a capped Shyvana Dragon land division route in `common/national_focus/DEM.txt`; keep that distinct. |
| Camavoran dragon | Possible Black Mist-corrupted unique creature | Requires its own Mist route and 990 provenance; not a generic Shadow Isles bomber. |
| Vel'Koz or other airborne Voidborn | Restricted Void creature or unique asset | Individual hovering creatures do not prove a repeatable air force. Keep Void Storm/Onslaught and air recruitment separate. |
| The Leviathan | **Naval** warship, not an air bomber | [Its LoR card](https://wiki.leagueoflegends.com/en-us/LoR:02NX001) calls it a steel warship of the Noxian navy. |
| Boom Baboon, Chump Whump, Jagged Taskmaster, desert skiffs, Rimefang Wolf | Ground or naval work only unless a different flying source is shown | The supplied Gemini roles do not by themselves establish flight. |

## Image shortlist from local archives

The full `E:/Downloads/League Universe` archive contains 5,713 image files. `E:/Downloads` contains 17,983 image files including that archive; `C:/Users/stena/Downloads` contains 5. This count is an inventory, not visual approval of every image. We searched names across the whole archive and inspected candidates. The author's attached drake insignias and heads are promising **node art**; the following are stronger **wallpaper** candidates:

- `E:/Downloads/League Universe/Creatures/Inferno_Drake.jpg`: a drake in flight above a burning settlement; strong combat scene, but too Infernal-specific for the entire air page.
- `E:/Downloads/League Universe/Creatures/Dragon_OriginalSkin.jpg`: inspect for a neutral dragon panel before use.
- `E:/Downloads/League Universe/Targon Research - 2026-11-27/Art/03MT087_StormDragon-full.png`: a distinct drake image for a creature lane, subject to origin/skin-line check.
- `E:/Downloads/League Universe/Champions/Corki/LoL - Corki - Base Splash.jpg`: an engineered-flight lane candidate, not an airship proof.
- `E:/Downloads/League Universe/Runeterra World Art/Zaun x Piltover/Piltover_Workshops.webp`: production context already used on Hextech; avoid duplicating it for Airships if a better flying-vessel scene exists.

Before a new background is bound, compare its actual crop behind 60-pixel nodes and text at the research screen's 1920-pixel layout. Keep a source path for every chosen DDS.

## Current implementation boundary

The PLT startup effect calls `rt_grant_airship_route`, which sets `rt_airship_knowledge` and `rt_airship_production_access` and grants `rt_airship_design`. A named later focus may call the same effect for another nation. That unlocks the Skycruiser transport model on the new Air Combat page, with no wing or stockpile. The wallpaper and design icon use Riot's [Ferros Skycruiser card art](https://dd.b.pvp.net/latest/set5/en_us/img/cards/05PZ028-full.png).

Both inherited Quarior aircraft research files now require `rt_general_aircraft_access` on every technology (42 classic, 43 BBA). The startup effect removes the inherited `early_fighter` and `cv_early_fighter` grants from all countries; no country starts with the general aircraft selector. A later named reward may pass it. This is a local override of the dependency files, so dependency updates and native load order require a new check.

Six scripted rewards set the corresponding route flag and design and prepare one roost where the country controls an owned capital without an air base. Ixtal's **Pact of the Upper Canopy** follows Elemental Engineering and Quarry Crews at the Front. Its four event options grant exactly one elemental route. Piltover's **Hextech Drake Field Trials** requires the shipping ledger, a patents route and Hextech Precision. Zaun's **Chemtech Drake Field Trials** requires the foundries, the freight lift and Chemical Containment. Both engineered routes also require an existing Ixtal and peace with it. These focus stories are 990 campaign adaptations. Riot introduced the engineered types in [League of Legends Patch 11.23](https://www.leagueoflegends.com/en-us/news/game-updates/patch-11-23-notes/).

The Demacia/Mage Rebellion shared **Silverwing Bonding** focus grants Swiftwing Flight and **Develop a Stockpile** supplies 50 Swiftwings. The Silverwing/Swiftwing unit names come from [Riot's Legends of Runeterra card list](https://playruneterra.com/en-us/news/game-updates/rotation-2024-full-list/). The 30 IC Swiftwing model has 420 range, 40 agility, 15 attack, 13 defence, 78% reliability and no fuel requirement. Nazumah can earn ten imported Skycruisers through its airport focus while Piltover is available as a supplier. The 994 long haul Skycruiser raises range from 800 to 1,100 for 46 IC and 0.35 fuel use.

## Implemented air equipment values

The route technologies unlock equipment for their wing types. Values below are model stats before designers, traits or other modifiers. Every drake model has reliability 0.62 and requires 60 manpower per equipment unit. The Chemtech line uses 1 iron and 1 coal. The Hextech line uses 1 iron and 2 Hexite. The Skycruiser line uses 2 iron, 2 wood and 1 Hexite.

| Model | Air type | IC | Speed | Range | Air attack | Ground attack | Air defence | Naval attack / targeting | Fuel |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cloud Drake | Fighter | 70 | 360 | 600 | 24 | 0 | 16 | 0 / 0 | 0 |
| Infernal Drake | Close support | 90 | 280 | 450 | 10 | 20 | 18 | 0 / 0 | 0 |
| Mountain Drake | Close support | 95 | 220 | 380 | 8 | 16 | 32 | 0 / 0 | 0 |
| Ocean Drake | Naval strike | 90 | 250 | 750 | 8 | 4 | 18 | 12 / 6 | 0 |
| Chemtech Drake | Close support | 110 | 310 | 480 | 12 | 19 | 20 | 0 / 0 | 0.2 |
| Hextech Drake | Fighter | 130 | 420 | 650 | 36 | 0 | 22 | 0 / 0 | 0.25 |

Skycruiser Transport is a separate `air_transport` model: 38 IC, 80 manpower, reliability 0.72, speed 170, range 800, defence 22 and fuel 0.30. It can supply or transport; it cannot win air superiority. The drake numbers are initial contrasts, not native balance proof. The existing anti-air artillery line and the two public Air Combat technologies provide ground counters; their native balance remains open.
The Air Combat page also contains two public ground-defence technologies. **Skyward Watch** adds `air_attack = 0.05` to anti-air equipment and foot/motorized anti-air battalions. **Layered Air Screens** adds another 0.05 to the same groups and `tech_air_damage_factor = -0.02`. Neither grants flight. Their node art reuses Riot's Ashe Hawkshot and Quinn Heightened Senses icons from the doctrine icon library.
