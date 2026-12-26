# 990 Research Schools and Army Designs

Implemented 25 December 2026. Static checks only; the game has not been loaded.

All data lives in [the generator](../tools/build_rt_schools_and_armies.py). Edit it there, run it, then run it again with `--check`. The [register](<technology-990/990 army designs and sizes.csv>) lists every country with its divisions, people, width, supply, equipment and required studies.

## Research schools

Each field climbs through school decisions, using the prices the naval schools already had. One school runs at a time across all fields, naval included. A school that loses its capital or entry condition closes and refunds its political power. Earned levels are never removed.

| Step | Cost | Days | Completed studies in the field |
| --- | --- | --- | --- |
| Basic | 25 | 35 | None |
| Intermediate | 50 | 70 | 1 |
| Advanced (Industry tools, Construction, Special Forces, Roads and Freight) | 60 | 90 | 3, one at Intermediate or above |
| Sophisticated | 75 | 105 | 3, one at Intermediate or above. Tools and Construction need 5, two at Intermediate or above |

| Field | Entry condition |
| --- | --- |
| Infantry | A fielded division |
| Special Forces | Basic Infantry and a fielded division |
| Siege Train | A fielded division |
| Workshop | A working factory |
| Construction | Basic Industry |
| Prospecting | Basic Industry and Basic Construction |
| Signals and Instruments | Basic Industry and Basic Construction |
| Machinery | Basic Electronics, Intermediate Industry and a tie to Piltover or Zaun (alliance, subject or control of either city) |
| Roads and Freight | Intermediate Industry or Pack Trains |

Siege Train credit comes from any support company study. Roads and Freight credit comes from road, supply and pack animal studies, because the Vehicles tab stays closed. The vehicle studies which remain in use now sit on Riders and Freight.

Siege Train and Machinery have no study which asks for Advanced, so their Sophisticated school awards both records. Special Forces has no Sophisticated study and stops at Advanced.

Air, the leftover Creatures and Tribal tabs, Vehicles and power armour have no school. Generic aviation stays closed as decided earlier. The Creatures and Tribal tabs are hidden until something grants their access study; nothing does today.

## Opening levels

Infantry, Support, Naval and the existing Demacia, Piltover and Zaun grants are unchanged. The startup file adds these once in a new 990 game. Existing saves receive nothing and can use the schools.

| Level | Countries |
| --- | --- |
| Industry tools: Basic | ARB AUR AVA BHL BKT BLG BLH BLZ CQI CRY DAV DEL DEM FOC FRO FRT GES GWS HAR HJO HLD ICC ION IXT JKL KAL KLS KUM LFR MGT MUD NAS NAZ NBC NIO NOC NOX NTA PLT PLY RIJ RSW SHI SHK SHU SKA STO STP SWF SXN TAR TGC TOK URS VAR VLR VOI WAR WIN XER ZAU ZHY |
| Construction: Basic | ARB AUR AVA BHL BKT BLG BLH BLZ CQI CRY DAV DEL DEM FOC FRO FRT GES GWS HAR HJO HLD ICC ION IXT JKL KAL KLS KUM MGT MUD NAS NAZ NBC NOC NOX PLT PLY RIJ RSW SHI SHK SHU SKA STO STP SXN TAR TGC TOK URS VAR VLR VOI WAR WIN XER ZAU ZHY |
| Prospecting: Basic | DEL IXT KAL NAZ PLT SHU XER ZAU |
| Special Forces: Basic | AVA DEM FRO HJO ION IXT NOX PLT SHK TAR VAR WIN ZHY |
| Industry tools: Intermediate | NOX PLT ZAU |
| Construction: Intermediate | IXT NOX PLT TAR WAR |
| Prospecting: Intermediate | DEL IXT |
| Infantry: Intermediate | DEM NOX |
| Engineering: Intermediate | PLT |
| Roads and Freight: Basic | DEM NOX PLT WAR |
| Roads and Freight: Intermediate | DEM NOX PLT WAR |

## Three designs for each army

- **Home watch**, 5 political power. Garrisons, quiet borders and equipment shortages.
- **Field design**, 10 political power. The standard division for an equal war.
- **Campaign design**, 20 political power. An offensive at a chosen point. Keep these near one division in four.

