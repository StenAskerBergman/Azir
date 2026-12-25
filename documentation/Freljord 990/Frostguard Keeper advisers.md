# Frostguard Keeper advisers

The four Keepers are paid political appointments in Economic Policies. A fresh FRO start recruits them to the roster. The player chooses whom to appoint. Existing staff and the three available seats are unchanged.

| Candidate | Base PP | Effect | Availability |
|---|---:|---|---|
| Halla Ice-in-her-Soul | 100 | −7% supply consumption | From the start |
| Ralakka Split-Tongue | 75 | +5% stability | From the start |
| Olar Stonefist | 25 | +8% army defence | Until The Eye in the Abyss |
| Sigvar Half-Quiver | 75 | +10% division recovery rate | After The Eye in the Abyss |

[Riot's story](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/) supplies the people and expedition. The advisory duties, bonuses and prices are game adaptations. The existing report in fro_freljord.2 establishes Olar's loss and Sigvar's return with Halla. Its immediate effect retires Olar before either choice. Sigvar needs a separate appointment. The AI skips the temporary hire.

The portrait references include the Halla review master, Eyes in the Abyss, The Draklorn and LoR artwork 04FR006 and 03FR009. The review masters and previews are in E:/Local Repo/Runeterra-diagnostics/rt-politics-five/Halla-review. The game uses the 156×210 and 60×68 DDS files in gfx/interface/ideas/FRO_keepers.

Static checks covered recruitment, eligibility, event ordering, localisation, traits, sprite paths and dimensions. For a native check, start fresh as FRO, inspect the three opening choices and Sigvar's focus requirement, hire Olar, complete The Eye in the Abyss and check that Olar's seat and bonus clear and Sigvar can be hired.
