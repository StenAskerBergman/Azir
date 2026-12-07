# Country and Faction Completion Action Plan

Updated 4 December 2026. This is the execution map for the open work in [Country and Faction Completion Checklist](Country%20and%20Faction%20Completion%20Checklist.md). For the user's expanded all-system and per-nation scope, see [Azir Mod Development Completion Map](Azir%20Mod%20Development%20Completion%20Map.md). The checklist remains the detailed source of truth for individual questions, route steps, commands and evidence. Its current tally is **244 checked / 166 open** (recounted 4 December).

## Scope and operating rules

- Finish the authored Azir/Runeterra country and faction work represented in the checklist. Fallout/Old World Blues research pages and the comparison overlay are out of scope.
- Work in the existing local checkout. Preserve unrelated source, staged work and ignored art. Do not create a worktree, commit, publish, or change Trello status as part of this plan.
- Reuse completed source audits and accepted designs. Keep design decisions, implementation, static checks, native play, multiplayer and packaging evidence separate.
- The author performs all HOI4 interface and gameplay checks. The current agent prepares exact launches and acceptance steps; it does not operate the game.
- Do not contact or wake another Codex chat, including PTT, without explicit permission in the current chat naming that recipient and purpose. No contact is part of this plan.
- Proposed worker slots below are task-local roles, not existing chat assignments. No worker is dispatched by saving this map. Use the existing cost table: Standard speed, Light effort by default; Sol Light for source repair, Terra Light for bounded narrative/visual interpretation, Luna Light or a script for exact inventory. Do not start Astra work without the required individual author approval.

## Order of work

| Step | Action | Owner | Depends on | Close evidence |
| --- | --- | --- | --- | --- |
| 0 | Reuse the current checklist, approved source checks and dated playtest records as the baseline. Resolve stale or duplicated rows only when new evidence exists; do not repeat already-passed audits. | Lead / current Codex | None | One current evidence row per open item; closed work stays closed. |
| 1 | Gather the unresolved player-facing decisions into a short decision queue, grouped by the packets below. Present each consequential choice to the author in this chat before implementation. | Lead / current Codex | Step 0 | Each question is answered, explicitly deferred, or marked as a release decision; no inferred designs. |
| 2 | Turn approved decisions and already-approved defects into bounded source packets with exact owners, files, callers, locked behavior and acceptance checks. | Lead + relevant subagent | Step 1 for decision-dependent work | Packet has a single owner for each shared route and no overlapping writable files. |
| 3 | Implement only approved gaps and run the narrow static check for each packet, then the combined regional validator. Update checklist evidence after each result. | Packet owner; lead integrates | Step 2 | Relevant focused checks pass; combined validation records any remaining source failures. |
| 4 | Complete fresh-start and route playtests using the checklist's exact commands and steps. The author supplies the observed result/log/capture; the lead updates only the evidence actually demonstrated. | Author/player; lead prepares and records | Static packet ready; game closed for launch | Startup, route progression, refusal/alternate branches, cleanup, save/reload and error log recorded separately. |
| 5 | Run the listed two-player checks on the same candidate and dependency versions. Record both participants' outcomes, stalls and out-of-sync incidents. | Author/player; lead prepares and records | Relevant single-player routes ready | Each shared chain has sender and recipient evidence, including refusal/timeout and reload where listed. |
| 6 | Decide release set/dependencies, reconcile the dirty and Git-ignored runtime inventory, finish art/provenance and broad error review, then validate the exact candidate package. Publication remains a separate author decision. | Lead + one inventory/diagnostic subagent | Country packets and evidence mature | Reviewable package inventory, dependency choice, runtime-art inclusion, attributed log findings and final checklist tally. |

## Proposed task-local work packets

Assignments are grouped by shared source and route ownership. Small factions stay with their region; they do not get separate agents. The lead owns shared contracts, evidence integration and the checklist. A packet may be split further only when its files and route ownership are genuinely independent.

