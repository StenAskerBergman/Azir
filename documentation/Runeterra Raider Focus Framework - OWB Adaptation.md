# Runeterra raider focus framework: OWB adaptation

Status: implementation brief, 2 December 2026. The author selected GES, GWS and JKL for the first implementation and directed us to preserve SHK. The 990 Prime campaign and existing authored country routes take priority.

## Reference and ownership

The reference image is `E:/Downloads/League Universe/hoi4 trees/Old World Blues/Screenshot 2024-01-13 142454.png`. It is **a focus tree**, not the OWB Research tab. Its implementation is the installed OWB `common/national_focus/Generic Raider Focus.txt` plus `Shared Raider Focus.txt`, with localization and ideas in `localisation/english/Generic_Raider/`. The structure is useful: a short origin spine, then a camp/territory branch and a people/industry/spoils branch that meet the faction's army and knowledge needs. Fallout's slavers, chems, robots, terminals, generators and equipment cannot be copied as Runeterra facts or rewards.

The opening Azir map gives land to SHK, GES, GWS and JKL. SHK already has `common/national_focus/shakkal_focus.txt` and an authored 16-node `RAI_rise_of_the_shuriman_raiders` shared branch. The tree previously selected only its root; the 15 descendant IDs are now explicitly imported as part of the 16-node branch. Its leadership and clan content is preserved, and `Planner.md` records all 16 shared descriptions as reviewed. GES, GWS and JKL have starting land and raider/slaver ideas but no dedicated focus tree in this checkout; their exact local political and material culture beyond the authored history needs review. RAI and WRL have history files and country tags but no opening owned state in the inspected 990 state histories, so a new opening tree for them would not currently serve a playable starting country. The country-owner register records SHU and TAR only; no owner chat is recorded for these raider tags.

