# Infantry Training adaptation

Shared human infantry in 990. Basic through Sophisticated use the same Runeterra research baseline across countries. Unique is a separate column for the gated Military Heritage sequence in this pass. Preserve existing modifiers and unlocks by default. Names approved by the author are recorded below. A proposed description or icon still needs review.

Live script: `common/technologies/owb_tech_infantry.txt`. OWB reference: `common/technologies/tech_infantry.txt`.

Author direction, 5 December 2026: Basic → Intermediate → Advanced → Sophisticated, with a separate Unique column. The presentation now reserves five readable columns and maps the two existing late technologies to Sophisticated without changing their IDs or effects. Advanced's two effects and research access remain draft; its preview nodes are not live technologies.

This sequence has no direct equipment, module or battalion unlocks.

## Basic

**1. Warrior Training** - (Warrior Training) · author-approved title
- Live gain: front line: +1% reliability; -5% army training time
- The original description was previously restored at the author's request. The new wording is a draft for this reskin review.
- Requires `infantry_tech_level_tribal = 1`. Leads to `unit_training_tech_2`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 8 }`.
- OWB reference: **Warrior Training** · `unit_training_tech_1` · `gfx/interface/technologies/unit_training_tech_icon_1.dds` · script SHA-256 `2da1160bcfae`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_1.dds`
- Other script references: `common/technologies/owb_tech_tribal.txt`
- Description (proposed): Recruits practise with their kit and learn to fight together.
- Original icon preview (60 × 60): ![Warrior Training](icons/unit_training_tech_1/preview.png)

**2. Defensive Training** - (Defensive Training) · author-approved title
- Live gain: front line: +5% defence
- Ionian militia remain an example of how a country can teach this.
- Requires `infantry_tech_level_tribal = 1`. Leads to `unit_training_tech_3`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 12 }`.
- OWB reference: **Militia Training** · `unit_training_tech_2` · `gfx/interface/technologies/unit_training_tech_icon_2.dds` · script SHA-256 `2d8380b885e6`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_2.dds`
- Description (author-approved): Train front-line troops to prepare and hold defensive positions.
- Original icon preview (60 × 60): ![Defensive Training](icons/unit_training_tech_2/preview.png)

**3. Formation Training** - (Formation Training) · author-approved title
- Live gain: front line: +5% breakthrough
- Requires `infantry_tech_level_tribal = 1`. Leads to `unit_training_tech_4`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 16 }`.
- OWB reference: **Guerilla Tactics** · `unit_training_tech_3` · `gfx/interface/technologies/unit_training_tech_icon_3.dds` · script SHA-256 `1d23f3b8fcab`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_3.dds`
- Other script references: `common/decisions/owb_science_projects.txt`
- Description (author-approved): Train front-line troops to move and advance together as a unit.
- Original icon preview (60 × 60): ![Formation Training](icons/unit_training_tech_3/preview.png)

Tier review fingerprint: `ba5708a8c8beb23b74a85b312672604b9ee642af227f2cbe59be5270097fe7c8`

## Intermediate

**4. Basic Drills** - (Platoon Training) · author-approved title
- Live gain: +5% army organisation; `on_research_complete = custom_effect_tooltip = caps_unlock_academy_decisions`
- The academy investment decision checks this tech and its category requires the caps economy. The first training research decision can award this tech to countries without Intermediate or Sophisticated access.
- Requires `infantry_tech_level_settler = 1`. Leads to `unit_training_tech_5`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 20 }`.
- OWB reference: **Platoon Training** · `unit_training_tech_4` · `gfx/interface/technologies/unit_training_tech_icon_4.dds` · script SHA-256 `bda39d81f744`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_4.dds`
- Other script references: `common/decisions/owb_research_caps.txt`, `common/decisions/owb_science_projects.txt`
- Description (proposed): Repeated drills help troops follow orders and stay organised under pressure.
- Original icon preview (60 × 60): ![Basic Drills](icons/unit_training_tech_4/preview.png)

**5. Regroup Drill** - (Basic Drills) · author-approved title
- Live gain: +5% army recovery rate
- Requires `infantry_tech_level_settler = 1`. Leads to `unit_training_tech_6`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 24 }`.
- OWB reference: **Basic Drill** · `unit_training_tech_5` · `gfx/interface/technologies/unit_training_tech_icon_5.dds` · script SHA-256 `6d1dfcce06d8`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_5.dds`
- Description (proposed): Troops practise getting back into formation quickly after falling back or being scattered.
- Original icon preview (60 × 60): ![Regroup Drill](icons/unit_training_tech_5/preview.png)

