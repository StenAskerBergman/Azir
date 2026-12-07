# Armored Infantry research

## Current implementation

The author replaced the proposed material forks with one shared progression. **Leather Armor → Hardened Leather → Chain Mail → Riveted Mail → Steel Plates → Half Plate → Full Plate.** The existing intermediate upgrades remain on that same research path. Leather Armor can be researched directly. The shared line no longer depends on the inherited armour access tiers or Scout Kit. Chain Mail still opens Night Fighting.

Leather Armor enables the **Armored Battalion** and **Armored Support Company** and can grant the four-battalion **Armored Infantry Division** template. The HQ guard still depends on Thunder at Our Gates. Armored Battalions retain the former Power Armour line battalion's special-forces role, stats and equipment quantities, including regular infantry weapons. The shared armor models no longer consume fuel. Equipment stats and production costs carry forward for this first pass. The former composite model now precedes the first steel plate model.

The existing internal technology, unit and equipment IDs carry forward. Old saves can retain already researched techs and the names of templates that were created before the rename. Full Plate now opens the country's [Unique elite armour](<elite-armour/Faction Elite Armor.md>) where available. The notes below record the earlier designs and balance drafts.

Half Plate and Full Plate sit on the Armored Infantry row, leading left to right into the faction's Unique armour. The optional Assault Harnesses upgrade sits above the space between the two shared plate technologies.

[Technology](../../common/technologies/owb_tech_infantry.txt) | [Armored Battalion](../../common/units/owb_doctrine_units.txt) | [Equipment](../../common/units/equipment/owb_inf_power_armour_eq.txt) | [Division template](../../history/units/unlock_power_armour.txt)

## Earlier design notes

Draft Runeterra counterpart for the shared Power Armour sequence. Its battlefield role is heavily protected infantry with equipment that offsets the burden of the extra armour as the line progresses. The names leave open whether the later suits use craft, magic, or a mixture. The shared sequence spans three physical rows.

## Existing Power Armour trade-offs

These are base values per line battalion before equipment, doctrine or other modifiers. Later suit models add their own equipment stats.

| Measure | Regular Infantry | Power Armour Platoon |
|---|---:|---:|
| Supply use | 0.35 | 1.00 |
| Combat width | 2 | 2.5 |
| Training time | 120 | 150 |
| Base recovery | 0.30 | 0.25 |
| Equipment per battalion | 25 infantry equipment | 20 infantry equipment plus 20 armour suits |
| Strength (HP) | 25 | 45 |
| Base organisation | 60 | 70 |

Power Armour is flagged as special forces. It gets +10% attack and defence in cities and forts, and a 10% movement penalty in jungle, marsh, mountains, river crossings and amphibious movement. Stripped and Scavenged suits use zero fuel. Wasteland is the first suit that uses fuel. [OWB battalion definitions](../../common/units/owb_doctrine_units.txt)

## Runeterra direction under discussion

Give the player three armour families to develop. Leather favours mobility and affordable issue. Mail balances protection and burden. Plate offers the most protection and costs the most to produce. The author first chose a production premium for Plate, then added a speed distinction. Light is fastest, Medium balances speed and protection, and Heavy is slowest and best protected. Use the same organisation and supply rules across the shared armour families. Exact speeds, production costs and layout remain open.

**Unit roles, author direction on 5 December 2026.** Light and Medium armour equip ordinary infantry in their first two tiers. Reinforced Leather (Light III) and Full Mail (Medium III) each open a special-forces option. Heavy Armour is special forces from its first tier, in the role of the inherited Power Armour Platoon. Super Heavy is also special forces. The truck and mechanized comparisons describe relative combat weight. The exact unit templates and how the top Light and Medium kits are issued remain open.

**Balance target.** Armour gives troops a meaningful advantage over a comparable unarmoured formation. Moving between Leather, Mail and Plate gives a smaller increase in protection. Heavy trades speed and production cost for protection.

**Research forks, author direction on 5 December 2026.** Leather opens two paths: improve Leather or research Mail. Mail also opens two paths: improve Mail or research Plate. A player can keep advancing Leather without researching Mail, or keep advancing Mail without researching Plate.

The author's sketch shows three research nodes per material. The first node of Leather and Mail opens both the next upgrade in its own material and the first node of the next material.

```text
Leather I
|- Leather II -> Leather III
`- Mail I
   |- Mail II -> Mail III
   `- Plate I -> Plate II -> Plate III
```

The working draft keeps these forks non-exclusive and earlier armour available for production. Leather III, Mail III and Plate III finish in the same research tier. Sophisticated is the working placement for all three capstones. Align their access timing in the eventual layout so each is a viable late-game choice. Individual node names, effects and the mapping of the earlier OWB nodes remain open.

**Heavy Armour.** This is the working in-game name for the extra step after Full Plate. The three shared Heavy-class kits keep their Plate names. Super Heavy is the internal class for this final suit. Heavy Armour adds extra plates over the chest and reinforced guards at the joints. It would equip an elite special-forces formation with the strongest protection, the slowest movement and the highest production cost. The three shared capstones still end in the same tier. Placement in Unique, access, equipment values and whether an existing Heavy Armour formation receives the kit remain open.

## Nine-node naming draft

