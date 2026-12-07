# Runeterra land doctrine archetype catalogue

Design and implementation record, 2 December 2026. All 70 original IDs remain: four original army roots are joined by seven new army methods, while the fourteen original magic IDs now form an independent Arcane Magic track. Field, chemical, Hextech, robotic, beast, and operational research have definitions and icons on their respective pages. See the [original effect inventory](Runeterra%20Doctrine%20Effect%20Inventory.md) and [expansion effect inventory](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md) for actual rewards. New content has static checks only; in-game layout, progression, balance and multiplayer remain unverified.

## The design decision

Build the long-term doctrine system on **two axes**:

1. **Army method:** one generic root describes how the force organizes and wins a campaign. A nation can use it with cheap steel, firearms, Hextech, magic, or monsters as its *separate* access permits.
2. **Capability package:** researched technologies, equipment, country flags and routes make particular arms available. These add specialist nodes or variants without redefining every country's entire army.

Technology remains the largest determinant of *what can be fielded*. A doctrine determines *what the army does with what it can field*. A region or tag can choose what appears and influence AI preferences, but a geographic label alone should not grant True Ice, Ascended warriors, Shimmer, dragons, or the Void. Engineered Warfare remains an army method; Arcane Magic now occupies its own page and can coexist with that method. The Void root stays gated. This design resolves the earlier raider question in favor of a separate **Irregular Warfare** root; Grand Army's militia branch is a defensive mass-army choice, not a complete raider identity.

OWB's five displayed ideas translate as **Refined → Professional**, **Conventional → Grand**, **Asymmetric → Irregular**, **Automated → a gated Construct/Engineered force form**, and **Outsider → a gated Void or other exceptional force form**. That is a comparison of player choices, not a plan to copy Fallout names or grant their technology in Runeterra.

### Nine worthwhile generic roots

Each root below has a different combat promise and a cost that the other roots do not share. All nine generic methods now have technology definitions. The seven additions have eleven nodes each, including two exclusive forks; their balance values are initial implementation targets, not native-playtested results.

| Root | Player decision and signature gameplay | Cost or weakness that keeps it distinct | First fork worth building |
| --- | --- | --- | --- |
| **Professional Cadres** (current Elite Army) | Preserve trained personnel; turn planning, experience and high organization into precise attacks or reliable defense. | Few fielded units and lengthy replacement of losses; it must not become the cheapest mass army. | Vanguard strike / disciplined line. |
| **Grand Host** (current Grand Army) | Fill and replace a wide front through levies, reserves and depth. | Large supply demand and weaker quality per formation; numbers need a real production and food burden. | Offensive levy / defensive militia. |
| **Irregular Warfare** | Survive with cheap, mixed or captured arms; use concealment, ambush, local supply and selective raids. This is the recommended OWB Asymmetric analogue. | Weak in prolonged open-field assaults and against strong reconnaissance; captured advanced arms do not grant production knowledge. | Predatory raiders / territorial resistance. |
| **Warband Command** | Fight in semi-independent bands under captains or champions, changing targets quickly and recovering momentum after skirmishes. A warband may be well armed and disciplined. | Less benefit from large centralized plans or simultaneous multi-front operations. | Coordinated host / autonomous captains. |
| **Mobile Maneuver** | Screen, flank, encircle and pursue. It works with mounted troops, fast infantry or machines when the country has them. | Loses value when pinned in forts, mountains or bad supply; high mobility cannot be a free attack bonus. | Reconnaissance and harassment / shock pursuit. |
| **Stronghold Warfare** | Hold important passes, towns and layered defensive positions, then counterattack at the chosen point. | Cedes initiative and struggles to exploit a distant breakthrough. | Deep defense / fortress counterstroke. |
| **Siege Warfare** | Reduce a defended place through preparation, sappers, bombardment and a deliberate breach. Weapons depend on the armory. | High preparation and supply cost, slow advance, vulnerable to mobile relief forces. | Sapper breach / sustained bombardment. |
| **Expeditionary Warfare** | Keep a force effective far from its own depots or across severe terrain with transport, reconnaissance and organized supply. | Gains little in a short home-front battle; supply infrastructure and transport consume investment. | Maintained supply line / local sustainment. |
| **Integrated Host** | Coordinate distinct line, support and specialist arms so each covers another's weakness; viable without high technology if the army has several simple arms. | Training and supply complexity; a single cheap troop type cannot collect the full bonus. | Combined field formations / reserve and support network. |

