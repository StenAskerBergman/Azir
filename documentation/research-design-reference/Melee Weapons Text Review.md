# Melee Weapons research

Draft the shared line as an affordable close-combat equipment path. Existing melee equipment has lower production cost and defence than the corresponding ballistic tiers. Its later tiers offer more breakthrough. The names leave individual weapon choices open across Runeterra's regions.

| Research Name | Draft Description | Existing Effects |
|---|---|---|
| **1. Basic Melee Arms** | Give infantry simple hand weapons that local workshops can supply. | Unlocks Basic Melee Weaponry. |
| **2. Standard Melee Arms** | Adopt a common set of hand weapons for regular infantry service. | Unlocks Slashing Melee Weaponry. Mutually exclusive with Basic Ballistic Weaponry, drafted as Infantry Bows. |
| **3. Heavy Melee Arms** | Equip assault troops with heavier arms for close fighting. | Unlocks Heavy Melee Weaponry. Opens Simplified Designs and provides an alternate route to Warrior Equipment. |
| **4. Lightened Kit** | Reduce what troops carry so they can close the distance sooner. | Adds 0.10 to the maximum-speed modifier for leg infantry and super mutant infantry. Mutually exclusive with Common Ballistic Weaponry, drafted as Longbows. |
| **5. Masterwork Melee Arms** | Issue the army's best close-combat equipment to its assault troops. | Unlocks Powered Weaponry, the fourth melee equipment tier. |

The two skater technologies also sit on this row in the Unique area. Their replacements are recorded below for the later Unique pass.

## Placement decisions

The author moved the shared melee sequence later starting at Melee Weaponry II. This is the target layout for the text review.

| Existing research | Current column | Target placement |
|---|---:|---|
| Melee Weaponry I | 1 | Basic, column 1 |
| Melee Weaponry II | 2 | Basic, one column later in column 3 |
| Melee Weaponry III | 3 | Intermediate, one column later in column 4 |
| Simplified Designs (`warrior_melee_tech`) | 5 | Sophisticated, before Melee Weaponry IV |
| Melee Weaponry IV | 6 | Sophisticated, after Simplified Designs |

Keep the existing order from I through IV, including the link from III to Simplified Designs. The final Sophisticated columns and research access dates depend on the shared Infantry tier layout. The author specified tier placement here. Existing access gates, dates and cross-row links remain as recorded in the source.

## Weapon specialisations

The author agreed to keep the early melee equipment shared and introduce an exclusive weapon specialisation after **Heavy Melee Arms**. The choice represents what the army trains with and issues in quantity.

| Specialisation | Gameplay role | Draft development |
|---|---|---|
| Spears | Defence and holding the line. | Pikes are the proposed Sophisticated upgrade. |
| Swords | Soft attack against lightly armoured infantry. | Sophisticated upgrade open. |
| Maces | Hard attack and breakthrough against armoured infantry. | Sophisticated upgrade open. |

These are new research paths. Their equipment unlocks, exact modifiers and connection to the existing Sophisticated nodes still need design. The recorded placements for Simplified Designs and Melee Weaponry IV serve as the baseline for that work.

## Unique · Tribal arms

Earlier placement proposal. Replace **Roller Skates** and **Rocket Skates** with two independent tribalised weapons technologies in the same Unique area. The author's working wording was **tribalised primitive**, **tribalised refined**, and **tribalised primordial** as another possibility. The later direction reserves this area for True Ice and Dark Ice. Final placement, titles and effects for the tribalised concepts are open.

Two additional independent Unique concepts are a tribal ranged weapon and a tribal melee weapon. Their names, access, effects and positions are open. The live script still uses the original skate chain.

### Freljord lore check

