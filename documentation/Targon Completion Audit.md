# Targon completion audit

**Approved 8 December 2026 (D1–D16) and implemented the same day · static checks only, not yet played.** The implementation record is in §5; sections 0–4 are the audit as approved and describe the tree before the repair.

Scope: Targon (TAR) only. Nothing in the game files was changed for this audit. No game, parser run or playtest was performed; every finding below comes from reading the current checkout (`HEAD 48e2e3f`, working tree identical for every Targon file) and its git history. Native behaviour is listed under required playtests, not claimed.

Read for this audit: [Inventory](<Targon Unified Tree - Inventory.md>), [Narrative](<Targon Unified Tree - Narrative.md>), [visual tree](<Targon Unified Focus Tree.html>), [Eclipse verification](<Targon Champion Eclipse Verification.md>), `Planner.md`, and the live focus, event, decision, mission, trigger, effect, on-action, idea, character, history and interface files.

## 0. The headline finding: the live tree is not the documented tree

| Version | Commit | Focuses | What it is |
| --- | --- | --- | --- |
| Pre-unified | `5d5319e` | 19 | Prologue + settlement layer (Our Past … Rebuild Targon, charters) |
| Unified build | `fd8ba0b` (1 Dec) | 62 | The Inventory/Narrative design, fully hooked to `tar_unified` events and missions |
| **Live** | `c33d420` (7 Dec) onward | **51** | The October 2024 testing draft (`documentation/focus_drafts/testing_focus.txt`, 49 IDs) plus `TAR_the_ascended_conflict` and `TAR_recognize_the_moon`, syntax-repaired and gated by the Give Your Word mandate flags |

- 32 live IDs also exist in the unified build; 19 live IDs are draft IDs the Inventory marked MERGE (16), DEFER (2) or kept only as archive (`TAR_the_ascended_conflict`).
- 30 unified IDs are absent from the live tree: the four prologue focuses, `TAR_purity`/`TAR_reform`/`TAR_rejectors`, `TAR_remember_summit`, `TAR_remember_us`, `TAR_help_our_allies`, the Reform pledge focuses, `TAR_sunforger_program`, the three crisis focuses, Rebuild Targon, the four settlements, two recovery focuses, three charters, Beyond the Passes and The Other Side of the Mountain.
- The events, missions and triggers written for the unified build were left in place. Section 1.3 lists what that orphaned.
- The 7 Dec Planner entry "Targon Ascended Conflict prologue" records the deliberate wiring of this October-based tree. However, `Planner.md` ("Targon unified tree — 1 December 2026"), `HOI4_Modding_Progress_Review.md` §1.3 (lines 192–205, 684) and `Azir Mod Development Completion Map.md` (TAR row) still say the 62-focus tree is live. The Inventory, Narrative and visual tree all describe the 62/77-ID proposal.

**Decision required before any repair (D1):** is the 51-focus October hybrid the approved base, to be completed in place, or should the 62-focus unified build from `fd8ba0b` be restored? Everything below assumes the 51-focus tree is the base, because that is what this request names. Where the unified build already contains a repair, it is cited as the ready-made reference.

---

## 1. Phase 1 — gameplay audit

### 1.1 Confirmed bugs

