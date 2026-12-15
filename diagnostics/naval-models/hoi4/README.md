# HOI4 ship models and naval research

13 December 2026 · Installed Operation Postern 1.20.2.0.25c1 · Design review only

[Open the offline comparison gallery](gallery.html) or [look up the exact model paths](inventory.csv). Select **Pick** on several ships, then **Compare**. The gallery also includes the [earlier League and TFT survey](../README.md) with L-prefixed numbers.

## Installed artwork

| Sheet | Reference numbers | What to look for |
|---|---|---|
| [Shortlist](shortlist.png) | Nine selections | Industrial hulls, working vessels and one unusual silhouette |
| [Small ships and support](small.png) | 01–14 | 02 and 03 show the freighter at two detail levels. Compare the cranes on 04 and 10. |
| [Cruisers](cruisers.png) | 15–35 | 32 has an uncluttered outline with two tall masts. |
| [Capital ships](capital.png) | 36–58 | 39, 40 and 51 show three very different industrial profiles. |
| [Carriers](carriers.png) | 59–69 | 60 is a visual reference for a floating platform. Its flight deck would need reconsideration. |
| [Submersibles](submersibles.png) | 70–87 | Included for completeness. No corresponding ordinary OWB hull line. |
| [Archive](archive.png) | 88–96 | 88–95 lack matching ship mesh paths in the graphics definitions. 95 duplicates 28 byte for byte. 96 is an alternate Nelson stored under tanks/ships. |

The installation contains 99 mesh files in ships directories across the game, integrated DLC and DLC. Three are formation, convoy and combat placeholders. Of the 96 remaining entries, 87 have matching mesh paths in graphics definitions. These are files, not a count of distinct classes or guaranteed selectable designs. The 87 break down into 18 core files, seven Battleships pack files, seven Heavy Cruisers pack files, nine Man the Guns, one Battle for the Bosporus, three Arms Against Tyranny, nine Götterdämmerung, three Seaplane Tenders and 30 Warships of the Pacific. The two older pack groups use the core installation directories and their own graphics definitions. The local Heavy Cruisers ZIP contains only a thumbnail.

The previews use installed geometry and diffuse textures, a fixed camera per angle and approximate shading. Ships are scaled independently to fit. Small helper shapes and detached position markers are omitted. No HOI4 water, animation or effects are simulated. Source paths are relative to the installed game directory. Check runtime availability and DLC requirements before binding a model. No original meshes or texture files are included in this report.

## Research findings

- [Vanilla page visibility](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/common/technology_tags/00_technology.txt#L167>) switches between the single naval page and the two Man the Guns pages. The [layout](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/interface/countrytechtreeview.gui#L1514>) gives hull families separate starting points. Transport moves to naval support with the designer. Counting folder placements before DLC and project conditions gives 32 on the single page, 38 on the hull page and 43 on the support page. The two extra single-page placements come from the support file.
- [Early carrier research](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/common/technologies/MTG_naval.txt#L1388>) unlocks two conversion designs before purpose-built hulls. A comparable Runeterra transition could let shipyards adapt merchant vessels before building dedicated steamships. Preserve a full traditional progression.
- [Starting designs](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/common/technologies/MTG_naval.txt#L1949>) include pre-dreadnoughts and coastal defence ships absent from regular research. [Germany](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/history/countries/GER - Germany.txt#L160>) and [Denmark](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/history/countries/DEN - Denmark.txt#L384>) illustrate grants. This separates inherited designs from shipyard knowledge. A physical named flagship still needs its own custody decision.
- [Support and repair projects](<E:/SteamLibrary/steamapps/common/Hearts of Iron IV/common/technologies/MTG_naval_Support.txt#L2334>) require No Compromise, No Surrender and a prior special project. A similar support branch could reward overseas operations without another capital ship tier. Core file presence alone does not grant these technologies.
- [Azir's pages](../../../common/technology_tags/00_technology.txt#L303) are both registered without a DLC condition. [Seafaring](../../../common/technologies/owb_tech_naval.txt#L66) requires Man the Guns. Its research paths connect all 23 ordinary ship projects. The [fittings root](../../../common/technologies/owb_tech_naval_modules.txt#L86) requires Seafaring and leads to all 44 fittings. No direct regular naval tier grants were found in local country history, events or effects. These are static access risks. Test both designer settings in a fresh campaign before drawing conclusions about playability.
- The [990 shipyard proposal](<../../../documentation/990 Shipyards and coastal watches.md>) already describes standard designs in both modes. Keep these plans separate from free ships, preserve the two Unique slots and verify navy research bonuses against the live categories.

No roster, technology, country grants or game files were changed.
