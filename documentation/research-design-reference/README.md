# Runeterra research designs before OWB integration

Captured from the Azir `main` checkout on 5 December 2026 before replacing its research navigation. The [research screen](source/interface/countrytechtreeview.gui) preserves the tab positions, node grids, labels and sprite references. The [folder registry](source/common/technology_tags/00_technology.txt) preserves the folder IDs and visibility rules. The source copies under this directory are documentation examples outside the game's load paths.

| Page | Design to preserve for later adaptation |
| --- | --- |
| Infantry | Common, Muster, Standard and Masterwork Arms across the campaign years, with separate workshop firearms and conventional mobility rows. |
| Army Methods | Alternative army organizations occupy distinct lanes with dedicated art. Elite Guard and operational schools add specializations. |
| Arcane Magic | Magic is independent of army method. Its lanes represent distinct traditions. |
| Chemical Arts | Chemtech and Shimmer have separate access rules. |
| Hextech | Workshop, deployment and precision research, with a separate Hexcore milestone. |
| Robotics | Machine support and maintenance form a distinct capability. |
| Beasts & Creatures | Mounted training and restricted creature integration occupy separate lanes. |
| Air Combat | Ground warning and defence are shared. Airships, drakes and Swiftwing use separate access routes. |
| Ranged Arms | Slings, bows and workshop firearms each unlock a support company and its matching equipment. |
| Mythic Arms & Relics | The True Ice path depends on harvesting and a scarce issue of equipment. |
| Earned Powers | Displays capabilities awarded by campaign progression, with no research reward of its own. |

The [page design record](../Runeterra%20Research%20Page%20Split%20-%20Proposal.md) describes the source artwork, access decisions and progression in more detail. The [screenshot from the normal Piltover launch](piltover-infantry-990.png) shows the Infantry page at the 990 start. The `source` directory includes the research and GFX definitions for the authored pages. GFX definitions reference the existing project artwork.

## 990 orders of battle

The [OOB backup](runeterra-990-oob-backup.zip) captures the active mod stack's country, general, and unit history by mod layer, including the current local Azir edits. It contains 957 source files, including 166 under `history/units`, with a SHA-256 manifest. Keeping the separate layers preserves same-path overrides and the country history references needed to identify each country's starting roster.

The integration keeps the 990 bookmark and replaces the inherited default unit roster. Retain the project's authored Runeterra materials and remove the six imported OWB materials. Trace production costs, fuel, generators, research requirements and UI filters before retiring those resource IDs.

## Integration status

The normal Azir checkout now contains the OWB research GUI, folder registration, technologies and their preview-supplied dependencies. The 990 campaign bookmark remains the entry point. OWB research dates and date conditions retain their offset from campaign start, with 2275 mapped to 990. The preview descriptor, comparison bookmark and test events are outside the live import. Existing Runeterra research definitions retain their IDs for country histories and scripted rewards while their former tabs are hidden.

The first material pass redirects OWB equipment, generator and research references to the existing host IDs. `water` uses `rubber`, `energy` uses `coal`, `metal` uses `steel`, `composites` uses `tungsten`, `circuitry` uses `aluminium`, and `advanced` uses `chromium`. These are mechanical substitutions pending equipment and economy design. The game retains its host fuel and energy resource settings.

The page verifier matched 19 layouts, 224 grids and 1,005 technology icons against the source. Initial common research access is derived from existing country history grants. Country OOBs that still use inherited battalions require separate migration checks, along with country access to higher tiers. Native tab visibility, production, template rewards and save/reload require a fresh 990 run in the normal playset.

Run `python -B tools/owb_research_ids.py --integrated` from Azir to check the normal playset's definitions and direct research unlocks. The 5 December pass resolved all 1,095 OWB technologies, 124 subunits, 321 equipment definitions and 108 modules, plus 248 equipment unlock entries, 87 subunit unlock entries, 117 module unlock entries and all 27 active research-granted OOBs and their battalion equipment. This checks IDs and references in the installed text files. It does not interpret country access or enact the unlocks.

OWB also provides 11 Science decisions that award individual technologies to countries below the usual research tier. These decisions, their research penalty and their labels are now in Azir. A source comparison verified all 22 translated dates and the original technology gates and rewards. The separate Fallout-country focuses and events that grant whole tiers still require Runeterra progression decisions.

Tribal remains visible for inspection in the normal 990 playset, and its 40 nodes retain their access technology requirement. On 5 December the author removed Equine Technologies from the live research interface and retired all 27 crossover technologies. The earlier artwork samples and the frozen OWB baseline preserve the reference.

On 5 December the Play Tester started fresh Piltover in the normal five-mod playset on HOI4 1.20.1. The native log reached the single-player start at 990.1.1.12. It caught an old `energy` trigger in the infantry tree. The source now uses `coal` in both AI conditions. A fresh launch is required to verify that repair. The `set_technology: Invalid tech` messages match PT-064 in total and source locations: 92 history warnings and 98 from the existing aircraft reset on startup. The open session can be used to inspect the tab row and Enforcers reward. Those manual observations are pending.

The author's subsequent screenshots verify the [OWB Infantry page and tab strip](piltover-owb-infantry-990.png) in 990, including researched Crowd Gear and a visible Pipe Guns unlock tooltip. [Recruit & Deploy](piltover-rioters-recruit-990.png) shows Rioters available alongside the existing Enforcer template, with one Rioters division entered in the training queue. The [designer](piltover-rioters-template-990.png) shows four battalions and a requirement of 100 Infantry Armour and 100 Infantry Equipment. The screenshots do not establish factory production of Crowd Control Gear, deployment, or individual navigation into the other pages.

A later author run confirmed Crowd Control Gear in production at 1.27 per week. The author's reported designer problem is that Enforcers do not appear in the battalion picker. Crowd Gear enables `heavy_infantry`, and all four existing Rioters slots use that same ID. The supplied picker screenshot shows an Infantry option, but does not indicate which slot was clicked. It remains to reproduce the picker from an empty slot in an existing Rioters column. The separate estimated cost and equipment warning are not evidence of the missing picker entry.

## Infantry Training adaptation decisions

The latest assignments and original icon previews are in the [Infantry Training review](infantry-training/Review.md). The [workflow](infantry-training/Workflow.md) explains how to rerun the review and apply an approved tier.

- **5 December 2026.** Warrior Training keeps its original name and description. The second Basic node is **Defensive Training**, with its existing defence bonus for all front-line units. Ionian militia are an example of how a country can teach defensive training. Militia Training is a lore note for future regional writing. [Noxian Invasion of Ionia](https://wiki.leagueoflegends.com/en-us/Universe%3ANoxian_Invasion_of_Ionia)
- **5 December 2026.** The third Basic node is **Formation Training**. The common name leaves room for different countries to teach formation movement in their own ways. Its existing front-line breakthrough bonus stays in place.
- **5 December 2026.** The second Intermediate node is **Basic Drills**. The author approved the plural name. Its description and army recovery effect stay in place.

The OOB trace found 629 ordinary infantry slots, the largest remaining use of inherited units, plus cavalry, artillery, conventional support and a smaller group of motorized and armoured slots. Several of the latter occur in special Demacian formation files, where the base unit can represent an authored character or creature. The next migration needs to preserve those formation roles and reconcile stocks and starting production with any changed battalion equipment family.
