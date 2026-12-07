# Runeterra doctrine native verification

Static build record, 2 December 2026. `python -B tools/validate_rt_doctrine_expansion.py` passes for ten research pages, eleven army roots, Void routes, themed art, ranged armories, True Ice and creature rewards. The repository-only validator reports 263 findings. Installed Runeterra and Quarior English files supply 262 of those keys. The remaining inherited finding is a Demacian focus without a completion reward. Native rendering, research, AI, save/reload and multiplayer remain unverified.

## User-run checks

The doctrine page is **Research → Army Methods**; Arcane Magic, Chemical Arts, Hextech, Robotics, and Beasts & Creatures are separate research tabs. Use `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country TAG -Preview` before any launch; the launch script uses the active launcher playset. Run the actual game manually. Check the same questions in a base-game-only playset and, if available, playsets with Arms Against Tyranny, No Compromise No Surrender, and both. The Runeterra research nodes do not contain `has_dlc` gates; DLC parity remains a native check.

## Air Combat and magic page test added 2 December 2026

Previewed fresh launch arguments for PLT, IXT, ZAU, DEM, VOI, GES and FRO with `-Mode Fresh -Country TAG -Preview`. Use a fresh game for startup access. Existing save files can already contain aircraft designs predating this update.

1. With the Runeterra/Quarior/Azir playset active and the game closed, run `pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country PLT`. Inspect the two rows in Research. Air Combat should show the researched Skycruiser. Start a production line with the custom design and confirm that the country started with no wing or stockpile.
2. Restart as VOI. The early fighter designs should be absent and Ground Air Defence available. Check both Icathian openings. Embrace should admit Void Swarm. Resist should leave it unavailable and keep normal doctrine choices and the Resistance Hybridization route available at their intended gates. If a campaign can reach the civil-war split after researching Void Swarm, check that the Resistance side has no inherited Void doctrine.
3. As IXT, open Arcane Magic and complete the existing Elemental Engineering requirements. Follow Quarry Crews at the Front into Pact of the Upper Canopy and choose one drake. Reopen Air Combat and Earned Powers, then verify the matching design, roost and ability to start producing replacements. Save and reload, verify the chosen route persists, then deploy a wing when enough equipment exists.
4. As PLT and ZAU, complete the corresponding workshop research and the Field Trials focus. Verify the distinct equipment and production requirements. DEM can instead earn Swiftwing Flight through Silverwing Bonding.
5. As GES, research Sling Drills. Produce the matching kit and attach a Slinger Company to a division. Powder Armories should be open to BLG, PLT and ZAU. As FRO, pursue the harvest route and issue the once-only True Ice armaments. Test that the Mythic record updates, the 24 arms can equip a company, and Production has no matching line.
6. Repeat PLT and VOI with By Blood Alone enabled and disabled. Check the independent doctrine pages with Arms Against Tyranny and No Compromise, No Surrender combinations as available. Capture `error.log` if a tab, reward, sprite or equipment type fails.

| Country/route | Expected page and choice |
| --- | --- |
| GES, GWS, JGL | Thirteen Army Methods columns render: eleven army methods, Elite Guard, and operational schools. Irregular Warfare is visible; Void Swarm is hidden. AI preference favors Irregular. SHK keeps its existing preference. |
| PLT | Hextech Deployment appears on Hextech; Robotic Technology appears on Robotics. Chemtech and Shimmer remain hidden on Chemical Arts. Robotic research modifies existing support forces and field work, without creating robot battalions. The startup effect grants airship knowledge and production flags, but airship equipment and the air page are not implemented yet; inherited generic aircraft tech is still present. No wing is granted by that effect. |
| ZAU | Chemtech and Shimmer appear on Chemical Arts; Hextech and Robotic pairs remain hidden on their pages. Their research modifies existing units and supply costs, without creating new equipment. |
| VOI before either route | Void Swarm and Void Hybridization are hidden. The AI should wait to select a root until the Embrace or Resist focus resolves. |
| VOI after Embrace the Void | Void Swarm appears. Void Storm and Void Onslaught are mutually exclusive second branches. Void Hybridization is hidden. |
| VOI after Resist the Void, and its Resistance civil-war side | Void Swarm is hidden unless an older save already researched its root. Void Hybridization appears on Beasts & Creatures, while the Void-aligned side cannot research it. |
| Any ordinary country | Eleven army roots are mutually exclusive. Arcane Magic can coexist with one army root. Elite Guard remains on Army Methods, Mounted Maneuvers on Beasts & Creatures. Operational Schools are selectable after an army root and are mutually exclusive with each other. |

Inspect League ability, passive and item icons at native size, long localization, branch connectors, panel cropping and horizontal scrolling. Save and reload after choosing a root and a specialization; the choices and selector visibility should persist. Compare actual tooltips and unit statistics with [the original effects](Runeterra%20Doctrine%20Effect%20Inventory.md) and [the expansion effects](Runeterra%20Doctrine%20Expansion%20Effect%20Inventory.md). Run a two-player test after the single-player page and progression checks pass.

The 990 equipment restructuring, recruitable robot/hybrid forces, native balance and artwork redistribution review are separate work. The currently implemented capability tracks are research modifiers on existing force categories.
