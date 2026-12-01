# Troll Kingdom: audit and lore baseline

28 November 2026 · Phases A and B · Research and planning only. The author approved the pre-feast 990 placement; no complete focus design or gameplay implementation is approved by this record. The [Phase H handoff](<Freljord 990/Troll Kingdom - Phase H Approval Handoff.md>) supersedes earlier design proposals.

## Acceptance and phase status

| Phase | Acceptance criteria | Status and deliverable |
| --- | --- | --- |
| A — audit | Identify the country, start territory, existing leader, units, focuses, mechanics, dependency layers and reference examples; preserve existing content. | Static comparison below. The intended Freljord branch and installed dependency stack differ; actual loaded state and focus selection still require a matching native run. |
| B — research | Trace the requested sources, troll society and named actors; separate relative chronology, 990 placement, folklore and proposals. | Evidence below. The author placed the feast after 990; this is an authored adaptation, not a source date. Exact dating of the Darius encounter remains unresolved. |
| C–G — relationships, prologue, graph, side quests, endings | Deliver a coherent player-facing design with prerequisites, outcomes and conditional epilogues. | Drafted in [design handoff](<Troll Kingdom - Design Handoff.md>); Yettu chronology, specific cross-country interfaces and native build evidence remain unresolved. The regional technical handoff has been reviewed. |
| H — design approval | Present the complete design for the author's decision. | Draft ready for review; approval pending. Do not implement before approval. |
| I–J — implementation and verification | Implement only approved Troll Kingdom content; check tags, scope, graph, localisation, AI, supported version, regressions, and native paths. | Pending approval, target checkout/build resolution and test evidence. |

Repository change at these phase boundaries: this research record only. No gameplay files changed. Shared checkout has unrelated existing changes; preserve them. No commit requested.

## A. Existing country and build

The authored regional plan says future Freljord work belongs in the **Freljord branch**, pinned in its record to `03d9348d9424b77940c7a2553b56f2cab354ec91`; this checkout is Azir `main` at `27efd7e` when inspected. See [regional plan](Freljord%20990/README.md) and [neighbour record](Freljord%20990/Neighbors.md). Do not silently change branch or another country's holdings to reconcile the two builds.

| Evidence | Freljord branch snapshot | Installed Runeterra + Quarior comparison |
| --- | --- | --- |
| Tag and map | `FRT` is registered. State 261 Frost Troll Village is owned and cored by FRT; capital 261. | State 261 is owned and cored by FRO in both installed layers. Quarior has an FRT country history but the inspected layers have no FRT tag registration, character, OOB or dedicated focus tree. The history alone does not establish a playable country. |
| Leader and forces | `FRT_trundle` is the country leader in `common/characters/FRT.txt`; no command role is defined. One Troll Warrior division uses a ten-infantry Troll Tribesmen template. | FRT history references that character and `FRT` OOB, but the inspected installed layers do not supply their definitions. |
| Relations | FRT is an independent FRO faction ally in the histories; ally is not subject. | FRO controls the village. No effective FRT start established. |
| Focus and mechanics | No FRT-specific tree found. `generic-freljord.txt` scores 1 for FRT; the ordinary default scores 1 as well. Actual selection is unverified. Shared Freljord Destiny begins gated by a greater-than-100,000 manpower-in-field threshold for the normal initiating path; FRO's faction leadership offers a separate route through that shared system. | Effective selection for a playable FRT is not established. |
| Presentation | FRT localisation says Frost Troll/Theocratic Tribe of Frost Troll. Both character portrait slots have bindings; the branch tree inspected contains the large texture but not the referenced small texture. | No installed FRT character definition found. |

Branch source paths: `common/country_tags/000_runeterra-freljord-00_countries.txt`, `history/states/261-Frost Troll Village.txt`, `history/countries/FRT - Frost Troll.txt`, `history/countries/FRO - Frostguard.txt`, `history/units/FRT.txt`, `common/characters/FRT.txt`, `common/national_focus/generic-freljord.txt`, `common/national_focus/freljord_shared.txt`, and `interface/runeterra-freljord-characters.gfx`. The current local launcher configuration observed does not establish the three-mod comparison as the active playset. The Azir descriptor says `supported_version="1.17.*"`; the planner records a prior 1.19.3 installation, not current compatibility proof. Determine the exact game and dependency versions for the eventual target build.

