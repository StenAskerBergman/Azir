# Azir discussion review · 14 December 2026

## What to assign first

**Start with [#43](#t43) and [#17](#t17).** One determines whether entire research branches are accessible. The other can fix a specific broken player choice with existing code. They touch different systems. If only one slot is available, choose #43. For a quick player-visible repair, choose #17.

| Order | Proposed owner | What the next turn should deliver | Where to stop |
|---|---|---|---|
| 1 | [#43 Starting technology](#t43) | Country-by-page access table, starting with four diagnostic countries | Separate missing grants from deliberate restrictions before changing eligibility |
| 2 | [#17 Log errors](#t17) | Two working ruler fallbacks and an independent finding on Demacia’s anchor | Keep working folio timing and existing tree geometry |
| 3 | [#2 Industry](#t2) | Approved Tools and Organisation rows with a measured comparison of the branches | Proceed on content now. Wait for #43 before claiming playability |
| 4 | [#104 Freljord](#t104) | One integration proposal for the region | [#102](#t102) and [#105](#t105) can progress separately in staging. No shared switch yet |
| 5 | [#98 Character catalog](#t98) | A smaller, counted backlog of unimplemented recruits and a separate trait decision | Keep two disputed traits from halting every other faction |
| 6 | [#9 Playtest evidence](#t9) | One consolidated author-run checklist after the relevant fixes | Keep existing passes. Group checks by build and scenario |

The remaining independent work is [#29 Targon](#t29), [#51 global rules](#t51), [#127 packaging](#t127), [#25 radio](#t25) and [#6 Frostguard sources](#t6). For design time, take [#58](#t58) and [#136](#t136) together. Decide what each city earns at Tier 3 before designing Portal cargo. For artwork, settle [#3](#t3) before spending another turn on five icons.

## How to use this list

Each heading links to its discussion. Numbers are local references. The date is the last captured exchange. Imported dates can differ from original work dates. The bold instruction is the proposed goal. For any assignment, return the result, exact evidence, remaining uncertainty and the one decision needed if progress truly stops. Preserve approved work and unrelated changes. Follow the project’s lore, art, testing and commit rules. These recommendations grant no permissions.

| Recommendation | Threads | Treatment |
|---|---:|---|
| Run | 12 | Independent deliverable with a stopping point |
| Verify | 34 | Reuse existing receipts and group checks |
| Decide | 27 | Present one concrete choice with consequences before expanding scope |
| Fold | 29 | Reuse evidence in the numbered destination without opening another assignment |
| Hold | 12 | Wait for the stated trigger or approval |
| Close | 23 | No outstanding independent deliverable found |

**64 threads can stay idle** through consolidation, a specific hold or closure. Verification work can usually be attached to a feature owner.

## Evidence that changes the priorities

- The [startup script](../common/on_actions/owb_research_990_on_actions.txt) maps basic_machine_tools, construction1 and excavation1 to Industry access. I found no matching direct grants in local country histories. HAR and MUD now have infantry_weapons, correcting part of the old diagnosis. The effective dependency stack and indirect grants still need checking. The [research tab validator](../tools/validate_rt_research_tabs.py) passed 40 buttons and 40 panels. That proves layout and sprite coverage only.
- [Shurima_events.txt](../events/Shurima_events.txt) lines 96 and 105 still call SHU_opening_choose_ruler. No definition appeared in local common or events. [SHU_opening_folio.txt](../common/scripted_effects/SHU_opening_folio.txt) already defines SHU_opening_choose_azir and SHU_opening_choose_sivir. Check the fallback caller before editing. [DEM.txt](../common/national_focus/DEM.txt) references MRE_we_stand_united in a separate file, so establish load order before changing it.
- [Industry decisions](<Industry Research - Runeterra 990.md>) and the [icon brief](<Industry Planning - Final Icon Brief.md>) carry the 14 December direction beyond the last Extraction preview. The −21% cumulative retention figure is for balance review. Preserve the current values.
- The [Targon tree](../common/national_focus/targon_focus.txt) contains 55 TAR-prefixed ID lines. Lines 137–149 contradict the old Taric analysis. The pledge flag is set, but a search of local common and events did not show a subsequent consumer.
- [Freljord handoff](<Freljord 990/Regional Technical Handoff.md>) separates approved work from integration. The live focus folder contains AVA, WIN, FRO and URS files. Treat older branch receipts as comparisons. [Twin Cities decisions](<Twin Cities Signature Research.md>) already separate the Core from the Portal.
- The tester recorded Palette B success and playset restoration on 5 December. The 13 December Piltover run reached the campaign and reported 42 sound-category issues. The later queue message supplies no pass. PT-022 is a separate wallpaper test.

## Coverage and limits

Snapshot of the existing Azir checkout at 63f4e80 plus local changes. I extracted conversation text across 137 other unarchived top-level Codex sessions registered to this checkout, including imported Claude discussions. I reviewed the latest requests and outcomes, searched earlier exchanges for relevant decisions and checked selected claims against current files. This prioritization review does not independently validate every older completion claim, attachment, runtime observation or external branch. Archived chats, child agents, other checkout roots and standalone ChatGPT histories are outside this count. Three missing or malformed labels use descriptive names. No tasks were dispatched.

## First assignments

<a id="t43"></a>

### [43 · starting-tech-country-history-check](codex://threads/01a26739-df9c-7e72-927b-b0c5f7ea0919)

**Run** · 2026-12-11 · The old audit reported four locked pages. HAR and MUD now have infantry access, but local Industry grants still look absent.

**Calculate effective 990 access across every playable tag and all loaded layers. Start with PLT, ZAU, HAR and MUD. For each page show starting grant → startup effect → first reachable node, or the missing prerequisite. Separate deliberate locks from defects. Propose the smallest country-specific grant diff and list any design choices before changing eligibility.**

<a id="t17"></a>

### [17 · Resolve game log errors](codex://threads/01a2689a-06ee-7fc1-9452-058b7cb22b88)

**Run** · 2026-12-12 · The latest log review stopped after identifying two concrete failures. Both ruler options still call an undefined local effect.

**Trace both shurima.1 fallback options through the existing folio handlers. Preserve character checks, complete the chosen focus and resolve the crown exactly once. Prove parity with the normal route. Separately verify DEM’s cross-tree anchor and preserve its coordinates and prerequisites if a repair is required. Return before/after references and the two log signatures to retest.**

<a id="t2"></a>

### [2 · Adapt OWB Industry tab to Runeterra](codex://threads/01a26e96-ef36-78d3-9d40-b0bb13f1cf4e)

**Run** · 2026-12-14 · Extraction I–VI reached a preview. The newer 14 December decisions on Tools and Organisation go further.

**Finish the approved universal Tools and Organisation rows using the Industry brief. Check all 15 Organisation nodes, independent I–VII numbering, mutual exclusion, dates and the 998 tool capstone. Preserve costs and the current retention penalty. Show both paths at game size and quantify the cumulative penalty for review. Use [#43](#t43) for reachability.**

<a id="t104"></a>

### [104 · Freljord Development Coordinator](codex://threads/01a22009-dea9-7b83-882b-1c6b85590b90)

**Run** · 2026-11-28 · Four regional trees are visible locally. The approved Troll and Notai work is still described as staged. Integration authority remains separate.

**Compare the live AVA, WIN, URS and FRO files with the FRT and NTA receipts. Produce one dependency table for Destiny, selector, shelter and support. Name the writer and recipient for each shared change, isolate independent work for [#102](#t102) and [#105](#t105), and present one integration decision with exact files and rollback scope. Keep the overlay separate.**

<a id="t98"></a>

### [98 · Check animated 3D model implementation](codex://threads/01a21f83-df4a-7953-b271-6b80be1e4968)

**Run** · 2026-11-29 · The catalog task keeps stopping on individual trait conflicts. The original request also covers recruitment and remaining field units.

**Resume the faction checkpoint. Isolate emperorsands and mageseeker_influencer for a precedence and intended-effect decision. Continue every unaffected faction through character → model → recruitment route → field unit or justified exclusion. Complete approved missing units under the lore rules. Report remaining counts by faction and prove no duplicate recruits.**

<a id="t9"></a>

### [9 · RPT - Runeterra Play Tester Thread - PTT](codex://threads/01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc)

**Verify** · 2026-12-13 · Palette B reached PLT and the regular playset was restored on 5 December. The 13 December Robotics audio retest was queued.

**Keep the old crash closed unless reproduced. Prepare one fresh 990 PLT checklist covering research visibility, three Robotics grants, Crowd Gear and the 42 sound warnings. Record ZAU grants separately. Distinguish startup, audible playback, interaction and reload. Use author-run evidence only.**

## Research, economy and laws

<a id="t5"></a>

### [5 · Update Naval Research Tab](codex://threads/01a26e94-85a8-76f1-bbda-0eb4e9170c68)

**Decide** · 2026-12-14 · Home Waters describes three ship families. Mixed fleets and regional model coverage remain uncertain.

**Show one complete regional navy and one mixed fleet using inspected model references. Map each family to a research choice and explain what happens when ships change owner. Recommend whether tradition follows hull or operator, with one counterexample.**

<a id="t8"></a>

### [8 · Update Creature Research Tab](codex://threads/01a26e30-7870-7672-af91-2bc790b78343)

**Decide** · 2026-12-13 · A natural and magical ecology replaced the rejected roster concept. Acquisition rules remain open.

**Build one native and one importing country’s route to the same eligible creature. Show habitat, trade or breeding access, what survives lost access and the payoff. Separate dragons and exclude Void entities, willing spirits and sapient peoples. Reconcile [#23](#t23).**

<a id="t13"></a>

### [13 · Audit OWB research tree overhaul](codex://threads/01a2692b-13d5-7a80-b89f-b7b0ae0c560c)

**Decide** · 2026-12-13 · The overhaul discussion narrowed to illustrated equipment icons and the risk of depicting a unique personal item as standard issue.

**Show one source-backed ordinary equipment illustration beside the current symbol at its actual research size. Identify the exact node, distinguish personal artifacts and wait for style selection.**

<a id="t23"></a>

### [23 · runeterra creature research page](codex://threads/01a26739-ddfd-7cd2-ade2-da50de945f5b)

**Verify** · 2026-12-11 · Ten rider starts were reported before the ecological redesign.

**List the ten effective tags and two negative controls. Check both rider technologies on a fresh start and show whether [#8](#t8) would accidentally remove existing access.**

<a id="t24"></a>

### [24 · runeterra infantry support research](codex://threads/01a26739-de0a-7903-abf0-9e65f2468da8)

**Verify** · 2026-12-11 · Support was adapted without changing mechanics. Later drafts may duplicate it.

**Map each visible Support line to its actual unlock and unit consumer. Compare [#52](#t52)’s draft and [#30](#t30)’s descriptions, then report only missing or misleading labels.**

<a id="t30"></a>

### [30 · tech-line-counter-descriptions](codex://threads/01a26739-e0fa-7890-a56e-28cc973735ec)

**Fold** · 2026-12-11 · The OWB screenshot explained counters without proving Azir effects.

**Use as a glossary in [#24](#t24). Keep a counter claim only where current modifiers support it.**

<a id="t31"></a>

### [31 · owb laws review](codex://threads/01a26739-e160-7942-b04b-90f527d85f71)

**Decide** · 2026-12-11 · The political laws proposal stopped before approval and #14 moved to portraits.

**Extract the first consequential law choice from the proposal. Show present versus proposed eligibility, AI behavior, cost and consequences for two different governments. Recommend one pilot with an explicit keep-current option.**

<a id="t35"></a>

### [35 · myth-in-sand-construction-debuff](codex://threads/01a26739-e2a1-7881-894c-10cb60f43e3c)

**Hold** · 2026-12-11 · The final task was an icon pipeline. Both sample icons failed visual review.

**Retain export tooling. Resume only with one confirmed placeholder, a source-backed subject and a native comparison against the accepted baseline.**

<a id="t40"></a>

### [40 · owb currency branch merge](codex://threads/01a26739-e2bb-7303-9450-7e107d00e366)

**Verify** · 2026-12-11 · Five resources, 25 deposits and a second filter row were reported. Production usefulness is unclear.

**Trace each resource from deposit to visible filter and actual consumer. Flag resources with no demand and show one supply shortage and recovery calculation before expanding deposits.**

<a id="t51"></a>

### [51 · Recent OpenAI Agents changes](codex://threads/01a26739-e80f-7ae3-b900-905bb1ceb724)

**Run** · 2026-12-11 · An old review raised global OWB balance and permission questions across a now-changed checkout.

**Diff the reported global rules against current effective defines. Separate intentional imports from unexplained changes, list distribution evidence for retained assets and return only still-live exceptions with file locations.**

<a id="t52"></a>

### [52 · Analyze OWB research and units](codex://threads/01a2455f-195f-79f1-b62d-f2f6dcc00ee5)

**Fold** · 2026-12-06 · The Fireteam text remained a draft while #24 adapted the page.

**Give [#24](#t24) the draft as a wording candidate. Retire claims without a matching unlock.**

<a id="t55"></a>

### [55 · Restore and complete the OWB page](codex://threads/01a23dc7-6172-7930-bb7c-080cf348373d)

**Fold** · 2026-12-05 · The author corrected the Basic background mapping before the larger replacement pass.

**Use the corrected mapping as a regression case for [#12](#t12). Preserve the author’s files.**

<a id="t58"></a>

### [58 · Project Manager Thread](codex://threads/01a244ea-475a-7a61-9b1f-688f70513ba0)

**Decide** · 2026-12-05 · Hexcore rewards remained open after discussion of the cramped Advanced tier.

**Using Twin Cities Signature Research, show what Tier 3 lets Piltover do before the Portal. Compare two defender rewards, timing and costs. Recommend one, pair it with [#136](#t136) and show whether the Advanced row has space. Defer cargo details.**

<a id="t60"></a>

### [60 · Astra Debugging](codex://threads/01a2464a-790d-7061-8e3a-8bc997031f65)

**Verify** · 2026-12-05 · Crowd Gear has an unlock but the affected save may predate it.

**Compare the affected save’s researched state and Enforcer availability with fresh completion. Identify whether the effect failed or never replayed. Recommend migration only if the old-save gap is reproduced.**

<a id="t61"></a>

### [61 · Runeterra Master Lead · OWB Research…](codex://threads/01a244ba-9d04-72d1-bd7a-2c56dbce9d76)

**Fold** · 2026-12-05 · The frozen OWB candidate was unregistered and later work moved to live pages.

**Use the frozen inventory to explain missing nodes in [#43](#t43). Keep the candidate out of the active registry.**

<a id="t77"></a>

### [77 · Compare OWB mechanics to vanilla](codex://threads/01a2379a-3171-76e0-bfc5-f9d10963653e)

**Verify** · 2026-12-04 · Economic checks passed on an earlier branch. Research bar interaction and reload remained open.

**Use [#9](#t9)’s evidence to check one research selection, progress persistence and reload against the current build. Preserve prior economy results with their original build.**

<a id="t78"></a>

### [78 · Compare OWB mechanics to vanilla](codex://threads/01a240f8-f534-7ca0-8a96-6d400750d89b)

**Close** · 2026-12-04 · This side conversation has only an inherited boundary and no independent request.

**Keep the parent [#77](#t77) as the evidence source. No separate assignment.**

<a id="t87"></a>

### [87 · Clarify content and strategy distillation](codex://threads/01a2379f-6aff-7fa0-a185-eff45ab4f84f)

**Close** · 2026-12-03 · The Equine entry came from an OWB tag-specific folder.

**Keep it excluded from universal requirements. Reopen only if [#8](#t8) finds a real consumer.**

<a id="t88"></a>

### [88 · Review equipment code](codex://threads/01a23a8f-879c-7e40-8c52-2ee6fcadd673)

**Close** · 2026-12-03 · The mythic relics review found no confirmed defect.

**Reopen only for a named unresolved consumer or reproducible load error in that file.**

<a id="t89"></a>

### [89 · Fix Void doctrine selection](codex://threads/01a23758-6a87-7e93-9360-19a0adc83376)

**Fold** · 2026-12-02 · The ten-page validation predates additional research tabs.

**Give [#43](#t43) the old page list as a baseline. Derive coverage from today’s registrations and keep visual validation separate from access.**

<a id="t108"></a>

### [108 · Inspect mega project handling](codex://threads/01a21b1a-8c6a-7b73-a9da-5c137b01e465)

**Close** · 2026-11-27 · The Metropolis investigation explained the Capital Architect screen.

**Retain as a reference if a specific megaproject needs a screen. No parallel framework.**

<a id="t134"></a>

### [134 · Analyze HOI4 tech for narrative fit](codex://threads/01a21498-be50-72d1-9696-bc1fecfeb5e8)

**Decide** · 2026-11-26 · The final request asked why the proposed Nami meeting might fail. The reply supplied another scene.

**Return a short plausibility critique covering location, motive, timing and what each party knows. Recommend the smallest bridge to the existing quest or dropping the encounter.**

<a id="t136"></a>

### [136 · Research HOI4 technology modding](codex://threads/01a214b1-54d3-7b51-932b-ac9d2a1aadc7)

**Decide** · 2026-11-26 · Political routes were found but none settled Zaun’s Tier 3 defenders.

**For each viable regime, show who can authorize Shimmer, who benefits and what a regime change does to an earned defender. Recommend one rule compatible with [#58](#t58) without assigning unsupported characters.**

<a id="t12"></a>

### [12 · Replace research background images](codex://threads/01a26e30-1d4c-7f61-9580-aa62a7745986)

**Verify** · 2026-12-13 · 22 replacement backgrounds were reported. Correct page ownership still matters.

**Check all 22 bindings against active tabs, including Basic from [#55](#t55). Produce a contact sheet grouped by page and flag cropped controls or inherited imagery only.**

<a id="t18"></a>

### [18 · Match the second tab’s accent colors](codex://threads/01a26914-3cb7-7a41-bbd6-a0ddd151b85c)

**Fold** · 2026-12-12 · Infantry colors were changed before broader page checks.

**Add the Infantry active, inactive and hover states to [#12](#t12)’s comparison. Keep accepted colors intact.**

<a id="t21"></a>

### [21 · Locate @Row_power definition](codex://threads/01a24b6e-990f-79a0-89b3-f257299a2cb9)

**Verify** · 2026-12-06 · The renamed technology chain may have external consumers.

**Search old and new IDs in grants, prerequisites, icons and localization. Prove a single reachable chain and identify any old-save dependency.**

## Freljord

<a id="t3"></a>

### [3 · Explore the Freljord](codex://threads/01a26e8e-cdfc-7fc2-b104-59839cc05665)

**Decide** · 2026-12-14 · Four Forge Beneath the Mountain variants exist. None was installed.

**Show the original and strongest anvil candidate at 94 × 86 with the real reward and the reason it reads more clearly. Get one named verdict.**

<a id="t6"></a>

### [6 · Find Frostguard pictures](codex://threads/01a2729a-d2b3-73f2-8a08-f17316c245b4)

**Run** · 2026-12-14 · The Raid stills were saved but Warmother issues 2 and 3 were not checked panel by panel.

**Finish those issues and the remaining artist sources. Deduplicate against the archive and show new panels inline with source, location and direct versus inferred Frostguard association. Feed [#14](#t14).**

<a id="t14"></a>

### [14 · Improve OWB law system](codex://threads/01a2692a-6a50-7e90-b496-3c200d9a5469)

**Decide** · 2026-12-13 · Frostguard portrait attempts were rejected for missing lore. The thread’s title still says laws.

**Build a Halla Ice-in-her-Soul reference sheet from primary descriptions and [#6](#t6). Mark fixed features and invention. Review one face and costume study before resuming the cast.**

<a id="t15"></a>

### [15 · Audit Freljord focus trees](codex://threads/01a269c7-3e4c-7e11-889a-ffac6336930c)

**Hold** · 2026-12-13 · Five replacement previews followed a rejected batch. Forge now has a dedicated comparison.

**Let [#3](#t3) settle the first style question. Then review The Bloodsworn Pact against its actual reward and both participants, one original and candidate at native size.**

<a id="t44"></a>

### [44 · freljord-remaining-work-audit](codex://threads/01a26739-e557-74c3-84e0-a7e1a9f27317)

**Fold** · 2026-12-11 · The older audit left regional location, art and testing open.

**Give [#104](#t104) the old gap list. Strike items already present in Azir and separate remaining overlays from native proof.**

<a id="t99"></a>

### [99 · Create Avarosan focus tree](codex://threads/01a22129-34cd-72c1-bd57-60d658c450cf)

**Verify** · 2026-11-28 · Ashe’s implementation was reported in a separate Runeterra path.

**Diff that tree against local AVA by focus ID, reward and recipient event. Send only real divergences into [#104](#t104)’s comparison.**

<a id="t101"></a>

### [101 · Develop Ursine focus tree](codex://threads/01a22003-408d-7913-8ed2-83ffb50f4e27)

**Decide** · 2026-11-28 · Recovery timing would change WIN consent and payment. Interrupted custody is unresolved.

**Finish the Ursine Phase H packet with a state table for discovery, loan, refusal, interruption and return. Preserve approved payment timing and isolate the smallest decision needed for recovery.**

<a id="t102"></a>

### [102 · Develop Troll Kingdom focus tree](codex://threads/01a22002-f659-7902-8891-be87e0f92ffc)

**Run** · 2026-11-28 · FRT has a staged tree but lacks the 30-day occupied-state defense decision.

**Finish the independent decision in the approved staging scope. Prove eligibility, timeout, state loss and cleanup. Keep FRO support disabled until both sides agree and isolate the Destiny dependency for [#104](#t104).**

<a id="t103"></a>

### [103 · Build Avarosan focus tree](codex://threads/01a21fff-24bf-7a13-9272-4cc9e61080d5)

**Fold** · 2026-11-28 · Staged Avarosan recipient events overlap #99 and #105.

**Compare event IDs and acceptance outcomes once in [#105](#t105). Keep one recipient implementation.**

<a id="t105"></a>

### [105 · Develop Notai](codex://threads/01a22003-c4cd-7212-9c4b-b950ba0ec6a3)

**Run** · 2026-11-28 · Shelter reconciliation has a staging receipt. Shared invitation and Union dependencies remain.

**Finish independent Notai content against the receipt. Trace invite, refusal, acceptance, partner loss and Union cleanup with one outcome per case. Hand [#104](#t104) the exact shared changes still needed.**

## Ionia, Ixtal and regional campaigns

<a id="t4"></a>

### [4 · Ionia Chat](codex://threads/01a26738-9963-7bd3-b602-aabfd4d79547)

**Decide** · 2026-12-14 · Three Ionian icon styles were compared. No style selection is established.

**Use a single confirmed placeholder to choose the style that reads beside Shurima and Aurma at 100 × 88. Record the chosen version before any batch.**

<a id="t10"></a>

### [10 · Ionia focus tree redesign](codex://threads/01a26739-de1a-7212-bfe4-0abeb1e78a07)

**Decide** · 2026-12-13 · The Price of Peace is a proposal. Movement balance and alternate outcomes remain open.

**Play through the same first crisis on two political paths, including peaceful nationalist unification. Show which existing focus changes hands, provincial reactions and one reversible balance choice. Identify the first decision that prevents implementation.**

<a id="t22"></a>

### [22 · ionian-lore-thread-lookup](codex://threads/01a26739-ddeb-7351-ba65-5a14c970fb14)

**Close** · 2026-12-11 · The original Ionia session was located.

**Keep its session identifier as provenance for [#10](#t10). No new search.**

<a id="t57"></a>

### [57 · Create flags for Ionia’s new provinces](codex://threads/01a247c2-8664-7831-86f8-256b0332b821)

**Verify** · 2026-12-05 · Four provincial banner sets were supplied before later Ionia work.

**Check registered tags and every required size against the current roster. Flag missing variants and accidental reuse.**

<a id="t97"></a>

### [97 · ionia-national-spirits](codex://threads/01a26739-e85f-73f3-a80e-3d330d137571)

**Verify** · 2026-12-11 · Three starting placements and a decision category were reported.

**Check each start, transfer, lost province and invalid recipient against [#106](#t106). Prove no duplicate character or stranded decision.**

<a id="t106"></a>

### [106 · Plan Runeterra focus trees](codex://threads/01a21fe6-6d00-79f0-9d3e-f4391d7e75c7)

**Verify** · 2026-11-28 · Coastal Watch was committed before the latest campaign design.

**Trace one warning from report to mobilization and expiry. Check refusal and repeated calls, then tell [#10](#t10) which existing switches can be reused.**

<a id="t34"></a>

### [34 · skarner-paranoia-audit](codex://threads/01a26739-e2a6-7221-877a-c9c79a68a2d4)

**Decide** · 2026-12-11 · Ixtal chronology ended with six questions and no implementation.

**Compare the six questions with newer Yun Tal changes. Remove answered items and present the earliest remaining Skarner decision with consequences for CRY and IXT, respecting [#126](#t126).**

<a id="t62"></a>

### [62 · LH · Ixtal commander portraits](codex://threads/01a244bb-174f-7081-9105-8da46cde2861)

**Fold** · 2026-12-05 · The Ixtal portrait handoff recorded status without a final selection.

**Consolidate the region and art notes into [#70](#t70)’s four-person review.**

<a id="t65"></a>

### [65 · Ixtal research and portrait routing](codex://threads/01a2154a-8122-79a1-80a0-a83582235b45)

**Fold** · 2026-12-05 · This discussion ended on Ixtal routing instructions.

**Use any distinct lore evidence in [#70](#t70). No coordination-only turn.**

<a id="t70"></a>

### [70 · Define nation character portraits](codex://threads/01a1ae39-0fc0-7852-9f40-44cba5cfab1c)

**Decide** · 2026-12-05 · A command dress comparison exists. No approved four-person set is established.

**Show each commander’s proposed dress and silhouette beside the strongest regional reference. Identify invented details and request a verdict per design.**

<a id="t71"></a>

### [71 · Ixtal army portrait bindings](codex://threads/01a21653-ad0b-7322-aa14-724a2edf37e2)

**Hold** · 2026-12-05 · Eight army references were identified. Art approval controls placement.

**After selection, verify large and small pairs for the four commanders and produce an exact sprite diff. Leave other roles alone.**

<a id="t74"></a>

### [74 · Expand Ixtal campaign](codex://threads/01a21ff5-c92d-79a0-9b9d-cab58d185f26)

**Fold** · 2026-12-05 · The four commanders have no established appearance in the reviewed sources.

**Preserve that uncertainty in [#70](#t70) and distinguish original design from canon.**

<a id="t109"></a>

### [109 · Ixtal (IXT) Owner](codex://threads/01a2179d-9cbd-7d03-b675-98705283401e)

**Verify** · 2026-11-26 · The owner thread ended on a coordination question with test coverage unclear.

**Reconcile IXT gameplay receipts with the current Yun Tal path. Identify the first unproven transition and its expected outcome. Keep portrait work in [#70](#t70).**

<a id="t7"></a>

### [7 · Review Bilgewater lore and focus art](codex://threads/01a272af-533d-7a03-bcb4-877191106676)

**Decide** · 2026-12-14 · Bilgewater received three style examples without a branch-level selection.

**Use one actual focus, its reward and the current icon to compare the strongest candidate at native size. Resolve the Shipbuilders overlap with [#69](#t69) first.**

<a id="t69"></a>

### [69 · Assess Bilgewater focus branch theme](codex://threads/01a237d7-46b6-76e3-9646-41f8109fd77d)

**Fold** · 2026-12-05 · The Shipbuilders preview was associated with more than one region.

**Identify the exact focus, country and sprite before [#7](#t7) uses the comparison. Preserve any intentional shared art.**

<a id="t86"></a>

### [86 · Generate General Buhru portraits](codex://threads/01a236df-dc56-7e53-891f-d6a2f5eca479)

**Hold** · 2026-12-03 · Eight Buhru portraits were revised for clothing and skin-tone variety.

**Review the revised lineup against the supplied references before choosing individual placements. No new batch.**

<a id="t93"></a>

### [93 · Make Buhru playable and lore accurate](codex://threads/01a236de-c33d-7462-8aa1-72402230d2b9)

**Decide** · 2026-12-02 · Independent Buhru and Sarah Fortune’s default start were recommendations.

**Show the opening map, control of the port, first diplomatic choice and AI response for independence versus dependency. Recommend one starting arrangement with clear consequences.**

<a id="t38"></a>

### [38 · noxus-focus-tree-runeterra-mod](codex://threads/01a26739-e446-79a1-af2a-fbd1a00134d7)

**Verify** · 2026-12-11 · The 84-focus Noxus implementation has static evidence only.

**Trace a complete path through each principle to its ending. Check blocked alternatives and whether the rewards activate [#46](#t46) exactly once.**

<a id="t46"></a>

### [46 · runeterra featured focus bookmarks](codex://threads/01a26739-e677-70a0-9922-c39213895134)

**Verify** · 2026-12-11 · Four-tier Trifarix mechanics were built separately from the tree.

**Calculate gain, threshold crossing, monthly decay and balance recovery for each principle. Report discrepancies with [#38](#t38) and duplicate spirit states.**

<a id="t41"></a>

### [41 · mudtown-focus-lore-setup](codex://threads/01a26739-e477-7842-a3d7-daeea7b8a3d3)

**Verify** · 2026-12-11 · The empty chair and No Oversight should disappear on election.

**Check every winner, delayed election and interrupted election. Require exactly one mayor and no lingering vacancy penalty after success.**

<a id="t91"></a>

### [91 · Add Mudtown mayor portraits](codex://threads/01a236d5-feda-7360-a37e-a860b935028d)

**Verify** · 2026-12-02 · The illustrated upgrade reports followed a black-square complaint.

**Check the actual texture, sprite and event for all three reports and verify one firing per completed upgrade. Keep rendering open until observed.**

<a id="t59"></a>

### [59 · Map Demacian city roads](codex://threads/01a246ff-c891-7543-a3cf-049244133102)

**Close** · 2026-12-05 · Two Demacian road references were provided without an implementation request.

**Keep the references together. Reopen for a named route or map discrepancy.**

<a id="t96"></a>

### [96 · Add Noxian Northern Shurima modifiers](codex://threads/01a236cf-e737-7863-9959-0c4edf120e20)

**Verify** · 2026-12-02 · BLZ received colony modifiers. Their lifetime needs checking.

**Compare the opening tooltip with actual effects and trace independence or ownership change to proper removal.**

<a id="t80"></a>

### [80 · Complete Shakkal nation content](codex://threads/01a23aee-d68a-75c0-8a1f-df1056e10fbe)

**Verify** · 2026-12-04 · Shakkal’s accepted 21 icons and seven scenes were installed.

**Check every binding and packaged texture. Flag only missing or incorrectly displayed assets, preserving the accepted style.**

## Targon, Shurima and the Twin Cities

<a id="t1"></a>

### [1 · Find Targon art inspiration](codex://threads/01a26913-2377-7e10-ab0a-10ac5dcb8219)

**Decide** · 2026-12-14 · Repeated Rakkor faces led to a written portrait standard.

**Use the supplied references to compare two distinct facial structures under the same approved clothing and lighting. Show portrait-size crops and settle the facial direction before expanding.**

<a id="t26"></a>

### [26 · targon qa focus fixes](codex://threads/01a26739-df7f-7f33-be5a-87712912920f)

**Fold** · 2026-12-11 · Five QA fixes and bookmark order were reported before subsequent changes.

**Add the original failures as regression cases to [#29](#t29) with the actual expected featured order.**

<a id="t27"></a>

### [27 · targon reformer trait localization](codex://threads/01a26739-df8a-7d52-9587-11af5f4b2421)

**Verify** · 2026-12-11 · Custom traits resolve statically. Their in-game effects remain unseen.

**Match each active trait to its owner, localized tooltip and real modifiers. Return only incorrect displays or mismatched effects.**

<a id="t29"></a>

### [29 · targon focus tree extraction](codex://threads/01a26739-df9d-7651-be8f-020d5bb41103)

**Run** · 2026-12-11 · The 55-focus completion superseded the 51-focus baseline. Other threads still reference older designs.

**Check the live tree against D2–D16. Trace the five opening events, route exclusions, four postwar outcomes and current Taric requirements. Publish a discrepancy list with exact IDs and one author-run route per distinct outcome.**

<a id="t32"></a>

### [32 · targon focus tree extraction](codex://threads/01a26739-e125-7eb0-b963-33d38a87fa7f)

**Fold** · 2026-12-11 · The earlier extraction ended on a missing generic alliance sprite.

**Check for a surviving consumer in [#29](#t29). Close if none remains.**

<a id="t47"></a>

### [47 · targon-cast-animated-portrait-check](codex://threads/01a26739-e718-7462-bb6f-ebc4ad6bd936)

**Hold** · 2026-12-11 · Leona and Diana loops exist as a comparison.

**Check whether the preferred loops are already bound before proposing any portrait change. Preserve accepted portraits.**

<a id="t48"></a>

### [48 · solari targon freljord renames](codex://threads/01a26739-e714-7492-a07a-a5003dd7d4fd)

**Verify** · 2026-12-11 · TAR and VOI names change with campaign state.

**Check the 990 bookmark, new start and both VOI choices. Confirm Icathia remains named on resistance and changes only upon embracing the Void.**

<a id="t50"></a>

### [50 · targon focus early events](codex://threads/01a26739-e2db-77d3-bcc4-1f25542c802f)

**Fold** · 2026-12-11 · Five previously disconnected events were wired to the opening focus.

**Supply [#29](#t29) with their trigger order, duplicate-fire guard and final state.**

<a id="t63"></a>

### [63 · LH · Targon crescent artwork](codex://threads/01a244ba-fa00-7491-9312-2ee76a5ba009)

**Fold** · 2026-12-05 · Taric v3 was waiting for review.

**Keep the exact v3 reference in [#68](#t68) and avoid a second preview stream.**

<a id="t66"></a>

### [66 · Targon · 990 research icon lore](codex://threads/01a2154a-6b72-7c62-8819-c11795c5506d)

**Close** · 2026-12-05 · The last exchange concerned routing Targon research questions.

**Retain as a source for a specific future research contradiction. No separate coordination goal.**

<a id="t68"></a>

### [68 · Targon · National focus art](codex://threads/01a21630-2d8b-7b52-8440-0b381267188e)

**Decide** · 2026-12-05 · Taric v3 exists but the earlier reward description is stale.

**Present the current factory icon and Shield v3 at native size for TAR_tarics_shield. Explain the Taric requirement, 25 Army XP and pledge flag. Confirm the flag’s consumers before claiming further benefits. Await the named choice.**

<a id="t73"></a>

### [73 · Taric reward and placement](codex://threads/01a21654-3414-7c03-8234-356ff2757677)

**Fold** · 2026-12-05 · The old analysis says no character check and XP only. Live code contains both a check and a flag.

**Correct the comparison in [#68](#t68) using the live block. Do not reuse the obsolete reward summary.**

<a id="t75"></a>

### [75 · Targon (TAR) Owner](codex://threads/01a2180b-e75f-7433-b487-41496229ba1f)

**Fold** · 2026-12-05 · The owner traced the crescent tree before later completion.

**Use [#29](#t29) to prove which tree is selected and [#68](#t68) for the sole art choice.**

<a id="t76"></a>

### [76 · Trace old Targon focus references](codex://threads/01a243ce-9634-7fd2-852a-ad2cb2b0d38c)

**Close** · 2026-12-05 · An older 21-focus draft was found outside the active tree.

**Retain for historical comparison only. No restoration.**

<a id="t121"></a>

### [121 · Design Targon focus tree](codex://threads/01a2018a-a879-76b3-a9b0-3783c1131b24)

**Fold** · 2026-11-22 · The older three-doctrine implementation predates the unified tree.

**Check which approved outcomes survive in [#29](#t29). Flag story losses without reinstating obsolete systems.**

<a id="t20"></a>

### [20 · Map surviving Sunborn](codex://threads/01a267f5-8c33-7202-9e36-9ca97297c4f5)

**Decide** · 2026-12-12 · The Icathia audit found recovery mechanics but no agreed immediate civilian objective.

**Sketch one evacuation with distinct roles for Jax, Zilean and residents. Show refusal, failure and success against the existing civil-war timeline. Identify the first new story decision and mark invention.**

<a id="t39"></a>

### [39 · moonstone-quest-lore-verification](codex://threads/01a26739-dfb9-7ba0-8c09-e612bf01fb70)

**Verify** · 2026-12-11 · Moonstone retry passed static checks but renewal of an existing idea was uncertain.

**Test refusal, expiry, retry and renewal against [#132](#t132)’s loss cases. Require one active petition, no doubled benefit and one reachable recovery route.**

<a id="t42"></a>

### [42 · planner-progress-gap-check](codex://threads/01a26739-e48e-7251-acf2-369022e24f98)

**Decide** · 2026-12-11 · The Great Hunt was recovered from two author messages.

**Convert those decisions into a sequence showing who starts the hunt, how the three participants react and what ends it. Mark any remaining choice separately from established intent.**

<a id="t45"></a>

### [45 · lawless-slavery-spirit-debuffs](codex://threads/01a26739-e621-72b2-9a08-fd0951c28521)

**Decide** · 2026-12-11 · Xerath’s abolition storyline drifted toward a liberator framing.

**Show one opening incident, the affected households’ response and the player cost of restoring order. Compare it with the current spirits and seek a verdict on motive and consequence.**

<a id="t64"></a>

### [64 · LH · Shurima maritime artwork](codex://threads/01a244bb-07b9-7d83-936d-1a62052ad36d)

**Fold** · 2026-12-05 · Three maritime candidates have source triggers.

**Use those three as the evidenced subset in [#72](#t72). Preserve missing scene identities as unknown.**

<a id="t72"></a>

### [72 · Azir · Shurima (SHU)](codex://threads/01a20190-4e87-7d42-a44b-4b6ae0b33063)

**Hold** · 2026-12-05 · The six original maritime scenes could not all be identified.

**Match the known scenes to exact events and rewards. Recover the remaining three only from original evidence. Leave unidentified art unassigned.**

<a id="t81"></a>

### [81 · Add Shurima event styles](codex://threads/01a23e7d-61ff-7db1-b0fc-fb8044e4302b)

**Verify** · 2026-12-04 · The opt-in event layout was implemented after scope changes.

**Confirm one opted-in and one ordinary event render independently, including long text, image area and choices. Reuse [#82](#t82)’s six-event comparison.**

<a id="t82"></a>

### [82 · Verify audio quote assignments](codex://threads/01a23b0d-f824-7eb1-9529-9e5cf92521ab)

**Fold** · 2026-12-04 · The final request concerned six event layouts despite the audio title.

**Use the 500 × 176 mockups as comparison material for [#81](#t81), with no second layout implementation.**

<a id="t85"></a>

### [85 · Develop Shuriman myth iconography](codex://threads/01a23ba1-a989-7b80-9880-1d547270859b)

**Decide** · 2026-12-03 · The myth emblem was overcomplicated and the author requested a simple replacement.

**Compare a single eagle or broken Sun Disc against the original at target size with the reward explained. Keep one subject and wait for selection.**

<a id="t116"></a>

### [116 · Align the XER tree](codex://threads/01a11446-39ca-7881-80be-02121cbe00ac)

**Verify** · 2026-10-07 · Xerath alignment was reported in a separate worktree.

**Check current coordinates, overlaps and displaced connectors against that patch. Return a diagram of remaining collisions only.**

<a id="t118"></a>

### [118 · Add Azir assets to Shurima](codex://threads/01a113cf-e965-74e2-968b-7887d4d968e7)

**Close** · 2026-10-07 · Two Emperor’s Guard clips were wired to infantry.

**Retain as a working reference. Reopen for a missing binding or incorrect playback.**

<a id="t120"></a>

### [120 · Set up HOI4 focus lore writer](codex://threads/01a1144b-c7fb-7d70-a368-71b9d7c90fc8)

**Decide** · 2026-11-05 · Fourteen proposals were classified but later changes may have resolved some.

**Refresh the callers. Start with Shuriman Heritage, assassination aftermath and the Policy Council. Present one remaining decision at a time with actor, timing and consequence. Resolve the technical Library check independently.**

<a id="t122"></a>

### [122 · Map Remaining Shurima Countries](codex://threads/01a20b4b-594d-76e0-b475-6adea3b01ab0)

**Verify** · 2026-11-24 · SHU-F1 was committed. Fallback handling sits outside that change.

**Check both Our Leader choices under missing-character conditions and share the expected result with [#17](#t17). Do not create a second repair.**

<a id="t125"></a>

### [125 · Add Piltover institutional endgames](codex://threads/01a20b6c-68e6-7041-b507-e32fcedb3869)

**Verify** · 2026-11-26 · Tikras withdrawal and the separate Portal project were addressed in different layers.

**Trace the withdrawal default and alternative through both scenes. Compare event and sprite coverage with [#127](#t127). Leave the Portal reward to [#58](#t58).**

<a id="t126"></a>

### [126 · Clarify CRY focus tree lore](codex://threads/01a2156e-b0a4-7451-98e4-6b9c62f68d1c)

**Close** · 2026-11-26 · The CRY note records the author’s Skarner direction.

**Use as a constraint in [#34](#t34). No new storyline.**

<a id="t127"></a>

### [127 · Add Zaun institutional endgames](codex://threads/01a20b6c-224e-7613-93d6-7346fc71676b)

**Run** · 2026-11-26 · The Twin Cities ledger found both Tikras scenes, event script and sprites absent from RC13.

**Compare the current candidate manifest with all 20 milestone assets and their consumers. Produce an exact missing-file list and separate rights, packaging and rendering status. Do not publish or rebuild from the old manifest.**

<a id="t128"></a>

### [128 · Separate the overlapping elements](codex://threads/01a2156b-38f9-7043-836f-d7ba24ed11b4)

**Hold** · 2026-11-26 · A one-crate comparison sits on a disabled focus.

**Confirm the comparison remains isolated from normal play. Await a named version choice before live replacement or removal.**

<a id="t131"></a>

### [131 · Reconcile Shurima and Targon sprint](codex://threads/01a20b0c-270c-7e42-856f-740c54c5303e)

**Verify** · 2026-11-24 · RC08 defector choices and adviser thresholds were left as proposed tests.

**Locate their current IDs before testing. Compare shelter and refusal, then check both adviser thresholds, cost, reversal and reload. Record missing routes separately from failed ones.**

<a id="t132"></a>

### [132 · Verify Shurima events](codex://threads/01a2156d-08be-79e2-8bea-d61433467dba)

**Fold** · 2026-11-26 · Loss of Targon or Diana was addressed independently of the retry patch.

**Give [#39](#t39) both disappearance cases and the expected exile search. Keep a single petition state table.**

<a id="t135"></a>

### [135 · Audit country BOP needs](codex://threads/01a2165a-3cd1-7ea0-a724-4a026475ccc8)

**Decide** · 2026-11-26 · Two balances of power were recommended before subsequent campaign designs.

**Compare Ionia and resistant Icathia with [#10](#t10) and [#20](#t20). Recommend a new meter only if it expresses a recurring choice existing systems cannot handle. Preserve all existing balances.**

<a id="t137"></a>

### [137 · Create country to-do lists](codex://threads/01a212e0-8627-7522-abc6-dadd94e8e2cf)

**Decide** · 2026-11-26 · A broad country checklist narrowed to two Shuriman adviser art choices.

**Show the actual Imperial Engineers and Provincial Delegates sources side by side, with crop, role and provenance. Let [#131](#t131) own gameplay checks.**

## Assets, presentation and sound

<a id="t11"></a>

### [11 · Collect League Universe assets](codex://threads/01a26e5d-8600-7553-a0bd-47a0c4c48559)

**Fold** · 2026-12-13 · Five Twin Cities names remained unmatched and animations were structurally checked only.

**Feed [#98](#t98) the unresolved aliases for Heenot, Chross, Margot, Finn and Marcus. Search again only for an actual missing role.**

<a id="t16"></a>

### [16 · Collect champion default audio](codex://threads/01a269c5-2107-7821-822f-22418e6287db)

**Hold** · 2026-12-12 · The audio-titled thread ended with 536 portfolio artworks and blocked sources.

**Use Coverage.csv to target missing cards required by [#6](#t6) or a named portrait. Keep blocked entries explicit and avoid a full redownload.**

<a id="t25"></a>

### [25 · runeterra radio station restore](codex://threads/01a26739-ddf6-77b3-aece-3c1e149253ad)

**Run** · 2026-12-11 · An imported session stopped after the author requested regional stations instead of adding every track.

**Work exclusively in the separate Runeterra Radio mod. Trace why three songs dominate, restore missing stations above vanilla and use a curated regional sample. Show eligible counts and normalized weights by region, with a fallback for empty pools. Leave Azir untouched.**

<a id="t33"></a>

### [33 · league-login-videos-download](codex://threads/01a26739-e24b-7592-914b-da97914388f3)

**Close** · 2026-12-11 · 174 login videos were reported downloaded exactly once.

**Reuse the archive for [#56](#t56). No bulk download.**

<a id="t54"></a>

### [54 · Download LoR foe character images](codex://threads/01a247e3-8714-7a23-a231-010255b31daf)

**Close** · 2026-12-05 · The requested 19 Champion Foe illustrations were delivered.

**Reuse the level-one originals for named needs only.**

<a id="t56"></a>

### [56 · Update animated champion portraits](codex://threads/01a22146-6292-7780-be3b-65632f3d73e2)

**Verify** · 2026-12-05 · K’Sante was bound but the original request covered other missing login screens.

**Cross-check [#33](#t33) against [#100](#t100). Identify genuinely missing eligible loops, confirm K’Sante’s two large slots and preserve the small adviser portrait.**

<a id="t83"></a>

### [83 · Find prior resolution attempt](codex://threads/01a23d93-e06a-7a13-bd39-d9f2cacdd5c0)

**Verify** · 2026-12-04 · A map-wide terrain change addressed the suspected cause without proving the visible result.

**Compare identical Bilgewater camera positions at the original and wider zoom plus an unaffected coast. Check channel visibility and shoreline loss. Require evidence before another shader change.**

<a id="t84"></a>

### [84 · Create Runeterra division icons](codex://threads/01a23aa7-f071-7912-ac39-b6b33506a399)

**Decide** · 2026-12-04 · Division icon sheets exist for roles, regions and technologies.

**Map requested categories to actual selectable entries. Show the most easily confused pair at picker size before expanding the set.**

<a id="t90"></a>

### [90 · Update faction icons and goals](codex://threads/01a2376e-9e5f-77f0-ab51-420bfa545c65)

**Verify** · 2026-12-02 · Faction logos were installed in ignored paths. Creation and invitation were unverified.

**Check packaged textures and sprite references for each changed faction. Prepare one creation and invitation case with expected logo and goals.**

<a id="t92"></a>

### [92 · Organize League champion models](codex://threads/01a236d1-dd2b-73e3-897a-41842df24a19)

**Close** · 2026-12-02 · 181 models were organized with 18 name overlaps preserved.

**Use hashes and animation lists for [#98](#t98) when selecting a model. Keep alternate versions.**

<a id="t94"></a>

### [94 · Generate building model concepts](codex://threads/01a23720-ef32-73c2-b4bd-363859d48d78)

**Decide** · 2026-12-02 · Separate regional concepts conflicted with global building-ID bindings.

**Offer one shared building family across three common building types at map scale. Identify which regional variations have a real separate binding before proposing more.**

<a id="t95"></a>

### [95 · Diagnose coastline rendering artifacts](codex://threads/01a236ce-4420-7df0-81a6-a5919bcf3c6e)

**Fold** · 2026-12-02 · The reflection comparison predates #83’s shader change.

**Use the original zoom and reflection toggle as controls in [#83](#t83). Avoid another independent fix.**

<a id="t100"></a>

### [100 · Find why animated portraits are unused](codex://threads/01a21f83-0de5-7412-8a6b-81f93f9351d2)

**Fold** · 2026-11-28 · The animated portrait script counts local references only.

**Refresh it for [#56](#t56) and distinguish unused local files from absent sources and inherited bindings.**

<a id="t123"></a>

### [123 · Add League-style loading bars](codex://threads/01a20c85-d42f-73d2-ae63-92e5601109a2)

**Verify** · 2026-11-24 · The custom loading panel was installed before wallpaper testing.

**Use [#124](#t124)’s ultrawide case to check bar position, status text and image overlap once.**

<a id="t124"></a>

### [124 · Fix All The Wallpapers](codex://threads/01a20d30-0775-76e1-aed6-e0dd6e29b400)

**Verify** · 2026-11-24 · 96 files were upscaled. The knight composition is still unproven.

**Check the knight at 3440 × 1440 for full coverage and a visible helmet below the bar. Keep [#130](#t130)’s Yasuo experiment separate.**

<a id="t129"></a>

### [129 · Check Azir audio assets](codex://threads/01a2160a-c030-7e31-b48a-136efbd469c3)

**Hold** · 2026-11-26 · 153 Azir clips were registered without event consumers.

**For a named event, identify one suitable existing cue, timing and fallback. Avoid registering another collection before a consumer exists.**

<a id="t130"></a>

### [130 · Fix wallpaper black bars](codex://threads/01a2160a-2311-7fa3-acfc-d5a81fa4dfad)

**Verify** · 2026-11-26 · PT-022 was queued for two identical Yasuo textures. No three-size result was found in the tester conversation.

**Use PT-022 at 1280 × 720, 1024 × 768 and 2560 × 1080. Record bars and cropping separately for each. Keep other wallpaper files unchanged.**

## Maintenance, release and previous coordination

<a id="t19"></a>

### [19 · Audit worktrees for merging](codex://threads/01a268c8-5173-7bd1-b265-6b4d2ad8d6f5)

**Close** · 2026-12-12 · The two examined tips were already in main. Fatoch was explicitly excluded.

**No merge. Reopen only on new divergence within the requested scope.**

<a id="t28"></a>

### [28 · hoi4 runeterra mod load order](codex://threads/01a26739-e11b-7363-8a83-745ba8c7089c)

**Verify** · 2026-12-11 · Stale local overrides and a missing dependency were reported against an older playset.

**Compare current descriptor and latest load evidence for one disputed file. Identify the winning path before proposing launcher changes. Reuse [#9](#t9)’s later four-mod evidence.**

<a id="t36"></a>

### [36 · commit-scope-json-staged-push](codex://threads/01a26739-e377-7732-87d8-205e78eddb35)

**Close** · 2026-12-11 · The regional resource batch was committed and pushed.

**Use the recorded revision for [#40](#t40). No repeat publication.**

<a id="t37"></a>

### [37 · git status diff commit push](codex://threads/01a26739-e0f3-75d2-a5e1-466fee482855)

**Hold** · 2026-12-11 · A cleanup proposal stopped before deletion.

**If disk cleanup is requested, separate reproducible candidate output from unique receipts and provide a dry-run inventory. Leave files intact.**

<a id="t49"></a>

### [49 · staged changes commit](codex://threads/01a26739-e731-7851-883e-1a6193ae0dd3)

**Close** · 2026-12-11 · The background scan stopped after the commit task.

**Keep the commit receipt. No new scan or Git operation.**

<a id="t53"></a>

### [53 · Fix HOI4 mod validation errors](codex://threads/01a247e9-0859-7103-8100-d03bd914ab63)

**Fold** · 2026-12-05 · Earlier folio parser fixes preserved rewards and the 13-day timeout.

**Give [#17](#t17) the timeout and AI behavior as regression checks. Do not duplicate the folio repair.**

<a id="t67"></a>

### [67 · Delivery Watch · Runeterra](codex://threads/01a2018c-2bd2-7d70-87b0-54518b280cb7)

**Close** · 2026-12-05 · Delivery Watch ended with a reporting arrangement.

**Keep as historical context. No wakeups or status-only work.**

<a id="t79"></a>

### [79 · Find remaining Azir work](codex://threads/01a237f1-464e-71d1-a713-30d94daf2fa6)

**Fold** · 2026-12-04 · The broad completion map exists and cannot prove delivery on its own.

**Use the map as an index. Update only rows backed by new evidence from the named work, avoiding another project-wide inventory.**

<a id="t107"></a>

### [107 · Develop Runeterra focus trees](codex://threads/01a21ff9-ca83-7240-85f3-f78ad5c28731)

**Close** · 2026-11-28 · Notai was proposed before the later approval and staged work.

**Use [#105](#t105) as the continuation. No second design.**

<a id="t110"></a>

### [110 · Report regional lore and gaps](codex://threads/01a21800-7fc7-7863-9747-dd9c60a3c5aa)

**Fold** · 2026-11-26 · The regional report predates newer country-specific decisions.

**Route unresolved evidence to [#34](#t34), [#42](#t42), [#45](#t45) and [#120](#t120). Retire contradicted findings.**

<a id="t111"></a>

### [111 · Import Trello board into Codex tracker](codex://threads/01a120f9-f5a1-7571-80db-462dd398b21b)

**Close** · 2026-10-09 · The local board import served an earlier workflow.

**Keep historical reference only. No board sync.**

<a id="t112"></a>

### [112 · Launch current Azir iteration for playtest](codex://threads/01a12098-f34e-7710-80e4-fbf0d3103412)

**Close** · 2026-10-09 · The author took control of the earlier launch.

**Use [#9](#t9) for subsequent receipts. No repeat launch.**

<a id="t113"></a>

### [113 · Check mod code for patch readiness](codex://threads/01a1133f-f897-70e0-89b9-a44b2fcdfa77)

**Close** · 2026-10-06 · Planner and board references were recorded.

**Use current checkout guidance. No new planning pass.**

<a id="t114"></a>

### [114 · Commit & push](codex://threads/01a1137c-b795-7b93-8530-1218f37d11f0)

**Close** · 2026-10-06 · Commit classification safeguards were implemented.

**Keep the existing scope checker for an explicitly requested commit. No staging.**

<a id="t115"></a>

### [115 · Fix nonworking features](codex://threads/01a113c3-a162-7f11-8998-0332806da16c)

**Hold** · 2026-10-07 · The last response handed Back and Esc testing to the author.

**Reopen only on a current menu regression with the exact navigation path. Preserve accepted menu work.**

<a id="t117"></a>

### [117 · Improve focus menu readability](codex://threads/01a113cb-b4fe-74e2-8425-c16813af34eb)

**Close** · 2026-10-07 · Menu and focus readability changes were consolidated.

**Keep the accepted layout. Reopen only for a named regression.**

<a id="t119"></a>

### [119 · Consolidate Azir changes into Runet](codex://threads/01a1144e-4384-7002-bee1-cee9041ff7a9)

**Hold** · 2026-10-07 · The older sprint anticipated a future Shurima release.

**Keep release authorization separate from development. Use [#127](#t127)’s candidate evidence when a release is requested.**

<a id="t133"></a>

### [133 · Clean mod error log](codex://threads/01a20d36-8acd-7d72-8983-a51888435257)

**Fold** · 2026-11-26 · An older log pass proposed regional AI changes.

**Check whether the four regional warnings still exist in a current log before adding them to [#17](#t17). Retire stale signatures.**
