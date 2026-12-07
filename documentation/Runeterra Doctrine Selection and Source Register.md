# Runeterra doctrine selection and source register

Status: implementation record and design register, 2 December 2026. The 990 campaign and authored country routes take precedence over a wiki's default chronology. See the [original effect inventory](Runeterra%20Doctrine%20Effect%20Inventory.md) and [expansion effect inventory](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md) for what research **currently buffs**; values are read from production script, not promised balance targets.

## Selection contract

- All 70 original technology IDs stay stable. Four original army roots and seven additional army-method roots in `rt_land_doctrine_expansion.txt` are mutually exclusive. The fourteen existing `rt_arcane_*` IDs are an independent Arcane Magic track on another page and can coexist with an army method. Their technology prerequisites and XOR branches govern progression. The separate [expansion effect inventory](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md) records the new rewards.
- `rt_doctrine_show_void` admits Embrace the Void, an explicit campaign flag, or an existing researched root. Resistance flags and focus completion override these cases. AI preference by itself confers no visibility. The breakaway Resistance clears inherited Void Swarm technologies on formation so its ordinary army choices are available.
- `rt_doctrine_ai_void` uses the same selector, but does not redirect an AI that already researched another root. Other AI preferences yield to an eligible, uncommitted Void path. A late Void route cannot erase an existing doctrine.
- The older `rt_doctrine_ai_*` flags are AI preferences, not technology ownership or army composition. GES, GWS and JGL now receive `rt_doctrine_ai_irregular`; SHK is unchanged. Unlisted nations still prefer Grand Army. Existing root AI scores combine a fourfold initial preference with fielded army size, available manpower, mobile templates, or Ixtali elemental engineering where relevant. Hextech, Chemtech, and Axiomata selectors multiply the matching root's preference sixfold. The new generic roots have a low default AI weight until specific countries are reviewed. Downstream nodes follow the researched root. Void eligibility overrides ordinary root preferences while a country remains uncommitted.
- Display selectors may be set by original country identity or by campaign effects. A selector means the path ought to appear; individual bonuses still come from researching its nodes. It does not assert that a nation already fields the associated unit.
- Fielded division scale and national recruitable manpower are separate inputs for future AI scoring. Equipment access means a researched, producible, or route-unlocked armory item. Do not use current stockpile fluctuations to change doctrine visibility or repeatedly scan divisions for display purposes.

## Selector namespace for other agents

The names below are proposed shared selectors. `rt_doctrine_show_void` controls the branch; the Piltover, Zaun, and Ixtal flags have startup setters and influence AI preferences where noted. Others are reserved. Record a future setter, remover if any, source, and test country in this table. Avoid reusing a focus receipt or political status as generic military access.

