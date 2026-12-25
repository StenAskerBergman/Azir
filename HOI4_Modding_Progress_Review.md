# Hearts of Iron IV: Runeterra Mod - Progress Review Document

**Mod Name:** Azir (Runeterra - Shurima)  
**Document Date:** Current Progress Review  
**Purpose:** Comprehensive review of all HOI4 modding work completed to date

**Twin Cities · 19 December 2026.** The [990 implementation and acceptance record](<documentation/Twin Cities 990 focus trees.md>) covers 216 Undercity and Zaun focuses, 218 Piltover focuses, both institutional balances, bilateral settlements and the custom icon set. Focused static validation passed. Native and multiplayer checks remain open.

**990 research and generic units · 25 December 2026.** Static work is complete for the open pages and 52 of 54 listed units. The [checklist](<documentation/990 Research and Units Checklist.md>) names each blocker. In-game testing is outstanding.

**Research schools and armies · 25 December 2026.** The [design record](<documentation/990 Research Schools and Army Designs.md>) covers nine research school fields, opening levels, 78 division designs and army sizes for 62 countries. Static checks pass; in-game testing is outstanding.

---

## Executive Summary

This document consolidates all major HOI4-related material from past work, including focus trees, lore logic, design rules, GFX setup, and faction-specific mechanics. The mod represents a substantial conversion of League of Legends' Runeterra universe into Hearts of Iron IV, with particular focus on the Shuriman region and its complex political dynamics.

**Note:** This document provides historical design and progress context. Read [Planner.md](Planner.md) for the author's Trello board, current constraints and repair checkpoint; verify implementation and completion claims against current code and runtime evidence. For official HOI4 scripting documentation, refer to the `documentation` folder in the Hearts of Iron IV installation directory.

---

## 0. Official HOI4 Modding Documentation Reference

### 0.1 Documentation Location

The official Hearts of Iron IV modding documentation is located in the **`documentation`** folder at the root of the Hearts of Iron IV installation directory.

### 0.2 Available Documentation Files

All documentation files are available in both **Markdown (.md)** and **HTML (.html)** formats:

1. **`script_concept_documentation.md/html`** - Script concepts:
   - Bindable localization
   - Collections
   - Contextual localization
   - Formatted localization
   - Script constants

2. **`effects_documentation.md/html`** - Effects reference:
   - Effects for different scopes (CHARACTER, COUNTRY, STATE, etc.)
   - How to modify game state through scripts
   - 8,500+ lines of documentation

3. **`triggers_documentation.md/html`** - Triggers reference:
   - Triggers for different scopes
   - Conditions you can check in scripts
   - 7,400+ lines of documentation

4. **`modifiers_documentation.md/html`** - Modifiers reference:
   - All available modifiers by scope
   - How to apply stat changes
   - 5,000+ lines of documentation

5. **`console_commands_documentation.md/html`** - Console commands

6. **`dynamic_variables_documentation.md/html`** - Dynamic variables

7. **`loc_formatter_documentation.md/html`** - Localization formatters

8. **`loc_objects_documentation.md/html`** - Localization objects

9. **`script_collection_input.md/html`** - Collection input operations

10. **`script_collection_operator.md/html`** - Collection operators

**These are the official modding references for Hearts of Iron IV and should be consulted for all scripting questions.**

---

## 1. Focus Tree Content

### 1.1 Nazumah Focus Tree (`nazumah_focus.txt`)

**Status:** Substantially Complete  
**File Location:** `common/national_focus/nazumah_focus.txt`  
**Total Focuses:** 100+ focuses across multiple branches

#### Core Themes:
- **National Identity & Pride:** Focuses on hunter culture, warrior traditions, and national pride
- **Military Development:** Warrior guild improvements, armed forces foundation, hunter-based militarization
- **Economic Infrastructure:** Capital development, banking, regional development funds, industrial expansion
- **Diplomatic Paths:** Friend/Foe system with Shurima, alliance options with Azir/Sivir, or independence path
- **"We Are the Hunters Now":** Predatory readiness and confrontation with demi-gods (Azir, Nasus, Renekton)

#### General Unscripted Events (Happenings):

**Our Path! or Theirs Path?**
- Picking out a place for Nazumah's future
- Decision point for national direction

**Together or On Our Own?**
- Picking allies or foes for Nazumah's future
- Determines diplomatic alignment

#### Path Options:

**Various Independent Options:**
- Full independence paths
- Territorial expansion
- National pride and self-determination

**Obedience/Puppet Options:**
- Subject nation paths (akin to Manchuria)
- Integration with overlord's systems
- Conditional focuses based on subject status

#### Key Branches:

**Economic Development Path:**
- `NAZ_develop_capitalstate` → State Bank → Regional Development → Industrial Fund
- Infrastructure: Roads, railways, harbors, airports
- Resource exploitation and local crafts promotion

**Military Path:**
- `NAZ_basic_armed_forces` → `NAZ_warrior_tradition` → Specialization branches
- Hunter Warriors division templates
- Options: Strengthen Hunters vs Universal Conscription
- Military cooperation and doctrine development

