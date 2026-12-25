# Twin Cities · 990 national focuses

The author requested implementation of the second redesign on 19 December 2026 in [the Twin Cities discussion](codex://threads/01a28b41-5f09-73f0-87eb-9890440ae65d).

## Editing the live trees

Edit [TC_ZAU.txt](../common/national_focus/TC_ZAU.txt) and [TC_PLT.txt](../common/national_focus/TC_PLT.txt) as ordinary HOI4 scripts. These are the source of truth. Saving the files completes the edit. No generator, catalogue, Python or Node step is required.

- Change coordinates, prerequisites, mutual exclusions, availability, rewards, shortcuts and chapter placement in the relevant tree. Keep focus IDs stable. Check partner conditions in the other tree before changing a requirement.
- Follow scripted references into the corresponding TC files in common/scripted_triggers, common/scripted_effects, common/decisions, common/ideas, common/on_actions and events. Check both countries for shared effects.
- Edit English titles and descriptions in [the focus localisation](../localisation/english/TC_institutions_l_english.yml) and related TC files in localisation/english. Preserve the UTF-8 BOM.
- Inspect [focus sprites](../interface/TC_focus.gfx), [chapter sprites](../interface/TC_chapters.gfx), [chapter GUI](../interface/TC_chapters.gui) and [inlay definitions](../common/focus_inlay_windows/TC_chapters.txt) when checking layout. Preserve approved art and shared bindings.
- Historical authoring tools are local only. Do not regenerate these files or use a historical catalogue to reverse direct edits.

## Starting a campaign

Use the local Azir checkout with Workshop Runeterra in a fresh campaign. ZAU begins as Piltover's subject with Vander alive. The subject name is the Undercity. Releasing it restores Zaun through existing country localisation. Z091 opens negotiations. The first successful founding, Z092 through Z097, is recorded once. Z104 confirms the national settlement. Changing government through Z207 or P209 leaves this history intact.

The first political priority is a change of mandate. Vander's wards protect families and seek a treaty. Silco's movement must settle the revolutionary debts. The Firelights can organize relief or resist repression. Glasc uses creditor leverage, Sevika brings district delegates together and an uprising can establish a congress. The corresponding 990 outcomes are campaign divergences. The Council and Vander are the starting authorities in country history. A government programme changes who exercises institutional powers without scripting a portrait replacement or a death. Piltover can fund a public charter, inspectorate, merchant republic, industrial executive or company congress.

Open Institutional hearings under the national balance of power with By Blood Alone and an active balance. Otherwise open Decisions and look for Institutional hearings. Government, justice and security count in both cities. Zaun also counts industry and essential services. Piltover counts knowledge and commerce. Public control contributes −20, contested control 0 and exclusive control +20. Transfers replace previous ownership. The first mandate starts a 180-day confidence term. War or low stability permits an early challenge. Emergency authority expires after 90 days unless superseded.

Use Z164 and P149 to declare intentions. The diplomacy category shows the current matrix cell, freight and agreement status. Opening the crossing is independent of the mandate. Z167 and P153 build the two approaches. A one-sided reservation can be exploited for 30 days. Z168 and P154 take 14 days.

- Unification requires both Common Future declarations, equality, peace, the Accord and public justice and government. Neither city may have an exclusive office. Both need at most −60 to convene and −80 to ratify. Both signatures are required. The four forms preserve both commands. An additional, irreversible central merger requires two separate signatures and transfers Zaun to Piltover.
- Dependency requires both National Primacy declarations, sovereignty, both balances at +100, seven live international operations on each side and specialist production. The Directorate can pair with either corporate constitution. Four bilateral stages culminate in Z206 and P208. Expired signatures can be renewed through decisions. The partner's specialization is represented by asymmetric military and industry modifiers. Route interruption suspends output, with 30 days to restore service. Collapse creates a 270-day conventional replacement period.
- A matrix cell identifies opportunities. It never grants a free annexation or forces a war. Corporate capture requires a controlling bid and holdings. Recognition, a limited compact, refusal, independent operations and military escalation are separate actions.

## Audit repairs · 990 campaign

The [implementation request](codex://threads/01a28b41-5f09-73f0-87eb-9890440ae65d) covers the political, commercial and treaty defects in the grand audit.

### Zaun first

Z091 now requires the sitting government's own bid as well as district readiness, defence and a funded quarter. A change of cabinet closes a pending petition. A transfer records the government that secured it. Liberation records the government that declared the war. Z092–097 honour that record after succession. A wartime victory does not sign a Piltovan guarantee. Either side can propose a new one and Z102 ratifies it. Both Z102 and Z104 are required to enter the convention.

| Mandate | Bid | Lasting consequence |
|---|---|---|
| Ward government | Z029 | Mediation courts. After Z030 retirement elected stewards carry the ward programme. |
| Revolutionary council | Z039 | Liberation reserve. A refusal can bring volunteers. The original leadership dispute survives unrelated commercial disputes. |
| Popular federation | Z057 | District reconstruction funds and local equipment. |
| Directorate | Z069 | A voluntary transfer costs 75 PP and pays Piltover 40. Only the purchase grants commercial credit at Z095. |
| Coalition | Z078 or Z079 | District representation survives cabinet changes. |
| Revolutionary congress | Z088 or Z089 | Militia committees and a choice of rebuilding crews or trained reserves. |

The hospital investigation can precede the missing patient. A surviving witness, private sponsorship and retirement let the wards identify Vander as Warwick and choose family care or supervised isolation. This is a conditional 990 story result represented by mutually distinct care states. Existing country portraits remain unchanged. The ward succession follows the original mandate rule in the live Zaun tree. See [Riot's Warwick biography](https://universe.leagueoflegends.com/en_US/story/champion/warwick/) and the [character ledger](<Runeterra Character Catalog - Twin Cities source ledger.csv>).

Z118 establishes the industrial settlement. Pay for seven separate mills, issue the monopolies and register each company in a market with room. A market holds four operations. Deployment takes 14 days. The Shimmer monopoly requires ten advanced carbines through commissioning. Production still requires the licence, a functioning military factory and control of the Sump. Z128 settles the board challenge before Z130. A host can service outstanding debt after withdrawing its grant. Loss of industrial authority suspends the dependent benefits. A controlling interest requires sovereign Zaun and a new accepted bid after foreclosure.

### Piltover and the institutions

An institutional hearing occupies the assembly for 30 days and locks its office for 90. Executive transfers require an open session and start a fresh 180-day term. A company government must yield its mandate for public control. Crisis focuses respect the ballot schedule, with war and low stability as exceptions. The AI can revisit its declaration and transfer offices. Each government can see its counterpart's declaration after both have stated a policy.

Public Charter administrations settle the merchant dispute and complete P032 before entering the convention. The inspectorate can void a fraudulent controlling interest. Merchant insurance must precede the seizure, and each incident pays at most once. The Executive needs P070 and a prestige project. Congress needs P086, a chair and four interests with operating premises. The minority veto protects the smaller trust at P080. One Executive order or two Congress orders can run at once. Each order ships actual equipment. Two distinct ports can serve all seven lines. Contracts suspend during route loss while paid domestic investment survives.

The four protectorate offers each cost Piltover 100 rifles on acceptance. Exclusive procurement and company jurisdiction impose costs on Zaun. Accepting the final protectorate creates actual subjecthood. Withdrawal releases Zaun only if the agreement established that relationship. A later secession no longer leaves the intervention route blocked by an old acceptance.

### The two declarations

| PLT / ZAU | Common future | Separate sovereignty | Primacy |
|---|---|---|---|
| Common future | A · Convention and four constitutional forms | B · Recognition with six months of transit rights | C · A controlling shareholder may request voluntary submission |
| Separate sovereignty | D · Delegated budget under home rule | E · Reciprocal customs inspections for two sovereign states | F · Exercise a Gate proxy to contest Piltovan commerce |
| Primacy | G · Intervention and a district defence vote | H · Preferential terms and substitute suppliers | I · Competition or four negotiated stages of Dependency |

A declaration creates opportunities. Either party may refuse an offer. C requires a live lien and two independent countries at peace outside factions. Piltover alone decides whether to submit. E distinguishes subjecthood from independence.

### Freight and command

An Accord requires overlapping live offers once both approaches are built. Normal freight claims lapse after 180 days. A temporary occupation of an approach suspends trade without dissolving a signed union. Shared research licences lapse on dissolution. The central merger requires separate signatures and excludes independent command afterward.

The Concordat protects the southern and northern markets, with joint terms for overlapping Bilgewater concessions. Every 60 days Piltover pays 80 rifles and Zaun pays 12 support equipment. The recipients get 60 rifles and 10 support equipment after depot costs. Commercial orders give 2% output at stage III and 6.5% under specialization. Peak command requires outward activity on both sides through an offensive war, control of non-core territory or operations in three markets. Defensive wars require mutual assistance. Front-specific penalties and lost independent capabilities continue during a supply interruption.

A broken link gives 30 days of grace. Seven days of reliable service restore the route. A single day cannot reset the clock. Collapse requires 270 days, 120 rifles, 20 support equipment and 10 army experience per city. Z216 and P218 handle the first reconstruction. The repeat decision pays the same material costs. Renewed specialization takes at least 154 days after fresh deliveries.

## Direct verification

Check changed IDs and references, reciprocal exclusions, alternative prerequisites, indirect completion checks and partner scope. Verify sprites and localisation resolve. The optional repository validator can report unrelated issues.

```
python -B tools/validate_hoi4_mod.py
```

The checkout contains 424 dedicated focus icons and ten retained bindings. The two former trees retain their authored bindings with selection weight zero.

### Focus artwork · 22 December 2026

Z001 follow-up — the author requested both Arcane-inspired compositions. [A](../diagnostics/twin-cities-review/Z001-v2-0.png) emphasizes Vander as host. [B](../diagnostics/twin-cities-review/Z001-v2-1.png) emphasizes the Last Drop as a meeting place. Both use a tankard and replace the candles. Reviewed at 89 × 81. Neither is selected or installed.

The author rejected the repeated badge treatment and wants custom focus illustrations for both cities at the standard of the other nations. The 211 Zaun and 213 Piltover files in `gfx/interface/goals/twin_cities` count as technical coverage only. Preserve the ten retained bindings and any accepted work. Review each replacement at 89 × 81 against its actual reward before installation.

Z001, Meet at the Last Drop — the author approved making a preview on 22 December. [Version 1 at 89 × 81](../diagnostics/twin-cities-review/Z001-v1.png) uses the blue-green window and counter from the existing event illustration. Four candles evoke “Four places at the table” (tc_zaun.1). The focus grants 50 political power and opens the choice between shelter and contacting the wards. The illustration leaves both outcomes open. Checked the transparent PNG at native size and against a dark background. Installation awaits approval.

Historical validation baseline. The focused verifier checks script structure, localisations, flag producers, event calls, all 434 focus IDs, positions, DDS registrations, alternatives, exclusions and 120 combinations of initial mandates and freight policies. The scenario suite reads the game conditions and checks all 55,296 permanent choice masks, all 11 mandates across 243 institution assignments each, the 30 government pairs, 36 declaration and freight settings, 5,120 sector combinations and founder continuity. The treaty suite exercises signature expiry, renewals, interruptions and reconstruction. These are bounded script simulations with explicit external assumptions. Native campaign timing, AI, balance, reload and multiplayer remain unverified. The repository validator also reports 94 issues outside this change, in Demacia, generic shared focus localisation and the two OWB infantry keys.

## Second audit repairs

- **Zaun** keeps one petition route per constitutional state. Reopening Home Rule withdraws its privileges and representation. Recognition, delegated budgets and ordinary petitions cannot be initiated over one another. A firm can redeploy in 14 days. The AI can move one firm out of a shared market to reach three markets.
- **Piltover** checks live representation, can renew broken reciprocal guarantees and needs an actual port refusal and a current corporate constitution to contest a lease. Ending a voluntary protectorate leaves earlier agreements intact unless the player also withdraws those.
- **Outcomes B–H** share negotiation locks. A subject Piltover can request release even after declarations change. Refusal or expiry permits a player to fight for independence within the 120-day notice period. Either city can offer customs inspections. Proxy intervention respects the hearing and office clocks. District defence can renew. Substitute suppliers mitigate procurement costs while withdrawal ends the terms.
- **Unification** shares one annual project. Peaceful separation preserves the draft for up to 180 days while eligibility holds. War, political rupture or expiry requires matching forms and 35 PP per city to recommit reserves before fresh votes. A merged Piltover keeps freight while it owns and controls 50 and 52.
- **Dependency** requires mutual defence at signing. Only loss of an active specialization starts repeat training. Commercial or office failures suspend peak output under the existing 30-day deadline and seven-day recovery rule. Emergency hearings can restore exclusive offices. Voluntary withdrawals, incompatible mandates, war between the cities or loss of sovereign command still end specialization. Stand down or exit explicitly before pursuing conflicting mobilization. Active exposure imposes −25% attack and defence against designated opposing fronts. Collapse still impairs independent command generally.
- **Static evidence** includes the simulations in scenarios.py and treaty_cases.py. Equal base factory capacity gives +31.5% for Zaun and +38.5% for Piltover from specialization and orders alone, compared with +14% from combined command and freight. These totals exclude other spirits, changes in factories, technology, logistics, military casualties and downtime.

## Focus cleanup · 20 December 2026

The [19 December chapter preview](codex://threads/01a28b41-5f09-73f0-87eb-9890440ae65d) informed the [implemented atlas layout](codex://threads/01a291f2-89ec-7910-9a06-ce422469a28b). Both trees use two chapters per row, three rows, six native shortcuts and the chapter and branch at the top of each description. Chapter order adds no progression gates. Each tree opens on its original first focus. The continuous focus panel has a reserved area below the crisis branch.

| Chapter | ZAU shortcut and destination | PLT shortcut and destination |
|---|---|---|
| I | Lanes · Z001 | Progress · P001 |
| II | Government · Z047 | Government · P043 |
| III | Recognition · Z091 | Industry · P108 |
| IV | Industry · Z131 | Undercity · P149 |
| V | Expansion · Z173 | Expansion · P163 |
| VI | Two Cities · Z199 | Two Cities · P201 |

The 216 ZAU and 218 PLT focuses retain all 753 catalogue connections. The first cleanup had 586 drawn links. This pass moved 55 Zaunite and 42 Piltovan cross-branch links to completion checks and restored eight local Zaunite connections as lines. The result is 497 drawn links, 228 additional domestic completion checks and 28 partner checks. Only Z001 and P001 open without a focus predecessor. Hover over the other branch entrances to see their requirements. All 22 ZAU and nine PLT exclusion pairs remain reciprocal. A mandate can still change through a confidence vote.

Visible links use prerequisite blocks. Additional completion checks appear in availability conditions. When moving a branch, check both types, the chapter gutters and continuous-focus clearance.

P159 and P213 now check the four districts and the district certificate before offering a transfer. Neither can offer it during war between the cities. P159 keeps its independent trade outcome. Test coverage includes loss of each district, refusal, competing offers and the independent alternative.

Keep the 49 hearing actions consistent across both menus. The panel test compares each action's triggers, cost, effects and AI rules and evaluates category visibility with By Blood Alone enabled and disabled, with and without an active balance. The underlying office score drives treaty eligibility in both cases. The treaty simulation credits the current OWB support model to its support equipment archetype. The focused verifier, scenario suite, treaty suite and both fresh launcher previews passed locally. The repository validator still reports the 94 unrelated issues above.

## Native chapter decoration · 20 December 2026

ZAU Chapter I was the first prototype. Both trees now reference [native inlay definitions](../common/focus_inlay_windows/TC_chapters.txt) and [GUI components](../interface/TC_chapters.gui). Each chapter has an illustrated title strip, two narrow side rails and a footer. The 35 branch plaques occupy separate windows in the gutters. The illustrations stay inside the headers so the center remains clear for focus interaction. No full-screen background was enabled. The [old map-leaking scripted GUI](../common/scripted_guis/PIL_ZAU_focus_backgrounds.txt) remains disabled.

The six ZAU seals read Undercity while subject to PLT. Independence restores Zaun. The shared union or central merger uses a combined crest on Chapter VI. The inlays use the viewed country's original tag, local DDS files and the existing game fonts. No inlay depends on a DLC check. The gapped layout uses the 96 × 130 spacing in nationalfocusview.gui. UI scale, scrolling, visibility outside the focus view and the precise draw order still require native evidence.

The 42 chapter textures are ready to use. The game reads the inlays, GUI, sprite bindings and English strings directly.

Previous inlay checks covered 42 ZAU and 41 PLT windows, sprite files, seal conditions, tag scope, passive controls, modeled clearances and absence of independent map registrations. All 434 focus bodies matched the preceding scripts after excluding coordinates. The 753 connections and 31 exclusion pairs are unchanged.

## Native acceptance

Requested through the [Runeterra Play Tester Thread](codex://threads/01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc). Static launcher previews passed for both countries. No native acceptance is recorded here.

The coordinator queued four author-run inlay checks while playtests are paused. Start fresh as ZAU first and then PLT, each with normal DLC and DLC disabled. Confirm the world map is clear before opening the tree, after closing via Escape and the close button, after switching countries and on reload. Check Under the Bridge first, then all six shortcuts, scroll and zoom, select a focus and check every chapter edge. A decoration outside its tree, a covered control or a GUI error fails acceptance.

1. Open a fresh ZAU game. Check Z001 and the fork to Z002 and Z003. Open the shortcut list and visit all six destinations above. Z021 must require Z012 despite the gap between chapters. Check Z092–097 for a single uninterrupted row of six founding choices. Repeat in PLT. Check P060–062, the requirement for P157 on P213, and the continuous focus panel below the crisis branch in each city. Check the focus icons, chapter tooltips and connector routing at normal zoom.
2. Agree to recognition and verify the country name. Reject a second run's petition and check the strike, new petition and liberation alternatives. Switch a mandate and verify ownership, benefits and founding history.
3. In a paired session save during a draft, let a signature expire, reload and counter-sign. Verify that only the second signature grants shared command bonuses. Reject the separate territorial merger and confirm that both tags remain playable.
4. Sign the fourth stage with each corporate government. Interrupt one route, restore it, then break the pact and verify that the two different losses apply. Check reserve reconstruction and repeat negotiation before recording multiplayer acceptance.
5. Repeat fresh PLT and ZAU openings with By Blood Alone enabled and with DLC disabled. After the first mandate, check that only one hearings menu offers a justice transfer and that moving from contested to public changes the balance by −20. Check P159 and P213 during a district occupation and again after control returns. Confirm that Z092–097 show the correct founding alternatives. Check long connections at normal zoom.