Source anchors: [SHK tree](../common/national_focus/shakkal_focus.txt), [shared raider branch](../common/national_focus/raider_focus_shared.txt), [GES history](<../history/countries/GES - EasternSai.txt>), [GWS history](<../history/countries/GWS - WesternSai.txt>), [JKL history](<../history/countries/JKL - Jakkel.txt>), [990 state owners](../history/states/), [reviewed wording](../Planner.md). For world context, the [League Wiki's Shuriman raider account](https://wiki.leagueoflegends.com/en-us/Universe:Shurima) describes Shakkal raiders' bone braces and vaulting polearms; it does not establish that every Shuriman polity uses them.

## Adapt the graph's job, not its nouns

| OWB screenshot role | Runeterra design role | Gameplay promise |
| --- | --- | --- |
| Origin of the Gang → Gang Lifestyle → Gang Ambition | Origins of the camp → Terms among captains → Choose what the confederation protects or takes | Establish political authority, then expose local choices. Do not assign a canonical origin to every tag. |
| Improving the Heartland → Raider Headquarters → Territorial Loyalties | Water and route control → camp council or command tents → local loyalty | Supply, reconnaissance, defense or stability on held land. Claims and cores need their own owner decision. |
| Incorporating Slavers → forced labor/trade | A **country-specific** captive labor, ransom or caravan-bargain branch only where the 990 country already has that institution | A benefit with political and stability cost. The branch does not claim that all raiders enslave people. |
| Enslaving Scientists → Slave Researchers | Scribes, lore keepers, quartermasters or workshop recorders according to the faction. A coerced-scribes route may exist for an authored slaver state; a negotiated or free-scribes route is a distinct political choice. | Limited research or planning benefit tied to documents, logistics and ordinary craft. No free Hextech, Axiomata or Ascended access. |
| Stealing Tools → Stolen Blueprints → Shiny New Toys | Captured tools → copied workshop patterns → maintainable field gear | Salvage and production capability when a supply route and workshop exist. Advanced gear is shown only after a capability flag or technology is actually gained. |
| Doped Raiders → Chems | Local endurance, mounts, rations or rites. Shimmer belongs only to a Zaunite or proven trade/capture route. | Raider mobility or short assault advantages with attrition and supply tradeoffs; no universal chemical buff. |

The first three focuses should be a compact playable opening. At the fork, a raider can develop a **territorial camp** and a **spoils/knowledge economy** in parallel, with a genuine policy choice where the country's story supports it. A branch should grant one readable result at a time: an idea, a modest research bonus, a workshop, a route decision, or a specific unit/equipment unlock. Do not stack every bonus on one node or grant rare technologies because a focus name mentions a relic.

### First Shuriman graph for new generic raider starts

The first implementation has 12 shared focuses and three additional focuses for each of GES, GWS and JKL (21 distinct IDs). It adds no new Shakkal focus nodes. A separate reachability repair explicitly imports the 15 descendants of SHK's existing RAI root, restoring the documented 16-node branch without changing any Shakkal focus definition, prerequisite, reward or art. The 12 Sai focuses form the opening, territory and knowledge branches; each country imports all 12 and has a local center branch. IDs should remain stable once released.

```text
Origins of the Camp → Terms among Captains → The Road We Hold
                                      ├─ Waystations → Guard the Wells → Raid Routes → Trail Scouts
                                      ├─ [GES/GWS/JKL local waymarks] → [local watch] → [camp assembly]
                                      └─ Spoils Ledger → Scribes of the Camp → Workshop Patterns → Field Repairs
                                                        └─ Caravan Bargains
```

For GES and GWS, the Safir–Nafir split is an existing local political relationship, not an excuse to grant automatic union, cores or annexation. Their opening could share water-route and camp-logistics work, while later diplomacy and loyalty text names the relevant side of the Sai. JKL owns Jungle's Approach and has a mage ruling party in history. Its scouting, shelter and route nodes should respond to that frontier; a mage research branch still needs evidence of **which** magic and trained practitioners it can use. SHK's authored Icathian heritage, clan and coast routes remain separate. Adapt any SHK node only after tracing its existing reward and proposing that one change for review.

## Later regional variants

Treat the OWB structure as a design grammar, not a single tree given to every country with a raider flag.

| Region and possible owner | Local pressure | Appropriate people/knowledge branch | Capability gate |
| --- | --- | --- | --- |
| Great Sai: GES, GWS, JKL; SHK already authored | Water, caravan routes, dunes, clan authority, local border rivalries | Camp scribes, oral lore keepers, guides, quartermasters | Ordinary arms and regional scouting at start; rare relic or magic requires an evidenced route. |
| Freljord: Winter's Claw/WIN if its optional country content is integrated | Survival through winter, seasonal raids, ships, mounts, food | Skalds, route guides, hide workers and warband stewards | True Ice only with a specific Iceborn wielder/source and an authored technology gate. [Winter's Claw](https://wiki.leagueoflegends.com/en-us/Universe:Winter%27s_Claw) |
| Bilgewater: a named independent pirate crew, not BLG by blanket tag | Docks, prize cargo, captains, harbor bargains and the Mist | Chart keepers, shipwrights and prize clerks | Naval arms, ships and Black Mist routes need separate evidence. Preserve BLG's existing political campaign. [Bilgewater](https://wiki.leagueoflegends.com/en-us/Universe:Bilgewater) |
| Zaun: a specific sump gang if made playable | Chemicals, workshops, patronage and control of supply | Chemists, ledger keepers and reclaimers | Shimmer/Chemtech only through Zaun's established capability and country route; a raider label alone grants neither. |

## Icon and image brief

Use the author's focus-art rule: preserve accepted and intentionally generic icons; show the current icon, exact focus ID, reward and possible misread at 100 × 88 before replacing a live binding. The screenshot's colorful OWB rings are a readability reference, not assets to import. For new generic raider focuses, keep one shared frame language and change the central object by region and actual reward:

| Focus purpose | Image to seek first | Reading at game size |
| --- | --- | --- |
| Camp origins/authority | regional camp standard, knotted pole or map marker | who is organizing, without implying an empire or specific champion rules |
| Water and route control | waterskin, well marker, route stone, caravan trail | supply and movement, not an unearned territorial core |
| Camp scribes | written tally, ink, clay/stone or parchment ledger held by a local hand | record keeping and research organization, not a modern scientist or Hexcore |
| Captured tools/field repairs | salvaged spearhead beside repair tools | maintainable ordinary equipment, not automatically a new weapon tier |
| Winter/Bilgewater/Zaun variant | hide and ship harness / chart and mooring / chem apparatus | the region and material capability actually unlocked |

Existing local candidates checked: `E:/Downloads/League Universe/Focus Icons hoi4/Dune_Raider.png` is a small raider emblem; `Dune_Raider_again.png` reads as a single hooded fighter; `E:/Downloads/League Universe/Loose Files from Downloads/Raiders.webp` is a large group image. The originals are reference material only. Their source and redistribution rights need checking before release. No local scribe image was found that communicated the new knowledge reward. A generated **preview only** for `RT_SAI_scribes_of_the_camp` is at `E:/Local Repo/Runeterra-diagnostics/raider-focus/RT_SAI_scribes_of_the_camp-v1-native.png` (100 × 88). It shows a tally tablet and stylus at focus size; it is not bound into the game. Present one focus icon at a time for the author's choice before changing a live binding. Generate further images only where existing pictures cannot convey the focus's reward.

## Implementation and verification sequence

1. Resolve the target country list. Record the author's answer here with date and scope. Check current country trees, 990 owners, route decisions and local lore before assigning a shared import.
2. Build the first selected country tree from the opening, territory and knowledge branches. **Implemented in source:** `rt_sai_raider_shared.txt` plus `rt_ges_raider_focus.txt`, `rt_gws_raider_focus.txt`, `rt_jgl_raider_focus.txt`, their ideas and localization. The only persistent common bonuses are modest supply use, reconnaissance, research speed, production efficiency growth and attrition. Each local branch gives one country-specific modifier and two one-time rewards. The separate SHK selector repair restores only the existing RAI branch imports; its focus definitions, local graph and rewards remain unchanged.
3. Keep the technology boundary explicit: `Scribes of the Camp` may improve a local research process, while a Hextech/Shimmer/True Ice unlock requires the separately evidenced selector, research prerequisite and production path described in [the technology proposal](<Runeterra Technology Structure - OWB Comparison.md>).
4. Preview new candidate icons at native size. Install a named focus texture/binding only after the author's explicit choice under the focus-art rule.
5. Run exact ID, localization, graph, reward and sprite-path checks; verify the selected country loads the intended tree in-game with the user/playtester. **Static checks:** 21 focus IDs have unique definitions, resolvable prerequisites/positions, defined reward ideas and English names/descriptions. Each of GES, GWS and JKL now imports all 12 shared focus IDs, including `RT_SAI_the_road_we_hold`, which their local branches require. The focused selector/graph check passes; the repository validator reports 263 findings elsewhere and none in the Sai Raider files. **Pending:** native tree selection, rendered shared-focus expansion, art display, save loading and AI selection. The OWB session should not be interrupted for this test.

The three histories currently grant ordinary late HOI4 technologies such as early fighters, submarines and heavy cruisers. This focus batch does not change those starting technologies. Their equipment and capability alignment belongs to the separate [technology structure proposal](<Runeterra Technology Structure - OWB Comparison.md>) and requires its own country-by-country research pass.

### Open author decision · 2 December 2026

**Answered 2 December 2026:** GES/GWS/JKL first; preserve Shakkal. RAI/WRL and other regions remain outside this batch. The subsequent SHK repair only made the already-authored 16-node RAI branch explicit in its tree selector; no SHK focus IDs, definitions, local graph or art were changed.
