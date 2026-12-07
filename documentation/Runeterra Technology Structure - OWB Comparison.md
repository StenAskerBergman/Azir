# Runeterra technology structure: OWB comparison and proposal

Status: design proposal, 2 December 2026. No research or equipment definitions are changed by this document. The author's 990 timeline and country routes determine starting access. The [world capability ledger](technology-990/World%20Capability%20Evidence.csv) distinguishes established, route-limited, absent, and unreviewed access; use it before assigning a country a starting technology.

## What OWB actually does

Local reference: `E:/SteamLibrary/steamapps/workshop/content/394360/2265420196` (Old World Blues). The inspected files are `common/technologies/tech_tech_levels.txt`, `tech_infantry.txt`, `tech_hidden.txt`, `common/units/equipment/inf_infantry_eq.txt`, and its focus/decision unlock callers.

### Research presentation and doctrine layout (checked after the initial proposal)

The earlier inspection did **not** cover OWB's background images or full research GUI. The screenshots in `E:/Downloads/League Universe/hoi4 trees/Old World Blues/` show **national focus trees**, not research trees. The comparison below comes from the installed OWB `interface/countrytechtreeview.gui`, `interface/z_fallout_technology_folders.gfx`, `common/technology_tags/00_technology.txt`, and the actual DDS artwork. Its `common/doctrines/tracks/land_doctrine_tracks.txt` and `grand_doctrines/land_grand_doctrines.txt` contain only a comment in this installation; the five shown land doctrine research trees are defined in `common/technologies/tech_fallout_land_doctrine.txt`.

| OWB screen | Observed structure | Purpose for the player |
| --- | --- | --- |
| Land doctrine folder | Five adjacent 480-pixel columns: Automated Warfare, Elite/Refined Army, Grand/Conventional Army, Terror Tactics, Outsider Warfare. Each has a title, description, branch subtitles, its own colored node grid, and a separate 460 × 1406 dark monochrome character illustration behind it. The five root technologies are mutually exclusive through `XOR`. | The art and color make the doctrine identity visible while the node graph communicates the actual choices. The illustration is subdued so text and tech connections remain legible. |
| Infantry research folder | A wide 1920 × 1080 illustrated backdrop, labeled rows for infantry training, heavy infantry, energy, ballistic, melee, special forces and power armour, and columns for Tribal, Civilized, Advanced and Special. Individual technologies declare their folder position, prerequisites, categories, year and AI weight. | Players can compare parallel weapon families and see where a capability tier applies without mistaking one family for a universal upgrade chain. |
| Other research folders | Support, vehicles, robotics, air, naval, industry and engineering have their own folder containers and backgrounds. The Tech Levels folder shows field-specific access. Some extra folders have `available` gates, such as tribal and implants; ordinary field gates are also checked in technology `dependencies`. | The tab says what subject is being researched; the tech node says what it actually grants; the tech-level dependency says whether the country can research it. |

The OWB doctrine backgrounds are distinct from the small doctrine node icons. For example, `techtree_bg_doctrine_elite_army.dds` shows a power-armoured figure, while `techtree_bg_doctrine_outsider_warfare.dds` shows a rough wasteland fighter. The infantry folder uses a much brighter, full-width Fallout military painting. This is a deliberate art hierarchy: folder image, doctrine-column image, node icon. Source dimensions and bindings were checked; appearance in this exact installed build was not native-playtested.

**Runeterra presentation update, 2 December 2026:** Army Methods now has eleven exclusive roots plus Elite Guard and operational schools. Arcane Magic is independent; Chemical Arts, Hextech, Robotics, and Beasts & Creatures are separate research pages. The original 70 IDs are preserved; 104 added nodes use League ability or passive icons, while five original nodes use League item icons. Void Storm and Void Onslaught reuse existing save-stable Void branch IDs. See [the presentation record](Runeterra%20Doctrine%20OWB%20Presentation.md) and [the new effect inventory](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md). Ranged Arms and equipment families remain future work.