| Proposed country selector | Meaning and likely starting identity / route | Status |
| --- | --- | --- |
| `rt_doctrine_show_void` | Void-aligned path; VOI after Embrace the Void, or another country after an explicit route flag | Implemented at root and AI gate |
| `rt_doctrine_show_hextech` | Access to Hextech research or military application; Piltover or a documented transfer route | Set for PLT; AI engineered weight |
| `rt_doctrine_show_hexcore` | Hexcore-specific development; distinct from ordinary Hextech | Reserved |
| `rt_doctrine_show_robotics` | Eligibility for the robotic-support research pair; original PLT or an explicit transfer. The current pair improves support maintenance and field work, not a recruitable robot unit. | Set for PLT; research gate implemented |
| `rt_doctrine_show_shimmer` | Shimmer use and supply; Zaun or a documented transfer route | Set for ZAU; Chemical Arts research gate implemented |
| `rt_doctrine_show_chemtech` | Chemtech devices or augmentation; distinguish from Shimmer | Set for ZAU; Chemical Arts research gate and AI engineered weight |
| `rt_doctrine_show_ixtali_axiomata` | Ixaocan's taught elemental axioms and arcology institutions; Ixtal | Set for IXT; AI arcane weight |
| `rt_doctrine_show_mage_cadres` | Organized battle-mage force; specify school or tradition in the setter | Reserved |
| `rt_doctrine_show_dragons` | A route that makes dragon support available | Reserved |
| `rt_doctrine_show_true_ice` | Access to True Ice and a compatible wielder or armory route | Reserved |
| `rt_doctrine_show_iceborn_arms` | Organized Iceborn military practice; separate from finding True Ice | Reserved |
| `rt_doctrine_show_ascended` | Ascended / God-Warrior military path | Reserved |
| `rt_doctrine_show_darkin` | Darkin weapon or host route; distinct from an Ascended host | Reserved |
| `rt_doctrine_show_spirit_pact` | Specific relationship that supports field practice; no automatic grant from worship or region | Reserved |
| `rt_doctrine_show_watchers` | Watcher-linked threat or alignment; never inferred from ordinary Void contact | Reserved |
| `rt_doctrine_show_void_hybridization` | Reserved for a future transfer route. The current pair is gated by completion of `VOI_Resist_the_Void` and absence of `embraced_the_void`; the playable Resistance side uses VOI or a dynamic civil-war tag, not a defined ICA country tag. | Reserved; current Resistance focus gate implemented |
| `rt_doctrine_show_ruination` | Ruination-aligned route | Reserved |
| `rt_doctrine_show_harrowing` | Harrowing conduct or command route; distinct from the Shadow Isles tag | Reserved |
| `rt_doctrine_show_helia` | Helian institutional or relic inheritance, when an authored route establishes it | Reserved |
| `rt_doctrine_show_mordekaiser` | Mordekaiser-linked military or afterlife route | Reserved |
| `rt_doctrine_show_swain` | Swain's demon-linked intelligence/command route, if applicable in the authored 990 state | Reserved |
| `rt_doctrine_show_piltovan_clans` | Mercantile-clan financing/logistics archetype | Set for PLT; future specialization |
| `rt_doctrine_show_piltovan_enforcers` | Piltover's Enforcer/warden organization | Set for PLT; future specialization |
| `rt_magic_practice_access` | A country with an organized magical practice may begin the shared Arcane Magic track; later focus rewards can pass this flag | Startup selector list is ION, XER, MRE, ICA and IXT; ICA is not a defined start tag in this checkout. `tag = MRE` also reveals the root if the mage rebellion forms after startup. AI preference remains separate. |
| `rt_airship_knowledge` | Piltover's 990 airship design knowledge; a later named route may grant it elsewhere | `rt_grant_airship_route` sets it for PLT at startup and grants `rt_airship_design`, which unlocks `rt_airship_transport_1`. |
| `rt_airship_production_access` | Piltover's 990 means to construct airships, distinct from an operational wing | `rt_grant_airship_route` sets it for PLT; the `rt_airship_transport` archetype checks it. |
| `rt_general_aircraft_access` | Allows the inherited ordinary aircraft research trees after a named route | No 990 grant; 42 classic and 43 BBA inherited technologies require this flag. Startup clears inherited early fighter grants. |
| `rt_air_route_cloud`, `rt_air_route_infernal`, `rt_air_route_mountain`, `rt_air_route_ocean` | Specific elemental drake recruitment routes | Pact of the Upper Canopy grants one via a choice event. |
| `rt_air_route_chemtech`, `rt_air_route_hextech` | Specific engineered drake alteration routes | The corresponding Zaunite and Piltovan Field Trials grant these selectors. |
| `rt_powder_armory_access` | Access to powder manufacture | Reserved for later transfer. BLG, PLT and ZAU qualify by original tag. |
| `rt_magic_spirit_pacts` | Access to the Spirit Pacts branch | Reserved for later transfer. Ionia and existing researched saves qualify directly. |

