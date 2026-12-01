# Frostguard focus tree — research and audit working record

28 November 2026. Status: research in progress; no political route or implementation approved. This record concerns FRO alone. It does not alter the existing Freljord plan or gameplay files.

## Mandate and boundaries

The requested outcome is a playable 990 Frostguard campaign whose ruthless leadership must contain a threat to Runeterra. All nonhistorical outcomes are alternate history. The requested phases A–G require individual deliverables and acceptance checks; H is the consolidated author approval gate. I–J follow that gate. This file is an initial A–B handoff, not a claim that those phases or the full design are complete.

The 26 November author decision directs future Freljord implementation to the Freljord branch, recorded at `origin/freljord` commit `03d9348d9424b77940c7a2553b56f2cab354ec91`; the present Azir checkout is a different source layer. Do not switch branches, combine layers, or edit another country to make an unapproved design work. See [Freljord 990](README.md) and [existing Frostguard packet](FRO.md). The packet's incidents, costs, requests and abilities are proposals, not decisions approved by this task.

## A. Repository audit — initial findings, incomplete

- Azir features FRO in `common/bookmarks/990.txt` and places the Citadel landmark in `common/on_actions/runeterra_landmarks.txt`. This alone establishes neither the selected focus tree nor the effective country history.
- The existing Freljord branch record identifies `FRO_lissandra`, capital state 265/province 1625, the Abyss at state 266/province 5854, 14 Draklorn divisions, ICC and DAV subjects, and FRT ally. These are branch-specific reported facts, not proof of the current launcher state. Confirm current branch source and effective load order before implementation. [Branch plan](README.md)
- The branch already has a shared regional Destiny, Gather/Impose, Three Sisters Council and union structure. Their selection, shared focus IDs, other countries' responses and historical AI require tracing; they should not be silently replaced. The FRO-specific tree selector is not established by the current evidence.
- Existing `common/national_focus/void_focus.txt` and `common/decisions/VOI_dec.txt` contain southern Icathian Void Containment content. Its owner, location and scope differ from the northern Watcher prison. A similarly named focus is not proof of a reusable pressure mechanic. The prior plan reserves northern progression for FRO and leaves VOI flags with VOI. Inspect actual variable storage, ticking, triggers, effects, failure and user interface in each effective layer before proposing reuse or a new meter.
- The Azir descriptor declares `supported_version="1.17.*"`; the current local Runeterra descriptor declares `1.19.*`. These are declarations, not the installed game's executable version or proof of compatibility. Establish actual game build, DLC, launcher playset, dependency order and effective files at implementation and test time.
- Significant unrelated local changes exist. Do not stage, overwrite or assume ownership of them.

**A acceptance still outstanding:** full effective-stack and branch inventory of tags, map, selection/AI, characters, units, existing flags/variables and event callers; installed game and DLC version; current launcher playset; check concurrent ownership and compare against current branch tip. Trace candidate containment mechanics to their consumers. No runtime claims.

## B. Lore dossier — preliminary source-backed baseline

Sources below use Runeterra Prime as the project baseline, while the 990 bookmark is the author's adaptation. Do not assign a story a precise 990 date merely because its characters are recognizable. Source stories can have in-world narrators and conflicting versions. Link facts to the closest primary source where available; record limitations rather than invent a reconciliation.

### Timeline and knowledge