**6. Fitness Training** - (Mechanized Training) · author-approved title
- Live gain: +3% army speed; +3 percentage points land reinforcement rate
- Requires `infantry_tech_level_settler = 1`. Leads to `unit_training_tech_7`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 28 }`.
- OWB reference: **Mechanized Training** · `unit_training_tech_6` · `gfx/interface/technologies/unit_training_tech_icon_6.dds` · script SHA-256 `abca1810c530`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_6.dds`
- Other script references: `common/decisions/owb_science_projects.txt`
- Description (proposed): Endurance training helps troops march faster and lets reserves join a fight sooner.
- Original icon preview (60 × 60): ![Fitness Training](icons/unit_training_tech_6/preview.png)

Tier review fingerprint: `6b7b8e2d7dd62ee8d0c55c5e84dc00953d72798feb71b7f841d65dac163a3d8d`

## Advanced

**7. Objective Tactics** - (new node) · author-approved title
- Proposed in-game effect: +10% army planning speed (`planning_speed = 0.10`). Divisions assigned to an attack plan build their planning bonus faster.
- Open implementation decisions: Confirm the Advanced access gate and how the existing training research decision enters the new tier.
- Description (proposed): Officers rehearse attacks on key positions so their units can prepare to advance sooner.
- Original icon preview (60 × 60): ![Objective Tactics](icons/rt_infantry_objective_tactics/preview.png)

**8. Security Protocol** - (new node) · author-approved title
- Proposed in-game effect: −5% organisation loss while moving (`org_loss_when_moving = -0.05`). Divisions retain more organisation as they move.
- Open implementation decisions: Review the proposed effect and access rule together. Shield Formation Drills retains the existing entrenchment bonuses in the proposed Sophisticated mapping.
- Description (proposed): Troops drill watch routines and marching intervals to stay organised on the move.
- Original icon preview (60 × 60): ![Security Protocol](icons/rt_infantry_security_protocol/preview.png)

Tier review fingerprint: `5e681da77df2278e24fc7349d966e2460283a755eeaa1b2e29ba0c564633350a`

## Sophisticated

**9. Shield Formation Drills** - (Objective Security Tactics) · author-approved title
- Live gain: +10% max entrenchment; +5% dig-in speed
- Proposed mapping to the existing entrenchment node. The second training research decision currently awards this ID after node 6 for countries without Sophisticated access. Resolve how that route passes through the new Advanced tier when wiring it.
- Requires `infantry_tech_level_scientific = 1`. Leads to `unit_training_tech_8`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 43 }`.
- OWB reference: **Objective Security Tactics** · `unit_training_tech_7` · `gfx/interface/technologies/unit_training_tech_icon_7.dds` · script SHA-256 `39776a54ac5b`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_7.dds`
- Other script references: `common/decisions/owb_science_projects.txt`
- Description (proposed): Troops drill in shield formations so they can dig in quickly and build stronger positions.
- Original icon preview (60 × 60): ![Shield Formation Drills](icons/unit_training_tech_7/preview.png)

**10. Signal Training** - (Virtual Reality Training) · author-approved title
- Live gain: -10% army training time; +10% army experience gain
- Proposed mapping to the existing army training and experience node. The native icon is 64 × 64. Use the [60 × 60 comparison preview](icons/unit_training_tech_8/preview-60.png) to view it alongside the other Infantry Training icons.
- Requires `infantry_tech_level_scientific = 1`. Leads to end of branch. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 47 }`.
- OWB reference: **Virtual Reality Training** · `unit_training_tech_8` · `gfx/interface/technologies/unit_training_tech_icon_8.dds` · script SHA-256 `200065eec4c1`
- Live icon: `gfx/interface/owb_baseline/technologies/unit_training_tech_icon_8.dds`
- Description (proposed): Standard field signals speed up training and help troops learn more from each exercise.
- Original icon preview (64 × 64): ![Signal Training](icons/unit_training_tech_8/preview.png)

Tier review fingerprint: `cf095f76d6e61767849a0274c3684858e49c151c156564bae8ee7ab04a7dd2eb`

## Unique

Deferred for this pass. These cards appear when the country has the Military Heritage access grant or already owns the corresponding technology. The current effects and earlier drafts are recorded below.

**1. Lessons from Past Battles** - (Past Victories) · proposed title
- Live gain: +3% army organisation; +1 percentage point land reinforcement rate
- The shared Military Heritage gate has allow = no and needs an external grant. The local search found the gate definition and its dependents, but no grant. A dependency mod could still grant it.
- Requires `military_heritage_unlock_tech = 1`. Leads to `military_heritage_tech_2`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 55 }`.
- OWB reference: **Past Victories** · `military_heritage_tech_1` · `gfx/interface/technologies/basic_infantry_equipment_icon.dds` · script SHA-256 `00fde64857c6`
- Live icon: `gfx/interface/owb_baseline/technologies/basic_infantry_equipment_icon.dds`
- Description (proposed): Officers study their army's past battles to organise troops and bring reserves into a fight.
- Icon brief: A worn campaign journal and a wooden troop marker.

