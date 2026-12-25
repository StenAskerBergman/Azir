# Advanced vehicle research layout review

Preview only. The live mod, starting grants and playset are unchanged. Open [the proposal](proposal.html) to compare access levels, or [the current reconstruction](../layout-review/review.html) to see the starting layout.

## Riders

Retain the 21 studies, including the two conditional regional branches. The 70-pixel grid runs left to right. The Advanced panel is 840 pixels wide. The layout uses the active Infantry accents and Riders artwork, with approximate text and connectors. The two empty or sparse mounted rows remain reserved. Where space is tight, captions are shortened. The proposal adds nine nodes, including two preparation studies. Existing art stands in for Fuel Depots and Motor Workshops.

- Intermediate prepares storage and delivery. Keep animal logistics usable without access to oil.
- Advanced opens Motor Workshops after Fuel Depots. Allow both freight wagons and mechanical cycles, replacing their current mutual exclusion. Preserve the constabulary project condition and scout-car DLC condition. The road vehicle branch feeds reconnaissance and a later carrier. Freight workshops also lead to light siege engines. Retain the armour prerequisites, the design and the fixed-model fallback. Make those prerequisites reachable before replacing any existing research route.
- Sophisticated adds the carrier and final logistics improvements. Unique retains conditional regional content. Nothing in pairs 32–36 is assumed approved.

## Tech Levels

The left and right groups retain the same 13 domains. Industry and Construction already have an Advanced record. The other eleven cyan cells are possible rewards. Implement Vehicles first. Each domain can be granted independently. Keep the existing internal suffixes tribal, settler and scientific, inserting advanced before scientific. Unique remains conditional content.

For a future country grant, check a country flag such as rt_vehicle_advanced_access in country scope and use a guarded set_technology effect to issue vehicles_tech_level_advanced. Check has_tech before granting. Process a starting flag on startup and run the same effect when an event or focus awards it later. Explicitly grant missing lower tiers where intended. Do not rely on a research arrow to award earlier levels. Check existing higher-level owners during migration. The reward gives permission to study, with normal technology costs and project requirements still in force. No initial recipients are proposed.

Use the visible rt_riders_folder and the existing fallout_tech_level_folder. Move the relevant studies or make the visible study the sole unlock owner. Retain save IDs and existing conditions. The inherited Vehicles, Infantry, Armour and Support folders are disabled. The current vehicle levels depend on blocked_tech_level. Flag grants alone would not display the hidden studies.

## Fuel and verification

Gold drops are review annotations. The prototype marks equipment affected by a shortage and does not compute daily fuel expenditure. Current source values are 0.5 for cycles, 0.3 for mechanical carriages and steam freight wagons, 0.8 for the first scout car, 2.4 for the mechanized family and +2 from the compact steam module. These are inputs to the engine. Check actual template composition, unit multipliers, supply delivery and activity before balancing.

The horse-drawn wagon currently inherits 1.2 fuel consumption from motorized_equipment. Separate animal and powered roles before relying on this setup. Check that trucks and bicycles cannot supply an incompatible powered formation, and that the supply network itself does not charge fuel for animal haulage. Verify fuel production from oil or imports, stockpiles and front-line distribution. Industry already has fuel gain and capacity modifiers. The depot concept need not duplicate those bonuses.

Test one country with access and one without. Confirm research remains available when fuel runs out, shortages affect machines and horse formations can still move, and that reloads never double-issue designs. Test with and without the relevant DLC. Native tests remain paused.

## Sources in the live checkout

- [Research windows](../../../interface/countrytechtreeview.gui) and [folder visibility](../../../common/technology_tags/00_technology.txt)
- [Existing level rewards](../../../common/technologies/owb_tech_tech_levels.txt), [startup grants](../../../common/on_actions/owb_research_990_on_actions.txt) and [vehicle research](../../../common/technologies/owb_tech_vehicle.txt)
- [Wagons and cycles](../../../common/units/equipment/motorized.txt), [vehicles](../../../common/units/equipment/owb_mot_eq.txt), [carriers](../../../common/units/equipment/mechanized.txt) and [steam engine](../../../common/units/equipment/modules/rt_compact_steam_engine.txt)