**Remaining research presentation plan:** prepare distinct folder compositions for common arms, support, industry and signature capabilities. In the infantry view, place *weapon families as labeled parallel rows* and *capability stages as columns*; put Hextech, Shimmer/Chemtech and other signature work in visibly named sections or folders rather than implying they are the next universal stage after a basic sword. The same country flag can determine whether a special folder or branch is shown, while each node still checks its research prerequisites. The new doctrine panel assets are statically checked; native research-screen appearance is still unverified.

1. **Capability is per field.** OWB has separate tribal, settler, and scientific tech levels for infantry, vehicles, robotics, power armor, and other fields. These are dependency gates. A faction can be advanced in one field and weak in another; it is not assigned one universal civilization score.
2. **Weapons have parallel families.** Melee, ballistic, energy, and advanced branches sit in the infantry tree. `melee_weaponry_tech_1` unlocks equipment and infantry/militia subunits; its later nodes use `dependencies` and sometimes `XOR` to distinguish paths. AI weights include a melee preference flag and reductions when a different weapon family is already researched.
3. **Rare arms require a separate unlock.** `plasma_weaponry_1` needs both an infantry tech level and `plasma_unlock_tech`. That hidden unlock can come from focus, decisions, or scavenging; it is not granted by researching ordinary rifles. The weapon's research then enables plasma equipment.
4. **Superior firepower costs more.** In OWB's infantry equipment file, `melee_equipment_1` has soft attack 2.5, hard attack 1, build cost 2 and a simple metal input. `plasma_equipment_1` has soft attack 15, hard attack 7, build cost 12 and several resource inputs. Those numbers belong to OWB's combat scale and should not be copied into Runeterra. The reusable balance pattern is a powerful specialist arm that demands more industry and supply, while inexpensive arms can be issued widely.
5. **The AI follows access.** OWB uses country flags, researched technologies, and research weights to steer countries toward weapons they can plausibly maintain. An unlock changes availability; it does not automatically supply factories, resources, or troops.

## Proposed Runeterra structure

Use **two layers**. A common armory gives every state a viable early military path. Independent signature branches represent Shimmer/Chemtech, Hextech/Hexcore, Ixtali Axiomata, True Ice, Ascended forces, and other evidenced traditions. A branch's visibility comes from a country selector or a campaign route; its first research and equipment still have explicit prerequisites. A nation's place on one branch does not raise its access in unrelated branches.

| Layer | What the player sees | Gate | Reward |
| --- | --- | --- | --- |
| Common arms | Improvised and forged melee, simple ranged arms, armor, field medicine, logistics | Basic research and production access | Cheap, replaceable formations and incremental reliability or support improvements |
| Military organization | Doctrine roots and conventional support equipment | Research; army type and existing doctrine XOR | Organization, planning, tactics and formation buffs, never a free advanced weapon |
| Signature capability | Shimmer/Chemtech, Hextech, Axiomata, True Ice, etc. | Starting country selector or documented focus/decision/event route | Specialized equipment, subunits or support companies where implemented |
| Breakthrough | Hexcore, rare Ascended/Darkin or comparable exceptional projects | Family research plus a specific milestone/project | Scarce high-impact assets with production and deployment constraints |

Use the existing `allow_branch` pattern to hide a signature branch from countries without its selector, `allow`/`dependencies` for research conditions, and `enable_equipments`/`enable_subunits` for what the technology actually grants. A route may set the display flag before the player can afford to field its equipment. Existing technology IDs remain stable during migration; add new IDs for new weapon families rather than relabeling vanilla infantry equipment as Hextech.

### Opening examples

| 990 country profile | Start visibility | Plausible first military choice | Advancement route |
| --- | --- | --- | --- |
| Bare-handed or poorly armed raider state | Common arms and raiding support; no rare signature branch by tag alone | Improvised weapons, recovered arms, mobility and ambush practice | Scavenging, trade, capture or a specific patron can reveal better production; no automatic plasma-style leap |
| Zaun | Common arms, Shimmer and Chemtech | Low-volume chemical augmentation or support while ordinary troops still use common arms | The authored four-tier Shimmer program: foundations, industrial use, Core milestone, later breakthrough |
| Piltover | Common arms, Hextech and clan/Enforcer institutions | Precision devices and protected specialists, not a fully Hextech-equipped mass army at start | The authored four-tier Hextech program, with Hexcore and Portal gated by their own milestones |
| Ixtal | Common arms and Axiomata | Trained path wardens and elemental support | Arcology-specific research may unlock distinct elemental support without granting every other magical tradition |