- **Tribal weapons.** Riot depicts Freljordian blades and bows made of wood, steel and bone. Only rare examples incorporate True Ice. [Riot's Freljord overview](https://universe.leagueoflegends.com/en_US/region/freljord/)
- **Ranged and melee examples.** Ashe draws on ancestral magic to wield a True Ice bow. Sejuani leads Winter's Claw raids with a True Ice flail. Riot fiction also shows finished weapons containing only a portion of True Ice, such as a Frostguard warhammer and paired axes. [Ashe](https://universe.leagueoflegends.com/en_US/champion/ashe/) · [Sejuani](https://universe.leagueoflegends.com/en_US/champion/sejuani/) · [The Eye in the Abyss](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/)
- **True Ice and Dark Ice.** True Ice already carries elemental magic. Dark Ice is corrupted True Ice, associated with Lissandra and the Frostguard. The sources support a distinction between the material and a weapon that incorporates it. They give no separate canon grades called **primitive True Ice** and **magical True Ice** or **enchanted True Ice**. Those are the author's working phrases for a possible 990 design distinction. [The Eye in the Abyss](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/) · [Freljord loading-screen lore](https://wiki.leagueoflegends.com/en-us/Loading_Screen#Freljord)

### Freljord Unique concepts

Author approved the starting setup on 5 December 2026. **True Ice** and **Dark Ice** are the two country-gated Unique entries here. Named relics belong in the later Rewards tab.

| Research Name | Draft Description | Approved design effect |
|---|---|---|
| **True Ice** | Equip a single Iceborn division with True Ice. | Requires the country's True Ice access flag. Grants an allowance of one True Ice division. |
| **Dark Ice** | Equip a single Iceborn division with corrupted True Ice. | Frostguard only. Requires True Ice and the country's Dark Ice access flag. Grants an allowance of one Dark Ice division alongside the True Ice allowance. |

**Country access.** The Frostguard's existing harvest route is the starting source of True Ice access in 990. The matching flag must be present before the country can acquire or own either entry, including by direct grant. Dark Ice also checks Frostguard eligibility and the True Ice prerequisite. The event or decision that sets the Dark Ice access flag is an implementation detail for the later pass.

**Weapons page.** The later weapons page checks the matching material access flag before making its weapons available. The Unique entries grant division allowances. The named items remain Rewards references, and the later weapons pass will define how equipment is supplied. Azir's Air Combat page has examples of flag checks for research and production. [Airship research](../../common/technologies/rt_air_combat.txt) · [Airship equipment](../../common/units/equipment/rt_airships.txt)

**Division allowance.** Azir already caps recruitable locked templates for Ashe's Guard and Lissandra's Guard. If implementation reuses that pattern, verify whether editable templates can bypass the intended country-wide allowance. The Frostguard's existing one-time 24-armament requisition continues to serve the separate Iceborn Retainer support company. [Ashe's Guard decision](../../common/decisions/AVA_champion_units.txt) · [Lissandra's Guard decision](../../common/decisions/FRO_champion_units.txt) · [Retainer requisition](../../common/decisions/FRE_freljord_decisions.txt)

**Placement.** True Ice goes in the left Roller Skates slot, Unique column 11. Dark Ice goes in the right Rocket Skates slot, Unique column 12. The connector shows the True Ice prerequisite. The gap above is deferred to the layout pass. The earlier tribalised weapon concepts have no assigned slot here.

**Implementation.** Harvest the True Ice grants True Ice. The Edge of Oblivion grants Dark Ice after True Ice. Both grants require the original Frostguard tag, set the flag before setting the technology, and unlock a locked template capped at one division. A Frostguard-only weekly hook catches up saves that already completed those focuses.

The two templates use standard Frostguard infantry pending the material equipment pass. The later weapons page and production gates can use the dedicated access triggers. The existing Retainer requisition, named Rewards and final art are separate. The new nodes use temporary existing Runeterra icons.

[Country grants](../../common/scripted_effects/rt_freljord_unique_ice_effects.txt) | [Access checks](../../common/scripted_triggers/rt_freljord_unique_ice_triggers.txt) | [Save catch-up](../../common/on_actions/rt_freljord_unique_ice_on_actions.txt)

### Later Rewards tab

The author supplied these six True Ice references for the later Rewards discussion.

| Author's reference | Lore note | Source |
|---|---|---|
| **True Ice Flail — Winter's Wrath** | Sejuani's flail. The League Wiki names the weapon, and Riot uses the same name for her flail ability. | [League Wiki](https://wiki.leagueoflegends.com/en-us/Universe%3ASejuani) · [Riot profile](https://www.leagueoflegends.com/en-gb/champions/sejuani/) |
| **True Ice Bow — Avarosans Bow** | Ashe's bow, believed to have belonged to Avarosa. The wiki uses **Avarosa's Bow**. | [Ashe lore](https://wiki.leagueoflegends.com/en-us/Universe%3AAshe) |
| **True Ice Armor — Armsguard** | **Seeker's Armguard** is the wiki's name for the wrist armour associated with Sejuani. It contains a True Ice shard. | [True Ice objects](https://wiki.leagueoflegends.com/en-us/Universe%3ATrue_Ice) |
| **True Ice Club — Boneshiver** | Trundle's True Ice club, given to him by Lissandra. | [Trundle lore](https://wiki.leagueoflegends.com/en-us/Universe%3ATrundle) |
| **True Ice Svellsongur — Flute** | Nunu's flute, repaired by Willump with True Ice. | [True Ice objects](https://wiki.leagueoflegends.com/en-us/Universe%3ATrue_Ice) |
| **True Ice Bola** | Sejuani throws a True Ice bola in Glacial Prison. Keep it as a separate reference. A separate reward remains an open choice. | [Sejuani's ability history](https://wiki.leagueoflegends.com/en-us/Sejuani/History) |

The 990 notes describe Ashe's bow as a source of authority for her coalition and Sejuani's flail as her personal weapon. Neither note establishes a supply of those weapons for the army. The live Frostguard decision is a separate example of troop access. It issues a finite stock of True Ice armaments to the Iceborn Retainer Company. Use these distinctions when deciding whether the new entries show relic possession, unlock access, or grant a military effect. [Avarosan 990 notes](<../Freljord 990/AVA.md>) · [Winter's Claw 990 notes](<../Freljord 990/WIN.md>) · [Frostguard requisition](../../common/decisions/FRE_freljord_decisions.txt)

### Freljord background references

- **The sisters and their legacies.** Avarosa, Serylda and Lissandra are the three legendary sisters. Lissandra survives as the Ice Witch and publicly leads the Frostguard. The Avarosans revere Avarosa and see Ashe as her reincarnation. Sejuani is associated with Serylda as a possible reincarnation. Treat those identifications and any exact family relationships as lore claims to check when they affect a route. [Freljord lore](https://wiki.leagueoflegends.com/en-us/Universe%3AFreljord) · [Sejuani lore](https://wiki.leagueoflegends.com/en-us/Universe%3ASejuani)
- **Warmother-era background.** The author's reference flags losses and defections among Ashe's oathfathers during Grena's search, Noxian accounts of Tryndamere's tribe and Aatrox's attack, and the planned Winter's Claw attack on the Ebrataal, who became the first people to join Ashe's Avarosans. The count of oathfathers, Sejuani's age at the planned attack, and the dates of these events would need checking before assigning a 990 start condition. [Freljord lore and trivia](https://wiki.leagueoflegends.com/en-us/Universe%3AFreljord)
- **Watchers and regional references.** Lissandra sealed the Watchers beneath the Howling Abyss in True Ice. The reference notes also cover the prison weakening, Gnar's presence in the ancient Freljord, and a possible intervention by Bard. Keep the Nordic inspiration, the competing name explanations, the worker–warrior–priest comparison, the blue palette with Nunu's orange and Ornn's crimson, and the in-game Battle for Freljord event as background references. [The Void](https://wiki.leagueoflegends.com/en-us/Universe%3AThe_Void) · [Freljord lore and trivia](https://wiki.leagueoflegends.com/en-us/Universe%3AFreljord)

[Infantry technology source](../../common/technologies/owb_tech_infantry.txt) · [Infantry equipment source](../../common/units/equipment/owb_inf_infantry_eq.txt)