| Packet | Country/faction scope | Work to take forward | Proposed worker and lead ownership |
| --- | --- | --- | --- |
| A · Shuriman core | SHU, XER, SHK | Resolve the outstanding Shuriman event/library/unity decisions; test the Azir/Sivir petition, Xer'Sai encounter and abolition routes, Shakkal rally/market/terrain effects, save/reload and shared Shurima handoffs. Any Xerath–Noxus route stays gated on author approval and has one lead-owned cross-tag contract. | One Sol Light regional source worker after decisions; lead owns cross-tag contract and test evidence. |
| B · Shuriman neighbors | NAZ | Resolve Nazumah territory, crown/formable, rewards, template, Sivir/Great Hunt and DLC questions. Then test its opening and approved routes. AUR is author-closed as complete on 4 December and is excluded. | One Terra Light decision/evidence pass may prepare exact choices; one Sol Light implementation worker only for approved source gaps. Lead owns all author decisions. |
| C · Sai and reserve tags | GES, GWS, JKL, GSD, RAI, MAR, NAS, WRL | Decide starting OOBs and which tags are actual 990 playable starts; settle Marai role/response and Raiders/Warlord boundaries. Verify registered starts, trees, rosters and representative shared/local routes only after scope is set. | One Sol Light worker for disjoint history/tree repairs after approval; lead owns the country-boundary choices. |
| D · Ionia and Ixtal | IXT, ION, NIO, BHL, HAR, MUD, HJO, ZHY, SXN | Decide disconnected focus scope and Bahrl/Wuju recovery placement; complete each provincial start/tree and transfer route; verify Ixtal settlement, high-command and doctrine checks and neighboring agreements. | One Sol Light worker for source packets; route IDs/files split by country, with the lead owning shared transfer contracts. |
| E · Targon | TAR | Resolve art direction through one-at-a-time native-size comparisons, then test refusal and representative route outcomes, all missions/timers, AI, save/reload and multiplayer. | Terra Light for bounded visual evidence; lead relays any candidate and waits for named approval; no live art changes without it. |
| F · Northern region and companion factions | AVA, FRO, URS, WIN; Avarosan Coalition, Northern Claw, Guardian Pact, Three Sisters Defense Pact, Sons of the Storm; Freljord packaging | Decide companion/dependency/integration scope, WIN tree version and Sons of the Storm intent. Address the recorded council selector defect only within the chosen source owner. Test tree selection, faction membership, defensive calls, rules, AI and multiplayer for retained routes. | One Sol Light region worker; one owner for shared companion faction definitions; lead coordinates any external-source boundary. No companion chat contact without permission. |
| G · Demacia and political factions | DEM, MRE, NOX; Demacian League, Silver Veil Concord, Mage Alliance | Decide shared-focus allocation, absent-ruler behavior, invitation scope, Noxian membership/interactions and dedicated-tree scope. Then test both Demacian alliance routes, MRE transition/Concord, Noxian formation, goals/rules and multiplayer. | One Sol Light worker for non-overlapping local source packets; lead owns faction contracts spanning tags and unresolved design. |
| H · Bilgewater and Buhru | BLG, proposed Buhru; Free Captains | Decide Illaoi's role, displayed faction name and whether Buhru receives a separate tag/start/territory. Only then implement approved registration or shared events. Test BLG membership/exit/forming and, if approved and implemented, both starts and aid/refusal/timeout outcomes. | One Sol Light worker after boundary approval; lead owns BLG/Buhru cross-tag chain. |
| I · Piltover, Zaun and Crystal Scar | PLT, ZAU, CRY | Run the documented agreement matrix and country routes. Verify policy-gated advisors, missions, timers, owner/control/war changes, shipment/service effects, save/reload, AI and both sides of two-player agreements. | One Sol Light worker for any source defect; lead owns the combined offer contract and consolidates play evidence. |
| J · Void and Icathia | VOI, ICA; Anti-Void Coalition | Decide ICA's playable boundary; test Kai'Sa transfer, university gate, restoration with ICA present/absent, Zilean states, coalition limits and defensive-only rules, renamed IDs and Open Void Gate/Xer'Sai integration. | One Sol Light worker for local source gaps; lead owns the VOI–ICA and coalition contracts. |
| K · Shared release and verification | All listed countries and factions | Finish PT-051 and other queued user-run checks; validate openings/routes, recurring systems, cross-tag decisions, AI, reload and multiplayer. Reconcile package/dependency/radio choice, ignored art and attributed error findings. Do not re-audit completed source checks without a changed candidate or new evidence. | Lead / current Codex; a Luna Light inventory worker or deterministic script for file/reference reconciliation; author owns in-game play. |

## Decision queue to clear before dependent implementation

These are already described with alternatives and source evidence in the country sections of the [checklist](Country%20and%20Faction%20Completion%20Checklist.md). This map does not choose for the author.

- **Campaign and release scope:** release dependencies and radio package; shared-focus assignment for SHU/XER, DEM/MRE and ION/IXT; Freljord companion placement; paused drafts; publication.
- **Country boundaries and openings:** OOB/start design for GES, GWS and JKL; GSD, RAI, MAR, NAS and WRL's playable/territorial roles; separate Buhru boundary; ICA independence; Noxus tree scope.
- **Route and faction design:** SHU dormant events/shared libraries/unity cadence; Xerath–Noxus route; Nazumah claims/crown/rewards/template/recognition; Aurma pirate branch; WIN tree; MRE absent-ruler outcome; Noxian Federation membership and member changes; Demacian alliance invitation sets; Sons of the Storm.
- **Approved visual choices:** SHU related-focus icons, Nazumah Securing the Future icon, Targon event/decision art, and remaining generic focus art. Aurma is closed per the author's 4 December direction. Use native-size evidence and obtain explicit approval before changing any live binding or texture.

## Verification queue

The detailed steps stay in each country/faction checklist row. The execution order is:

1. **Fresh-start/menu and roster:** queued SHU/DEM/JKL high-command confirmation, then the country-specific fresh starts listed for NAZ, SHK, NAS, IXT, provincial Ionia, TAR, FRO, DEM/MRE, NOX, BLG, PLT/ZAU/CRY and VOI. AUR is author-closed.
2. **Single-player routes:** SHU petition and Xer'Sai; XER abolition; NAZ/SHK; Sai and regional minors after role decisions; IXT/TAR/Ionia transfers; Freljord routes/factions after packaging choice; DEM/MRE/NOX; BLG/Buhru if approved; PLT/ZAU/CRY; VOI/ICA.
3. **Persistent state and edge paths:** pending events/missions, expiries, occupation and ownership changes, refusal/withdrawal, AI responses, cleanup, and save/reload wherever each checklist row calls for them.
4. **Multiplayer:** paired agreement, transfer, faction invitation, defensive-call and cooperation/betrayal cases listed in the checklist, with both sides' results captured.
5. **Release candidate:** exact load order and dependency versions, broad error review, runtime art/provenance, startup and route evidence all attached to one candidate before the author makes any publication decision.

## Stop condition

This plan is the deliverable for the present pass. Do not start the packets, contact another chat, or change gameplay based on this map alone. Stop after saving this file; resume the work only when the author returns with direction or evidence. The checklist remains open until its specific decision, source and verification rows are actually closed.