| Research name | Draft description | Proposed effect |
|---|---|---|
| **Leather Armour** | Issue stitched hide armour that lets infantry move freely. | Unlocks the first leather kit. Opens Hardened Leather and Mail Shirt. |
| **Hardened Leather** | Shape hardened leather panels to protect the chest and shoulders. | Unlocks a more protective leather kit. |
| **Reinforced Leather** | Add a second layer over the areas most exposed in a fight. | Unlocks the highest-protection leather kit and a Light Armour special-forces option. |
| **Mail Shirt** | Issue shirts of interlocking metal rings over padded clothing. | Unlocks the first mail kit. Opens Riveted Mail and Breastplate. |
| **Riveted Mail** | Rivet the rings shut so the mail holds together under harder blows. | Unlocks more protective mail. |
| **Full Mail** | Extend mail coverage to the limbs and around the head. | Unlocks the highest-protection mail kit and a Medium Armour special-forces option. |
| **Breastplate** | Fit infantry with a shaped steel plate over the chest. | Unlocks the first plate kit and the Heavy Armour special-forces path. |
| **Half Plate** | Add shaped plates at the shoulders, arms and thighs. | Unlocks plate armour with more coverage. |
| **Full Plate** | Fit articulated steel plates across the body and limbs. | Unlocks the strongest and most expensive plate kit. |

## Vanilla tank balance reference

The fixed-model tank equipment in the installed game provides a cost benchmark for three classes with three models each. Source: `common/units/equipment/x_tank_chassis.txt` in the vanilla HOI4 installation. These figures are for completed tank models.

| Vanilla reference | Runeterra comparison | Tank production cost, I / II / III | Tank armour, I / II / III |
|---|---|---|---|
| Light | Leather | 8 / 9 / 10 | 10 / 15 / 30 |
| Medium | Mail | 12 / 13 / 14 | 60 / 80 / 90 |
| Heavy | Plate | 25 / 27 / 30 | 70 / 110 / 130 |

Use the relatively small cost increases within a class and the big price jump into Heavy as the reference. At tier I, Medium costs 1.5 times Light and Heavy costs about twice Medium. A starting proposal for armour is a base cost ratio of Leather 1, Mail 1.5, Plate 3. Exact armour values and equipment costs remain open. Plate's added trade-off remains production cost.

## Draft equipment values

These are per-item values for the nine proposed armour kits. The armour column is the equipment stat. The Division Designer calculates division armour from the equipment and battalions fielded.

| Armour family | Production cost, I / II / III | Equipment armour, I / II / III |
|---|---|---|
| Leather | 3 / 3.5 / 4 | 8 / 9 / 10 |
| Mail | 4.5 / 5 / 5.5 | 11 / 12 / 13 |
| Plate | 9 / 10 / 11.5 | 14 / 16 / 18 |

The opening cost ratio follows the tank benchmark at 1 / 1.5 / 3. Breastplate gives only 1 more equipment armour than Full Mail and costs 3.5 more per suit. Existing Crowd Control Gear has 17 equipment armour and Riot Gear has 25, so compare complete guard, common infantry and heavy specialist formations before finalising these values. Check protection against unarmoured infantry and piercing from the bow, crossbow and melee lines. [Existing guard equipment](../../common/units/equipment/owb_inf_heavy_eq.txt)

## Earlier linear draft and current unlocks

| Research Name | Draft Description | Existing Effects |
|---|---|---|
| **1. Heavy Battle Armour** | Equip dedicated heavy infantry with the first pattern of reinforced battle armour. | Unlocks Stripped Power Armour and line and support battalions. Can grant a division template. Also unlocks its HQ battalion with Thunder at Our Gates. |
| **2. Support Frames** | Give heavy infantry a frame that helps them carry their armour in battle. | +0.05 breakthrough and +0.01 reliability for affected armour units. |
| **3. Reinforced Frames** | Strengthen the frame so it holds up in close combat. | +0.05 soft attack and +10 percentage points hardness. |
| **4. Improved Battle Armour** | Issue a sturdier pattern to heavy infantry and their support companies. | Unlocks Scavenged Power Armour and enables line and support battalions. Can grant a division template. |
| **5. Balanced Harnesses** | Adjust the armour so wearers can move for longer with less strain. | +0.05 base recovery and −0.05 supply use for affected armour units. |
| **6. Standard Battle Armour** | Supply a common heavy armour pattern for regular campaigns. | Unlocks Wasteland Power Armour and opens Night Vision Devices on the adjacent row. |
| **7. Mobile Frames** | Improve the armour's movement so infantry can keep pace on the march. | Adds 0.10 to the maximum-speed modifier for affected armour units. |
| **8. Advanced Battle Armour** | Issue a more capable frame and protection for front-line heavy infantry. | Unlocks T-45d Power Armour and opens the lighter variant. |
| **9. Lightened Battle Armour** | Issue a lighter version of the advanced suit for units that need more mobility. | Unlocks T-45d Composite on the adjacent row. |
| **10. Assault Frames** | Equip armoured infantry for fighting heavily protected opponents. | +0.10 hard attack for affected armour units. |
| **11. Heavy Assault Armour** | Issue a heavy armour pattern built for spearheading assaults. | Unlocks T-60 Power Armour. It and the lighter variant are both required for the next node. |
| **12. Assault Harnesses** | Help armoured troops move through the fighting and press an advance. | Line armour gains +0.05 maximum-speed modifier and +0.10 breakthrough. Armour support gains +0.10 breakthrough. |
| **13. Masterwork Battle Armour** | Issue the most advanced shared battle armour pattern. | Unlocks T-51b Hardened Power Armour. This capstone sits on the Special Forces Equipment row. |

The existing equipment includes powered models with fuel demands, and the original mobility path includes a technology called Jetpacks. Choosing mundane armour for the entire line would require a decision about how those mechanics fit. Faction-gated Unique suits are outside this shared draft.

[Infantry technology source](../../common/technologies/owb_tech_infantry.txt) · [Power Armour equipment source](../../common/units/equipment/owb_inf_power_armour_eq.txt)