These are not synonyms. Irregular Warfare wins by denying a fair fight; Warband Command takes fights with decentralized leadership. Mobile Maneuver wins with tempo and position; Expeditionary Warfare makes distance sustainable. Stronghold Warfare holds ground; Siege Warfare takes it. Integrated Host rewards breadth of arms; Professional Cadres rewards quality of people. The Noxian account of specialized warbands, Freljordian raiding, Ionian provincial militias and Bilgewater's crew economy support these as *possible* military patterns, not automatic 990 country assignments. Sources: [Noxus](https://wiki.leagueoflegends.com/en-us/Universe:Noxus), [Freljord](https://universe.leagueoflegends.com/en_US/region/freljord/), [Ionia](https://universe.leagueoflegends.com/en_AU/region/ionia/), [Bilgewater](https://universe.leagueoflegends.com/en_US/region/bilgewater/).

### Four special force forms that can justify their own root

These are whole-army alternatives only if a playable route actually makes them the main fielded force. Otherwise they are specialist capability branches. They should never appear because a nation merely borders their source.

| Restricted form | Difference from an ordinary army | Gate and balance obligation |
| --- | --- | --- |
| **Void Host** (current Void Swarm) | Adaptive living creatures, coordinated hunger, replacement by brood and corruption. It is not simply a larger human levy. | Keep the current Void display selector; creature supply, counters and adaptation must be explicit. Watchers are a separate relationship. [Riot's Void region](https://universe.leagueoflegends.com/en_US/region/void/). |
| **Mist Host** | Wraiths, Harrowings and dead raised through the Black Mist; its replacement loop is death and haunting, not Void reproduction. | Require an authored Ruination/Harrowing route and a real undead force; constrain where Mist sustains it. Mordekaiser's death-realm forces need separate route logic. [Riot's Shadow Isles](https://universe.leagueoflegends.com/en_US/region/shadow-isles/). |
| **Death-Realm Legion** | Souls bound into a deliberately forged afterworld and commanded by Mordekaiser. Its source is his dominion over the dead, not the Black Mist or a Harrowing. | Reveal only through an authored Mordekaiser route with fieldable forces; its soul capture, realm link and command limits must be implemented independently of Mist Host. [Riot's Mordekaiser biography](https://universe.leagueoflegends.com/en_US/story/champion/mordekaiser/). |
| **Construct Host** | Artificial, animated or summoned bodies substitute for ordinary recruitment. It spends craft, power or magic and upkeep in place of manpower. | Require a producible construct or a specified summoning route; do not assume every machine, sand soldier or golem has the same source. This is a proposed gameplay abstraction, not a claim that one universal Runeterra construct technology exists. |

### Capability packages worth distinct names and technology gates

These are meaningful differences, but most are **not generic doctrine roots**. A country can mix an eligible package with a generic method. A selector may reveal a branch; research and a route still determine the actual reward. The author's 990 timeline and the [capability ledger](technology-990/World%20Capability%20Evidence.csv) decide the starting state.

| Capability package | Distinct military job and constraint |
| --- | --- |
| **Hextech / Hexcore** | High-precision tools, powered support and engineering with costly workshops, crystals and maintenance. Hexcore is a further milestone, not an automatic Hextech upgrade. [Riot's Piltover account](https://universe.leagueoflegends.com/en_US/region/piltover/). |
| **Chemtech** | Chemical propulsion, area denial and industrial devices with fuel, containment and reliability burdens. It is a different branch from crystal-powered Hextech; Shimmer use does not by itself mean all Chemtech machinery is available. |
| **Shimmer augmentation** | Short, strong assault or recovery by enhanced bodies; a supply of doses and the route's human costs constrain scale. It is not the same as a powered vehicle. [League Wiki's Shimmer account](https://wiki.leagueoflegends.com/en-us/Universe:Shimmer). |
| **Organized battle-mages** | Spellfire, wards, healing or scrying integrated with ordinary formations. The school changes the spells; a general Arcane label cannot grant every tradition. |
| **Ixtali Axiomata** | Trained elemental manipulation of terrain and material, with arcologies and Path Wardens as the relevant institutions. It should be a branch of organized magic with its own selector. [Riot's Ixtal account](https://universe.leagueoflegends.com/en_GB/region/ixtal/). |
| **Spirit pacts** | Local spirits guide, protect or hinder formations. Benefits depend on an actual pact and location, not generic mage access or a region name. [Riot's Ionia account](https://universe.leagueoflegends.com/en_AU/region/ionia/). |
| **True Ice / Iceborn arms** | Scarce relic armory and compatible wielders produce a powerful specialist arm. Neither winter terrain nor ordinary steel weapons imply this access. [Riot's True Ice story](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/). |
| **Petricite / anti-magic** | Counter magic and protect selected formations or works; a defensive tool with specific material production, not a universal attack bonus. |
| **Beast and dragon cohorts** | Handlers, riders and large creatures change shock, screening and upkeep. Dragons require a route and are not granted by every Ixtali ruin. [Riot's Ixtal account](https://universe.leagueoflegends.com/en_GB/region/ixtal/). |
| **Ascended God-Warriors** | Scarce, exceptional commanders or battlefield assets supported by ordinary troops. The Sunborn are not a mass recruitable troop tier. [Riot's Shurima account](https://universe.leagueoflegends.com/en_US/region/shurima/). |
| **Darkin weapons and hosts** | A weapon-bound being and transformed host produce a different risk and force relationship from an available Ascended champion. [Riot's Aatrox account](https://universe.leagueoflegends.com/en_GB/champion/aatrox/). |
| **Celestial or Aspect support** | Rare divine or celestial actors can change a battle; their route, bearer and scarcity matter more than army size. This needs country-specific evidence before a common branch exists. |
| **Mist / death-realm practices** | The Black Mist, Helian relics, Harrowings and Mordekaiser's death realm have different provenance and should have separate selectors even if a future Mist Host root shares some combat effects. |
| **Portal or spatial mobility** | Exceptional repositioning or supply through a specific portal method, with range and throughput limits. A normal fast army does not gain portals by choosing Mobile Maneuver. |

The capability list is intentionally more detailed than the root list. Shimmer and Chemtech can share Zaun as a source yet demand different factories and field effects; Ascended and Darkin are historically related but cannot share an access flag; Void, Mist and Mordekaiser's death realm have different bodies, sources and counters. These distinctions justify separate technology flags and icons even when they do not justify another 14-node land doctrine column. The existing [selector register](Runeterra%20Doctrine%20Selection%20and%20Source%20Register.md) should keep the source and setter for each route. No entry above grants a 990 start automatically.

## Author's expanded candidate set and DLC-safe placement (2 December 2026)

This section records the author's follow-up candidates and their first implementation. The original IDs remain; seven new generic root IDs expand Army Methods to eleven choices including Engineered and Void. Arcane Magic is independent. The name **Elite Units** describes the existing army-wide professional method; **Elite Guard** is a separate specialist program that an otherwise Grand, Irregular or Integrated army may also develop. Likewise, a nation may field mounted troops without making mobility the organizing principle of its whole army.

| Candidate | Proposed place | Distinguishing effect and access rule |
| --- | --- | --- |
| Elite Units | Generic root; rename current Elite Army only after a save-safe display review | Training, experience retention, organization and coordinated limited attacks; expensive replacements. |
| Grand Army | Existing generic root | Large front, reserves and replacement; supply and equipment quantity are the price. |
| Irregular Warfare | New generic root | Raiding or resistance fork; ambush and local sustainment instead of a fair open battle. |
| Warband Command | New generic root | Autonomous captains and fast target changes, with weaker central coordination. |
| Stronghold Warfare | New generic root | Prepared positions and counterstrokes, with poor long-range exploitation. |
| Siege Warfare | New generic root | Sappers, bombardment and breach, with preparation and supply costs. |
| Expeditionary Warfare | New generic root | Distance, transport and field sustainment, with investment that yields little at home. |
| Integrated Host | New generic root | Coordinated ordinary and specialist formations; requires actual mixed arms. |
| Robotic Technology | Piltover-linked capability research; separate whole-army root only if constructs replace most soldiers | Require a documented robotics technology or a transfer flag and producible constructs. Hextech access alone does not grant robots. |
| Chemical Warfare | Zaun-linked Chemtech capability research | Require a documented chemical technology or transfer flag, plus production and supply. Keep gas/area denial separate from Shimmer augmentation. |
| Void Hybridization | Icathian Resistance-only restricted branch | Requires the completed Resist the Void focus and excludes the embraced route, including the civil-war Resistance side. The current two nodes buff special forces; a hybrid battalion, mutation cost and counters remain future design. |
| Void Storm / Void Onslaught | Two mutually exclusive branches within the existing gated Void root | **Storm** favors rapid, distributed breaches and disruption; **Onslaught** favors sustained pressure and brood replacement. Both use the Void selector, but their effects and counters must differ. |
| Hextech Deployment | Hextech capability package | Research unlocks equipment/support; a show flag controls visibility, and a separate Hexcore milestone controls the later tier. |
| Shimmer Technology | Shimmer capability package | Dosed assault and recovery, limited by supply and reliability; separate from Chemtech devices. |
| Mounted Maneuvers | Common mobility specialization | Require a usable mounted unit/armory; give movement, screening or pursuit to those units, not free speed to all infantry. |

**Elite Guard program:** Elite Warriors and Elite Units duplicate one another. Keep *Guard Selection* (recruitment and cap), *Elite Training* (experience retention), *Elite Gear* (protection and supply), *Elite Weapons* (only equipment actually unlocked), *Elite Formations* (coordination), and *Guard Tradition* (organization or recovery). A guard's buffs should apply to an identified unit category or template, not every formation in an army that merely owns the technology. Equipment and culture need different icons and tooltips.

**Grand Army program:** the old labels *Grand Battleplan*, *Mass Assault*, *Mobile Warfare* and *Superior Firepower* express operational choices, not four ranks of a Grand Army upgrade. **Mass Assault appears twice in the author's list and is one candidate.** A Grand host can branch into *Levy Surge* or *Reserve Depth*. Prepared plans, mobile operations and concentrated fire should remain available to other army methods when their organization and armory support them. In particular, concentrated fire must not give a poorly equipped host advanced guns for free.

**Mobile distinction:** retain *Mobile Maneuver* from the earlier generic-root proposal as an army-wide method only when the whole force is organized around tempo, screening and pursuit. *Mounted Maneuvers* is a unit specialization that can sit under any eligible root, including Grand Army. Whether Mobile Maneuver earns a full column remains a balance and layout decision.

### Installed-game DLC audit and implementation boundary

Checked against the local HOI4 1.20.1 scripts in `E:/SteamLibrary/steamapps/common/Hearts of Iron IV/common/doctrines/` and `common/technologies/infantry.txt` on 2 December 2026. This is source inspection, not a four-playset native test.

| Enabled expansions | Native special-forces doctrine folder | Native subdoctrine choices | Common Runeterra design requirement |
| --- | --- | --- | --- |
| Neither Arms Against Tyranny nor No Compromise, No Surrender | Hidden by the folder's `allowed` condition | None | Elite Guard and other essential Runeterra access must work through ordinary technology, units and country routes. The vanilla `tech_special_forces` research branch is present when AAT is absent. |
| Arms Against Tyranny only | Available | Two each for Mountaineers, Marines and Paratroopers (six total) | Do not put an essential Runeterra guard or magical-unit unlock solely in one of these DLC branches. |
| No Compromise, No Surrender only | Available | Two Ranger subdoctrines | Do not assume AAT's six choices exist. The older `tech_special_forces` branch is still permitted because it checks only for absence of AAT. |
| Both expansions | Available | All eight choices, with each pair mutually exclusive | Any optional native integration must avoid stacking a duplicate Runeterra reward. |

The two native special-forces tracks draw from the same eligible pool; the second track is separately activated. Their quantity and quality grand doctrines, mastery and milestones are engine features of the current doctrine system. Ordinary land doctrine remains available through a separate always-allowed folder, though individual land subdoctrines can carry other DLC gates. The Runeterra mod's expanded research page remains a technology-tree implementation; moving its IDs or effects into the newer native grand-doctrine system needs a separate save and compatibility plan.

## Worth noting, but not another land root yet

| Candidate | Why it remains a branch or another research page |
| --- | --- |
| **Contract or mercenary armies** | Potentially distinct if pay, contracts, loyalty and replenishment are real systems; without those, it duplicates Professional Cadres or Warband Command. Bilgewater and Shuriman mercenary examples alone do not supply the mechanic. |
| **Ranged skirmish / stand-off fire** | Worth a later root only if archers, gunners and spellfire share a reliable ranged-unit category and credible counters. Otherwise it belongs inside Mobile Maneuver, Siege Warfare or Integrated Host. |
| **Nomadic warfare** | Camp mobility and foraging are a meaningful Mobile/Expeditionary fork; making them a separate root would duplicate both. |
| **Urban street fighting, mountain, jungle, desert and winter warfare** | Terrain training and local tactics are specializations. A country can change terrain without changing how its entire army is organized. |
| **Naval, amphibious and air warfare** | Their fleets and aircraft require separate doctrine pages or supporting nodes; Bilgewater's maritime strength should not be reduced to a land-root label. |
| **Assassins, spies and demon intelligence** | Covert action, intelligence and target selection are valuable supporting systems, but a few agents do not define every field battalion. |
| **Slavery, conscription law, religion or regional identity** | These affect politics, recruitment or morale. They become doctrine content only when the army's operations and costs change. Do not copy OWB's Fallout social policies into a generic Runeterra military tree. |

## Build order and proof standard

1. **Implemented:** Irregular Warfare, Mobile Maneuver, Stronghold Warfare, Warband Command, Siege Warfare, Expeditionary Warfare and Integrated Host now have eleven-node columns and two forks each. GES, GWS and JGL prefer Irregular; other new-root AI assignments await country-specific evidence.
2. **Implemented:** the cross-cutting field, signature and operational research panels preserve the original Engineered, Arcane and Void IDs. Robotic support and hybridization do not create new battalions. Future equipment and route work must give these themes their intended physical cost and country consequences.
3. **Still required:** native visual and progression checks, save/reload, AI choice checks, and balance comparison at equal industry, manpower, width, terrain and supply. Each new root needs a favorable and unfavorable matchup before its values are accepted. Art redistribution suitability remains a release check.

This catalogue distinguishes implemented research from future campaign design. The added research does **not** create new robot or hybrid battalions, approve country stories or establish native balance. Country route and equipment expansion still needs its own evidence and gameplay pass.
