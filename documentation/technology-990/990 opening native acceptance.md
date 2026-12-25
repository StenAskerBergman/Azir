# 990 research opening acceptance

15 December 2026 · Current local Azir with Workshop Runeterra · HOI4 1.20

PT REQUEST: Live Azir opening research and ship plan changes — HOI4 1.20 — One fresh 990 Noxus campaign on the checked main playset — Inspect Research → Ships and Production → Ships before unpausing, research one available successor, then reload the same compatible save — One session and one reload — 990 starting tech thread.

The Noxus start should know the first light, medium and heavy hulls, Nautics, both opening fittings studies and the first landing study. Production should list Coastal escort I, Fleet escort I and Capital ship I, with the three slots in the [ship design register](<990 ship designs.csv>). Verify the next researched hull gains one named standard. Save and reload, then confirm the new plan is still present in one copy. Check that the five lookout studies are reachable from Ships and that Ship Fittings remains available.

| Fresh country | Screen | Expected opening result |
|---|---|---|
| ION | Ships research and production | Nautics, two fittings studies, Coastal escort I and the first lookout study. |
| NIO | Ships research and production | Nautics, two fittings studies and Coastal escort I. No Ionian lookout or imperial landing study from this package. |
| BLG | Ships research | Second Naval tier. Nautics is available to research. The Noxian starting plans are absent. |
| PLT | Engineering, Air Combat and Production | The two Electronics roots are available. The Skycruiser design is complete and the long-range successor is visible. Generic aviation is closed. |
| ZAU | Engineering and Chemical Research | The two Electronics roots and Chemical Warfare are available. |
| HAR | Infantry and Ships research | Basic Infantry and Naval study are available. |
| MUD | Infantry research | Basic Infantry is available. The Naval grant is absent. |
| DEM | Industry research | Tools and Construction start at their authored levels. Economic Revitalization can award the next Tools tier. |

Use `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country TAG` for opening checks. Preview resolved every listed tag on the required Azir playset. Record startup, plan appearance, actual study completion and reload separately. The ship designer is part of the 1.20 base game.