1. Freljordian stories call the ancient land Vorrijaard and attribute its shaping to spirit gods. The retrieved [Freljord overview](https://wiki.leagueoflegends.com/en-us/Universe%3AFreljord) describes a land, not proof of a single ancient civilization called Vorrijaard. [The Lost Tales of Ornn](https://universe.leagueoflegends.com/en_US/story/tales-of-ornn/) is a cycle of tales; its accounts of the sisters and Abyss are traditions, not automatically literal engineering history.
2. Lissandra and her sisters precede the present political factions. The [Ice Witch biography](https://wiki.leagueoflegends.com/en-us/Universe%3AThe_Ice_Witch) and [Legend of the Frozen Watchers](https://universe.leagueoflegends.com/en_US/story/legend-of-the-frozen-watchers/) place her bargain with the Watchers before her sisters' resistance, the terrible confrontation and the entombment. Avarosa and Serylda's armies and allies are sacrificed with them. Preserve differences of source perspective when detailing the exact order and motives.
3. Volibear blinded Lissandra, but detailed chronology against the bargain requires direct source comparison. The Watchers helped create Iceborn; do not imply that every present-day Iceborn knowingly serves the Watchers or resolve disputed origins without checking the sources.
4. After entombment Lissandra and her followers maintain the prison, recruit Iceborn and obscure history. The [biography](https://wiki.leagueoflegends.com/en-us/Universe%3AThe_Ice_Witch) describes the Watchers corrupting surrounding True Ice. Her historical bargain and present role as their jailer both matter: old portrayals of her as a straightforward loyal herald must not replace the later jailer story.
5. In [The Eye in the Abyss](https://universe.leagueoflegends.com/en_AU/story/the-eye-in-the-abyss/), Halla leads a Keeper descent with Olar and Sigvar; they find a melting pillar. Olar is infected and Halla kills him; Sigvar and injured Halla return. Ralakka is the Keeper Lodge's frostpriest. Placing Olar alive in a later 990 scene depends on when this story happens in the campaign; presenting all four as simultaneously available without that decision is unsafe. [Full story mirror](https://luis.toino.pt/story/the-eye-in-the-abyss/).
6. [The Dream Thief](https://universe.leagueoflegends.com/en_US/story/dream-thief/?pid=102588409) shows Lissandra risking herself in dreamwalking to put a stirring Watcher back to sleep. [Hero of the Frost Moon](https://therune.lol/lore/stories/lissandra-color-story/) depicts the human cost of maintaining dreamers. Those practices should be treated as consequential cruelty, not a cost-free heroic solution.

### Institutions and other actors — initial scope

The Draklorn, Keeper's Lodge, frostpriests, Black-Clads, recruits and healers are institutions or roles to investigate; the evidence above does not establish them as separate political parties. Halla is an expedition leader, Olar an experienced veteran, Sigvar a younger Keeper, and Ralakka a senior religious figure in the cited story. Presence in a story does not establish survival at the bookmark or entitlement to a military command slot.

Trundle is an independent troll leader whose True Ice club and ambitions matter to any alliance. Avoid assuming he is a subject or that all troll tribes agree; inspect [Trundle](https://universe.leagueoflegends.com/en_US/champion/trundle/) and the branch's FRT setup further. Nunu and Willump, yeti song magic and the events of *Song of Nunu* require a dedicated source and chronology comparison before specifying a containment solution. Old-god stories are not evidence that each god would agree to negotiate with Lissandra. Avarosa and Winter's Claw must retain agency in any later offer.

**B acceptance still outstanding:** read/compare all requested sources including *Warmother*, *Hero of the Frost Moon*, *Lost Tales of Ornn*, Trundle biography and *A Feast Fit for a King*, Nunu/Willump stories, *Song of Nunu*, relevant LoR cards; detailed citation and chronology for dreams, bargain, creation of Iceborn, suppression, Mortis Stones and Black Ice; map outdated versus current retellings; source each institution and character. Some Riot Universe pages expose only a shell via direct open; search-indexed Riot texts or attributed mirrors were used above and remaining inaccessible text must be identified explicitly. The current wiki was consulted first; it is a secondary source.

## Reference files — first inspection

All eight supplied files are examples under `documentation/focus_drafts/ENC Example/Events`, not instructions or proof of current HOI4 compatibility. Initial structural inventory: `erb_nf.txt` links an opening focus to `enc.1`; `enc_events.txt` offers prior-history choices; `enc_events_reformers.txt` stores durable flags; `enc_events_epilogue.txt` checks completed focuses for conditional presentation; `enc_events_purists_llw.txt` contains an event; `targon_focus.txt` calls `targon.1`; `Targon_events.txt` contains opening options; `testing_focus.txt` includes experimental/commented focus material. These illustrate approaches worth tracing, not logic or content to copy wholesale. The large reformer example has hundreds of event definitions; full relevance and dependencies remain to be reviewed before the design is complete.

## Phase and handoff ledger

| Phase | Status / deliverable | Acceptance and dependencies |
| --- | --- | --- |
| A | Started: repository baseline above | Effective-stack and branch tracing, containment comparison, version and playset evidence outstanding. |
| B | Started: cited preliminary timeline above | All requested source comparisons, chronology and character provenance outstanding. |
| C | Not started | Map actual authority, secrecy, incentives and neighboring agency without inventing parties. Depends on A–B. |
| D | Not started | Historical prologue and persistent choice contract with consequences and reload behavior. Depends on A–C. |
| E | Not started | Complete graph, prerequisites, costs, rewards, AI and reachable fallback paths. Depends on A–D. |
| F | Not started | Side quests with owners, triggers, costs, refusal and consequences. Depends on A–C. |
| G | Not started | Crisis, endings and conditional epilogues with loss and failure cases. Depends on D–F. |
| H | Not reached | Present consolidated design and ask for author approval before implementation. |
| I | Blocked by H | Only implement approved work at the author-designated destination, preserving neighboring ownership and existing IDs. |
| J | Blocked by I | Static, fresh native play, paths, reload and multiplayer each require their own evidence; no runtime success has been claimed. Follow current cross-chat permission and playtest rules. |

**Next handoff:** finish the A source and layer trace; finish the B source ledger; then build the C–G designs with exact dependencies and open author decisions. No country gameplay files have been changed.

## Additional branch evidence from the source audit

At branch snapshot `03d9348d`, `common/country_tags/000_runeterra-main_countries.txt:23` registers FRO. `common/characters/FRO.txt:2–39` defines Lissandra in three ideology leader slots with portraits and no commander role. ICC and DAV histories establish subjects; FRT is an independent faction ally. `generic-freljord.txt:18–48` imports shared focuses and scores 1, tying ordinary `generic.txt:18–26`; actual selection remains unverified. The shared file contains Destiny, Gather/Impose, Council and True Ice. Do not silently replace their IDs or neighboring responses.

The inspected launcher `dlc_load.json` does not confirm an active Runeterra playset; the previous installed-stack comparison is not proof of the currently selected playset. Quarior’s installed descriptor replaces histories, focuses and events, and its FRO history and OOB differ from the branch.

The branch seeds `VOI_northern_void_threat`; Azir `common/decisions/VOI_dec.txt:172–212` checks and clears it, while `common/scripted_effects/void_gate.txt` governs the southern gate in state 91/province 2883. The audit found no FRO vigil implementation in the inspected branch, Azir or installed copies. A flag is not by itself an escalating northern pressure system; trace all consumers before deciding whether any existing mechanism can be reused.