| # | Bug | Location | Effect in game |
| --- | --- | --- | --- |
| B1 | `TAR_change_of_hearts` lists `TAR_shadow_rising` as a prerequisite; no such focus exists anywhere. | `targon_focus.txt:1048` | Error log entry; the other three OR prerequisites still work. |
| B2 | `form_political_alliance = { target = Lunari }` is not an HOI4 effect (absent from the game's `effects_documentation.md` and every vanilla focus/event), and `Lunari` is not a country tag. | `targon_focus.txt:119` (Rakkor Mediation) | The focus's only reward does nothing and logs an error. The unified build fired `tar_unified.53` (Rakkor Mediation council) here. |
| B3 | Religious Zeal grants `TAR_solar_ascendancy`, which its prerequisite Solari Ascendancy already granted. | `targon_focus.txt:472` and `:499` | The second grant does nothing; Religious Zeal yields only +5% stability and +5% Theocracy popularity. |
| B4 | Shadow Uprising grants `TAR_lunari_revolution` and +10% war support, then fires `targon.101`, which grants the same idea and another +10% war support (and −5% stability). | `targon_focus.txt:1033–1036`; `Targon_events.txt:396–407` | Duplicate idea grant (no-op plus log noise); war support is doubled to +20%. |
| B5 | Pantheon's Demands `allow_branch` hides it whenever Strengthen the Lunari *or* Strengthen the Solari is complete. Its offset block (lines 205–210) shows it was meant to appear on the Lunari side. | `targon_focus.txt:211–227` | Atreus's Rakkor mandate opens Strengthen the Lunari, but that route can never reach Pantheon's Demands, Rise of Pantheon, Split Summits or Rakkor Sovereignty. The 7 Dec Planner claim "both reach Pantheon's Demands" is false for the Lunari side. |
| B6 | Shadow Uprising is reachable only through Silent Assault → Hidden Resistance. On the Lunari route it is the only source of an Eclipse cause (`TAR_eclipse_cause_lunari_challenge`). | `targon_focus.txt:1015`, `:1030` | Taking Aphelios's Strike lets the player complete Prepare for War, but the Eclipse decision never becomes visible, because no cause can be recorded. Midnight Retribution ("With the Eclipse begun") likewise has no Eclipse gate. |
| B7 | `GFX_focus_generic_alliance` is defined in none of the four layers (local, Runeterra, Quarior, vanilla). | `targon_focus.txt:21` | The opening focus, The Ascended Conflict, shows a blank icon. |
| B8 | `GFX_report_event_Lunari_Uprising` is undefined. | `Targon_events.txt:382`, `:399` | `targon.101` (reachable through Shadow Uprising) shows no picture. |
| B9 | `GFX_decision_rakkor_tenacity` and `GFX_decision_celestial_pilgrimage` are undefined. | `TAR_dec.txt:524`, `:540` | Blank decision icons on two reachable decisions. |
| B10 | Two flags are read but never set in the live tree: `TAR_handover_ultimatum` (Pantheon's Threat set it in the unified build) and `TAR_rakkor_sovereignty_ratified` (Rakkor Sovereignty set it). | `TAR_unified_missions.txt:140`; `TAR_00_unified_triggers.txt:58` | The ultimatum cause can never qualify. `TAR_route_resolved` can never pass for Rakkor; it is currently unused anyway. |
| B11 | Dead loops. `TAR_relief_corridor` and `TAR_rakkor_handover` are activated only by their own "reopen" decisions, which are visible only after the mission has timed out once. `TAR_reconvene_mediation` needs `TAR_mediation_refused`, which only the orphaned `tar_unified.53` sets. | `TAR_unified_missions.txt:118–283` | Six decisions and four reachable-in-code events (`tar_unified.41/.42/.51/.52`) can never occur. `TAR_convene_village_assembly` is visible and spends 25 PP per use, but its pledges feed only the dead handover mission. |
| B12 | `TAR_hc_ilena_deyre` defines only a small portrait. | `azir_generic_high_command.txt:3261` | No large portrait in the high-command and leader views. |

### 1.2 All 51 focuses reconciled against the design

"Lost hook" means the unified build (`fd8ba0b`) attached that event, mission or flag to the same focus ID, and the live focus no longer has it. "Design" is the Inventory disposition.

**Prologue**

| Focus | Live completion | Design | Gap |
| --- | --- | --- | --- |
| The Ascended Conflict `TAR_the_ascended_conflict` | +50 PP; `targon.1` → `targon.3` → `targon.20` → (`tar_unified.1`) → `tar_unified.2` | MERGE → Our Origins | Works as the prologue opener. Blank icon (B7). |

**Mending (Taric and Soraka; also Leona's Reform and Atreus's Rakkor mandates)**

| Focus | Live completion | Design | Gap |
| --- | --- | --- | --- |
| Path of Mending `TAR_path_of_mending` | +5% stability | RESTORE | Lost `tar_unified.50` (The Relief Commission). Unlocks the Rakkor mandate vote. |
| Healers of Targon `TAR_healers_of_targon` | +10% stability | RESTORE | Lost `activate_mission = TAR_relief_corridor`; its description promises the corridor. |
| Taric's Shield `TAR_tarics_shield` | +25 army XP | RESTORE | Lost flag `TAR_taric_protection_pledged`; no Taric-present gate. |
| Soraka's Gift `TAR_sorakas_gift` | +10% Absolutist popularity | RESTORE | Lost flag `TAR_soraka_aid_extended`; no Soraka-present gate. |
| Rakkor Mediation `TAR_rakkor_mediation` | invalid effect (B2) | RESTORE | Lost `tar_unified.53`. |
| Celestial Alliance `TAR_celestial_alliance` | +10% stability | ADAPT | Design prerequisite is Shield & Gift & Mediation; live is Mediation only. No "both delegations agree" gate. |
| Balance Restored `TAR_balance_restored` | +10% stability, +100 PP, `TAR_balance_ratified` | ADAPT | No corridor-protected or mediation-accepted gate (see 1.5). Uses the `major_war` icon on a peace ending. |
| Pantheon's Demands `TAR_pantheon_demands` | `tar_unified.40`, −10% war support | ADAPT (Rakkor entry) | Hidden from Lunari (B5). Village pledges go nowhere (B11). |

**Solari (Leona or Rahvun with the Purity mandate)**

| Focus | Live completion | Design | Gap |
| --- | --- | --- | --- |
| Strengthen the Solari `TAR_strengthen_the_solari` | +5% stability, `selected_solari_path` (never read) | MERGE → Purity | Works as the route root. |
| Side With the Rakkor `TAR_siding_with_the_rakkor` | +50 army XP | RESTORE | Lost `tar_unified.10` (clan pledge or neutrality); its description promises that choice. Also reachable from Mending. |
| Hold the Light `TAR_hold_the_light` | +50 PP, `tar_unified.11` | RESTORE | Hooked. |
| Purify the Mountains `TAR_purify_the_mountains` | 2 military factories, +5% stability, −10% Theocracy popularity | MERGE | Draft node; no design role. |
| Solari Ascendancy `TAR_solar_ascendancy` | idea, +10% stability, +5% Theocracy popularity | MERGE → Purge settlement | Draft node. |
| Religious Zeal `TAR_religious_zeal` | duplicate idea (B3) | MERGE → Divine Mandate | B3. |
| Crusade of Light `TAR_crusade_of_light` | +100 PP, +10% Theocracy popularity | ADAPT (post-victory, foreign) | Lost `tar_unified.75` (terms to a neighbour). Its description promises the foreign terms; it is placed mid-tree. |
| Equip the Sunforgers `TAR_Sunforger` | 1 military factory in the capital | MERGE → `TAR_sunforger_program` | Placeholder step. |
| Daylight's Spear `TAR_rahvun` | `TAR_daylights_crusade` idea | ADAPT | Lost `tar_unified.12` (restraint or hard line); no Rahvun gate. |
| Divine Mandate `TAR_divine_mandate` | +5% stability, +50 PP, idea | ADAPT | Lost `tar_unified.14`. No "Rahvun leads" gate; not exclusive with Leona's Dawn. Unlocks Solari law and overture. |
| Enforce Solar Law `TAR_enforce_solar_law` | +10% stability | ADAPT | Lost `targon.10` (tolerance / arrest mandate / war demand). That event is the only source of `TAR_purist_tolerance_agreed` and `TAR_eclipse_cause_war_demand`, and the description promises it. |
| The Rakkor Crusade `TAR_rakkor_crusade` | +10 army XP | MERGE | Draft node. |
| Leona's Dawn `TAR_leonas_dawn` | +50 army XP | ADAPT | Lost `tar_unified.13`; no "Leona leads" gate or exclusivity. |
| Find the Heretics `TAR_find_the_heretics` | starts the `TAR_arrest_warrant` mission | ADAPT | Hooked; the warrant works. The design gates it on the arrest mandate from `targon.10`; live has no such gate. |
| Pantheon's Warning `TAR_pantheon_warning` | −10% war support | RESTORE | Lost the `TAR_rakkor_handover` mission and its flag. Also reachable from Mending through Taric's Shield. |
| Pantheon's Threat `TAR_pantheon_threat` | −10% war support | ADAPT | Lost the mission and `TAR_handover_ultimatum` (B10). |
| Daylight's Crusade `TAR_daylights_crusade` | +15% war support, 2 military factories | MERGE | Draft node. |
| Solar Sanctification `TAR_solar_sanctification` | 2 civilian factories, +10% stability | MERGE | Draft node. |
| Pilgrimage Tax `TAR_pilgrimage_tax` | −5% stability, +5 oil | DEFER | The hinge that lets the Solari route reach the Rakkor endgame (1.4). |

**Lunari (Diana with the Rejectors mandate; Atreus with the Rakkor mandate)**

| Focus | Live completion | Design | Gap |
| --- | --- | --- | --- |
| Strengthen the Lunari `TAR_strengthen_the_lunari` | +5% stability, `selected_lunari_path` (never read) | MERGE → Rejectors | Works as the route root. Uses the `SHU_TAR` icon. |
| Lunari–Rakkor Alliance `TAR_lunari_rakkor_alliance` | `tar_unified.31`, +50 army XP | ADAPT | Hooked. Also reachable from Mending. |
| Embrace the Eclipse `TAR_embrace_the_eclipse` | +10% Oligarchy popularity | MERGE | Draft node. |
| Pantheon's Lies `TAR_pantheon_lies` | −10% war support | MERGE | Draft node. |
| Into the Shadows `TAR_into_the_shadows` | `TAR_start_remembrance` (`targon.16–18`) | RESTORE | The unified build fired `tar_unified.30` (The Cells) here and put Remembrance on Remember Us. Live fires Remembrance; The Cells is orphaned. Its description promises Cygnus a role. |
| Gather Lunari Outcasts `TAR_gather_lunari_outcast` | +2,000 manpower | ADAPT | No shelter or recruitment decision. |
| Aphelios's Silent Assault `TAR_aphelios_silent_assault` | `tar_unified.32`, +50 army XP | ADAPT | Hooked. No Aphelios-present gate. |
| Endure the Night `TAR_endure_the_night` | `TAR_endure_the_night_spirit` | RESTORE | Hooked. |
| Call of the Moon `TAR_call_of_the_moon` | +10 army XP | MERGE | Its description says "all-out civil war"; nothing happens. |
| Aphelios's Strike `TAR_aphelios_strike` | `tar_unified.32`, Wrath of the Moon | ADAPT | Lost the `TAR_aphelios_open_strike` flag (cosmetic). Cannot reach an Eclipse cause (B6). |
| Midnight Retribution `TAR_midnight_retribution` | +50 army XP | ADAPT | Design: Eclipse active and Lunari side. Live: ungated. |
| Prepare for War `TAR_prep_for_war` | tooltip only; unlocks the Eclipse decision | MERGE → Prepare for Eclipse | Works as the council gate. Lost `tar_unified.60`, which belonged to the absent `TAR_eclipse_preparation`. |
| Hidden Resistance `TAR_hidden_resistance` | +75 PP | MERGE | Draft node. |
| Shadow Uprising `TAR_shadow_uprising` | cause flag, idea, `targon.101` | ADAPT | B4 and B6. The design prerequisite is Into the Shadows. |
| Change of Hearts `TAR_change_of_hearts` | +150 PP, +10% stability, Lunari Dominance; unlocks Lunari law and overture | MERGE → settlements | B1. Also lists Pantheon's Warning (Solari/Mending) as a prerequisite. |
| Recognize the Moon `TAR_recognize_the_moon` | `tar_unified.33` | NEW | Hooked; obligations enforced (1.5). |

**Pantheon and Rakkor endgame**

| Focus | Live completion | Design | Gap |
| --- | --- | --- | --- |
| Rise of Pantheon `TAR_rise_of_pantheon` | +50 army XP | ADAPT | Lost `tar_unified.44` (the clans seat Atreus). No Atreus-present gate. |
| Fall of Pantheon `TAR_fall_of_pantheon` | +50 army XP | DEFER | Design leaves succession undefined. Reachable only from Solari through Pilgrimage Tax. |
| Split Summits `TAR_split_summits` | 2 military factories | ADAPT | Design gate: an order refuses the terms. Live: Rise or Fall. |
| Warrior's Spirit `TAR_warriors_spirit` | 2 military factories | RESTORE | No muster decision. |
| Rakkor Sovereignty `TAR_rakkor_supremacy` | Blessing of the Mountain; unlocks Rakkor law and overture | ADAPT | Lost `TAR_rakkor_sovereignty_ratified` (B10). Its description says "both orders have accepted the terms", which is never checked (1.5). |
| Disciplined Rakkor `TAR_disciplined_rakkor` | +100 army XP | RESTORE | — |
| Crush the Heretics `TAR_crush_the_heretics` | +10 army XP | MERGE → Prepare for Eclipse | Its description says "the final confrontation begins"; no war or cause follows. |

Totals: 17 focuses lost a hook from the unified build. 18 focus descriptions promise mechanics the focus doesn't perform: Healers of Targon, Taric's Shield, Rakkor Mediation, Side With the Rakkor, Enforce Solar Law, Daylight's Spear, Leona's Dawn, Divine Mandate, Crusade of Light, Pantheon's Warning, Pantheon's Threat, Into the Shadows, Call of the Moon, Midnight Retribution, Rise of Pantheon, Split Summits, Rakkor Sovereignty and Crush the Heretics. No focus checks for the character it's about (Taric, Soraka, Aphelios, Rahvun, Leona, Atreus, Cygnus).

### 1.3 Orphaned events, unreachable decisions and unused triggers

A static call graph runs from the 51 focuses, all Targon decisions and `tar_on_actions.txt`. Of 57 Targon event definitions, 21 are reachable, 4 are reachable in code but dead in practice (B11), and 32 have no live caller:

- **Legacy, uncalled since 1 Dec:** `targon.9` The Solari Decide, `targon.10` Enforce Solar Law, `targon.11` A Divided Targon, `targon.12` Promises of Reform, `targon.13` The Lunari Choice, `targon.100` Leona Addresses Targon, `targon.102` The Eclipse Begins, `TAR_reformers.1` The Reform Question.
- **Unified scenes whose focus is absent or lost its hook:**
  - Hooks lost from surviving focuses: `tar_unified.10, .12, .13, .14, .30, .44, .50, .53, .75`.
  - Absent focuses:
    - Reform pledges: `tar_unified.20` Leona's Pledges → `.21`/`.22`/`.23`, plus `.24`, `.25`, `.26`, `.27`.
    - Crisis: `.60` Prepare for Eclipse.
    - Foreign: `.70` Beyond the Passes → `.71`/`.72`, plus `.76`/`.77` (the Crusade of Light replies, reached only through `.75`).
    - Closing report: `.80` The Other Side of the Mountain.
- **Unreachable or unrewarding decisions:**
  - Reachable but pointless: `TAR_convene_village_assembly`.
  - Dead: `TAR_pass_company_oversight`, `TAR_reopen_handover`, `TAR_relief_delivery`, `TAR_reopen_relief_corridor`, `TAR_reconvene_mediation`.
  - Never activated: the missions `TAR_rakkor_handover` and `TAR_relief_corridor`.
- **Unused scripted triggers:** `TAR_route_resolved`, `TAR_domestic_crisis_pending`, `TAR_has_commission`. `TAR_reform_pledges_fulfilled` is used only inside orphaned events.
- **Eclipse causes:** of the six `TAR_eclipse_cause_*` flags, only `lunari_challenge` (Shadow Uprising) and `failed_arrest` (warrant expiry) can still be set. `war_demand`, `breach`, `ultimatum` and `corridor` come only from orphaned events or dead missions.
- **Flags set but never read:** 44 are recorded by events for a closing report that isn't built. They're harmless, but they're the data the closing report would need.
- **External:** `generic.1`, called by the BOP influence decisions, is not defined locally; confirm it exists in the Runeterra layer.

### 1.4 Prerequisites, flags, character assignments and settlement conditions

- **Cross-route leaks.** The Purist and Mending routes reach one another's chapters; Rakkor is reachable from three routes.
  - Mending → Side With the Rakkor → Hold the Light (Solari content).
  - Mending → Taric's Shield → Pantheon's Warning.
  - Mending → Lunari–Rakkor Alliance → Embrace the Eclipse.
  - Solari → Pilgrimage Tax → Fall or Rise of Pantheon → Split Summits → Rakkor Sovereignty, which unlocks Rakkor law under a Theocracy.
  - Whether these leaks are intended is design question D8.
- **Leona and Rahvun are indistinguishable** after Give Your Word. Both use the same Solari branch with no leader gates. In the design, Leona's Dawn and Divine Mandate are mutually exclusive and character-gated.
- **Character transfers in the Eclipse.** `TAR_establish_eclipse_rebels` moves only Diana, Aphelios, Alune and Rahvun. Leona, Kayle, Morgana, Cygnus, Taric, Soraka, Pantheon, Zoe, Bard, Aurelion Sol and the five high-command appointees stay with TAR whichever side the player keeps. The Eclipse verification document already records this as an open observation for Leona.
- **AI.** `TAR_eclipse_decision` has `ai_will_do = 0`, and every option of `TAR_eclipse.1` except adjourn has `ai_chance = 0`, so an AI Targon never starts the Eclipse. Mission and decision AI weights are untested.
- **No postwar settlement exists in the live tree.** Victory sets a victory flag and fires `TAR_eclipse.2`. A Lunari victory unlocks Change of Hearts; a Solari victory only unhides the Solari mandate vote. There's no Rebuild Targon, no settlement choice and no closing report.

### 1.5 Can a peaceful settlement bypass its obligations?

| Peaceful outcome | Obligation (design) | Live gate | Verdict |
| --- | --- | --- | --- |
| Balance Restored (Mending) | Corridor protected (2 deliveries in 30 days) and mediation accepted by both faiths' witnesses | Focus chain only | **Bypassed.** The corridor and mediation never run. |
| Rakkor Sovereignty | Both orders accept the handover (2 village pledges + pass company oversight in 30 days); clans consent; internal peace | Split Summits | **Bypassed.** The description claims acceptance; nothing checks it. |
| Reform (Leona, One Sky, Two Lights) | Every pledge kept; Lunari and Solari delegates ratify | The Reform mandate plays the Mending branch | **Bypassed.** No pledges are ever made, so none can be broken. |
| Solari charter (Divine Mandate → Solari law and overture) | A settled Purist outcome (tolerance, closed warrant, or victory) | Crusade of Light or Find the Heretics, plus Daylight's Spear; BOP below −65% for the law | **Bypassed.** Divine Mandate can be taken while the warrant is still open. |
| Recognize the Moon | Clans recognize the Lunari, defectors sheltered, or no organized Solari; no active council, Remembrance or Eclipse | Enforced by `available` and the `tar_unified.33` option triggers; refusal offers a 25 PP reopen | **Holds.** |
| Change of Hearts | Moon recognized or Lunari victory; no civil war | Enforced by `available` | **Holds**, but always grants sole Lunari Dominance; the reconciliation alternative is absent. |
| Warrant closure (Purists) | Arrest, negotiated surrender or recall within 30 days | `TAR_arrest_warrant` mission and its three decisions | **Holds.** Adjourning the council after expiry also closes it. |

---

## 2. Phase 2 — the six political routes

All routes share the prologue: The Ascended Conflict → Our Past (4 options) → Our Origins (admit / condemn / seal) → Leadership of Targon (pick a commission) → Give Your Word. Every candidate is recruited in history, so every commission is offered. An unkeepable commission reconvenes the Summit.

### 2.1 Leona's Purists

**Path.** Leona commission → Give Your Word "Unclouded Sun" (Theocracy, Leona promoted, `TAR_purists` trait, BOP −0.05) → Strengthen the Solari. From there:
- Enforce Solar Law → Rakkor Crusade → Leona's Dawn → Find the Heretics (the 30-day warrant).
- Hold the Light (village hearing).
- Divine Mandate → Solari law and overture.

**Outcomes.**

| Outcome | Status |
| --- | --- |
| Peaceful: inquiry / sweep / recall closes the warrant | Works. Nothing marks a settled route afterwards. |
| Tolerance settlement | Unreachable (`targon.10` orphaned). |
| Failed negotiation: warrant expires → `failed_arrest` cause → Prepare for War → Eclipse council | Works in source. |
| War demand | Unreachable. |
| Eclipse | Both orientations work in source. Leona stays with TAR even when the player keeps the Lunari side, and Diana is then seated. |
| Postwar | `TAR_eclipse.2` only; no settlement. |
| Leona-specific content | None beyond the trait. |

### 2.2 Rahvun's Purists

**Path.** Rahvun commission → Give Your Word (Theocracy, Leona's leader role removed, Rahvun promoted, cosmetic tag `TAR_solari_absolutist`, BOP −0.10). After that it is identical to 2.1.

**Outcomes.**

| Outcome | Status |
| --- | --- |
| Peaceful, failed negotiation | Same as 2.1. |
| Rahvun's restraint / hard-line choice (`tar_unified.12`) | Orphaned. |
| Divine Mandate binding the priesthood (`tar_unified.14`) | Orphaned. |
| Eclipse, Lunari orientation | Rahvun moves to the rebels. |
| Eclipse, Solari orientation | Rahvun is re-seated. |
| Postwar | Same as 2.1. |

### 2.3 Leona's Reformers

**Path.** Leona commission → Give Your Word "One Sky, Two Lights" (Theocracy, Leona promoted, `TAR_mandate_reform`). This opens **Path of Mending**; there is no Reform branch.

**Outcomes.**

| Outcome | Status |
| --- | --- |
| Pledges, Open the Temples, Free the Prisoners, Road to Diana, Honor the Accord | Absent; `tar_unified.20–.27` are orphaned. |
| Peaceful | Balance Restored, by the same chain as 2.6. |
| Failed negotiation (pledge breach) | Unreachable. |
| Eclipse | Unreachable: the Mending side can't complete Prepare for War. |
| Postwar | None. |

**Verdict: not implemented as a distinct route.**

### 2.4 Diana's Rejectors

**Path.** Diana commission (−25 PP) → after 7 days, Diana's Answer: guarantee her terms, or refuse and the Summit reconvenes without her → Give Your Word "Return of the Lunari" (Oligarchy, Diana promoted, BOP +0.25) → Strengthen the Lunari. From there:
- Into the Shadows → Remembrance (`targon.16`–`.18`, the defector verdict), the influence and vote decisions, and the champion guard decisions.
- Lunari–Rakkor Alliance → the clans send troops (which also grants Rakkor support for the war) or recognize the Lunari.
- Recognize the Moon.

**Outcomes.**

| Outcome | Status |
| --- | --- |
| Peaceful: Recognize the Moon accepted → Change of Hearts | Works. |
| Failed negotiation: the Solari refuse → reopen decision | Works. |
| Eclipse through Silent Assault → Hidden Resistance → Shadow Uprising → Prepare for War → council (rally / Diana / Rahvun / adjourn) | Works in source. |
| Eclipse through Aphelios's Strike | Dead end (B6). |
| Adjourning the council | Clears the cause permanently; Shadow Uprising is a one-time focus. |
| Postwar, Lunari victory | Change of Hearts. |
| Postwar, Solari victory | No settlement. |

### 2.5 Atreus's Rakkor sovereignty

**Path.** Atreus commission (+10 command power) → Give Your Word (Absolutist, Pantheon promoted, `TAR_atreus_mandate`). This opens Path of Mending *or* Strengthen the Lunari.
- **Through Mending:** Healers → Soraka's Gift → Pantheon's Demands (`tar_unified.40`) → Rise of Pantheon → Split Summits → Rakkor Sovereignty, Warrior's Spirit → Crush the Heretics, and Disciplined Rakkor.
- **Through Lunari:** Pantheon's Demands is hidden (B5), so the route has no Rakkor content.

**Outcomes.**

| Outcome | Status |
| --- | --- |
| Warning / Threat | Not on this route: they hang off Hold the Light and Taric's Shield. |
| Handover mission | Never starts (B11). |
| Peaceful: Rakkor Sovereignty | Reached without acceptance (1.5). |
| Failed negotiation: ultimatum refusal | Unreachable. |
| Eclipse | Unreachable. |
| Postwar | Rakkor law and overture; no settlement focus. |

### 2.6 Taric and Soraka's Path of Mending

**Path.** Taric commission (Taric + Soraka → Absolutist, Taric promoted), or Leona backing the relief commission (needs Soraka; Theocracy) → Path of Mending → Healers → Taric's Shield / Soraka's Gift / Rakkor Mediation (B2) → Celestial Alliance → Balance Restored → Celestial Pilgrimage decision.

**Outcomes.**

| Outcome | Status |
| --- | --- |
| Relief corridor, mediation council, safe-conduct breach | Absent. |
| Peaceful | Balance Restored without the obligations (1.5). |
| Failed negotiation | Unreachable. |
| Eclipse | Unreachable. |
| Postwar | None. |

### 2.7 Route summary

| Route | Entry | Peaceful end | Failed talks | Eclipse | Both orientations | Postwar |
| --- | --- | --- | --- | --- | --- | --- |
| Leona Purists | ✅ | ⚠ warrant only | ✅ warrant expiry | ✅ | ✅ (source) | ❌ |
| Rahvun Purists | ✅ | ⚠ same as Leona | ✅ | ✅ | ✅ (source) | ❌ |
| Leona Reformers | ✅ | ⚠ Mending stand-in | ❌ | ❌ | — | ❌ |
| Diana Rejectors | ✅ | ✅ | ✅ | ⚠ Silent Assault only | ✅ (source) | ⚠ Lunari victory only |
| Atreus Rakkor | ✅ | ⚠ unconditioned | ❌ | ❌ | — | ⚠ law/overture only |
| Taric & Soraka Mending | ✅ | ⚠ unconditioned | ❌ | ❌ | — | ❌ |

---

## 3. Phase 3 — artwork inventories

Layer key: **local** = this checkout; **RT** = Runeterra workshop 3032467701; **van** = the installed game. The sprites `GFX_goal_generic_*` are registered in local `interface/goals.gfx`, and their textures resolve from RT. Existing icons, including vanilla ones, are treated as deliberate choices (Planner author constraint); every replacement needs per-item approval.

### 3.1 Focus icons (51)

Status key: **T** Targon art · **S** shared custom art · **G** generic (vanilla/RT/local generic) · **X** broken.

| Focus ID | Sprite | Texture | Status | Intended subject | Narrative context |
| --- | --- | --- | --- | --- | --- |
| TAR_the_ascended_conflict | GFX_focus_generic_alliance | — undefined | **X** | Sun and moon over a divided summit | Prologue opener |
| TAR_path_of_mending | GFX_goal_generic_improve_relations | gfx/interface/goals/goal_generic_improve_relations.dds (RT) | G | Taric and Soraka under one pact | Mending root |
| TAR_healers_of_targon | GFX_goal_generic_improve_relations | same | G | Healers' tents open to both faiths | Relief corridor |
| TAR_tarics_shield | GFX_goal_generic_construct_mil_factory | …/goal_generic_construct_mil_factory.dds (RT) | G | Taric's shield over pilgrims | Civilian protection |
| TAR_sorakas_gift | GFX_focus_generic_welfare | gfx/interface/goals/focus_generic_welfare.dds (van) | G | Soraka healing rival households | Aid across faiths |
| TAR_rakkor_mediation | GFX_goal_generic_political_pressure | …/goal_generic_political_pressure.dds (RT) | G | Rakkor elders as witnesses | Mediation council |
| TAR_celestial_alliance | GFX_goal_generic_improve_relations | (RT) | G | Clans and protectors bound together | Relief compact |
| TAR_balance_restored | GFX_goal_generic_major_war | …/goal_generic_major_war.dds (RT) | G (war icon on a peace ending) | Sun and moon in balance | Mending peace |
| TAR_pantheon_demands | GFX_goal_generic_improve_relations | (RT) | G | Atreus demanding the levy rolls | Rakkor entry |
| TAR_strengthen_the_solari | GFX_focus_Targon_Crest_Solari | gfx/interface/goals/TAR/Targon_Crest_Solari.dds (local) | **T** | Solari crest | Purist root |
| TAR_siding_with_the_rakkor | GFX_goal_generic_construct_mil_factory | (RT) | G | Temple priests and Rakkor spears | Clan consent |
| TAR_hold_the_light | GFX_goal_generic_national_unity | …/goal_generic_national_unity.dds (RT) | G | Lit shrine guarding a pass | Village hearing |
| TAR_purify_the_mountains | GFX_goal_generic_political_pressure | (RT) | G | Solari cleansing column | Purist crackdown |
| TAR_solar_ascendancy | GFX_goal_generic_propaganda | gfx/interface/goals/generic/GFX_goal_generic_propaganda.dds (local) | G | Faithful rallying to the sun | Priesthood authority |
| TAR_religious_zeal | GFX_goal_generic_national_unity | (RT) | G | Temple sermon | Priesthood authority |
| TAR_crusade_of_light | GFX_goal_generic_major_war | (RT) | G | Solari banners beyond the passes | Foreign terms |
| TAR_Sunforger | GFX_goal_generic_army_doctrines | …/goal_generic_army_doctrines.dds (RT) | G | Sunforger artisans at the forge | Temple workshops |
| TAR_rahvun | GFX_goal_generic_army_doctrines | (RT) | G | Rahvun with Daylight's Spear | Rahvun's command |
| TAR_divine_mandate | GFX_goal_generic_improve_relations | (RT) | G | Priestly authority enthroned | Rahvun's mandate |
| TAR_enforce_solar_law | GFX_goal_generic_political_pressure | (RT) | G | Solari judges / the law tablets | Tolerance, arrest or war |
| TAR_rakkor_crusade | GFX_goal_generic_allies_build_infantry | …/goal_generic_allies_build_infantry.dds (RT) | G | Rakkor warriors under the sun | Purist campaign |
| TAR_leonas_dawn | GFX_goal_generic_national_unity | (RT) | G | Leona addressing the villages | Leona owns the terms |
| TAR_find_the_heretics | GFX_goal_generic_major_war | (RT) | G | Sealed warrant, inquisitors | Arrest warrant |
| TAR_pantheon_warning | GFX_goal_generic_improve_relations | (RT) | G | Atreus offering terms | Handover talks |
| TAR_pantheon_threat | GFX_goal_generic_improve_relations | (RT) | G | Atreus's spear and ultimatum | Handover ultimatum |
| TAR_daylights_crusade | GFX_goal_generic_army_doctrines | (RT) | G | Temple guard marching | Mobilization |
| TAR_solar_sanctification | GFX_goal_generic_construct_civ_factory | …/goal_generic_construct_civ_factory.dds (RT) | G | Sun shrine settlement | Shrine upkeep |
| TAR_pilgrimage_tax | GFX_goal_generic_production | …/goal_generic_production.dds (RT) | G | Toll on the pilgrim road | Temple finance |
| TAR_strengthen_the_lunari | GFX_focus_SHU_TAR | gfx/interface/goals/TAR/SHU_TAR.dds (local) | S (Shurima–Targon icon) | Lunari crest under the moon | Lunari root |
| TAR_lunari_rakkor_alliance | GFX_goal_generic_allies_build_infantry | (RT) | G | Lunari and clan warriors | Clan assemblies |
| TAR_embrace_the_eclipse | GFX_goal_lunari | gfx/interface/goals/generic/GFX_goal_lunari.dds (local) | S | The eclipse | Lunari turn |
| TAR_pantheon_lies | GFX_goal_generic_improve_relations | (RT) | G | Pantheon's broken spear | Lunari accusation |
| TAR_into_the_shadows | GFX_goal_generic_intelligence_exchange | …/goal_generic_intelligence_exchange.dds (RT) | G | Cygnus and the hidden cells | Underground network |
| TAR_gather_lunari_outcast | GFX_goal_generic_demand_territory | …/goal_generic_demand_territory.dds (RT) | G | Refugees arriving by moonlight | Shelter |
| TAR_aphelios_silent_assault | GFX_goal_generic_allies_build_infantry | (RT) | G | Aphelios and Alune, stealth | Covert operation |
| TAR_endure_the_night | GFX_goal_generic_propaganda | (local) | G | Hidden stores and routes | Survival |
| TAR_call_of_the_moon | GFX_goal_generic_major_war | (RT) | G | Diana rallying under the moon | Lunari rally |
| TAR_aphelios_strike | GFX_goal_generic_intelligence_exchange | (RT) | G | Aphelios's open strike | Visible attack |
| TAR_midnight_retribution | GFX_goal_generic_propaganda | (local) | G | Night assault on a Solari keep | Wartime raid |
| TAR_prep_for_war | GFX_goal_generic_major_war | (RT) | G | The Eclipse council | Crisis gate |
| TAR_hidden_resistance | GFX_goal_generic_political_pressure | (RT) | G | Secret meeting | Resistance |
| TAR_shadow_uprising | GFX_goal_generic_political_pressure | (RT) | G | Uprising in the dark | Lunari challenge |
| TAR_change_of_hearts | GFX_goal_lunari | (local) | S | Diana's open hand | Lunari settlement |
| TAR_recognize_the_moon | GFX_goal_lunari | (local) | S | Solari standards lowered to the moon | Peaceful transfer |
| TAR_split_summits | GFX_goal_generic_allies_build_infantry | (RT) | G | Summit split in two | Rival shrines |
| TAR_fall_of_pantheon | GFX_goal_generic_army_doctrines | (RT) | G | Pantheon's fallen spear | Loss of mandate |
| TAR_rise_of_pantheon | GFX_goal_generic_army_doctrines | (RT) | G | Atreus raised by the clans | Clan mandate |
| TAR_warriors_spirit | GFX_goal_generic_allies_build_infantry | (RT) | G | Rakkor volunteers | Muster |
| TAR_rakkor_supremacy | GFX_goal_generic_construct_mil_factory | (RT) | G | Rakkor crest (exists unused, see below) | Rakkor sovereignty |
| TAR_disciplined_rakkor | GFX_goal_generic_army_doctrines | (RT) | G | Rakkor drill on the slopes | Pass defense |
| TAR_crush_the_heretics | GFX_goal_generic_major_war | (RT) | G | Final battle on the slopes | Rakkor war demand |

Totals: 1 broken, 1 Targon-specific, 4 shared custom (3 × `goal_lunari`, 1 × `SHU_TAR`), 45 generic. Two generic sprites carry most of the load: `improve_relations` × 8 and `major_war` × 6.

**Existing Targon focus art not in use:**
- `GFX_focus_Targon_Rakkor_Crest` (`gfx/interface/goals/TAR/Targon_Rakkor_Crest.dds`) is registered but unused.
- `gfx/interface/goals/TAR/TAR_our_past.dds` and `TAR_our_origin.dds` (art for the removed prologue focuses) and `Our_Story.png` are on disk but unregistered.

### 3.2 Recruited character portraits (19)

All 19 are recruited in `history/countries/TAR - Targon.txt`. Sprites are in `interface/new_targon_characters.gfx`, except the high-command appointees. **Animated portraits are preserved and not proposed for replacement** (memory rule: hand-made or existing animation is never swapped).

| Character | Roles | Sprite (large / small) | Texture | Status | Narrative context |
| --- | --- | --- | --- | --- | --- |
| TAR_leona | Leader (solari), high command, field marshal | GFX_portrait_tar_leona_large / _small | gfx/leaders/TAR/portrait_tar_leona_large.dds, _small.dds | Static | Starting ruler; Purity, Reform or Mending commission |
| TAR_diana | Leader (lunari), high command, field marshal | GFX_portrait_tar_diana_large / _small | portrait_tar_diana_login_anim.dds (60 frames) for both | **Animated — preserve** | Rejector claimant; Eclipse Lunari leader |
| TAR_rahvun | Leader (solari), high command, general | GFX_portrait_tar_rahvun_large / _small | portrait_tar_rahvun_large.dds, _small.dds (alternates _large2–4 unused) | Static | Purist hard-liner; Eclipse Solari leader |
| TAR_pantheon (Atreus) | Leader (absolutists), political adviser | GFX_portrait_tar_pantheon_large / _small | portrait_tar_pantheon_login_anim.dds | **Animated — preserve** | Rakkor sovereignty |
| TAR_taric | Leader (absolutists), high command, general | GFX_portrait_tar_taric_large / _small | portrait_tar_taric_login_anim.dds | **Animated — preserve** | Mending protector |
| TAR_aurelionSol | Leader (cosmic_dragon), political adviser | GFX_portrait_tar_aurelion_sol_large / _small | portrait_tar_aurelion_sol_login_anim.dds | **Animated — preserve** | No route uses him (celestial branch deferred) |
| TAR_kayle | High command | GFX_portrait_tar_kayle_large / _small | portrait_tar_kayle_login_anim.dds | **Animated — preserve** | Deferred Celestial Judgment concept |
| TAR_morgana | Political adviser | GFX_portrait_tar_morgana_large / _small | portrait_tar_morgana_login_anim.dds | **Animated — preserve** | No route role |
| TAR_aphelios | High command, general | GFX_portrait_tar_aphelios_large / _small | portrait_tar_aphelios_login_anim.dds | **Animated — preserve** | Silent Assault / Strike; transfers in the Eclipse |
| TAR_Alune | Political adviser, general | GFX_portrait_tar_alune_large / _small | portrait_tar_alune_large.dds, _small.dds | Static | Remembrance narrator; transfers in the Eclipse |
| TAR_cygnus | Political adviser, general | GFX_portrait_tar_cygnus_large / _small | portrait_tar_cygnus_large.dds, _small.dds (alternate _large2 unused) | Static | Into the Shadows cell leader |
| TAR_soraka | Political adviser | GFX_portrait_tar_soraka_large / _small | portrait_tar_soraka_large.dds, _small.dds | Static | Mending healer; required for both Mending commissions |
| TAR_zoe | Political adviser | GFX_portrait_tar_zoe_large / _small | portrait_tar_zoe_login_anim.dds | **Animated — preserve** | No route role |
| TAR_bard | Political adviser | GFX_portrait_tar_Bard_large / _small | portrait_tar_bard_login_anim.dds | **Animated — preserve** | Deferred cosmic concept |
| TAR_hc_kaelos_ardent | High command (army_commando_2) | GFX_Portrait_South_America_Generic_land_1 / _small | gfx/leaders/South America/Portrait_South_America_Generic_land_1.dds (van) | Vanilla generic | Generic Targon officer |
| TAR_hc_ilena_deyre | High command (army_entrenchment_1) | — / GFX_idea_generic_army_female_south_america | gfx/interface/ideas/idea_generic_army_female_south_america.dds (van) | **Missing large** (B12) | Generic Targon officer |
| TAR_hc_thessos_kar | High command (army_infantry_1) | GFX_Portrait_South_America_Generic_land_3 / _small | …/Portrait_South_America_Generic_land_3.dds (van) | Vanilla generic | Generic Targon officer |
| TAR_hc_myrin_ashtal | High command (army_logistics_1) | GFX_Portrait_South_America_Generic_land_5 / _small | …/Portrait_South_America_Generic_land_5.dds (van) | Vanilla generic | Generic Targon officer |
| TAR_hc_dorek_halvos | High command (army_regrouping_1) | GFX_Portrait_South_America_Generic_land_2 / _small | …/Portrait_South_America_Generic_land_2.dds (van) | Vanilla generic | Generic Targon officer |

Summary: 9 animated (preserve), 5 static champions (Leona, Rahvun, Alune, Cygnus, Soraka), 4 vanilla generics and 1 incomplete generic.

Observations, not proposed changes:
- The nine animated champions bind their **small** sprite to the full 60-frame login sheet, while static `portrait_tar_*_small.dds` files (6 Nov) sit unused. Check this at native size before touching anything.
- `portrait_tar_lyra_large.dds` exists, but no Lyra character is defined. The Narrative names Lyra as the persecutor.

### 3.3 Event illustrations (57 Targon events + 1 received)

Vanilla generic pictures resolve to `gfx/event_pictures/report_event_<name>.dds` (van) through local `interface/eventpictures - Generic.gfx`. Status: **R** reachable · **D** dead in practice · **O** orphaned.

| Event | Title | Sprite | Texture | Status | Intended subject | Narrative context |
| --- | --- | --- | --- | --- | --- | --- |
| targon.1 | Our Past | report_event_generic_conference | van | R | Winter muster, delegate with a levy roll | Prologue |
| targon.3 | Our Origins | report_event_generic_parliament | van | R | Temple archive, Lunari testimony | Prologue |
| targon.20 | Leadership of Targon | report_event_generic_parliament | van | R | Leona chairing the Summit | Commission choice |
| tar_unified.1 | Diana's Answer | report_event_generic_read_write | van | R | Diana's reply to the safe-conduct | Diana commission |
| tar_unified.2 | Give Your Word | report_event_generic_conference | van | R | Candidate before the constituencies | Route commitment |
| targon.9 | The Solari Decide | report_event_generic_parliament | van | O | Solari council | Legacy leader policy |
| targon.10 | Enforce Solar Law | report_event_generic_parliament | van | O | Solari tribunal | Purist choice (should be on Enforce Solar Law) |
| targon.11 | A Divided Targon | — none | — | O | Split mountain | Legacy |
| targon.12 | Promises of Reform | — none | — | O | Leona before Lunari families | Legacy Reform |
| targon.13 | The Lunari Choice | — none | — | O | Diana's public answer | Legacy Reform |
| targon.100 | Leona Addresses Targon | GFX_event_TAR_leona_speech | **undefined** | O | Leona's speech | Legacy |
| targon.101 | A Voice from the Shadows | GFX_report_event_Lunari_Uprising | **undefined** (B8) | R | Lunari unrest | Shadow Uprising |
| targon.102 | The Eclipse Begins | GFX_report_event_Lunari_Uprising | **undefined** | O | Eclipse outbreak | Legacy |
| TAR_reformers.1 | The Reform Question | report_event_generic_conference | van | O | Reform council | Legacy |
| targon.16 | In the Shadow of the Sun | GFX_TAR_remembrance_aphelios_card | gfx/event_pictures/rt_lor_tar_aphelios.dds (local) | R | Aphelios / Alune remembrance | Into the Shadows |
| targon.17 | Diana's Call | GFX_TAR_remembrance_diana_card | gfx/event_pictures/rt_lor_tar_diana.dds (local) | R | Diana's return | Remembrance |
| targon.18 | The Defectors at the Door | — none | — | R | Solari defectors seeking shelter | Defector verdict |
| TAR_doctrines.1 | Offer Pilgrim Escorts | — none | — | R (to SHU/NAZ/XER) | Solari escorts | Solari overture |
| TAR_doctrines.2 | Offer Night Shelters | — none | — | R (to neighbour) | Lunari observatory shelter | Lunari overture |
| TAR_doctrines.3 | Offer Joint Pass Drills | — none | — | R (to neighbour) | Rakkor drills | Rakkor overture |
| TAR_eclipse.1 | The Eclipse Council | — none | — | R | Council at the eclipse | War decision |
| TAR_eclipse.2 | The Standards Come Down | — none | — | R | Victors on the summit | Postwar |
| tar_unified.10 | The Clans Reply | report_event_soldiers_marching | van | O | Clan assembly | Side With the Rakkor |
| tar_unified.11 | Hold the Light | report_event_generic_rally | van | R | Village hearing at a shrine | Hold the Light |
| tar_unified.12 | Daylight's Spear | report_event_military_planning | van | O | Rahvun's captains | Daylight's Spear |
| tar_unified.13 | Leona's Dawn | report_event_journalists_speech | van | O | Leona's address | Leona's Dawn |
| tar_unified.14 | Divine Mandate | report_event_generic_parliament | van | O | Priesthood binding the state | Divine Mandate |
| tar_unified.15 | The Warrant Expires | report_event_generic_army | van | R | Sanctuary mobilizing | Warrant failure |
| tar_unified.16 | The Inquiry Concludes | report_event_generic_read_write | van | R | Surrender or arrest | Warrant inquiry |
| tar_unified.20 | Leona's Pledges | report_event_generic_conference | van | O | Leona's three offers | Reform |
| tar_unified.21 | A Pledge Falls Due | report_event_generic_read_write | van | O | Families waiting | Reform deadline |
| tar_unified.22 | A Pledge Broken | report_event_generic_rally | van | O | Protest | Reform breach |
| tar_unified.23 | The Cure Period Ends | report_event_generic_army | van | O | Crisis | Reform breach |
| tar_unified.24 | The Temples Open | report_event_generic_rally | van | O | First protected rite | Reform |
| tar_unified.25 | The Prisoners Come Home | report_event_generic_read_write | van | O | Released prisoners | Reform |
| tar_unified.26 | The Road to Diana | report_event_soldiers_marching | van | O | Atreus seeking Diana | Reform |
| tar_unified.27 | The Accord Is Honoured | report_event_generic_sign_treaty1 | van | O | Ratification | Reform |
| tar_unified.30 | The Cells | report_event_military_planning | van | O | Cygnus's cells | Into the Shadows |
| tar_unified.31 | The Clan Assemblies Answer | report_event_generic_conference | van | R | Clan assembly | Lunari–Rakkor Alliance |
| tar_unified.32 | Aphelios and Alune Report | report_event_generic_army | van | R | Aphelios and Alune | Silent Assault / Strike |
| tar_unified.33 | Terms for the Solari | report_event_generic_sign_treaty2 | van | R | Solari answer the moon | Recognize the Moon |
| tar_unified.40 | Pantheon's Demands | report_event_generic_conference | van | R | Atreus before both shrines | Pantheon's Demands |
| tar_unified.41 | The Orders Accept | report_event_generic_sign_treaty1 | van | D | Handover accepted | Handover |
| tar_unified.42 | An Order Refuses | report_event_generic_army | van | D | Refusal | Handover |
| tar_unified.44 | The Clans Seat Atreus | report_event_generic_rally | van | O | Atreus raised | Rise of Pantheon |
| tar_unified.50 | The Relief Commission | report_event_generic_conference | van | O | Taric and Soraka's convoy | Path of Mending |
| tar_unified.51 | The Corridor Holds | report_event_generic_rally | van | D | Relief convoy | Corridor |
| tar_unified.52 | The Corridor Lapses | report_event_generic_read_write | van | D | Abandoned convoy | Corridor |
| tar_unified.53 | Rakkor Mediation | report_event_generic_conference | van | O | Mediation council | Rakkor Mediation |
| tar_unified.60 | Prepare for Eclipse | report_event_military_planning | van | O | Crisis preparation | Absent focus |
| tar_unified.70 | Targon Asks for Passage | report_event_generic_sign_treaty2 | van | O | Envoy to a neighbour | Absent focus |
| tar_unified.71 | Our Neighbour Accepts | report_event_generic_sign_treaty1 | van | O | Treaty | Absent focus |
| tar_unified.72 | Our Neighbour Refuses | report_event_generic_read_write | van | O | Refusal | Absent focus |
| tar_unified.75 | The Crusade of Light | report_event_generic_army | van | O | Terms to a neighbour | Crusade of Light |
| tar_unified.76 | The Terms Are Accepted | report_event_soldiers_marching | van | O | Escorts admitted | Crusade |
| tar_unified.77 | The Terms Are Refused | report_event_generic_read_write | van | O | Refusal | Crusade |
| tar_unified.80 | The Other Side of the Mountain | report_event_generic_parliament | van | O | Closing report | Absent focus |
| shurima_moonstone.3 (SHU file, TAR receives) | Moonstone petition | report_event_generic_naval_treaty | van | R (if SHU petitions) | Shurima asks for the Moonstone | Diana eligible |

Summary:
- 2 Targon event illustrations exist (the Remembrance cards).
- 2 sprite names are undefined, used by 3 events; 1 of those events is reachable.
- 9 events have no picture; 6 of them are reachable.
- All other events use vanilla generics.
- 19 of the 21 reachable events have no Targon art; only the 2 Remembrance cards do. The received Moonstone event also uses a vanilla picture.

---

## 4. Phase 4 — prioritized implementation plan (for approval)

### P0 — Decide the base (blocks everything else)

- **D1.** Is the 51-focus October hybrid the approved base, or should `fd8ba0b`'s 62-focus unified tree be restored? Then correct `Planner.md`, `HOI4_Modding_Progress_Review.md` §1.3 and the Completion Map TAR row, which still claim 62.

### P1 — Confirmed bugs (small, low-risk, each reversible)

1. B1: drop `TAR_shadow_rising` from Change of Hearts' prerequisites.
2. B2: replace the invalid alliance with the existing `tar_unified.53` call (the unified build's hook).
3. B3: give Religious Zeal a non-duplicate reward. Needs D6.
4. B4: grant the idea and war support once, either in the focus or in `targon.101`.
5. B5: let Pantheon's Demands show on the Lunari route (edit `allow_branch` only). Needs D7.
6. B6: let the Strike branch reach an Eclipse cause (e.g. Shadow Uprising prerequisite Into the Shadows, as the design has it). Needs D7.
7. B7: give The Ascended Conflict a defined sprite (candidate: the unregistered `TAR_our_past.dds` or `Targon_Rakkor_Crest`). Needs approval of the art.
8. B8/B9: register or replace `GFX_report_event_Lunari_Uprising` and the two decision icons.
9. B10: restore `TAR_handover_ultimatum` on Pantheon's Threat and `TAR_rakkor_sovereignty_ratified` on Rakkor Sovereignty.
10. B12: give `TAR_hc_ilena_deyre` a large portrait.

### P2 — Missing gameplay connections (restore hooks that already exist in `fd8ba0b`)

The events, missions and flags are already written and localised; only the focus side is missing.

| Focus | Restore |
| --- | --- |
| Path of Mending | `tar_unified.50` |
| Healers of Targon | `activate_mission = TAR_relief_corridor` (revives B11's corridor loop) |
| Taric's Shield / Soraka's Gift | their record flags |
| Rakkor Mediation | `tar_unified.53` (P1.2) |
| Side With the Rakkor | `tar_unified.10` |
| Enforce Solar Law | `targon.10` (restores tolerance, arrest mandate and war demand) |
| Daylight's Spear / Leona's Dawn / Divine Mandate | `tar_unified.12` / `.13` / `.14` |
| Pantheon's Warning / Threat | `TAR_rakkor_handover` + flags (revives the handover loop and the village pledges) |
| Rise of Pantheon | `tar_unified.44` |
| Into the Shadows | `tar_unified.30` (alongside Remembrance) |
| Crusade of Light | `tar_unified.75` (only if D10 keeps it as the foreign campaign) |

Then add the settlement gates from 1.5:
- Balance Restored: requires `TAR_corridor_protected` + `TAR_mediation_accepted`.
- Rakkor Sovereignty: requires `TAR_orders_accept_terms`.
- Divine Mandate / Solari law: requires a settled Purist outcome.

Add character gates only where D4 approves them.

### P3 — Unfinished narrative content (needs design approval; new focuses)

- Reform route (D2): One Sky, Two Lights, the pledge focuses and Honor the Accord, reusing `tar_unified.20–.27`.
- Postwar layer (D3): Rebuild Targon, settlements, charters and closing report (`tar_unified.80`), reusing the `TAR_route_resolved` and `TAR_domestic_crisis_pending` triggers.
- Prepare for Eclipse / Beyond the Passes (`.60`, `.70–.72`) if they return.
- Decide for each of the 8 legacy orphans (`targon.9`, `.11`, `.12`, `.13`, `.100`, `.102`, `TAR_reformers.1`; `targon.10` is covered above): reconnect or retire.
- Rewrite the 18 focus descriptions that promise unbuilt mechanics (listed after the 1.2 tables), or build the mechanics, once D1–D3 settle which.

### P4 — Missing artwork (each piece approved individually; animations preserved)

1. **Broken or undefined first:**
   - The Ascended Conflict icon.
   - `GFX_report_event_Lunari_Uprising` (used by `targon.101`).
   - `GFX_decision_rakkor_tenacity` and `GFX_decision_celestial_pilgrimage`.
   - Ilena Deyre's large portrait.
2. **Reuse unused Targon art:** `Targon_Rakkor_Crest` (candidate: Rakkor Sovereignty or Pantheon's Demands), `TAR_our_past.dds` and `TAR_our_origin.dds` (candidate: Ascended Conflict), and the Lyra portrait if a Lyra character is approved.
3. **Route-identity focus icons:** one per route root and per ending.
   - Roots: Path of Mending, Pantheon's Demands, and Strengthen the Lunari (replacing `SHU_TAR`, D11).
   - Endings: Balance Restored, Rakkor Sovereignty, Recognize the Moon, Change of Hearts, Divine Mandate.
   - Champion beats: Taric's Shield, Soraka's Gift, Daylight's Spear, Leona's Dawn, Aphelios ×2, Into the Shadows (Cygnus), Rise of Pantheon.
4. **The remaining generic focus icons**, as the author chooses (the full queue is in 3.1).
5. **Static champion portraits:** Leona, Rahvun, Alune, Cygnus, Soraka, if the author wants new art. **Do not replace the 9 animated portraits.**
6. **Generic high command:** five Targon-styled officer portraits to replace the South American vanilla set (D12).
7. **Event art:**
   - The 6 reachable events with no picture: `targon.18`, `TAR_eclipse.1`, `TAR_eclipse.2`, `TAR_doctrines.1–3`.
   - The reachable key scenes: Our Past, Our Origins, Summit, Give Your Word, Diana's Answer, Clan Assemblies, Aphelios and Alune Report, Terms for the Solari, Pantheon's Demands, warrant events.
   - Then any orphan scenes that P2 or P3 bring back.

### P5 — Design questions requiring author approval

| # | Question |
| --- | --- |
| D1 | 51-focus hybrid or restore the 62-focus unified tree? |
| D2 | Should Leona's Reform get its own branch (pledges), or stay folded into Mending? If folded, retire `tar_unified.20–.27` and `targon.12/.13`. |
| D3 | Restore Rebuild Targon, the settlements, the charters and the closing report? Which ones? |
| D4 | Differentiate Leona's and Rahvun's Purists: gate Leona's Dawn on Leona and Daylight's Spear / Divine Mandate on Rahvun, mutually exclusive? Gate Taric's Shield, Soraka's Gift, the Aphelios focuses and Rise of Pantheon on their characters being present? |
| D5 | Rakkor Mediation: confirm `tar_unified.53` as its effect. |
| D6 | Religious Zeal: what should it give instead of the duplicate idea (the Inventory suggests folding it into Divine Mandate)? |
| D7 | Should Atreus's Rakkor mandate work from the Lunari side (B5)? Should the Strike branch reach Shadow Uprising (B6)? |
| D8 | Are the cross-route leaks intended (Mending into Solari/Lunari chapters, Solari into the Rakkor endgame through Pilgrimage Tax)? |
| D9 | Should Rakkor and Mending be able to fall into the Eclipse (ultimatum / corridor causes), or stay peace-only? |
| D10 | Crusade of Light: keep it mid-tree as domestic mobilization, or move it after a Solari victory as the foreign terms campaign? |
| D11 | Strengthen the Lunari uses the Shurima–Targon `SHU_TAR` icon. Intended? |
| D12 | Targon-specific generic high-command portraits? |
| D13 | Which characters follow which side in the Eclipse (Leona, Cygnus, Kayle, Morgana, Taric, Soraka, Pantheon)? Should the AI ever start the Eclipse (currently never)? |
| D14 | After adjourning the council, should a route be able to record a new cause? |
| D15 | Animated small portraits use the full 60-frame sheet: keep, or use the existing static `_small.dds` for the small slot only? |
| D16 | Midnight Retribution: gate it on an active Eclipse on the Lunari side? |

### P6 — Required playtests (fresh 990 TAR; Runeterra + Quarior + local Azir; `-debug`)

1. **Prologue:** all four Our Past and three Our Origins options; each Summit commission. Also:
   - Diana's summons both ways (refusal removes her from the reconvened Summit).
   - Taric's commission with Soraka present.
   - The reconvene loop.
2. **Each route as in 2.1–2.6:**
   - Confirm the right root opens and the others stay hidden.
   - Record every hidden or visible focus (`allow_branch`), the mission timers, the decision costs and re-enable times.
3. **Warrant:** inquiry (10 days), sweep and recall each close the warrant; the 30-day expiry records the cause and fires `tar_unified.15`.
4. **Recognize the Moon:** accept and refuse; the reopen decision after 30 days.
5. **Eclipse, from one saved checkpoint:**
   - Rally (30 days, 50/50), the Lunari orientation (Solari get 65%) and the Solari orientation (Lunari get 35%).
   - Record tags, side flags, the four transferred characters and Leona's placement.
   - Check the copied focuses on the rebel tree and the champion-guard category on both sides.
   - Win and lose each orientation; check `TAR_eclipse.2`, the victory flags, Change of Hearts / the Solari vote after victory, and save/reload. This matches the existing Eclipse verification sheet.
6. **Adjourn:** confirm the causes clear and the warrant closes.
7. **Visual:** the focus tree layout per route (relative positions to hidden focuses, offsets), the blank icons noted above, animated portraits at large and small size, event pictures.
8. **AI:** an AI-controlled Targon to 1000: route choice, no Eclipse, mission handling.
9. **Multiplayer:** a two-player run through Give Your Word and one Eclipse, watching for desyncs in `start_civil_war` and the character transfers.
10. **`error.log`:** expect entries for B1, B2, B7, B8 and B9 (and possibly B3/B4 duplicate-idea notices) before repair; confirm they are gone after.

---

*Method: Python scripts in the job's temporary folder built a call graph and a flag set/read table over all Targon script files. Sprites were resolved across the local, Runeterra, Quarior and vanilla layers, and the result was compared against `fd8ba0b`, `5d5319e` and `documentation/focus_drafts/testing_focus.txt`. No game files were edited.*

---

## 5. Implementation record (8 December 2026)

Base (D1): the 51-focus October hybrid stays; the missing mechanics were recovered from the 62-focus unified build (`fd8ba0b`). Four postwar focuses were restored (D3), so the tree now has **55 focuses**. No existing focus moved; the four new ones sit at x 7 to 9 at base rows 10, 11 and 13. Existing artwork and the nine animated portraits are untouched. Nothing was committed.

### 5.1 Final design decisions

| # | Decision as implemented |
| --- | --- |
| D2 | Leona's Reform stays on the Path of Mending column but is politically separate. Path of Mending fires Leona's pledge hearing (`tar_unified.20`) instead of the relief commission (`.50`). Three decisions keep the pledges: Open the Temples (`.24`), Free the Prisoners (`.25`), The Road to Diana (`.26`). The 60/90/30-day warning, breach and cure (`.21–.23`) run from the hearing. Reform has no relief corridor; its Rakkor Mediation and Celestial Alliance need the pledges kept and a Lunari endorsement; its Balance Restored is the Accord (`.27`, `TAR_accord_ratified`). An uncured breach is a cause the Eclipse council can hear. Legacy `targon.12/.13` stay uncalled. |
| D3 | Rebuild Targon, Reconcile Sun and Moon, Purge the Lunari, The Other Side of the Mountain. |
| D4 | Leona's Dawn needs Leona's commission; Daylight's Spear needs Rahvun's; they are mutually exclusive. Find the Heretics accepts Leona's Dawn or The Rakkor Crusade, and Divine Mandate accepts Daylight's Spear or Leona's Dawn, so both Purist leaders keep their full route. Taric's Shield, Soraka's Gift, both Aphelios focuses and Rise of Pantheon need their character. |
| D5 | Rakkor Mediation fires `tar_unified.53`. |
| D6 | Religious Zeal no longer re-grants Solari Ascendancy. No replacement reward was added: nothing in its scene justifies extra war support. |
| D7 | Hidden Resistance accepts either Aphelios focus; Shadow Uprising also needs Into the Shadows. The Strike path therefore reaches the Eclipse one focus *later* than Silent Assault, never earlier. Pantheon's Demands appears on the Lunari side for Atreus. |
| D8 | Mandate gates close the cross-route leaks; see the matrix in 5.4. |
| D9 | Atreus: Pantheon's Warning and Threat accept Pantheon's Demands as a prerequisite and, under his mandate, start the handover mission (Threat sets the ultimatum). A refusal records `TAR_eclipse_cause_ultimatum`; Crush the Heretics is his council gate. Rise of Pantheon no longer hides when Atreus issues his own ultimatum. Taric and Soraka's Mending stays peace-only: `tar_unified.53`'s war option is Atreus-only, and a lapsed corridor can be reopened. |
| D10 | Crusade of Light stays mid-tree as domestic mobilisation; text rewritten. `.75–.77` remain deferred. |
| D11 | Strengthen the Lunari keeps the `SHU_TAR` icon. |
| D12 | Ilena Deyre uses the registered Targon officer portraits. |
| D13 | In the Eclipse, Leona follows the Solari side and Cygnus the Lunari side, alongside the existing Rahvun / Diana / Aphelios / Alune transfers. **Unfinished AI behaviour (temporary):** an AI Targon never convenes the council (`ai_will_do = 0`; every war option of `TAR_eclipse.1` has `ai_chance = 0`). |
| D14 | Adjourning clears the current causes and closes the warrant or war demand, but does not block a new Eclipse. A new cause can come from a refused reopened handover, from the Solari refusing reopened moon terms after Shadow Uprising, or from a corridor repudiated in reconvened mediation (Atreus only). |
| D15 | Animated small portraits kept; checked only in the visual playtest. |
| D16 | Midnight Retribution needs Targon on the Lunari side of the Eclipse. It is bypassed once the Eclipse is decided, the moon is recognised, Change of Hearts is complete or Targon holds the Solari side, so it never blocks the tree. No focus depends on it. |

### 5.2 Bugs B1–B12

| # | Repair |
| --- | --- |
| B1 | Removed `TAR_shadow_rising` from Change of Hearts. |
| B2 | Rakkor Mediation fires `tar_unified.53`. |
| B3 | Duplicate Solari Ascendancy grant removed from Religious Zeal. |
| B4 | Shadow Uprising records the cause and fires `targon.101`; the spirit and war support come from the event once (+10%, not +20%). |
| B5 | Pantheon's Demands shows on the Lunari side under Atreus's mandate. |
| B6 | Strike reaches Shadow Uprising through Hidden Resistance (D7). |
| B7 | The Ascended Conflict uses the existing Targon art `TAR_our_past.dds`, registered as `GFX_focus_TAR_our_past` (+ shine). |
| B8 | `targon.101` (and the uncalled `targon.102`) use `GFX_report_event_generic_rally`. |
| B9 | Rakkor's Tenacity uses `generic_military`, Celestial Pilgrimage `generic_civil_support` (vanilla). Celestial Pilgrimage is also offered after Reconcile Sun and Moon, which already advertised it. |
| B10 | Pantheon's Threat sets `TAR_handover_ultimatum` (Atreus); Rakkor Sovereignty sets `TAR_rakkor_sovereignty_ratified`. |
| B11 | Healers of Targon starts the relief corridor (Taric's and Atreus's commissions); Warning/Threat start the handover (Atreus); `.53` can refuse mediation. All six dead decisions and `.41/.42/.51/.52` are now reachable, and the village assemblies feed the handover. |
| B12 | `TAR_hc_ilena_deyre` large portrait: `GFX_portrait_rt_TAR_2`. Small portrait: `GFX_idea_rt_face_TAR_2`. |

### 5.3 Restored connections, settlements and events

**17 restored focus hooks:** Path of Mending (`.50`, or `.20` for Reform), Healers of Targon (corridor), Taric's Shield and Soraka's Gift (record flags), Rakkor Mediation (`.53`), Side With the Rakkor (`.10`), Enforce Solar Law (`targon.10`), Daylight's Spear (`.12`), Leona's Dawn (`.13`), Divine Mandate (`.14`), Pantheon's Warning and Threat (handover mission and flags), Into the Shadows (`.30`, before Remembrance), Aphelios's Strike (`TAR_aphelios_open_strike`), Prepare for War (`.60`), Rise of Pantheon (`.44`), Rakkor Sovereignty (ratified flag). Crusade of Light (`.75`) was left out under D10.

**Settlement obligations now enforced:**
- Balance Restored (Mending): corridor protected and mediation accepted.
- Balance Restored (Reform, the Accord): pledges kept, Lunari endorsement, Diana's answer, no breach outstanding.
- Rakkor Sovereignty: Atreus's mandate, both orders accepted the handover, no civil war.
- Divine Mandate: a settled Purist outcome (tolerance, warrant closed, war demand withdrawn or Solari victory) and no open warrant.
- Find the Heretics: needs the arrest mandate from `targon.10`; tolerance bypasses it.

**Eclipse council gate** (`TAR_eclipse_council_ready`, used by the decision and `TAR_can_begin_eclipse`): Prepare for War; a Purist war demand; Crush the Heretics under Atreus's mandate; or a Reform pledge breach. All six `TAR_eclipse_cause_*` flags can now be set.

**Orphaned events recovered (23):** `targon.10`; `tar_unified.10, .12, .13, .14, .20–.27, .30, .41, .42, .44, .50, .51, .52, .53, .60, .80`.

**Still uncalled (13), by decision:**
- Retired legacy: `targon.9`, `.11`, `.12`, `.13`, `.100`, `.102`, `TAR_reformers.1`. Their content is superseded by Give Your Word and the Reform pledges.
- Deferred: `tar_unified.70–.72` (Beyond the Passes, not restored) and `.75–.77` (D10).

`targon.100` still names the undefined `GFX_event_TAR_leona_speech`. It is uncalled, so nothing displays it.

### 5.4 Mandate eligibility matrix (D8)

Generated from the live prerequisite graph and the `available` mandate/commission gates. Character gates assume the champion is present. ✅ means the focus can be taken on that route in some playthrough; mutually exclusive pairs (Warning/Threat, Silent Assault/Strike, Demands/Lies, Reconcile/Purge) are each marked reachable. Change of Hearts also needs the moon recognised or a Lunari Eclipse victory.

| Focus | Leona Purists | Rahvun Purists | Leona Reform | Mending (Taric / Leona) | Diana Rejectors | Atreus via Mending | Atreus via Lunari |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| The Ascended Conflict | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Strengthen the Solari | ✅ | ✅ | · | · | · | · | · |
| Path of Mending | · | · | ✅ | ✅ | · | ✅ | · |
| Strengthen the Lunari | · | · | · | · | ✅ | · | ✅ |
| Purify the Mountains | ✅ | ✅ | · | · | · | · | · |
| Enforce Solar Law | ✅ | ✅ | · | · | · | · | · |
| Side With the Rakkor | ✅ | ✅ | · | · | · | · | · |
| Healers of Targon | · | · | ✅ | ✅ | · | ✅ | · |
| Lunari–Rakkor Alliance | · | · | · | · | ✅ | ✅ | ✅ |
| Into the Shadows | · | · | · | · | ✅ | · | · |
| Endure the Night | · | · | · | · | ✅ | · | · |
| Solari Ascendancy | ✅ | ✅ | · | · | · | · | · |
| The Rakkor Crusade | ✅ | ✅ | · | · | · | · | · |
| Hold the Light | ✅ | ✅ | · | · | · | · | · |
| Taric's Shield | · | · | ✅ | ✅ | · | ✅ | · |
| Rakkor Mediation | · | · | ✅ | ✅ | · | ✅ | · |
| Soraka's Gift | · | · | ✅ | ✅ | · | ✅ | · |
| Embrace the Eclipse | · | · | · | · | ✅ | ✅ | ✅ |
| Gather Lunari Outcasts | · | · | · | · | ✅ | · | · |
| Call of the Moon | · | · | · | · | ✅ | · | · |
| Religious Zeal | ✅ | ✅ | · | · | · | · | · |
| Leona's Dawn | ✅ | · | · | · | · | · | · |
| Pantheon's Threat | ✅ | ✅ | · | · | · | ✅ | ✅ |
| Pantheon's Warning | ✅ | ✅ | · | · | · | ✅ | ✅ |
| Celestial Alliance | · | · | ✅ | ✅ | · | · | · |
| Pantheon's Demands | · | · | · | · | · | ✅ | ✅ |
| Pantheon's Lies | · | · | · | · | ✅ | · | · |
| Aphelios's Silent Assault | · | · | · | · | ✅ | · | · |
| Aphelios's Strike | · | · | · | · | ✅ | · | · |
| Crusade of Light | ✅ | ✅ | · | · | · | · | · |
| Find the Heretics | ✅ | ✅ | · | · | · | · | · |
| Daylight’s Crusade | ✅ | ✅ | · | · | · | · | · |
| Balance Restored | · | · | ✅ | ✅ | · | · | · |
| Hidden Resistance | · | · | · | · | ✅ | · | · |
| Prepare for War | ✅ | ✅ | · | · | ✅ | · | · |
| Midnight Retribution | · | · | · | · | ✅ | · | · |
| Equip the Sunforgers | ✅ | ✅ | · | · | · | · | · |
| Divine Mandate | ✅ | ✅ | · | · | · | · | · |
| Solar Sanctification | ✅ | ✅ | · | · | · | · | · |
| Recognize the Moon | · | · | · | · | ✅ | · | · |
| Shadow Uprising | · | · | · | · | ✅ | · | · |
| Daylight's Spear | · | ✅ | · | · | · | · | · |
| Pilgrimage Tax | ✅ | ✅ | · | · | · | · | · |
| Change of Hearts | Lunari victory | Lunari victory if prerequisite met | · | · | Recognition or Lunari victory | Lunari victory | Lunari victory |
| Rise of Pantheon | · | · | · | · | · | ✅ | ✅ |
| Fall of Pantheon | ✅ | ✅ | · | · | · | · | · |
| Split Summits | ✅ | ✅ | · | · | · | ✅ | ✅ |
| Disciplined Rakkor | ✅ | ✅ | · | · | · | ✅ | ✅ |
| Warrior's Spirit | ✅ | ✅ | · | · | · | ✅ | ✅ |
| Rakkor Sovereignty | · | · | · | · | · | ✅ | ✅ |
| Crush the Heretics | ✅ | ✅ | · | · | · | ✅ | ✅ |
| Rebuild Targon | after settlement | after settlement | after settlement | after settlement | after settlement | after settlement | after settlement |
| Reconcile Sun and Moon | after Solari victory | after Solari victory | after Solari victory | peace only | after Solari victory | after Solari victory | after Solari victory |
| Purge the Lunari | after Solari victory | after Solari victory | after Solari victory | peace only | after Solari victory | after Solari victory | after Solari victory |
| The Other Side of the Mountain | after settlement | after settlement | after settlement | after settlement | after settlement | after settlement | after settlement |

### 5.5 Static validation (8 December 2026)

- `python -B tools/validate_hoi4_mod.py`: FAIL with 261 issues, all outside Targon (137 `DEM.txt`, 70 `MRE.txt`, 53 `DEM_MRE_shared_focus_tree.txt`, one duplicate OWB loc key). **No Targon item.**
- Targon cross-reference check (job script):
  - 55 unique focus IDs; every prerequisite, exclusion and relative position resolves; exclusions are symmetric.
  - Every called event exists; every scripted trigger and effect exists.
  - Every focus name and description, tooltip, event key and new decision key resolves in English localisation.
  - Every Targon flag that is read is also set.
  - No two focuses share a position without offsets.
  - All focus icons, event pictures (except the uncalled `targon.100`), decision icons and high-command portraits resolve across local, Runeterra and vanilla.
  - `TAR_our_past.dds` exists on disk.
- Brace balance on all 13 Targon script files; line endings match the index for every touched file; no added trailing whitespace; localisation BOMs kept.

### 5.6 Native playtesting

**None performed.** Every P6 test in §4 is still open. Each test below must also check `error.log`.
- **Each of the seven route columns of 5.4,** from a fresh 990 start. Record which focuses are visible and available.
- **Mending:** the corridor delivery loop.
- **Atreus:** the village assemblies, pass-company oversight and the handover timeout. Then the ultimatum → Crush the Heretics → council path.
- **Reform:** the pledge decisions, a deliberate breach, the cure, and the Accord.
- **Eclipse, both orientations:** where Leona and Cygnus end up, and whether a transferred Leona leaves Targon leaderless (`TAR_seat_eclipse_leader` should seat Diana).
- **Adjourn-then-new-cause** for each D14 path.
- **Postwar chain** after a Solari victory, and after each peaceful ending.
- **Midnight Retribution:** that its bypass behaves as designed.
- **Layout:** the postwar nodes at base rows 10, 11 and 13 under every route's offsets.
- **AI run** to 1000.
- **Multiplayer:** a two-player Eclipse.


### 5.7 Closing reports and author-run routes · 15 December 2026

Fresh 990 TAR on local Azir with Workshop Runeterra. The checked preview resolved to `-start_tag=TAR` with `ugc_3032467701.mod` and `Azir.mod`. Record the game version and checksum. Use normal progression. Save just before decisions that split these routes.

Complete The Ascended Conflict for `targon.1` immediately. Choose an option and wait five days for `targon.3`, then another five for `targon.20`. Ordinary commissions reach `tar_unified.2` after three days. Diana reaches `tar_unified.1` after seven days. Acceptance reaches Give Your Word one day later. On a separate reload refuse the summons and expect the Summit to reconvene one day later with Diana excluded.

After meeting each row’s ending conditions, complete Rebuild Targon and The Other Side of the Mountain. A Solari victory requires an intervening settlement focus. Record the title, body and option tooltips of `tar_unified.80`.

| Ending | Route and expected report |
| --- | --- |
| Purist tolerance | Leona → Purity → Enforce Solar Law → tolerance. Skip the warrant. Expect limited worship protections. |
| Purist warrant closed | Rahvun → Purity → arrest mandate → Find the Heretics → close the warrant. Expect Solari rule and the relevant arrest, surrender or recall tooltip. Verify the commission-specific focus exclusion in each Purist run. |
| Purist demand withdrawn | Enforce Solar Law → explicit war demand → council → adjourn. Expect withdrawal text and access to Rebuild. |
| Reform Accord | Leona → Reform → keep pledges → Road to Diana → accepted mediation → Celestial Alliance → Balance Restored. Expect Accord text and pledge tooltips. |
| Relief pact | Taric or Leona → Mending → complete corridor deliveries → accepted mediation → Celestial Alliance → Balance Restored. Skip Shield and Gift. Expect relief-pact text. Taric’s champion decision separately requires him to rule. |
| Moon recognized | Diana → Rejectors → Into the Shadows and Lunari–Rakkor Alliance → Recognize the Moon → acceptance. Expect Lunari text plus peaceful recognition tooltip. |
| Rakkor sovereignty | Atreus via Mending → Soraka’s Gift → Demands → Warning → two assemblies and oversight → handover succeeds → Rise → Split Summits → Rakkor Sovereignty. Expect clan settlement text. |
| Lunari victory | Diana → Strike, Into the Shadows and Hidden Resistance → Shadow Uprising and Prepare for War → keep Lunari → win. Expect Lunari text even before Change of Hearts. Check Midnight Retribution during the war and its bypass after victory. Repeat entry from Silent Assault. |
| Solari integration | Purity → war demand → keep Solari → win → Rebuild → Reconcile Sun and Moon. Expect integration text and Purge excluded. |
| Solari purge | Reload before the Solari settlement choice → Purge the Lunari. Expect purge text and Reconcile excluded. |

For D14, use Atreus’s Lunari entry through Embrace the Eclipse and Demands. Issue Threat, secure two pledges, leave oversight incomplete and let the mission expire. Finish the Rise → Split Summits → Warrior’s Spirit → Crush route. Adjourn, reopen the handover and let it expire again. Expect a new council. On Diana’s route, adjourn after Shadow Uprising and obtain a fresh refusal through reopened moon terms. On Reform, let the cure expire and adjourn. The same missed deadline stays in the record and does not open a second council by itself. Fulfill the outstanding pledge and continue to the Accord. On a separate reload fulfill it after cure expiry but before calling the council and verify the active cause clears in `tar_unified.24` or `.25`.

Rebuild is at (8,10), report at (8,11), integration at (7,13) and purge at (9,13) before runtime offsets. Check the focus view on both Atreus entries. Native evidence remains open.

### 5.8 Focus art approvals

See [Targon focus art and political beliefs](<Targon Focus Art and Political Beliefs.md>) for current review direction. The numbered previews below record earlier work. For Enforce Solar Law the concealed shrine brief supersedes the scales and open doorway. No replacement has been approved by that change of direction.

- Balance Restored: author approved the original sun-and-crescent mountain emblem. Installed as GFX_focus_TAR_balance_restored with a dedicated texture and shine; reflects peaceful settlement. Static bindings checked.
- Healers of Targon: relief satchel, folded cloth and mountain arch author approved and installed. Reward is stability and, outside Reform, the relief corridor.
- Rakkor Mediation: clan council table approved and installed. The 94 x 76 uncompressed BGRA texture matches the approved preview pixel for pixel.
- Soraka's Gift: the live screenshot shows the unknown icon. The healing star between open hands represents aid to rival households. Approved and installed as GFX_focus_TAR_sorakas_gift with a dedicated shine and uncompressed 94 x 76 BGRA texture.
- Taric's Shield (TAR_tarics_shield) approved and installed as GFX_focus_TAR_tarics_shield with dedicated shine and uncompressed 84 x 80 BGRA texture. The protective arc and crystal represent [Bastion](https://www.leagueoflegends.com/en-us/champions/taric/) and the protection pledge (+25 army experience). The metal surround is an original design.
- Celestial Alliance (TAR_celestial_alliance) approved and installed as GFX_focus_TAR_celestial_alliance with dedicated shine and uncompressed 94 x 77 BGRA texture. The clasp in We Stand Together (05MT002) and the peak in Mountain Sojourners (03MT081) represent the neutral relief compact (+10% stability).
- Pantheon's Demands (TAR_pantheon_demands) approved and installed as GFX_focus_TAR_pantheon_demands with dedicated shine and uncompressed 94 x 77 BGRA texture. Atreus's spear from Pantheon (05MT003) and Shield Vault (05MT008) lies across the levy roll demanded in tar_unified.40. Completion costs 10 percentage points of war support.
- Side with the Rakkor (TAR_siding_with_the_rakkor) approved and installed as GFX_focus_TAR_siding_with_the_rakkor with dedicated shine and uncompressed 84 x 80 BGRA texture. The cliff dwelling from Home of the Rakkor stands between a Solari Soldier (03MT088) spear and a clan spear inspired by Iula (05MT013). Gain 50 army experience, then accept the pledge for 1,500 manpower or leave the clans neutral for 25 political power (tar_unified.10).
- Hold the Light (TAR_hold_the_light) approved and installed as GFX_focus_TAR_hold_the_light with dedicated shine and uncompressed 94 x 86 BGRA texture. The shield and red binding from Solari Shieldbearer (03MT028) carry the sun from Morning Light (03MT082) above the Solari Prayer Shrine dais. Gain 50 political power, then choose local guards (+5% stability) or a temple levy (+2,000 manpower and -3% stability) in tar_unified.11.
- Purify the Mountains (TAR_purify_the_mountains) approved and installed as GFX_focus_TAR_purify_the_mountains with dedicated shine and uncompressed 94 x 76 BGRA texture. A patrol from Solari Soldier (03MT088) searches a pass under the light of Eye of the Ra-Horak (04MT014). The focus grants two building slots, two military factories, +5% stability and -10% Theocracy popularity.
- Solari Ascendancy (TAR_solar_ascendancy) approved and installed as GFX_focus_TAR_solar_ascendancy with dedicated shine and uncompressed 94 x 81 BGRA texture. The raised sun draws on Solari Priestess (03MT096), Leona (03MT054) and Morning Light (03MT082). Gain 10% stability and 5% Theocracy popularity plus a national spirit granting +5% recruitable population factor and +0.05 daily political power.
- Religious Zeal (TAR_religious_zeal) approved and installed as GFX_focus_TAR_religious_zeal with dedicated shine and uncompressed 94 x 86 BGRA texture. A kneeling worshipper in the Solari Prayer Shrine draws on the ceremonial staff of Solari Priestess (03MT096) and the robes in Leona (03MT054). Gain 5% stability and 5% Theocracy popularity.
- Crusade of Light (TAR_crusade_of_light) approved and installed as GFX_focus_TAR_crusade_of_light with dedicated shine and uncompressed 89 x 79 BGRA texture. The temple guard rallies at home under an original banner based on Morning Light (03MT082), with ranks and helmets inspired by Rahvun (03MT026) and Solari Soldier (03MT088). Gain 100 political power and 10% Theocracy popularity.
- Equip the Sunforgers (TAR_Sunforger) approved and installed as GFX_focus_TAR_Sunforger with dedicated shine and uncompressed 88 x 87 BGRA texture. The focus from Solari Sunforger (03MT057) channels sunlight into a polearm inspired by Solari Soldier (03MT088). The anvil represents the workshop. An owned and controlled capital gains one building slot and one military factory.
- Daylight's Spear (TAR_rahvun) approved and installed as GFX_focus_TAR_rahvun with dedicated shine and uncompressed 88 x 87 BGRA texture. His lowered spear, sunburst shield and red cloak draw on Rahvun, Daylight's Spear (03MT026). The focus grants TAR_daylights_crusade (+10% military factory construction speed and +10% army attack on core territory) and opens the restraint or hard-line choice in tar_unified.12.
- Divine Mandate (TAR_divine_mandate) preview only, 1 of 33 remaining generic focuses after Daylight's Spear. The handshake suggests diplomacy. A bound charter with the circlet of Solari Priestess (03MT096) and the sun of Morning Light (03MT082) represents the priesthood taking authority in tar_unified.14. Gain 5% stability, 50 political power and the Divine Mandate spirit. See [LoR artwork references](<Targon LoR Artwork References.md>).
- Enforce Solar Law (TAR_enforce_solar_law) preview only, 2/33. The fist suggests force is inevitable. Level scales combine the staff of Solari Priestess (03MT096) with the gate pattern from Solari Soldier (03MT088). Gain 10% stability and decide between limited tolerance, a bounded arrest mandate and a war demand in targon.10.
- The Rakkor Crusade (TAR_rakkor_crusade) preview only, 3/33. The steel helmet suggests modern infantry recruitment. A Ra'Horak warrior advances over snow with the bound shield from Solari Shieldbearer (03MT028) and the crimson mantle of Rahvun (03MT026). The focus grants 10 army experience.
- Leona's Dawn (TAR_leonas_dawn) preview only, 4/33. The unity icon hides who takes command. Zenith Blade (03MT027) stands upright against the dawn in Leona (03MT054), distinct from Rahvun's lowered spear. Gain 50 army experience. In tar_unified.13 prior tolerance grants 5% stability, otherwise the crackdown grants 5% war support.
- Find the Heretics (TAR_find_the_heretics) preview only, 5/33. The crossed weapons suggest war. A Solari warrant shows a hood inspired by Lunari Shadestalker (03MT094) and the sun of Morning Light (03MT082) on a wax seal. At peace, the arrest mandate opens a 30-day mission. Agreed tolerance bypasses the focus.
- Lunari-Rakkor Alliance (TAR_lunari_rakkor_alliance) preview only, 6/33. The helmet implies troops are guaranteed. Two original standards tied together draw on Diana (03MT056), Lunari Priestess (03MT075) and the kinship theme of We Stand Together (05MT002). Gain 50 army experience, then choose 2,500 manpower and rallied clans or political recognition and 5% stability in tar_unified.31.
- Pantheon's Lies (TAR_pantheon_lies) preview only, 7/33. The handshake suggests agreement. The torn scroll echoes Pantheon's Demands, with the spear from Shield Vault (05MT008) and a silver crescent inspired by Diana (03MT056). The Lunari accusation costs 10 percentage points of war support.
- Into the Shadows (TAR_into_the_shadows) preview only, 8/33. The briefcase implies intelligence exchange. Three anonymous scouts under a crescent draw on Cygnus the Moonstalker (03MT047), Lunari Shadestalker (03MT094) and Aphelios (03MT217). Commits Aphelios and starts Remembrance if eligible. In tar_unified.30, Cygnus can coordinate the cells for 10 army experience if present, or isolated cells grant 5% stability.
- Gather Lunari Outcasts (TAR_gather_lunari_outcast) preview only, 9/33. The raised fist suggests revolt. Two travelers approach shelter inspired by Crescent Guardian (03MT089) and the Duskpetals in Lunari Duskbringer (03MT073). Volunteers provide 2,000 manpower.
- Aphelios's Silent Assault (TAR_aphelios_silent_assault) preview only, 10/33. The infantry helmet hides Alune's guidance. Her hand offering Calibrum (03MT217T8) draws on Gifts From Beyond (03MT215) and The Veiled Temple (03MT219). Weapon choice is illustrative. Gain 50 army experience and the covert report in tar_unified.32, excluding the open strike.
- Endure the Night (TAR_endure_the_night) preview only, 11/33. The loudspeakers suggest public propaganda. A concealed supply chest beside a Duskpetal (03MT073T1, 03MT073) represents protected stores and hidden routes. The national spirit grants 10% core defence, 10% resistance growth in occupied home states and 3% stability.
- Call of the Moon (TAR_call_of_the_moon) preview only, 12/33. The crossed weapons suggest immediate war. A raised crescent blade and spears beneath the moon draw on Diana (03MT056) and Crescent Strike (03MT011). The Lunari rally and train for 10 army experience.
- Aphelios's Strike (TAR_aphelios_strike) preview only, 13/33. The briefcase suggests covert cooperation. Crescendum (03MT217T10) splitting the sun of Morning Light (03MT082) symbolizes the public challenge in tar_unified.32. The weapon choice is illustrative. TAR_wrath_of_the_moon grants 10% army attack and 5% army defence. No war begins.
- Midnight Retribution (TAR_midnight_retribution) preview only, 14/33. The loudspeakers suggest propaganda. A Lunari night raid mirrors Purify the Mountains, drawing on Lunari Shadestalker (03MT094), Cygnus (03MT047) and Eye of the Ra-Horak (04MT014). Completing it on the Lunari side of the Eclipse grants 50 army experience.
- Prepare for War (TAR_prep_for_war) preview only, 15/33. Crossed weapons suggest an automatic war. Opposing council markers beneath an eclipse adapt Heavens Aligned (04MT015) and The Golden Sister (03MT059). The focus reports causes through tar_unified.60 and meets the council readiness condition. Convening still requires a recorded cause and the other decision conditions.
- Hidden Resistance (TAR_hidden_resistance) preview only, 16/33. The raised fist suggests open revolt. A secret message passes over the candlelit pool inspired by The Sky Shadows (03MT216) and Lunari Priestess (03MT075). Either Aphelios operation can lead to this focus for 75 political power. Shadow Uprising also requires Into the Shadows.
- Shadow Uprising (TAR_shadow_uprising) preview only, 17/33. Hidden Resistance shares the generic fist. A raised banner with the crescent of Moonglow (03MT053) and broken chain marks open defiance. The focus records a Lunari challenge for the Eclipse council. Event targon.101 grants 10% war support, costs 5% stability and adds Lunari Revolution (+10% war support and +20% resistance growth in occupied home states).
- Pantheon's Warning (TAR_pantheon_warning) preview only, 18/33. The handshake suggests completed negotiations. An open palm offers terms before the shield from Shield Vault (05MT008), with blue cloth from Pantheon (05MT003). Atreus opens 30-day handover talks. Purists lose 10 percentage points of war support.
- Pantheon's Threat (TAR_pantheon_threat) preview only, 19/33. The handshake suggests agreement. The clenched spear from Shield Vault (05MT008), blue cloak from Pantheon (05MT003) and hourglass signal a deadline. Atreus gains 5 percentage points of war support and issues a 30-day handover ultimatum. Timeout records an Eclipse cause. Purists lose 10 percentage points of war support instead.
- Daylight's Crusade (TAR_daylights_crusade) preview only, 20/33. The generic army doctrines icon suggests research. The helmet and paired poleaxes draw on Solari Soldier (03MT088), with an anvil representing arms production inspired by Solari Sunforger (03MT057). Purists gain 15 percentage points of war support, two shared building slots and two military factories in one owned, controlled state.
- Solar Sanctification (TAR_solar_sanctification) preview only, 21/33. The generic factory omits the settlement's religious role. Two workshops flank a mountain shrine drawing on the Temple of the Solstice, Solari Prayer Shrine, Morning Light (03MT082) and Solari Priestess (03MT096). Grants two civilian factories and two shared building slots in one owned, controlled state, 10 percentage points of stability and 5 points of theocracy popularity.
- Pilgrimage Tax (TAR_pilgrimage_tax) preview only, 22/33. Crossed tools imply industrial production. A purse and coins mark the road levy, with a jug for the oil reward. The travel gear and mountain draw from Gift Giver (03MT048) and Mountain Sojourners (03MT081), the sun seal from Morning Light (03MT082). Adds 5 oil in one owned, controlled state and 5 points of theocracy popularity at a cost of 5 percentage points of stability.
- Split Summits (TAR_split_summits) preview only, 23/33. The helmet suggests infantry recruitment. Rival pennants flank a contested pass above crossed spears and two forges. The spires draw on Targon's Peak (03MT064) and the cliff buildings on Home of the Rakkor. Either Rise or Fall of Pantheon opens this focus, which adds two shared building slots and two military factories in one owned, controlled state.
- Fall of Pantheon (TAR_fall_of_pantheon) preview only, 24/33. The generic doctrine badge misses the political setback. A lowered spear rests against an intact shield and fallen blue cloak, drawn from Shield Vault (05MT008) and Pantheon (05MT003). The Purist focus grants 50 Army XP after Pilgrimage Tax. It does not remove Atreus or appoint a successor.
- Rise of Pantheon (TAR_rise_of_pantheon) preview only, 25/33. The doctrine badge obscures clan consent. The clasp from We Stand Together (05MT002) sits below the upright spear and shield from Shield Vault (05MT008). Requires the Rakkor mandate, Atreus and at least two village pledges after Pilgrimage Tax or Pantheon's Demands. Grants 50 Army XP and fires tar_unified.44 for 15 more Army XP or 25 political power.
- Warrior's Spirit (TAR_warriors_spirit) preview only, 26/33. The helmet suggests recruitment. The bow from Iula (05MT013) and spear from Against the Odds (05MT011) share a binding inspired by the solidarity in Battle Bonds (05MT009). A hammer and anvil show the actual reward after Split Summits, two military factories and two shared building slots in one owned, controlled state.
- Rakkor Sovereignty (TAR_rakkor_supremacy) preview only, 27/33. The factory badge suggests direct military construction. A charter below Home of the Rakkor bears an original mountain seal inspired by Targonian Tellstones (06MT043). After Split Summits, the Rakkor mandate, accepted terms and absence of civil war permit ratification. Rakkor Stewardship grants 10% faster construction and 10% more local resources.
- Disciplined Rakkor (TAR_disciplined_rakkor) preview only, 28/33. The generic doctrine badge omits the pass defenders. A drilled shield wall draws on The Rakkor, the gem-set spear in Against the Odds (05MT011) and the camaraderie of Battle Bonds (05MT009). The central shield repeats the proposed Sovereignty mountain mark. Training after Split Summits grants 100 Army XP and leaves peace open.
- Crush the Heretics (TAR_crush_the_heretics) preview only, 29/33. The major war badge risks implying automatic war. An original signal horn calls the mountain companies beneath crossed spears from Against the Odds (05MT011) and an eclipse lit by the palette of Eclipse Dragon (03MT100). Grants 10 Army XP after Warrior's Spirit. Under the Rakkor mandate it fires tar_unified.60 and meets the council focus requirement. A recorded cause such as a refused ultimatum is still required.
- Rebuild Targon (TAR_victory_speech) preview only, 30/33. The loudspeakers imply propaganda. Two hands set a bridge keystone below the summit, drawing on We Stand Together (05MT002), Targon's Peak (03MT064) and Home of the Rakkor. Any resolved route with no pending domestic crisis grants access. Completion gives 10 percentage points of stability and 100 political power.
- Reconcile Sun and Moon (TAR_integrate_opposition) preview only, 31/33. The generic unity badge misses the shared pilgrimage. Roads lit by Morning Light (03MT082) and the silver-blue palette of Gifts From Beyond (03MT215) meet at a mountain gate. After Rebuild Targon and Solari victory this excludes the purge, removes Solari Supremacy and Zealous Crusaders, grants Celestial Reconciliation and 5 percentage points of stability, and unlocks Open the Pilgrim Roads.
- Purge the Lunari (TAR_purge_opposition) preview only, 32/33. The major war badge suggests a new conflict. A closed gate and shattered crescent draw on Eye of the Ra-Horak (04MT014), Sunburst (03MT023) and The Veiled Temple (03MT219). After Rebuild Targon and Solari victory, this excludes reconciliation, grants Solari Supremacy and adds Solari Ascendancy if absent. Direct effects are +10 percentage points of war support and -5 points of stability.
- The Other Side of the Mountain (TAR_the_other_side_of_the_mountain) preview only, 33/33. The flask suggests scientific exchange. An open chronicle and quill beneath Targon's Peak (03MT064) and Written in Stars (03MT032) represent the closing report. Requires Rebuild Targon and no pending domestic crisis. Solari victors must also resolve integration or purge. The option in tar_unified.80 grants 5 percentage points of stability and 50 political power.

**Review queue completed after Daylight's Spear.** All 33 generic focuses have native-size comparison pairs awaiting approval. The 55-focus tree also has 15 installed replacements and seven retained bindings, including three shared Lunari uses. Static checks matched the 33 originals to their DDS files, verified dimensions and checked the 15 uncompressed BGRA textures and dedicated sprite and shine bindings. Daylight's Spear matched the approved 88 x 87 preview pixel for pixel. Native rendering remains untested during the playtest pause.

## Lunari worship in the balance of power, 20 December 2026

The author approved clandestine Lunari activity until religious tolerance is granted. On 20 December 2026 the author approved Restore the Authority of the Priesthood as a one-time decision costing 50 political power. It shifts influence 5 points toward the Solari, adds 5 points of theocracy support and raises stability by 2 points in the acting country. It does not choose a route. The author chose survival for persecuted families on 20 December 2026, leaving remembrance to Remember Us. The author approved two sequential one-time decisions on 20 December 2026. Hide Lunari Families requires clandestine worship and records the rescue. Help Lunari Families Return Home requires that rescue and current protection for public worship. Each costs 50 political power and adds 5 points each to Lunari influence and oligarchy popularity. Returning home also adds 3 points of stability.

The temporary Our Origins policy counts only while active. Limited tolerance, fulfilled worship protections, guaranteed shrines, the Accord, recognition of the Moon and Lunari victory permit public action. A Solari victory requires integration. A promise alone or a relief pact alone does not grant worship rights. The sustained Lunari decision still changes its wording with current protections.

Fresh TAR check: hide the families before Our Origins, then acknowledge the Lunari past. Check that the return becomes available once, and that skipping the rescue prevents it. If Give Your Word removes protection before the return, later tolerance should reopen the return without repeating the rescue. Native display and refresh remain unverified.

### Footprints in the Snow, 20 December 2026

The author chose imprisonment on discovery and release through Free the Prisoners. In the live tree this is a 25 PP, 14-day Reform decision following a release pledge at Path of Mending. Its event tar_unified.25 frees the families. Returning home still requires public worship. No other route releases these prisoners.

Implementation uses one encounter (tar_unified.90) when patrols and shelter overlap without protection, in either order or as the temporary policy ends. Only a search discovers the families. The report records suspicion without an arrest. No new encounter after return or after the one-time release has been used. Patrol and sanctuary numerical changes remain proposals.

Static tests covered 64 combinations of the encounter and return conditions. Fresh TAR verification still needed. Hide the families, expand patrols and search. Choose Reform, pledge both protections, open the temples and check that return remains blocked until the prisoner decision finishes and its event is accepted. Repeat in reverse patrol order with the sentry option to check the peaceful outcome.

### The Hidden Paths and the first Aphelios scene, 20 December 2026

The author approved The Hidden Paths for the Lunari side of the Eclipse. Starting Link the Hidden Sanctuaries and finishing its 60 days before the war earns one benefit. The implementation uses the policy at purchase, so later tolerance preserves work already started. Public gatherings alone do not qualify. The spirit grants +10% division recovery, −15% supply consumption, +10% division speed and +5% core defence for 90 days or until war end. Static checks covered both assignments with and without preparation and both removal scopes. Native checks remain open. In a fresh TAR game, finish the clandestine campaign before the council, check the Lunari national spirits after the split and check removal on victory or day 90.

20 December 2026. The author selected the Sunforger as the Silent Assault target and established his supply of enchanted weapons to the Burning Ones in 990. The author approved B, the extended Sunforger illustration based on 03MT217T13. Installed in silent event tar_unified.34 as gfx/event_pictures/rt_lor_tar_sunforger.dds (450 by 150, pixel match verified). The eight two-figure compositions are previews only. The public Strike retains tar_unified.32. The opening copy is for review. The outcome remains open and the smith commission is unchanged. Review subsequent scenes individually.
