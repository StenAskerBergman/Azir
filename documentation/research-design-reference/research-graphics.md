# OWB research graphics snapshot

Inventory of the Azir research interface captured on 5 December 2026, before Equine Technologies was retired. This snapshot covers the 19 OWB page layouts and their direct artwork. The live Piltover screenshot verifies Infantry rendering. Other page entries below are verified from their GUI and sprite bindings.

[Open the visual sample sheet](research-graphics-samples.html) to view the actual installed artwork by page. [Open the native Infantry screenshot](piltover-owb-infantry-990.png) to see how those pieces combine in game.

## Visual repertoire

- **Navigation.** Tab icon sheets include normal and selected frames. The bar supplies the viewport, arrow and scroll behavior. The land, naval and air doctrine variants reuse their matching tab artwork.
- **Page identity.** Background illustrations sit behind each page or doctrine lane. Infantry, Tech Levels and Reward Technologies share the Infantry background. Naval and Naval Modules share their background.
- **Tier panels.** Repeating bordered tiles distinguish columns and levels. They are shared textures, separate from the page illustrations.
- **Labels and fonts.** Page headers, branch names and tier labels are GUI widgets using localized text and bitmap fonts. They are not painted into the background.
- **Technology cards.** Separate art includes node or equipment icons, shared small and wide cards, state frames, connection lines, and the tooltip and detail windows. The native Infantry screenshot shows green researched cards and the Pipe Guns tooltip.
- **Equipment and designer artwork.** Research nodes can show equipment imagery. Production portraits, ship module icons and unit models have distinct bindings and are outside the page inventory below.

## Page inventory

| Page | Background texture file(s) | Tier tiles | Explicit folder nodes |
| --- | --- | ---: | ---: |
| Infantry | techtree_bg_infantry.dds | 4 | 76 |
| Support | techtree_bg_support.dds | 4 | 80 |
| Vehicles | techtree_bg_vehicles.dds | 4 | 45 |
| Robotics | techtree_bg_robotics.dds | 4 | 34 |
| Creatures | techtree_bg_creatures.dds | 4 | 66 |
| Land Doctrine | techtree_bg_doctrine_automated_warfare.dds, techtree_bg_doctrine_elite_army.dds, techtree_bg_doctrine_grand_army.dds, techtree_bg_doctrine_outsider_warfare.dds, techtree_bg_doctrine_terror_tactics.dds | 5 | 84 |
| Air | techtree_bg_air.dds | 4 | 44 |
| Naval | techtree_bg_naval.dds | 4 | 25 |
| Naval Modules | techtree_bg_naval.dds | 3 | 44 |
| Industry | techtree_bg_industry.dds | 4 | 84 |
| Engineering | techtree_bg_engineering.dds | 3 | 30 |
| Reward Technologies | techtree_bg_infantry.dds | 0 | 133 |
| Tech Levels | techtree_bg_infantry.dds | 3 | 39 |
| Artifacts | techtree_bg_implants.dds | 2 | 24 |
| Perks | techtree_bg_school.dds | 3 | 75 |
| Naval Doctrine | techtree_bg_doctrine_navy.dds | 1 | 23 |
| Air Doctrine | techtree_bg_doctrine_air_de.dds, techtree_bg_doctrine_air_ed.dds, techtree_bg_doctrine_air_pa.dds, strategic_destruction_bg.dds | 3 | 39 |
| Tribal | techtree_bg_tribal.dds | 1 | 40 |
| Equine Technologies | techtree_bg_horse_technology.dds | 0 | 27 |

The page bindings reference **16 distinct tab sheets, 23 background textures and 6 tier tile textures**, plus one shared window border. The technology column counts definitions with an explicit placement in each folder, including placements that may be restricted in play. It measures placements, not unique illustrations. The separate source verifier checks 1,005 technology icon bindings.

The bindings are in `interface/countrytechtreeview.gui`, `interface/owb_creature_research.gfx`, and `interface/owb_tech_levels.gfx`. The sample sheet includes each tab sheet, all directly bound backgrounds, and one shared set of tier and Infantry node samples.