**2. Campaign Endurance** - (The Long March) · proposed title
- Live gain: +3% army organisation; +3% army recovery rate
- Requires `military_heritage_unlock_tech = 1`. Leads to `military_heritage_tech_3`. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 59 }`.
- OWB reference: **The Long March** · `military_heritage_tech_2` · `gfx/interface/technologies/basic_infantry_equipment_icon.dds` · script SHA-256 `866c4ba4a9ad`
- Live icon: `gfx/interface/owb_baseline/technologies/basic_infantry_equipment_icon.dds`
- Description (proposed): Troops learn routines that help them stay organised and recover during long campaigns.
- Icon brief: A rolled bedroll, a canteen and a trail marker.

**3. Traditional Weapons Drill** - (Historical Firearms) · proposed title
- Live gain: +3% army organisation; army: +3% soft attack, +3% hard attack, +3% piercing
- Requires `military_heritage_unlock_tech = 1`. Leads to end of branch. Live placement: `name = fallout_infantry_folder position = { x = @Row_train y = 63 }`.
- OWB reference: **Historical Firearms** · `military_heritage_tech_3` · `gfx/interface/technologies/basic_infantry_equipment_icon.dds` · script SHA-256 `cb0cff822c8d`
- Live icon: `gfx/interface/owb_baseline/technologies/basic_infantry_equipment_icon.dds`
- Description (proposed): Units practise proven ways to use familiar weapons against different targets.
- Icon brief: A plain spear and a battered target shield with practice marks.

Tier review fingerprint: `8334536796477823335891463be3554678a90dc2d8eb8b5b4438861737bb39bd`

## Access gate references

- `infantry_tech_level_scientific` · `common/decisions/owb_science_projects.txt`, `common/technologies/owb_tech_tech_levels.txt`
- `infantry_tech_level_settler` · `common/decisions/owb_science_projects.txt`, `common/technologies/owb_tech_tech_levels.txt`
- `infantry_tech_level_tribal` · `common/on_actions/owb_research_990_on_actions.txt`, `common/technologies/owb_tech_tech_levels.txt`
- `military_heritage_unlock_tech` · `common/technologies/owb_creature_reward_gates.txt`

## Layout and background pass — 5 December 2026

The playset-facing Infantry folder now has a 4,650 × 1,240 scrollable canvas with five panels: Basic x=460–1295, Intermediate x=1295–2130, Advanced x=2130–2965, Sophisticated x=2965–3800, and Unique x=3800–4650. The headers follow those same columns. Training and Military Heritage grids keep their existing x=0/y=150 anchors and 70 × 70 slots; only the named Infantry and Military Heritage technology positions were moved into the corresponding horizontal columns. Their effects, prerequisites, IDs, category access, allow rules, and path links were not changed by this layout pass.

The Basic panel reuses a left crop of the approved wide Infantry armory art. Intermediate, Advanced, and Sophisticated use three new original portrait armory scenes. Unique keeps the existing original armour background. Five newly drawn, low-opacity tier accents use muted amber, teal, blue, bronze, and violet, with slim panel edges and a quiet title band. The OWB tile sprites were removed only from this Infantry folder; their shared bindings and other research pages remain untouched. Asset provenance and exports are recorded in the elite-armour art records.

The composite layout preview is `infantry-layout-preview.png` in this folder. It is a static rendering of the GUI geometry with the live nodes and separately marked draft Advanced placeholders; it does not substitute for viewing the folder in HOI4.