The decisions add templates. Opening divisions keep their layouts until the player converts them. The AI edits toward the field design as studies allow and never buys the decisions. Icathia keeps its existing AI and loses these designs if it embraces the Void.

The basis column records the evidence for each tradition. *Documented* means the published lore or the mod's own lore review describes the force. *Inferred* means only the place or its neighbours are documented, so the army is a design choice.

| Tradition | Countries | Home watch | Field | Campaign | Reason | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| Demacia | DEM | **Petricite Garrison**: 6 infantry (6,000 people, width 12) | **Demacian Shield Host**: 1 engineer + 1 recon + 1 medical chem company + 6 infantry + 3 heavy infantry (6,890 people, width 18) | **Royal Lance**: 1 rt creature scout company + 1 engineer + 3 infantry + 3 cavalry + 3 rt barded beast riders (8,500 people, width 18) | A trained royal army of footmen, cavalry and rangers. Armoured shield ranks hold while the horse strikes. | Documented |
| Noxus | NOX | **Provincial Garrison**: 6 infantry (6,000 people, width 12) | **Noxian Warhost**: 1 engineer + 1 recon + 1 owb logistics company + 9 infantry + 3 heavy infantry + 2 rt volley battalion (10,890 people, width 30) | **Basilisk Vanguard**: 1 engineer + 1 demolitions support + 1 fireteam support + 3 infantry + 3 heavy infantry + 3 rt barded beast riders (5,195 people, width 18) | The empire fields large combined warhosts drawn from many provinces, with a heavy core to break a line. | Documented |
| Noxian Colonies | NIO BLZ | **Colonial Garrison**: 6 infantry (6,000 people, width 12) | **Colonial Legion**: 1 engineer + 9 infantry (9,300 people, width 18) | **Landing Column**: 1 engineer + 1 demolitions support + 1 owb logistics company + 6 infantry + 3 heavy infantry (6,400 people, width 18) | Garrisons far from the capital. They hold ports first and need supply before they need numbers. | Inferred |
| Masons | WAR STO DEL PLY | **Gatehouse Watch**: 6 infantry (6,000 people, width 12) | **Wallbound Companies**: 1 engineer + 6 infantry + 3 heavy infantry (6,375 people, width 18) | **Breach Column**: 1 engineer + 1 demolitions support + 1 fireteam support + 6 infantry + 3 heavy infantry (6,395 people, width 18) | Builders, miners and cliff wardens. They fight from works and attack by breaking them. | Inferred |
| Valoran Towns | ARB BLH HLD KLS RIJ | **Town Watch**: 6 infantry (6,000 people, width 12) | **Ward Levy**: 1 engineer + 1 recon + 9 infantry (9,800 people, width 18) | **Sworn Shields**: 1 engineer + 1 medical chem company + 6 infantry + 3 heavy infantry (6,390 people, width 18) | Small states with rotating household service and few permanent soldiers. | Inferred |
| Ports | CQI HAR KUM MUD AUR | **Harbour Watch**: 4 infantry (4,000 people, width 8) | **Harbour Levy**: 1 engineer + 6 infantry (6,300 people, width 12) | **Quayside Column**: 1 recon company + 1 fireteam support + 6 infantry + 2 spec ops (6,065 people, width 16) | Trading towns. A short perimeter and a quick reaction force matter more than a field army. | Inferred |
| Frontier | NOC TGC SKA TOK VAR JKL | **Homestead Watch**: 4 infantry (4,000 people, width 8) | **Border Companies**: 1 recon + 9 infantry (9,500 people, width 18) | **Pathfinder Column**: 1 recon company + 1 dog company + 6 infantry + 3 spec ops (6,090 people, width 18) | Hunters, climbers and frontier families. Scouting decides whether they meet an army or avoid it. | Inferred |
| Avarosa | AVA | **Hearth Guard**: 6 infantry (6,000 people, width 12) | **Avarosan Host**: 1 engineer + 1 recon + 1 rt volley company + 9 infantry (10,100 people, width 18) | **Hearthbound Outriders**: 1 rt creature scout company + 1 medical chem company + 3 infantry + 3 cavalry + 3 rt mounted infantry (9,415 people, width 18) | A coalition of settled hearths. Archers cover the line and mounted patrols tie the settlements together. | Documented |
| Winters Claw | WIN | **Camp Guard**: 4 infantry (4,000 people, width 8) | **Raiding Host**: 1 recon + 6 infantry + 3 cavalry (9,500 people, width 18) | **Druvask Charge**: 1 rt creature scout company + 3 infantry + 3 cavalry + 3 rt barded beast riders (8,200 people, width 18) | Raiders who live from what they take. Druvask riders open the way and few wagons follow. | Documented |
| Frostguard | FRO | **Citadel Watch**: 6 infantry (6,000 people, width 12) | **Draklorn Line**: 1 engineer + 6 infantry + 3 heavy infantry (6,375 people, width 18) | **Abyss Wardens**: 1 engineer + 1 medical chem company + 3 infantry + 3 heavy infantry + 3 spec ops (3,450 people, width 18) | An oathbound standing order. It is smaller than its territory suggests and well drilled. | Documented |
| Ursine | URS | **Storm Camp Watch**: 4 infantry (4,000 people, width 8) | **Storm Host**: 9 infantry (9,000 people, width 18) | **Spirit Walker Band**: 1 recon company + 6 infantry + 3 spec ops (6,075 people, width 18) | Willing converts who march light. No engineers and no baggage train. | Documented |
| Clans | BKT DAV FOC ICC LFR MGT NBC NTA RSW STP SWF VLR | **Hearth Watch**: 4 infantry (4,000 people, width 8) | **Clan Band**: 6 infantry (6,000 people, width 12) | **Clan Champions**: 3 infantry + 3 heavy infantry (3,075 people, width 12) | A single clan can feed a band or two. Its best fighters form one strike group. | Inferred |
| Trolls | FRT | **Cave Watch**: 4 infantry (4,000 people, width 8) | **Troll Horde**: 6 infantry (6,000 people, width 12) | **Chosen Breakers**: 1 demolitions support + 3 infantry + 3 heavy infantry (3,085 people, width 12) | Rival bands follow a proven chief. The strongest break doors and walls. | Documented |
| Piltover | PLT | **Precinct Wardens**: 4 infantry (4,000 people, width 8) | **Warden Regiment**: 1 engineer + 1 recon + 1 owb maintenance company + 6 infantry + 2 rt volley battalion (7,815 people, width 18) | **Hextech Response Column**: 1 engineer + 1 fireteam support + 1 owb maintenance company + 3 infantry + 3 support robot + 2 rt volley battalion (4,340 people, width 18) | A wealthy city with few soldiers. Machines and ranged weapons replace manpower. | Documented |
| Zaun | ZAU | **Undercity Watch**: 4 infantry (4,000 people, width 8) | **Chem-Baron Muster**: 1 demolitions support + 9 infantry (9,010 people, width 18) | **Golem Column**: 1 demolitions support + 1 medical chem company + 3 infantry + 3 heavy infantry + 3 support robot (3,115 people, width 18) | Hired gangs and chemtech. Steam golems and fire weapons carry the attack through close streets. | Documented |
| Ionia | ION BHL HJO SXN ZHY | **Shrine Watch**: 4 infantry (4,000 people, width 8) | **Provincial Defenders**: 1 recon + 1 medical chem company + 9 infantry (9,515 people, width 18) | **Order Disciples**: 1 recon company + 1 medical chem company + 6 infantry + 3 spec ops (6,090 people, width 18) | Coastal households and independent orders. They defend familiar ground and strike in small trained groups. | Documented |
| Ixtal | IXT | **Arcology Watch**: 6 infantry (6,000 people, width 12) | **Ixtali Path Wardens**: 1 engineer + 1 recon + 9 infantry (9,800 people, width 18) | **Axiom Column**: 1 recon company + 1 IXT elemental engineering company + 6 infantry + 3 spec ops (6,325 people, width 18) | Jungle wardens guard the approaches. Trained elemental crews join only after their own programme. | Documented |
| Shurima | SHU | **Oasis Garrison**: 6 infantry (6,000 people, width 12) | **Imperial Sand Host**: 1 engineer + 1 rt volley company + 9 infantry (9,600 people, width 18) | **Sunlit Vanguard**: 1 engineer + 1 azir shu lion rider company + 6 infantry + 3 heavy infantry (6,675 people, width 18) | Risen soldiers fill the line. Lion riders scout ahead once their muster is complete. | Documented |
| Desert Cities | NAS KAL CRY | **City Watch**: 4 infantry (4,000 people, width 8) | **Caravan Guard**: 1 recon + 6 infantry + 2 cavalry (8,500 people, width 16) | **Dune Riders**: 1 rt creature scout company + 1 rt creature pack train company + 3 infantry + 6 cavalry (9,800 people, width 18) | Trading cities with an existing riding tradition. Horse and pack animals cover long dry distances. | Inferred |
| Raiders | SHK GES GWS | **Oasis Watch**: 4 infantry (4,000 people, width 8) | **Raiding Companies**: 1 recon + 6 infantry (6,500 people, width 12) | **Dune Raiders**: 1 rt creature scout company + 1 rt creature pack train company + 3 infantry + 3 cavalry (6,800 people, width 12) | Small mobile companies. They raid, withdraw to water and avoid sieges. | Inferred |
| Nazumah | NAZ | **Watering Place Guard**: 6 infantry (6,000 people, width 12) | **Hunter Host**: 1 engineer + 1 recon + 9 infantry (9,800 people, width 18) | **Great Game Column**: 1 rt creature handler company + 1 anti tank company + 6 infantry + 3 spec ops (6,375 people, width 18) | Monster hunters. Trackers, handlers and heavy hunting weapons work the same way against armour. | Documented |
| Xerath | XER | **Tomb Watch**: 6 infantry (6,000 people, width 12) | **Arcane Host**: 1 engineer + 1 rt volley company + 9 infantry (9,600 people, width 18) | **Ascension Guard**: 1 engineer + 1 rt volley company + 6 infantry + 3 heavy infantry (6,675 people, width 18) | A large following with little industry. Arcane siege units remain a separate project. | Documented |
| Targon | TAR | **Mountain Watch**: 6 infantry (6,000 people, width 12) | **Rakkor Host**: 1 engineer + 1 recon + 9 infantry (9,800 people, width 18) | **Summit Column**: 1 engineer + 1 recon company + 3 infantry + 3 heavy infantry + 3 spec ops (3,450 people, width 18) | Mountain warriors who train on the slopes. Every route can use these neutral names. | Documented |
| Bilgewater | BLG | **Dock Watch**: 4 infantry (4,000 people, width 8) | **Captains' Crews**: 1 recon + 6 infantry + 2 rt volley battalion (7,500 people, width 18) | **Boarding Crews**: 1 fireteam support + 1 demolitions support + 3 infantry + 3 spec ops + 1 rt volley battalion (3,580 people, width 15) | Ship crews with firearms. The fleet is the main force and land units stay light. | Documented |
| Shadow Isles | SHI | **Mist Watch**: 6 infantry (6,000 people, width 12) | **Risen Host**: 12 infantry (12,000 people, width 24) | **Harrowing Host**: 9 infantry + 3 heavy infantry (9,075 people, width 24) | The risen need no field hospital or engineers. Mass replaces support. | Documented |
| Icathia | VOI | **Icathian Ward**: 6 infantry (6,000 people, width 12) | **Resistance Line**: 1 engineer + 1 recon + 9 infantry (9,800 people, width 18) | **Containment Column**: 1 engineer + 1 demolitions support + 6 infantry + 3 heavy infantry (6,385 people, width 18) | Human designs for the route that resists the Void. Embracing it uses the separate brood units. | Documented |