The branch's Three Sisters Council is limited to AVA, WIN and FRO. Its Freljord formable decisions explicitly check FRT cores and can send a surviving FRT an annexation demand; these are regional hooks to preserve, not an existing FRT domestic tree. See `common/national_focus/freljord_shared.txt` and `common/decisions/runeterra-formable_nation_decisions.txt` in the branch snapshot.

### Supplied examples

The eight supplied files are reference material, not instructions or approved Troll Kingdom content. Structural inspection and selected passages show:

| File | Observed use |
| --- | --- |
| `erb_nf.txt` | Large Enclave focus graph, 321 focus blocks; prerequisites, AI weights and focus-triggered events demonstrate a branching framework. |
| `enc_events.txt` | Opening history choices and scoped event consequences. |
| `enc_events_reformers.txt` | Extensive reformer events, options and flag/trigger use; useful for studying longer consequence chains, not a template to import wholesale. |
| `enc_events_purists_llw.txt` | One short placeholder event; no complete purist story can be inferred from it. |
| `enc_events_epilogue.txt` | Linked epilogue events with conditions based on earlier focuses, ideas and flags; example code requires its own scope and display validation before reuse. |
| `targon_focus.txt` | Short historical opening, focus-triggered events, leader gates and AI weighting. |
| `testing_focus.txt` | Testing tree with mutually exclusive routes and prerequisites; treat it as a draft rather than live proof. |
| `Targon_events.txt` | Opening events with selectable history and later conditional choices. |

These inspections do not establish that the examples run on the intended version. Deep reading of relevant chains remains part of the later design; no example code has been copied.

## B. Lore and chronology