Existing flags that **must keep their current meanings**: `rt_doctrine_ai_void` is an AI preference; Shurima's `has_nationalized_hexcore` records nationalization; Demacia's `dragonsHelp` is a route state and `created_division_dragon` records a spawn. Freljord's local True Ice and Ascendant work needs an owning-source review before any shared selector consumes it. A historical reference to Helia, a Watcher, or the Black Mist can justify an entry in this register without automatically setting a country's flag.

## Original five roots and effect direction

The [archetype catalogue](Runeterra%20Doctrine%20Archetype%20Catalogue.md) explains the broader roster. This table describes the original four army roots and the separate original magic track; the seven new army root effects are in the [expansion inventory](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md).

| Root | Army type and player promise | Current effect direction | Future specialization to design within the existing nodes |
| --- | --- | --- | --- |
| Elite Army | Smaller trained forces, precise command | Planning, organization, special forces, defense | Demacian discipline, Noxian professional host, champion-led detachments |
| Grand Army | Large levies and sustained front | Conscription, reinforcement, light infantry, artillery | Distinguish fielded host size from available manpower; make regional levy and militia variants |
| Engineered Warfare | Engineered mobile and firepower-heavy force (stable `rt_hextech_*` IDs) | Speed, armor, artillery, engineering | The root text now includes Piltover's Hextech and Zaun's Chemtech as distinct applications; Bilgewater no longer receives the technology preference at startup |
| Arcane Magic (independent track) | Organized magic integrated with troops | Wards, scrying, healing, spellfire | Ixtal's Axiomata, Ionia's spiritual practice and other traditions need distinct selectors and text; True Ice belongs to the planned relic page |
| Void Swarm | Voidborn expansion and adaptation | Supply, light infantry, attrition, entrenchment | Void path uses its own selector; Watchers are a separate relationship and should not become a generic recruitment bonus |

The original and expansion effect inventories are the production baseline. Any balance pass must compare equivalent positions across all eleven army roots and audit country spirits and equipment already amplifying the same category. Arcane Magic is a separate axis. The former Void artillery mismatch was replaced by the Void Storm recon and speed effect; native comparison is still needed before further balance changes.

## Global tactic rewrite candidates

These are candidates for the later gameplay pass. The base tactic IDs are shared across countries, so preserve IDs where a familiar action still fits; review trigger, counter, weight, unlock, and every other user before changing mechanics. A renamed tactic alone cannot stand in for a mechanical rewrite.

| Existing tactic ID | Runeterra-facing candidate | Intended mechanic and counter relationship |
| --- | --- | --- |
| `tactic_planned_attack` | Prepared Assault | Planning and coordination reward; vulnerable to successful disruption or elastic defense |
| `tactic_elastic_defense` | Yielding Line | Organized fallback and reinforcement; counters a blunt charge, weak to rapid exploitation |
| `tactic_breakthrough` | Vanguard Breach | Concentrated professional shock; resisted by layered defense |
| `tactic_tactical_withdrawal` | Ordered Withdrawal | Preserves force cohesion and reduces losses while conceding ground |
| `tactic_human_wave_tactics` | Levy Surge | Rewards large fielded hosts; punished by area fire and poor supply |
| `tactic_relentless_assault` | Sustained Pressure | Maintains attack at an organization cost; checked by reserve depth |
| `tactic_infantry_charge` | Line Charge | Short shock attack; checked by prepared fire and wards |
| `tactic_delay` | Fighting Retreat | Buys time for reinforcement or evacuation |
| `tactic_overwhelming_fire` | Concentrated Fire | Suppresses frontage; countered by dispersion, cover, or magical protection where present |
| `tactic_barrage` | Saturation Strike | Area attack at a supply cost; countered by fortification and dispersal |
| `tactic_guerrilla_tactics` | Territorial Ambush | Terrain and local-knowledge advantage; countered by reconnaissance |
| `tactic_blitz` | Rapid Breach | Mobile exploitation; countered by depth and disrupted logistics |
| `tactic_unexpected_thrust` | Flank Opening | Surprise maneuver; countered by screening and scouting |
| `tactic_masterful_blitz` | Coordinated Pursuit | High-end mobile command; countered by prepared reserves |

