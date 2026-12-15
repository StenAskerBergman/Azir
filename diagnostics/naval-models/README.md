# Naval model survey · 13 December 2026

[Preview sheet](ships.png) from the installed League client under E:/Riot Games/League of Legends/Game/DATA/FINAL. These are inspection views of original mesh data, each scaled to fit. Lighting, opacity and material effects are approximate. Descriptive names are provisional. No ships assigned to technology slots.

| View | Client archive | Mesh or material | Triangles | Observations |
|---|---|---|---:|---|
| 01 | Map12 | crepe.mapgeo / Crepe_Boat_01_MAT | 18,557 | Tug with cabin and anchor. Check reduction for fleet use. |
| 02 | Map12 | crepe.mapgeo / Crepe_Boat_03_MAT | 10,276 | Covered launch. Check reduction for fleet use. |
| 03 | Map12 | crepe.mapgeo / Crepe_Boat_04_MAT | 2,902 | Open wooden rowboat. |
| 04 | Map12 | crepe.mapgeo / Crepe_Boat_05_MAT | 5,148 | Small powered workboat. |
| 05 | Map22 | tft_thebridge_boat_a_mesh.scb | 469 | Covered cabin. |
| 06 | Map22 | tft_thebridge_boat_b_mesh.scb | 352 | Open boat with flags. |
| 07 | Map22 | tft_thebridge_boat_c_mesh.scb | 348 | Canopy and portholes. |
| 08 | Map12 | bw_boat.skn | 560 | Wooden boat. |
| 09 | TFTSet7 | tft9_gangplank_bigship.skn | 4,134 | Matches the archived TFT 9.5 mesh byte for byte. SCB version also present. |
| 10 | Map12 | bw_vship.skn | 4,134 | Same silhouette as 09, different sail material. Count once for planning. |
| 11 | DATA | bw_ship.scb | 988 | Distinct single mast. Provisional texture from bw_vship. |
| 12 | Map22 | level1_7yanniversary_boat_mesh.skn | 3,504 | Mascot boat with detached detail. Poor Prime fit. |

Map12 and Map22 live in Maps/Shipping. The first four are separate material groups in data/maps/mapgeometry/map12/crepe.mapgeo. Their textures are under assets/maps/kitpieces/howling_abyss/crepe/textures. The three TFT boats are under assets/maps/particles/tft/set13_thebridge. The Big Ship uses tft9_gangplank_ship.tex. Its [archived mesh directory](https://raw.communitydragon.org/13.20/game/assets/characters/tft9_gangplank/skins/skinnone/particles/) and local SKN have SHA-256 6391E25A0484936AE66A993BC492AA283EACA0B801CC5E5DA5E77C421DAEE28D for the matching file.

## Scope and limits

The survey matched [CommunityDragon game paths](https://github.com/CommunityDragon/Data) to installed WAD entries, decoded selected SKN, SCB and MAPGEO geometry and projected textured triangles. [Bridge of Progress](https://wiki.leagueoflegends.com/en-us/Bridge_of_Progress) used the internal name Crepe. No scene animation, game conversion, distribution clearance or native HOI4 test is implied.

Sailing in Runeterra A and B appear as deck or hull pieces. The Bridge also contains a split scenic vessel. Set 15 Nocturne and Crew Ship do not resemble seagoing vessels. Lunar Revel, Night Market, Dragon Resort and Soul Fighter contain other small props. Unnamed geometry and older patches may hold additional candidates.

No confirmed Noxian ironclad, Leviathan, Syren or industrial capital ship in this sample. Vanilla fallback files verified under the installed HOI4 gfx/models/units/ships folder include generic_freighter.mesh, generic_destroyer.mesh, generic_light_cruiser.mesh, generic_heavy_cruiser.mesh, generic_battleship.mesh and generic_super_heavy_battleship.mesh. Check visual era and entity compatibility before assigning any.