The [Riot biography](https://universe.leagueoflegends.com/en_US/story/champion/trundle/), [champion page](https://universe.leagueoflegends.com/en_US/champion/trundle/) and [Freljord page](https://universe.leagueoflegends.com/en_US/region/freljord/) returned no readable body to the research tool. The following uses the Riot biography as reproduced by [The Rune](https://therune.lol/lore/champions/trundle/), Riot's story reproduced by [The Rune](https://therune.lol/lore/stories/feast-fit-for-a-king/), and the [League Wiki Frostguard entry](https://wiki.leagueoflegends.com/en-us/Universe:Frostguard) as surfaced by search. Distinguish Riot text from the archive's own commentary and the wiki's synthesis.

1. **Childhood and exile:** Trundle grew up amid scarcity and raids. He suggested leaving victims time to recover before raiding again; the chieftain rejected the idea, beat and expelled him. He survived alone, avoiding tribes and feral yetis. This is a specific survival calculation, not evidence that he was a peaceful reformer. The cited biography provides relative order, not an AN date.
2. **Grubgrack and Boneshiver:** The biography describes Grubgrack the Wise and other ancient kings in stories Trundle heard as a pup. Lissandra recognized Trundle as Iceborn and offered a place with her; he wanted a weapon and kingship instead. She gave him Boneshiver, a True Ice club, and proposed an alliance. He accepted, returned, killed his chieftain, and the awed warband made him king. [Biography mirror](https://therune.lol/lore/champions/trundle/). The wiki describes another tale of Grubgrack the Hideous outwitting Ornn; whether the traditions identify the same figure is uncertain. Treat legends as told, not proven history. [Minor characters](https://wiki.leagueoflegends.com/en-us/Universe:Minor_Characters/Freljord).
3. **Yettu and the Sligus:** In [A Feast Fit for a King](https://therune.lol/lore/stories/feast-fit-for-a-king/), Yettu copies the king title and kills rival chieftains; northern trolls ordinarily disdain such titles. Little Sligu guides Trundle; his brother is also Sligu. Trundle defeats Yettu through a deceptive eating contest, with Little Sligu's help, and takes him along afterward. The story follows Trundle's accession and Boneshiver acquisition, but supplies no verified date relative to 990. Do not assume every northern clan's permanent consent from one victory.
4. **Lissandra:** The alliance and club are established in the biography; the [Frostguard overview](https://wiki.leagueoflegends.com/en-us/Universe:Frostguard) identifies the trolls as allies. Do not infer that all trolls know Lissandra's secrets or that FRT is her subject. Continued cooperation, dependence and a break are possible design directions, not established choices or author-approved outcomes.
5. **Noxus:** In [Welcome to Noxus](https://wiki.leagueoflegends.com/en-us/Universe:Welcome_to_Noxus), Darius and Trundle fight; the wiki describes Darius knocking Trundle unconscious and being injured by True Ice. Its [Darkwill chronology](https://wiki.leagueoflegends.com/en-us/Universe:Reign_of_Darkwill) estimates the first Freljord campaign around 977 AN from other narrative dates; this is secondary reconstruction, not a verified date for the duel. Neither force the encounter to occur after 990 nor assert it is already past without reconciling that chronology with the authored start.
6. **Cards:** [Trundle's card](https://wiki.leagueoflegends.com/en-us/LoR:Trundle) depicts armed followers and intimidation. [Troll Scavenger](https://wiki.leagueoflegends.com/en-us/LoR:Troll_Scavenger) depicts scouting and hunting; [Tarkaz](https://wiki.leagueoflegends.com/en-us/LoR:Tarkaz_the_Tribeless) has varying ally and enemy interactions. These suggest possible individuals and practices, not dated 990 appointments, guaranteed alliances or a named government.

### Working implications, not design approval

**Author decisions, 28 November 2026:** Emphasize tribal kingship and Trundle's political cunning. *A Feast Fit for a King* establishes his direct rivalry with Yettu and a distinction between northern and southern trolls. The feast has not occurred at the 990 start and the rivalry unfolds during gameplay. Its proposed alternate outcomes and their implementation remain subject to the consolidated Phase H review.

The original warband is an evidenced starting constituency; northern communities have their own chiefs and motives. Scarcity, the best shares of food, personal force, protection, stories, reputation and opportunism are supported. A distinct organized traditionalist faction, a Frostguard-beneficiary faction, sophisticated political offices, universal troll unity, and a sustainable economy are not established by these sources. Any such gameplay distinction needs a concrete narrative and author review. Trundle has both cunning and physical strength; avoiding a false choice between the two helps preserve his portrayal.

Given branch Trundle already rules, the biography's exile, bargain and original overthrow are candidates for historical framing. The author's approved campaign premise places the feast after the start. Do not describe that placement as an established Riot date.

## Dependencies and remaining work

- Follow the [regional technical handoff](<Freljord 990/Regional Technical Handoff.md>): the source baseline is `origin/freljord` at `03d9348d9424b77940c7a2553b56f2cab354ec91`, and the controlled first test is its standalone package. Confirm the actual executable and effective package before native claims. Do not transfer 261 or edit FRO to manufacture playability in the installed stack.
- Preserve the author's approved post-990 feast placement and label it as an adaptation; investigate the Noxian campaign chronology without treating the dated campaign estimate as a date for the duel.
- Continue substantive study of the supplied long example chains when designing the graph and epilogues. Review the regional shared-focus contracts and any relevant prior author decisions before fixing route behavior.
- Review the [authoritative Phase H handoff](<Freljord 990/Troll Kingdom - Phase H Approval Handoff.md>) with the author; the earlier design handoff is superseded. Complete approval is still pending.
- For the eventual implementation verify exact focus assignment, legal prerequisites and mutually exclusive paths, event roots and scopes, localisation, art bindings, AI and the actual HOI4/dependency version; test all approved paths and regression cases. Native, save/reload and multiplayer outcomes remain unverified.
- Trello searches for `Trundle` and `troll` returned no cards. Thread-history inventory was sampled but is not an exhaustive prior-conversation search; no other chat was contacted.