The [Twin Cities signature research record](Twin%20Cities%20Signature%20Research.md) already approves the four-tier *concept* for Piltover and Zaun but says the tiers' gameplay is unimplemented. This proposal keeps Tier 1 researchable at the 990 start, puts Tier 2 in ordinary research, makes Tier 3 require the authored Core milestone, and leaves Tier 4 behind its specific project. It does not choose unresolved defender identities or Portal shipments.

## Balance contract: raiders, Shimmer, Hextech

Balance the **fielded formation**, not just one weapon tooltip. The reference comparison below uses an index where an early common-arms battalion's offensive output and equipment cost are 1.0. These are design targets for a later equipment prototype, not proposed HOI4 raw values.

| Package | Output target | Equipment cost target | Strength to preserve | Constraint to model |
| --- | ---: | ---: | --- | --- |
| Raider/common arms | 0.8–1.0 | 0.5–1.0 | Fast replacement, terrain familiarity, low supply draw, cheap width coverage | Low armor penetration and weak direct assault against prepared positions |
| Shimmer assault | 1.2–1.5 in short assaults | 1.8–2.5 | Burst breakthrough and recovery of wounded fighters | Scarce doses, attrition/reliability or supply burden, political/industrial route cost |
| Hextech specialists | 1.4–1.8 where precision or piercing matters | 3.0–5.0 | Range, accuracy, armor piercing, engineering and command synergy | Limited workshops, crystals/cores, higher factory and maintenance demand |

Do not grant all three packages blanket organization or soft-attack bonuses. Raiders should win some fights by ambush, terrain, cheap replacement and numbers; Shimmer should pay for a stronger assault with sustain and supply costs; Hextech should excel in narrow precision roles while being expensive to equip at scale. Compare equal **industrial investment and supply**, equal combat width, and mixed armies as well as one-to-one battalions. A 990 raider army should have a credible survival path without being made as lethal per weapon as a Hextech force.

Equipment price is the primary limiter for rare arms. Research time, route requirements, production inputs, reliability, supply draw, and the number of battalions the country can actually equip are separate knobs. Avoid an artificial global damage ceiling that makes Hextech feel cosmetic, and avoid a universal upgrade chain that turns every raider into Piltover. Allow battlefield capture or trade only through explicit equipment access and suitable production/maintenance rules.

## Implementation sequence after approval of this proposal

1. Inventory the actual 990 infantry equipment, battalion stats, starting stocks, factories, resources, and country routes in the mod plus Runeterra/Quarior dependency stack. Record save-visible IDs before edits.
2. Add common-armory entry technologies and one pilot equipment family for each of raiders, Shimmer and Hextech. Reuse existing country-specific designs and milestones where they are already implemented; connect new family unlocks with `allow_branch` and hidden route technology only where needed.
3. Put the three pilot packages through equal-industry and equal-supply comparison. Inspect attack, breakthrough, piercing, organization, attrition, production replacement, and AI research choice. Adjust costs and constraints before damage if both high-tech packages dominate at every scale.
4. Expand the family pattern to Ixtal, True Ice, Ascended, Darkin, spirit practice, Void, and Ruination only after each country's 990 access and route is established. Give each a distinct equipment or support role; a lore topic alone is not a weapon tier.
5. Reconcile doctrine AI preferences with the new technology selectors, then review country tooltips and native research layout. Preserve researched IDs in old saves, and verify multiplayer synchronization with the exact dependency stack before release.

### Decisions this proposal deliberately leaves for the country owners

The exact Tier 2 industrial effects, Tier 3 defender identities, Portal shipment payload, Zaun's late Shimmer counterpart, and production resources for a new equipment family are not established by the current author record. Their future entries must cite an approved country route or asset rather than borrowing OWB's Fallout material names or numerical stats.