## Army sizes

- **Peace** is the authored opening army.
- **War** adds one division per arms factory and one per two states.
- **Invasion** adds a quarter to the war figure.

The Army Designs category shows the player these figures. They are advice and impose no limit. The AI does not read them: it wants 30% fewer divisions at peace without an arms factory, and 25% more in a defensive war.

| Country | Peace | War | Invasion |
| --- | --- | --- | --- |
| NOX | 35 | 81 | 102 |
| DEM | 23 | 49 | 62 |
| IXT | 28 | 49 | 62 |
| ION | 23 | 41 | 52 |
| VOI | 17 | 30 | 38 |
| SHU | 15 | 27 | 34 |
| TAR | 11 | 25 | 32 |
| XER | 16 | 24 | 30 |
| FRO | 14 | 23 | 29 |
| BLG | 13 | 23 | 29 |
| SHI | 12 | 22 | 28 |
| WIN | 16 | 20 | 25 |
| URS | 11 | 20 | 25 |
| AVA | 9 | 15 | 19 |
| BLZ | 8 | 14 | 18 |
| TGC | 7 | 13 | 17 |
| TOK | 7 | 13 | 17 |
| NAZ | 8 | 13 | 17 |
| STO | 6 | 12 | 15 |
| SKA | 6 | 11 | 14 |
| VAR | 7 | 11 | 14 |
| PLT | 7 | 11 | 14 |
| NIO | 6 | 10 | 13 |
| WAR | 4 | 10 | 13 |
| HLD | 6 | 10 | 13 |
| RIJ | 5 | 10 | 13 |
| KUM | 5 | 10 | 13 |
| NOC | 5 | 10 | 13 |
| ZAU | 5 | 10 | 13 |
| DEL | 5 | 9 | 12 |
| PLY | 5 | 9 | 12 |
| KLS | 5 | 9 | 12 |
| CQI | 5 | 9 | 12 |
| SHK | 2 | 9 | 12 |
| BLH | 5 | 8 | 10 |
| ARB | 4 | 7 | 9 |
| FOC | 3 | 7 | 9 |
| ZHY | 3 | 7 | 9 |
| BHL | 3 | 6 | 8 |
| AUR | 3 | 5 | 7 |
| LFR | 3 | 5 | 7 |
| STP | 3 | 5 | 7 |
| HJO | 2 | 5 | 7 |
| GES | 2 | 5 | 7 |
| DAV | 2 | 4 | 5 |
| ICC | 2 | 4 | 5 |
| NBC | 1 | 4 | 5 |
| RSW | 2 | 4 | 5 |
| SXN | 3 | 4 | 5 |
| NAS | 3 | 4 | 5 |
| KAL | 3 | 4 | 5 |
| CRY | 3 | 4 | 5 |
| BKT | 1 | 3 | 4 |
| MGT | 1 | 3 | 4 |
| NTA | 1 | 3 | 4 |
| SWF | 2 | 3 | 4 |
| FRT | 1 | 3 | 4 |
| HAR | 1 | 2 | 3 |
| MUD | 1 | 2 | 3 |
| JKL | 1 | 2 | 3 |
| VLR | 1 | 2 | 3 |
| GWS | 1 | 2 | 3 |

## New opening armies

Eastern Sai (GES) gets two divisions, Western Sai (GWS) one and the Jungle Approach (JKL) one. They previously started with none. Placement uses each country's victory point.

## Headcount: kept small

A line infantry battalion has 1,000 people. Imported heavy infantry has 25 and specialists have 20. Designs using them look half empty and take almost no manpower losses. [Armies and Husbandry](<990 Armies and Husbandry.md>) proposed a ×40 correction for fresh games. Sten declined it on 26 December 2026, so headcounts stay as they are.

## Specialist armies for the AI

Ten countries with riders train a mounted division. Piltover and Zaun train a construct division. Each starts only with more than two military factories, and the equipment has to exist. The templates and weights come from the same generator.

## Placeholders

Every decision and category uses an existing base-game icon. No image was made or replaced.

## Test in game

1. Start 990 as a small state. Open Schools and Workshops, run a school, and confirm that a second one is blocked.
2. Let a school finish and confirm that its studies open in the tab.
3. Lose the capital during a school and confirm the refund.
4. As Demacia, buy all three designs and open them in the division designer.
5. Check GES, GWS and JKL for their new divisions.
6. Run an AI game for two years and check equipment shortages and division counts.