**Diplomatic Path:**
- `NAZ_Friend_or_Foe` → Three paths:
  - **Friend of Shurima:** Recognize Azir's/Sivir's sovereignty → Imperial/Republican Alliance
  - **Foe of Shurima:** Declare Independence → Fortify Borders → National Pride → War Preparations
  - **Common Cause:** Economic Alliance path

**Expansion Paths:**
- `NAZ_that_which_is_rightfully_ours` → Multiple territorial claims
- Lowlands, Highlands, Shakkal regions
- `NAZ_crowning_of_the_hunter` → `NAZ_proclaim_Kingdom_of_Nazumah`

**Subject/Independent Paths:**
- Subject path: Royal Subject → Capital Railroad → Invite Foreign Settlers
- Independent path: Political Equals → Country Leader/Securing Future → Military Cooperation

#### Notable Features:
- Conditional paths based on subject status
- Mutually exclusive focus options for strategic choices
- Integration with Shurima's political system via opinion modifiers
- Big Game focus for anti-Shurima path (currently placeholder)
- Branch options emphasizing "we are the hunters now," predatory readiness, and confrontation with demi-gods like Azir, Nasus, Renekton
- Manchuria-style subject mechanics with conditional focuses

---

### 1.2 Xerath Focus Tree (`xerath_focus.txt`)

**Status:** Partially Complete - Structure Established  
**File Location:** `common/national_focus/xerath_focus.txt`  
**Total Focuses:** 30+ focuses with extensive branching planned

#### Core Themes:
- **Power Struggle:** Arrogance, magical ambition, strategic manipulation
- **Temporary Alliances:** Unstable cooperation with Renekton and Noxus
- **Conquest Paths:** Xerath's Conquest vs Renekton's Conquest (mutually exclusive)
- **Foreign Interference:** Noxian Coalition and colonial pacts
- **Story Emphasis:** Xerath seeks outside power to tilt balance against Azir

#### Key Branches:

**Opening Path:**
- `XER_temporary_alliance` → `XER_usurp_the_throne` → Branch split

**Power Play Branch:**
- `XER_power_play` → Two mutually exclusive conquest paths:
  - **Xerath's Conquest:** `XER_xerath_conquest` → Power Pact → Baccai Ritual → Remove the Savages
  - **Renekton's Conquest:** `XER_renekton_conquest` → Blood Pact → Brutal Dominance

**Path of Domination:**
- `XER_path_of_domination` → Loyal Legionaries → Brutal Slavery → Raider Relationship
- Suppress Rebellions → Ruthless Cruelty → Endless Rage

**Path of Ascension:**
- `XER_path_of_ascension` → Internal Support → Loyal Henchmen → Abolish Slavery
- Foreign Interference → Power Struggle → Collective Punishment

**Noxian Path:**
- `XER_colonial_pact` → Noxian Coalition → Colonial Investments
- Identity Fusion / Colonial Identity branches
- Noxian Suppression focus for betrayal scenarios

#### Notable Features:
- Extensive commented design notes for future implementation
- Multiple betrayal and alliance scenarios planned
- Integration with Renekton's path via mutually exclusive focuses
- Noxian coalition mechanics with potential for double-cross

#### Implementation Status:
- Basic structure complete
- Many focuses have placeholder completion rewards
- Event triggers planned but not fully implemented
- AI will_do factors set but may need balancing

---

### 1.3 Mount Targon Focus Tree (`targon_focus.txt`)

**Status:** Completion pass implemented 8 December 2026 on the 51-focus October hybrid (static checks only; not yet played)  
**File Location:** `common/national_focus/targon_focus.txt`  
**Total Focuses:** 55 (51-focus October hybrid + four restored postwar focuses). The 62-focus unified build (`fd8ba0b`, 1 Dec) is no longer live; its events, missions and triggers are reused.  
**Design and status:** `documentation/Targon Completion Audit.md` (§5 is the implementation record and the mandate eligibility matrix); historical design in `Targon Unified Tree - Inventory.md` and `- Narrative.md`