Regional names may appear in localization or branch descriptions, but global tactic mechanics must remain credible for every eligible user. Proposed mechanical values require a separate combat-tactic diff and global counter audit before they enter the live definition.

## Art inventory and acceptance

The doctrine sprite bindings began with vanilla HOI4 icons. All 70 now bind 64×64 DXT5 images from League champion passive, ability or item icons. The [doctrine icon register](Runeterra%20Doctrine%20Icon%20Register.md) records each technology ID, source image and game texture. Five nodes use League item images where a concrete object conveys the effect better. The former local-archive Voidling, Void Rift and Axiom Arcanist DDS files were replaced by ability icons for the same three nodes. Source PNGs and a native-size contact sheet remain outside the mod; distribution rights require review before release. The previous generated brood image remains outside the mod as a fallback concept.

At 64×64, a cropped `Piltover_Workshops.webp` became unreadable and the Hextech crystal card back implied an exclusively Piltovan engineered path. The current ability and item icons supply node art instead. They are visual metaphors for production effects and do not imply that every country on a path owns the pictured champion's power. The OWB-style [presentation pass](Runeterra%20Doctrine%20OWB%20Presentation.md) adds fifteen tall panel illustrations behind the nodes; `Piltover_Workshops.webp` is legible at that larger size. The native research screen has not yet been observed after these bindings.

For each later replacement, log technology ID, current icon, actual buff, potential player misread, candidate image, and its 64×64 preview. Check GFX binding, DDS dimensions, and native research-screen appearance before accepting the asset.

## Source index

- Transformation and magic: [God-Warrior](https://wiki.leagueoflegends.com/en-us/Universe:God-Warrior), [Ascended](https://wiki.leagueoflegends.com/en-us/Universe:Ascended), [Darkin](https://wiki.leagueoflegends.com/en-us/Universe:Darkin), [Magic](https://wiki.leagueoflegends.com/en-us/Universe:Magic), [Spirit God](https://wiki.leagueoflegends.com/en-us/Universe:Spirit_God), [True Ice](https://wiki.leagueoflegends.com/en-us/Universe:True_Ice).
- Void and death: [Watcher](https://wiki.leagueoflegends.com/en-us/Universe:Watcher), [The Void](https://wiki.leagueoflegends.com/en-us/Universe:The_Void), [Helia](https://wiki.leagueoflegends.com/en-us/Universe:Helia), [Shadow Isles](https://wiki.leagueoflegends.com/en-us/Universe:Shadow_Isles), [Mordekaiser](https://wiki.leagueoflegends.com/en-us/Universe:Mordekaiser).
- Technology and institutions: [Swain](https://wiki.leagueoflegends.com/en-us/Universe:Swain), [Shimmer](https://wiki.leagueoflegends.com/en-us/Universe:Shimmer), [Hextech](https://wiki.leagueoflegends.com/en-us/Universe:Hextech), [Era of Hextech](https://wiki.leagueoflegends.com/en-us/Universe:Era_of_Hextech), [Mercantile Clans](https://wiki.leagueoflegends.com/en-us/Universe:Mercantile_Clans_of_Piltover), [Piltover Police Department](https://wiki.leagueoflegends.com/en-us/Universe:Piltover_Police_Department).
- Ixtal: [Ixaocan](https://wiki.leagueoflegends.com/en-us/Universe:Ixaocan), [Ixtal](https://wiki.leagueoflegends.com/en-us/Universe:Ixtal). Arcologies teach distinct elemental disciplines under the Axiomata; the Path Wardens are a specific military analogue.

The League Wiki's Era of Hextech dates 982–989 AN. Use the author's 990 premise and current country files to decide which technologies and institutions exist at campaign start. The source index establishes context; only an authored setter establishes an in-game selector.