#### Structure:
- **Prologue:** The Ascended Conflict → Our Past → Our Origins → Leadership of Targon (`targon.20`: Leona, Rahvun, Diana by safe-conduct summons, Atreus or Taric) → Give Your Word (`tar_unified.2` commits one mandate)
- **Leona's / Rahvun's Purists (Strengthen the Solari):** Enforce Solar Law (`targon.10`: tolerance, arrest mandate or war demand), Find the Heretics (30-day warrant), Leona's Dawn *or* Daylight's Spear by commission, Divine Mandate (needs a settled Purist outcome)
- **Leona's Reform (Path of Mending column):** pledge hearing (`tar_unified.20`) with 60-day warning, 90-day breach and 30-day cure; Open the Temples, Free the Prisoners and The Road to Diana as decisions; Balance Restored becomes the Accord (`.27`)
- **Taric and Soraka's Mending:** 30-day relief corridor, Taric's Shield, Soraka's Gift, Rakkor Mediation (`.53`), Celestial Alliance, Balance Restored; peace-only
- **Diana's Rejectors (Strengthen the Lunari):** Into the Shadows (The Cells + Remembrance), clan alliance, Aphelios's Silent Assault or Strike (both reach Shadow Uprising), Recognize the Moon, Change of Hearts
- **Atreus's Rakkor sovereignty (Mending or Lunari entry):** Pantheon's Demands, Warning (negotiation) or Threat (ultimatum) starting the 30-day handover with village assemblies and pass-company oversight, Rise of Pantheon, Split Summits, Rakkor Sovereignty (needs the orders' acceptance) or Crush the Heretics (Eclipse council gate after a refusal)
- **One Eclipse:** `TAR_eclipse_council_ready` opens the existing council for Purists, Diana, Atreus and a Reform breach; adjourning resolves the current crisis only. AI never starts it (unfinished AI behaviour)
- **Reconstruction:** Rebuild Targon (any settled route, no pending crisis) → Reconcile Sun and Moon or Purge the Lunari after a Solari victory → The Other Side of the Mountain (closing report). Charters stay on Divine Mandate, Change of Hearts and Rakkor Sovereignty; Beyond the Passes and the foreign Crusade of Light remain deferred

#### Not implemented (deferred by the design):
- Celestial Intervention/Reform, The Divided Mountain, The Coalition Breaks, Fall of Pantheon, Righteous Judgment, Pilgrimage Tax
- Random safe-conduct breaches, deliberate reversal of a kept pledge, and Eclipse pairings other than Diana against Rahvun

---

### 1.4 Shurima Focus Tree (`shurima_focus.txt`)

**Status:** Substantially Complete  
**File Location:** `common/national_focus/shurima_focus.txt`  
**Total Focuses:** 100+ focuses

#### Core Themes:
- **Imperial Restoration:** Azir's vision of reformed Shurima
- **Leadership Choice:** Emperor (Azir) vs Empress (Sivir) paths
- **Economic Revival:** Infrastructure and Sun Disc restoration
- **Diplomatic Expansion:** Relations with Nazumah, Targon, and other factions

#### Key Branches:

**Opening Path:**
- `SHU_sundisc_has_risen` → `SHU_our_leader` → Leader choice event

**Leadership Split:**
- `SHU_emperor` (Azir) vs `SHU_empress` (Sivir) - mutually exclusive
- Both lead to `SHU_imperial_courts`

**Economic Development:**
- `SHU_economic_revival` → `SHU_sun_disc_restorations`
- State building slots and infrastructure bonuses

**Imperial Administration:**
- `SHU_imperial_courts` → `SHU_imperial_law` → `SHU_public_order`
- Stability and governance improvements

#### Notable Features:
- Extensive focus tree with multiple parallel branches
- Integration with Nazumah diplomatic system
- Event-driven leader promotion
- Shared focuses with Xerath planned (`SHU_XER_shared.txt`)

---

### 1.5 Renekton Focus Tree

**Status:** Planned - Not Yet Implemented  
**Expected Location:** `common/national_focus/renekton_focus.txt` or integrated into Xerath tree

#### Core Themes:
- **Instability & Rage:** Rage-driven mobilization, reactive violence
- **Distrust:** Trauma-driven rejection of all authority
- **Unstable Alliances:** Possible temporary cooperation with Xerath or Noxian Coalition
- **Betrayal Scenarios:** May betray Xerath mid-war due to paranoia

#### Expected Mechanics:
- **Rage-Driven Mobilization:** Military bonuses at cost of stability
- **Reactive Warfare:** Decentralized carnage, brute force tactics
- **Distorted Heroism:** Branches representing betrayal and reactive warfare
- **Temporary Cooperation:**
  - Initial cooperation with Xerath against common enemies
  - Possible Noxian Coalition alliance
  - High risk of mid-war betrayal due to paranoia

#### Scenario Possibilities:
- Renekton initially cooperates with Xerath but turns unstable
- Attacks Xerath mid-war due to paranoia and distrust
- Forms temporary truce with Noxus if it serves immediate purpose
- Fragile alliances that break once immediate goals are achieved

**Note:** Renekton's path may be implemented as a separate focus tree or as integrated branches within the Xerath focus tree, given their interconnected storylines.

---

### 1.6 Other Focus Trees

**Aurma Focus Tree:** Maritime-focused nation with naval development paths  
**Shakkal Focus Tree:** Regional Shuriman power  
**Void Focus Tree:** Icathian/Void content  
**Raider Focus Tree:** Shared raider mechanics (`raider_focus_shared.txt`)  
**Mudtown Focus Tree (`MUD_focus.txt`, added 2 December 2026, not yet tested in game):** A Free Town north of the Serpentine River Delta, governed by its Local Council. The root focus, The Clock Is Ticking, sets the theme: the mainland powers are waking and the Mayor must have the town ready. The tree has 28 focuses in four branches:
- **Mud and Brick:** red-shale clay for Piltover's brickworks, Nirpooti groves (fed meat, never fish), the five-day trade run and cargo causeways.
- **Parlours and Rogues:** gambling dens, the Card Master (where Twisted Fate and Graves met), Ezreal's Krakenhand game and a thieves' amnesty.
- **Whose Free Town?:** three mutually exclusive routes. The Medarda Charter (Sallie One-Eye) asks Piltover to take Mudtown as an `autonomy_colony` subject. The Bilgewater Compact asks Bilgewater the same. A Free Town stays independent and guarantees Harelport.
- **Heed the Call:** town watch, red-brick bastions, coastal batteries and Watch Every Horizon.

The capstone is So... Are You Ready?. The subject routes are decided by event, so the overlord can refuse.

**Noxus Trifarix system (added 8 December 2026, statically checked and simulated, not yet tested in game):** Noxus now has its own focus tree (see below) and its own national mechanic. Three principle spirits, the Might of the Noxkri (Darius), the Vision of the Noxidi (Swain) and the Guile of the Noxtali (the Faceless), each track a 0–100 score that starts at 25. Each has four tiers, changing at 40, 65 and 90. A fourth spirit reflects the balance between them: The Three Pillars of Strength, Empire of Iron, Empire of Ambition, Empire of Shadows, A Fractured Trifarix or Noxus Ascendant. Scores rise through the decision category The Principles of Strength (50 PP, 90-day cooldown each), capitulations Noxus forces, one-time reform and research milestones, diplomacy, and completed espionage. They fall through capitulation, political crises, captured operatives and neglect (−5 a month after 180 days without investment). If Noxus stops being led under the `noxianTrifarix` ideology, the council is treated as abolished: the scores freeze, and the decisions and balance spirit disappear until it returns. Files: `common/ideas/NOX_trifarix_ideas.txt`, `common/scripted_effects/NOX_trifarix_effects.txt`, `common/scripted_triggers/NOX_trifarix_triggers.txt`, `common/on_actions/NOX_trifarix_on_actions.txt`, `common/decisions/NOX_trifarix_decisions.txt`, `common/decisions/categories/NOX_trifarix_categories.txt`, `common/scripted_localisation/NOX_trifarix_scripted_loc.txt`, `interface/ideas-NOX_trifarix.gfx`, `localisation/english/NOX_trifarix_ideas_l_english.yml`; art in `gfx/interface/ideas/noxus-ideas/` (git-tracked through a narrow `.gitignore` exception).

**Noxus focus tree (added 8 December 2026, statically checked, not yet tested in game):** `common/national_focus/NOX_noxus_focus.txt`, 84 original focuses with no shared generic branches. Five roots. *Ignite the War Machine* (13, economy): Ironspike/Delverhold ore, Rokrund saltpetre and the Black Powder Plot, Warmason roads, Zaunite chemtech, routes around Piltover, a research slot and factories. *Expand the Warbands* (14, army and air): legion/warhost/warband doctrine, the Warmason Corps, warband chieftains, siege engines, the Arcane Fist, the Xamari Redblades, the First Legion (Kled), and the Drakkengate air branch. *A New Ascension* (politics): Convene the Trifarix, then Might (Darius, the Reckoner arenas, the Trifarian Legion, drakehounds, basilisk riders, Kled, Sion), Vision (the Audience Chamber, the ravens, stewards, Citizenship Through Service, Noxtoraa, Hvardis, a second research slot) and Guile (the Faceless seat, the Du Couteau, and the Black Rose question resolved by an exclusive Purge or Bargain, followed by the Crimson Circle or Expose the Cabal, the Silken Danse and the Unseen Hand). *The Great Houses* (Darkwill loyalists, Medarda, Tewain's minotaur clans). *After Dalu Bay* (navy: Immortal Harbor, Basilich, the Leviathan, the Admiralty, the Ionian Crossing). Focus on Unity (needs the Trifarian Legion, Provincial Stewards and the Black Rose Question) swaps New Ascension for Noxian Strength. It opens Noxus Will Rise, the Noxian Federation, war goals on ION, DEM, WIN, BLG and SHU (Shurima only while it is at war or below 40% stability), The City of Progress, and the capstone Remembered Forever. Spirits are in `common/ideas/NOX_focus_ideas.txt`. Find a Suitable General and Political Favors are in `common/decisions/NOX_focus_decisions.txt`, and the localisation is in `localisation/english/focus_NOX_noxus_l_english.yml`. Focuses with a `NOX_ms_*` tooltip are paid through the Trifarix monthly milestones, which now accept the NOX focus or the old generic one. All icons are vanilla sprites, plus Runeterra's `GFX_DEM_attack_noxus`.

**Additions:**
- **Empty chair:** Mudtown starts with no Mayor. A placeholder leader, `MUD_empty_chair` ("The Empty Chair", using the unknown-leader portrait), holds office, and the No Oversight spirit (`MUD_no_oversight`) gives −25% political power gain, −5% stability and −5% war support. The candidates are no longer recruited in history; whichever one wins the election is recruited and promoted, and the election also retires the Empty Chair and removes No Oversight.
- **Opening events:** 30 days after startup, events `MUD_mudtown.100`–`.103` run the mayoral election (Quintero, Carbajal or Montoya), then decide who holds the docks, how the parlours are policed and where the Nirpooti harvest goes.
- **Starting spirits:** Mudtown begins with Rampant Gambling (debuff) and Wild Nirpooti Beds (weak buff). The gambling line upgrades Rampant → Licensed Parlours → The House Always Wins. The Nirpooti line upgrades Wild Beds → Groves → Well-Fed → Nirpooti for the North (a new focus, so the tree now has 29).
- **AI allegiance:** the AI elects Carbajal or Montoya 50/50. That sets `MUD_leans_piltover` or `MUD_leans_bilgewater`, and the focus AI follows the flag. AI overlords always accept an AI Mudtown's request. Files: `common/ideas/MUD_mudtown_ideas.txt`, `events/MUD_mudtown_events.txt` (namespace `MUD_mudtown`), `interface/ideas-MUD_mudtown_customicons.gfx`, `localisation/english/focus_MUD_mudtown_l_english.yml` and `MUD_mudtown_l_english.yml`. Focus icons and spirit art are existing vanilla or mod sprites used as placeholders.

---

## 2. Localization & Trait Index

### 2.1 Nazumah Localization

**File Location:** `localisation/english/focus_NAZ_nazumah_l_english.yml`

#### Traits:
- **Great Hunter:** Elite warrior tradition
- **Father of the Empire:** Leadership trait
- **Pride of Nazumah:** National identity trait

#### Ideas:
- **Improved Warrior Guild:** Enhanced warrior organization
- **Foundation of Armed Forces:** Military establishment

#### Localization Themes:
- Cultural identity and survival
- Elite warrior tradition
- Hunter culture and national pride

#### Ideas:
- `NAZ_improved_warrior_tradition_idea`
- `NAZ_foundation_of_armed_forces`
- `NAZ_state_bank_idea`
- `NAZ_improved_irregulars_idea`
- `NAZ_our_finest_idea`
- `NAZ_our_strength_fighting_idea` / `NAZ_our_strength_production_idea` / `NAZ_our_strength_research_idea`
- `NAZ_rallying_the_people_idea`
- `NAZ_jagged_alliance_idea`
- `NAZ_volunteers_idea`
- `NAZ_rightfully_ours_idea`
- `NAZ_education_idea`

### 2.2 Shurima Localization

**File Locations:**
- `localisation/english/focus_SHU_shurima_l_english.yml`
- `localisation/english/SHU_countries_l_english.yml`
- `localisation/english/SHU_parties_l_english.yml`

#### Key Localization:
- **Fate of the Crystal Scar:** Major narrative focus
- Supporting localization lines for SHU-specific focuses and events
- Additional narrative ties to Shurima's rise and ancient memory
- Extensive country name variations by ideology
- Party system with multiple subfactions:
  - Solari, Lunari, Noxian Trifarix, Chem Barons, Ascended Council, Hunters, Raiders, etc.
- Dynamic faction naming system

### 2.3 Shared Localization

**File Location:** `localisation/english/focus_SHU_XER_l_english.yml`

Shared focuses between Shurima and Xerath paths.

---

## 3. Icon & GFX Definitions

### 3.1 Standard SpriteType Pattern

**Location:** `interface/focus-*_customicons.gfx` files

#### Standard Icon Definition:
```hoi4
SpriteType = { 
    name = "GFX_focus_[FACTION]_[FOCUS_NAME]"
    texturefile = "gfx/interface/goals/[FACTION]/[ICON_FILE].dds"
}
```

#### Shine Variant Pattern:
```hoi4
SpriteType = {
    name = "GFX_focus_[FACTION]_[FOCUS_NAME]_shine"
    texturefile = "gfx/interface/goals/[FACTION]/[ICON_FILE].dds"
    effectFile = "gfx/FX/buttonstate.lua"
    animation = {
        animationmaskfile = "gfx/interface/goals/[FACTION]/[ICON_FILE].dds"
        animationtexturefile = "gfx/interface/goals/shine_overlay.dds"
        animationrotation = -90.0
        animationlooping = no
        animationtime = 0.75
        animationdelay = 0
        animationblendmode = "add"
        animationtype = "scrolling"
        animationrotationoffset = { x = 0.0 y = 0.0 }
        animationtexturescale = { x = 1.0 y = 1.0 }
    }
    # Second animation with rotation = 90.0
    legacy_lazy_load = no
}
```

### 3.2 Icon Files by Faction

**Nazumah Icons:** `interface/focus-NAZ_customicons.gfx`
- `GFX_focus_NAZ_Big_Game`
- `GFX_focus_NAZ_national_pride`
- `GFX_focus_NAZ_tribal_traditions`
- `GFX_focus_NAZ_invite_nearby_settlers`
- `GFX_focus_NAZ_City_On_Water`
- `NAZ_Big_Game_Big_Guns`

**Shurima Icons:** `interface/focus-SHU_customicons.gfx`
- `GFX_focus_SHU_we_remember_shurima`
- `GFX_focus_deep_pockets` (with shine variant)
- Multiple generic and custom icons

**Xerath Icons:** `interface/focus-XER_customicons.gfx`
- Custom Xerath-specific focus icons

**Targon Icons:** `interface/focus-TAR_customicons.gfx`
- Targon-specific focus icons

**Aurma Icons:** `interface/focus-AUR_customicons.gfx`
- Maritime and naval-themed icons

**Generic Icons:** `interface/focus-generic_customicons.gfx`
- Reusable generic focus icons
- `interface/focus-generic_customicons_with_shine.gfx` for shine variants

### 3.3 Icon Organization

Icons are organized by faction in:
- `gfx/interface/goals/[FACTION]/` directories
- Standardized naming: `GFX_focus_[FACTION]_[NAME].dds`
- Shine variants use same texturefile with animation overlay

### 3.4 Example Icons

**Notable Icon References:**
- `SHU_fate_of_crystal_scar` - Major Shurima narrative focus icon
- `NAZ_pact_of_shurima` - Generic reference icon (reusable across contexts)

---

## 4. Lore Logic & Faction Differences

### 4.1 Shurima Politics

#### Core Tensions:
1. **Slavery:** 
   - Azir: Reformed vision, opposes slavery
   - Xerath: Pragmatic tool, uses when useful
   - Renekton: Doesn't care, focused on warfare

2. **Divine Authority:**
   - Azir: Legitimate imperial order, structured state
   - Xerath: Power for its own sake, manipulation
   - Renekton: Rejects all authority, trauma-driven

3. **Supply Chains:**
   - Azir: Organized imperial supply systems
   - Xerath: Arcane-powered logistics
   - Renekton: Decentralized, survival-based

4. **Ancient Hierarchy:**
   - Azir: Restores and respects ancient order
   - Xerath: Subverts for personal power
   - Renekton: Destroys hierarchy through violence

### 4.2 Warfare Philosophies

**Azir:**
- Organized imperial armies
- Structured military doctrine
- Emphasis on discipline and order

**Xerath:**
- Arcane devastation
- Shock warfare with magical weapons
- Cunning over brute force

**Renekton:**
- Brute force and rage
- Decentralized carnage
- Reactive, trauma-driven tactics
- Reactive violence driven by trauma
- Distrust of all authority
- Instability and rage-driven mobilization

### 4.3 Noxus Relations

**Noxian Philosophy:**
- Accepts slavery if useful; rejects if inefficient
- Values strength, conquest, useful alliances
- Might ally with Xerath for opportunity but watches closely
- Tolerates raiders as long as they serve state goals
- Incorporates raiders into legions if they prove strength

**Noxian-Xerath Dynamics:**
- Temporary alliance possible
- Xerath plans eventual betrayal
- Noxus aware of Xerath's untrustworthiness
- Colonial investments and pacts

**Noxian-Raider Relations:**
- Integration vs suppression options
- Raiders can become regular army units
- Strength-based meritocracy

---

## 5. Scenario Possibilities

### 5.1 Xerath-Noxus Alliance

**Setup:**
- Xerath forms temporary alliance with Noxus
- Gains leverage against Azir
- Plans eventual betrayal

**Mechanics:**
- `XER_foreign_interference` → `XER_noxian_coalition` → `XER_colonial_investments`
- `XER_noxian_suppression` for betrayal scenario
- Colonial identity vs Shuriman identity conflict

### 5.2 Renekton-Xerath Cooperation

**Setup:**
- Initial cooperation against common enemies (defeating Nasus, reclaiming Shurima)
- Unstable alliance with constant power struggles
- Renekton may betray mid-war due to paranoia
- Possible temporary cooperation with Noxian Coalition

**Mechanics:**
- `XER_temporary_alliance` → `XER_power_play`
- Mutually exclusive conquest paths
- Blood Pact vs Power Pact branches
- Betrayal events planned
- Mid-war betrayal scenario: Renekton turns on Xerath due to paranoia

**Renekton's Perspective:**
- Rage-driven mobilization
- Unstable alliances that serve immediate purpose
- Fragile truces that break once goals are achieved
- Reactive warfare and distorted heroism

### 5.3 Nazumah Third Power

**Setup:**
- Nazumah rises as independent power
- Exploits chaos between Shurima factions
- Can align with Azir, oppose Shurima, or remain neutral

**Mechanics:**
- `NAZ_Friend_or_Foe` decision point
- Multiple alliance paths
- Independence declaration option
- Territorial expansion focuses

### 5.4 Targon Intervention

**Setup:**
- Solari or Lunari disputes
- Pantheon's warrior resurgence
- Cosmic branches involving Bard or celestial intervention

**Mechanics:**
- `TAR_our_leader` determines intervention type
- Reform path for reconciliation
- Purity path for Solari dominance
- Rejectors path for Lunari return

### 5.5 Multi-Faction Dynamic

**League-Style Conflict:**
- Azir rebuilds Shurima with reformed vision
- Xerath schemes for power, seeks outside leverage
- Renekton destabilizes through reactive violence and rage
- Noxus opportunistically invades, watches for opportunities
- Nazumah rises as third power exploiting chaos
- Targon intervenes in Shurima's crisis via Solari or Lunari disputes

**Complex Interactions:**
- Multiple temporary alliances
- Betrayal scenarios (Xerath-Noxus, Renekton-Xerath)
- Power struggles between all factions
- Regional conflicts with shifting allegiances
- Renekton's instability causing mid-war betrayals
- Nazumah's diplomatic navigation between major powers

---

## 6. Export & Technical Notes

### 6.1 3D Asset Export Workflow

**Location:** `NOTES and USEFUL CODE LINES.txt`

#### Azir Soldier Export Process:
1. **Blender Import:**
   - Import `.glb` file
   - Material assignment before PDX Mesh export
   - Quaternion view mode required before export

2. **Material Workflow:**
   - Using SUVA material workflow
   - Material assignment critical before export

3. **File Structure:**
```
/gfx/entities/
  - [TAG].gfx
  - [TAG].asset

/gfx/models/units/
  - [TAG]_infantry.mesh
  - [TAG]_infantry_diffuse.dds
  - [TAG]_infantry_normal.dds
  - [TAG]_infantry_spec.dds
```

### 6.2 Code Patterns

**Multi-Nation Triggers:**
```hoi4
every_country = {
    limit = {
        # CONDITIONS
        has_war = yes
        is_subject = no
        OR = {
            tag = GER
            tag = HUN
            tag = ROM
        }
    }
    # EFFECTS
    country_event = XXX
}
```

---

## 7. Speeches & Flavor Text

### 7.1 Shurima Rise Speeches

**Content:**
- Japanese versions calling for unity against invaders
- English poetic versions spoken as Azir
- Lines include calls for Rammus
- Declarations against false prophets
- Shouts for reclaiming Shurima's destiny
- Unity against external threats
- Imperial restoration themes

**Themes:**
- Imperial restoration
- Ancient memory
- Unity against external threats
- Reclaiming Shurima's glory

### 7.2 Flavor Text Integration

- Event descriptions
- Focus descriptions
- Trait tooltips
- Decision descriptions
- Localization for all major factions

---

## 8. Implementation Status Summary

### 8.1 Complete Systems

✅ **Nazumah Focus Tree:** Substantially complete with 100+ focuses  
✅ **Shurima Focus Tree:** Complete with extensive branching  
✅ **GFX Icon System:** Standardized pattern established  
✅ **Localization Framework:** Extensive coverage for major factions  
✅ **Lore Foundation:** Comprehensive political and military logic documented  

### 8.2 Partially Complete

⚠️ **Xerath Focus Tree:** Structure complete, many focuses need completion rewards  
⚠️ **Targon Focus Tree:** 55-focus completion pass implemented 8 Dec 2026 (bugs, restored hooks, settlements, postwar); needs an in-game, AI and multiplayer pass  
⚠️ **Freljord Trees (AVA, WIN, FRO, URS):** 125 focuses with real rewards, 39 event chains, cross-country exchanges and decisions from the v2 handoff (1 Dec 2026); focus icons, event art and in-game testing outstanding  
⚠️ **Event Integration:** Events planned but not fully implemented  
⚠️ **Shared Focuses:** `SHU_XER_shared.txt` exists but needs expansion  
⚠️ **Land Doctrines (1 Dec 2026):** Vanilla land grand doctrines/subdoctrines are disabled (empty overrides in `common/doctrines/`, land folder hidden). Land doctrines are now a research tab, following Old World Blues' layout: `rt_land_doctrine_folder` with five mutually exclusive 14-tech trees in `common/technologies/rt_land_doctrine.txt`: Elite Army, Grand Army, Hextech Warfare, Arcane Cadres and Void Swarm (VOI only). Each tree has two exclusive branch choices. Research uses normal slots plus a 25 army XP boost. The AI tree comes from startup flags (`common/on_actions/rt_land_doctrine_on_actions.txt`). Army spirits, the doctrine AI strategy and the doctrine achievement were remapped to the new techs. Icons are placeholders using vanilla doctrine art. Naval and air still use vanilla doctrines. Needs an in-game check of the tab layout, balance and AI research.  
⚠️ **Creature Research (9 Dec 2026):** The Beasts & Creatures research page now has five lanes: Animal Husbandry, Mounted Warfare, Armored War Beasts, Monstrous Creatures and Magical Creatures. It has 36 new technologies, 19 creature equipment models and 9 battalions/companies, which fill the roles of trucks, armoured cars, motorised and mechanised infantry, and tanks. Brackern (Ixtal) and Spirit Beasts (Ionia) are restricted. The existing Mounted Practice and Void Hybridization nodes are unchanged. See [Runeterra Creature Research](<documentation/Runeterra Creature Research.md>). Static check passes; in-game display, balance, AI and multiplayer are untested.  

### 8.3 Planned/Incomplete

❌ **Renekton Focus Tree:** Designed but not yet implemented (may be integrated into Xerath tree)  
❌ **Cosmic/Celestial Branches:** Planned for Targon (Bard, celestial intervention) but not implemented  
❌ **Betrayal Event Chains:** Designed but not scripted (Renekton-Xerath, Xerath-Noxus)  
❌ **Noxian Focus Tree:** Referenced but not created  
❌ **Full Event Integration:** Many focuses reference events that need creation  
❌ **General Unscripted Events:** Nazumah "Happenings" (Our Path/Theirs Path, Together/On Our Own) need implementation  
❌ **Kayle Path:** Referenced for Targon but not implemented  

---

## 9. Technical Architecture

### 9.1 File Organization

**Focus Trees:**
- `common/national_focus/[faction]_focus.txt`

**Localization:**
- `localisation/english/focus_[TAG]_[faction]_l_english.yml`
- `localisation/english/events_[TAG]_[faction]_l_english.yml`
- `localisation/english/SHU_countries_l_english.yml`
- `localisation/english/SHU_parties_l_english.yml`

**GFX Icons:**
- `interface/focus-[TAG]_customicons.gfx`
- `gfx/interface/goals/[TAG]/[icon].dds`

**Events:**
- `events/[Faction]_events.txt`

**Ideas:**
- `common/ideas/[faction]_ideas.txt`

**Characters:**
- `common/characters/[TAG]_characters.txt`

**Traits:**
- `common/country_leader/[Faction]_Traits.txt`

### 9.2 Code Standards

**Focus Naming:**
- `[TAG]_[focus_name]` (e.g., `NAZ_national_pride`)

**Icon Naming:**
- `GFX_focus_[TAG]_[focus_name]` or `GFX_[TAG]_[focus_name]`

**Event Naming:**
- `[faction].[number]` (e.g., `shurima.1`, `xerath.2`)

**Idea Naming:**
- `[TAG]_[idea_name]_idea`

---

## 10. Recommendations for Next Steps

### 10.1 Priority 1: Complete Core Systems

1. **Complete Xerath Focus Tree:**
   - Fill in placeholder completion rewards
   - Implement event triggers
   - Balance AI will_do factors

2. **Implement Event Chains:**
   - Create events referenced in focuses
   - Betrayal scenarios
   - Alliance formation events

3. **Renekton Focus Tree:**
   - Create separate focus tree or integrate into Xerath tree
   - Implement rage-driven mechanics
   - Betrayal scenarios

### 10.2 Priority 2: Expand Content

1. **Shared Focuses:**
   - Expand `SHU_XER_shared.txt`
   - Create shared focuses for other faction pairs

2. **Targon Branches:**
   - Play-test the unified tree, all five routes and the Eclipse
   - Deferred celestial and coalition branches, once designed

3. **Noxian Content:**
   - Create Noxian focus tree
   - Implement raider integration mechanics
   - Colonial management system

### 10.3 Priority 3: Polish & Balance

1. **Localization:**
   - Complete all focus descriptions
   - Add flavor text for events
   - Tooltip descriptions

2. **GFX:**
   - Create missing icons
   - Add shine variants where appropriate
   - Ensure consistency

3. **Balance:**
   - Test focus tree paths
   - Balance AI decision-making
   - Balance rewards

---

## 11. Summary of Entire Content

This unified document covers:

- ✅ **All major focus-tree material:** Nazumah, Xerath, Renekton (planned), Targon
- ✅ **All known localization and traits:** Nazumah, Shurima, and shared localization
- ✅ **All SpriteType/GFX formatting standards:** Standard patterns with shine variants
- ✅ **All lore foundations:** Political, military, and narrative design for Shurima's conflicts
- ✅ **All scenario logic:** Multi-faction dynamics, betrayals, alliances
- ✅ **All asset-export technical notes:** 3D model workflow and code patterns
- ✅ **All Shurima Rise speeches and flavor writing:** Japanese and English versions

**Everything relevant to HOI4 Runeterra modding is contained in this document.**

---

## 12. Conclusion

This mod represents a substantial conversion of League of Legends' Runeterra universe into Hearts of Iron IV, with particular depth in the Shuriman region. The work demonstrates:

- **Comprehensive Focus Tree Design:** Multiple factions with extensive branching paths
- **Rich Lore Integration:** Political, military, and cultural differences well-documented
- **Technical Competence:** Proper GFX setup, localization framework, code organization
- **Ambitious Scope:** Complex multi-faction dynamics with betrayal and alliance scenarios

**Current State:** The mod has a solid foundation with Nazumah and Shurima focus trees substantially complete. Xerath and Targon trees have good structure but need completion. The lore foundation is excellent and provides clear direction for future implementation.

**Next Phase:** Focus on completing Xerath tree, implementing event chains, creating Renekton content, and adding general unscripted events (Nazumah "Happenings") to realize the full vision of Shurima's complex political landscape.

**Document Status:** Historical design and progress reference. Follow [Planner.md](Planner.md) for current planning constraints and verify completion against current code and runtime evidence.

---

**Document End**

