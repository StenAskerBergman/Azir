# Ixtal: Skarner's Paranoia — Audit and Implementation Plan

8 December 2026. Sections 1–8 are the original audit and plan, kept as written apart from corrections marked **[Corrected]**. The approved plan has since been implemented: **§9 is the implementation record**, with the checklist, matrices, art manifest and validation status. Nothing has been committed. Sources: the current working tree (including uncommitted files), installed HOI4 **1.20.1.0 "Operation Postern"** at `E:\SteamLibrary\steamapps\common\Hearts of Iron IV`, and the League of Legends Universe wiki (Runeterra Prime) for lore. The companion design record is [Ixtal Campaign Architecture - 990](Ixtal%20Campaign%20Architecture%20-%20990.md). Its author decisions take precedence over this plan where the two conflict.

Status labels: **Implemented** · **Partial** · **Missing** · **Broken** · **Conflicting** (it works, but contradicts the brief, the lore or a recorded author decision).

## 1. Verdict

**Partial: a substantial, working port already exists.** Ixtal already has a nearly line-for-line structural adaptation of No Step Back's Political Paranoia, called *Vibrational Paranoia*. It includes the variable, the 21-frame gauge, weekly drift, daily buckets, regular and great purge rolls, inspections, portrait pins, the Qiyana conspiracy, and civil-war and recovery endpoints. Do **not** build a second system. The work is to repair, re-theme and extend this one.

## 2. Existing implementation inventory

| Component | File | IDs | What it does | Status |
|---|---|---|---|---|
| Variable and constants | `history/countries/IXT - Ixtal.txt` | `IXT_paranoia` = 15, `IXT_vigilance` = 15, step sizes ±5/10/20/30/50, thresholds 25/75, inspection costs and timers, purge counters, portrait array | Initialises everything at game start and sets `IXT_vigilance_active` on day 1 | Implemented |
| Legacy alias | `common/scripted_effects/IXT_yun_tal.txt` | `IXT_change_vigilance` (temp `IXT_vigilance_delta`), `IXT_access_granted/refused`, `IXT_tikras_*` | Generic ±N change. The PLT/ZAU/Tikras/focus callers use it. `IXT_vigilance` mirrors `IXT_paranoia` | Implemented (no tooltip of its own) |
| Tier steps | same | `IXT_paranoia_{very_low,low,medium,high,very_high}_increase_effect`, `…_{low,medium,high,very_high}_decrease_effect` | Fixed steps with tooltips, then clamp and UI update | Implemented |
| Clamp and gauge | same | `IXT_paranoia_clamp_and_update_ui_effect`, `IXT_update_ui_effect` | Clamps to 0–100 and maps to meter frames 1–21 | Implemented |
| Weekly sources | same | `IXT_recalculate_weekly_paranoia_modifiers_effect` | Skarner trait +1 (advanced/undermined +2); First Warden advisor +1 (Xolotl) or +2 (Tezcatl/Necalli). Recomputed from traits rather than vanilla's advisor on-add/on-remove counters, which is more reload-safe | Implemented |
| Start and stop | same; `events/IXT_yun_tal.txt` | `IXT_initiate_paranoia_effect`, `IXT_remove_paranoia_effect`, event `IXT_yun_tal.1` "The Watch Beneath Ixaocan" | Started by focus `IXT_convene_yun_tal` (event .1, `fire_only_once`). Adds trait `IXT_skarner_vibrational_paranoia` and arms the warden traits | Implemented |
| Save migration | `common/scripted_effects/IXT_paranoia_migration.txt`, `common/on_actions/IXT_yun_tal.txt` | `IXT_prepare_paranoia_migration` | Upgrades saves made before the gauge existed | Implemented |
| Daily and weekly loop | `common/on_actions/IXT_yun_tal.txt` | `on_daily_IXT`, `on_weekly_IXT` | Matches vanilla: daily bucket and medium/high day counters after a 15-day cooldown; weekly modifier drift; weekly random list of no purge / regular / great | Implemented |
| Purge selectors | `IXT_yun_tal.txt` effects | `IXT_manage_a_{regular,great}_purge_effect`, `IXT_pick_*_type_effect` (magistracy / elemental host / flotillas / workshops) | Picks an area, avoids repeating the last one, flags targets, fires an event | Implemented |
| Purge events | `events/IXT_yun_tal.txt` | `.21 .22 .23 .29 .31 .32 .33 .38 .39 .41 .48 .51 .58` | Accusation or tribunal: comply (lose a character or take a penalty idea, paranoia falls) or pay 40/75 PP (paranoia rises) | Implemented |
| Purge spirits | `common/ideas/IXT_yun_tal.txt` | `IXT_hollowed_yun_tal_magistracy`, `IXT_unorthodox_axiomata_banned_army`, `IXT_canopy_drills_curtailed`, `IXT_serpentine_flotilla_purged`, `IXT_purged_initiate_elementalists_1-3`, `IXT_sealed_arcology_workshops_1-2` | Long-term costs of purges | Implemented |
| Decision category | `common/decisions/categories/IXT_yun_tal.txt` | `IXT_paranoia_system` (localised as "Vibrational Paranoia"), scripted GUI `ixt_paranoia_system_ui` | Gauge panel | Implemented |
| Paranoia decisions | `common/decisions/IXT_yun_tal.txt` | `IXT_falsify_leyline_logs` (25 PP, −20, 150-day cooldown), `IXT_inspect_{yun_tal_magistracy,elemental_host,serpentine_flotillas,arcology_workshops}` (25 PP, 14 days, then −10/−20 and a forced regular purge in that area), `IXT_lift_axiomata_bans_dec`, `IXT_promote_initiate_elementalists_dec`, `IXT_recharter_arcology_workshops_dec`, `IXT_review_tikras` | Vanilla parity: forge reports, inspections and rehabilitation decisions | Implemented |
| Council decisions | `common/decisions/IXT_accord_restored.txt` | `IXT_frontier_petition` (+20), `IXT_hear_domestic_petitions` (20 PP, −15, every 42 days), `IXT_secure_prefectural_backing`, mission `IXT_crackdown_warning` (at ≥65, 14 days, then `IXT_enforce_crackdown`), `IXT_final_hearing`, `IXT_present_yun_tal_accord`, `IXT_withdraw_challenge` | Political challenge and accord | Implemented |
| Shared Watch (constructive recovery) | `common/decisions/IXT_shared_watch.txt`, focus `IXT_guardians_shared_watch` | `IXT_listen_to_the_wardens` → `IXT_prefectural_relief_dispatch` → `IXT_shared_defense_exercise` (each −10, one receipt each) → `IXT_guardians_promise` (paranoia <40) | Removes the system and grants `IXT_shared_watch_spirit`. Skarner stays guardian | Implemented |
| Qiyana conspiracy | decisions `IXT_qiyana_conspiracy_cat`; events `.3 .6 .12 .13 .60–.63` | `IXT_sway_*`, `IXT_recruit_elemental_cadres`, `IXT_subvert_path_wardens`, `IXT_divert_serpentine_armories`, `IXT_frame_rival_yunalai`, `IXT_strike_bedrock_chamber`, `IXT_ignite_yunalai_uprising`; army support 30/70 | NSB opposition-route parity | Implemented |
| Endpoints | `IXT_yun_tal.txt`, `IXT_civil_war.txt`, `IXT_accord_restored.txt` | `IXT_confirm_isolation` (Eternal Guardian trait, `IXT_sealed_arcologies`; paranoia kept), `IXT_confirm_qiyana` (Skarner retired), `IXT_finish_crisis`, `IXT_resolve_civil_war` | Isolation, Qiyana, accord and civil-war outcomes | Implemented |
| Traits | `common/country_leader/IXT_paranoia_traits.txt`, `common/unit_leader/IXT_paranoia_unit_traits.txt` | Skarner ×5, chief wardens ×9 (initial / active / no paranoia), five advisor traits, `trait_IXT_cowed_by_skarner` | Leader, advisor and general effects | Partial (see B2) |
| Tooltips | `common/scripted_localisation/IXT_paranoia_scripted_loc.txt`, `localisation/english/IXT_paranoia_l_english.yml` | `GetIXTAppropriateParanoiaTooltip` and others | Value, leader and warden sources, weekly change | Partial (see B7) |
| Art | `interface/IXT_paranoia.gfx`, `interface/ixt_paranoia_system_scripted_gui.gui`, `gfx/interface/paranoia/` | `GFX_IXT_paranoia_{bg,meter,needle,photo}` | Panel art | Conflicting (see B3) |
| History prologue | `events/IXT_history_prologue.txt`, focuses `IXT_history_*`, `IXT_council_of_witnesses` | `.1–.6` (first watch, desert alliance, Icathia, the veil, Vidalion, paths) | Records witness/receipt flags; does not change paranoia | Implemented |
| Bookmarks | `common/bookmarks/990.txt` (two blocks; file has unrelated uncommitted edits) | `IXT` entry has no `ideas =` line | Ixtal has no starting national spirits, which is correct today | Implemented |

Search coverage: Skarner, Paranoia, Isolation, Yun Tal, Vidalion, Qiyana and Purge are all present in the files above. **Milio, Nidalee and Neeko** appear only as debug model spawns (`common/decisions/IXT_champion_debug.txt`); `VOI_Milio` belongs to Void. **Lupé, Luné and Nasiana** do not appear in Ixtal content. **Aliay** is an advisor character (`IXT_aliay_qunlan`). The `SOV_*` files and `07_nsb_on_actions.txt` in the mod only stub out WWII focus checks and are unrelated.

## 3. Missing, broken or conflicting

| # | Finding | Evidence | Status |
|---|---|---|---|
| B1 | Eight advisor names have no localisation: `IXT_mivasim_name`, `IXT_aliay_qunlan_name`, `IXT_inessa_name`, `IXT_mara_name`, `IXT_bayal_name`, `IXT_warden_{xolotl,tezcatl,necalli}_name`. They show raw keys in the advisor list, purge events and `character_list_tooltip`. | `grep` over `localisation/` finds no definitions | **Broken** |
| B2 | `IXT_skarner_vibrational_paranoia_advanced` and `IXT_skarner_authority_undermined` are never granted, so the +2 weekly branch can never be reached. Vanilla grants them through focuses and opposition decisions. | No `add_country_leader_trait` caller | **Partial** |
| B3 | `IXT_paranoia_bg/meter/needle.dds` are pixel-identical to vanilla `SOV_paranoia_*.dds`, including the NKVD sword-and-shield emblem and red banners. Only the portrait strip is Ixtal art. | PIL diff: identical | **Conflicting** (Phase J) |
| B4 | In the Qiyana route, paranoia >89 runs a daily 20% roll that fires `IXT_yun_tal.60`. That event has a single option, which forces either the playable split (a civil war) or isolation. Player only (`is_ai = no`). | `on_daily_IXT`; event .60 | **Conflicting** (Phase H: do not force a civil war) |
| B5 | Random regular and great purges can retire **named lore figures**: Mivasim, Aliay, Inessa and Mara, who are purgeable political advisors. The architecture doc says "Do not random-kill named people" and defers named purge deaths. Vanilla does the same to Soviet figures. | `IXT_pick_regular_purge_administration_type_effect`, `.21`, `.29` | **Conflicting** |
| B6 | `IXT_change_vigilance` still changes `IXT_paranoia` while the gauge is inactive (before Convene, or after the Shared Watch removal re-sets `IXT_vigilance_active`), without any visible feedback. | `IXT_yun_tal_active` OR clause | **Partial** |
| B7 | The panel has no tier name, next threshold, or per-source breakdown beyond the leader and warden traits. It shows no trust or security value, and inspection cooldowns appear only on the decisions. | Scripted loc | **Missing** |
| B8 | The legacy alias has no tooltip. Focus tooltips such as Terms of Entry −8 and Hear the Prefectures −15 do not show the paranoia change. | `IXT_change_vigilance` | **Partial** |
| B9 | `IXT_convene_yun_tal` contains a dead branch that sets `IXT_vigilance = 45`, because history already sets the flag. The real start is 15. | Focus file | Harmless; note only |
| B10 | `IXT_falsify_leyline_logs` uses `icon = GFX_decision_eng_trade_unions_support`, a full sprite name, where vanilla uses short decision icon names. | Decision file | **[Corrected] Not a bug**: vanilla 1.20.1 uses this exact full-name form 111 times |

## 4. Vanilla Stalin paranoia (installed 1.20.1)

- **Initialisation**: the history file sets `SOV_paranoia` = 0 and every step size and threshold. `NSB_soviet_paranoia_system_events.01` (`fire_only_once`) calls `SOV_initiate_paranoia_effect`, which adds `stalin_political_paranoia` and swaps the NKVD chiefs' initial traits for active ones. Removal happens through focuses, decisions, or a change of ideology in `07_nsb_on_actions`.
- **Accumulation**: `on_weekly_SOV` adds `SOV_paranoia_modifier_increase` × `SOV_paranoia_weekly_modifiers_amount`. The amount is a counter changed by advisor `on_add`/`on_remove` (+1 to +3), focuses and decisions. Everything else uses the fixed ±5/10/20/30/50 steps.
- **Thresholds and roll**: low <25, medium 25–74, high ≥75. Each day, after a 15-day `SOV_last_purge_flag` cooldown, the paranoia value is added to a weekly bucket and medium/high days are counted. Each week a `random_list` chooses between no purge (×5 if bucket <400), a regular purge (weighted by medium days) and a great purge (weighted by high days). The roll is suppressed during inspections, purge focuses, and 15-day focus/decision cooldowns.
- **Selection**: purge areas are administration, army, navy and air force, with repeats down-weighted. Targets are characters with flags that pass `SOV_character_can_be_purged`, chosen with `random_character`. `SOV_purge_character_effect` uses `PREV = { retire_character = PREV }`.
- **Restoration**: rehabilitation decisions such as "reinforce officer ranks" and "reinstate design bureaus" undo the purge spirits.
- **UI**: decision-category `scripted_gui` with a 21-frame meter and needle, 12 portrait pins, and a `defined_text` tooltip. `SOV_paranoia_update_portraits_ui` pins named portraits when `has_character` becomes false.
- **Opposition and civil war**: when the opposition is active and paranoia >89, a daily player-only roll starts the civil war. Weekly purges pause during a civil war.
- **AI**: decision `ai_will_do` scales with `var:SOV_paranoia`. The AI rarely pays to avoid purges.
- **Persistence**: everything is country variables and flags, so it survives saving. **DLC**: No Step Back owns the vanilla content, but the IXT port uses only base-game effects, so it needs no DLC gate.

**Adoptable, and already adopted**: the variable-held constants, step effects, bucket roll, cooldown flags, `character_list_tooltip`, the purge-character scope pattern, portrait pins, and `days_remove`/`days_re_enable` inspections. **Adapt further**: vanilla's `on_add`/`on_remove` advisor hooks are unnecessary because IXT recomputes the weekly sources. Its focus-driven trait escalation is the model for repairing B2.

## 5. Lore and chronology (Runeterra Prime, wiki; checked against 1 January 990 AN)

The wiki infoboxes imply a "present" of about **997 AN**: Qiyana, born 976, is 21; Milio, born 985, is 12.

| Subject | Lore | 990 implication | Status |
|---|---|---|---|
| Skarner | Brackern, a founding member of the Yun Tal and "Guardian of Ixtal". He lives in a chamber beneath Ixaocan, senses vibrations, and his "paranoia festered". The Yun Tal once overrode him on the Shuriman alliance. | The mod makes him **country leader** by recorded author decision. Keep it, but write events as a guardian *demanding* authority, not an absolute ruler. | Conflicting (accepted author decision) |
| **Nasiana** | The Ixtali word for **outsiders / the World Beyond**. The Semchul gardeners' magical jungle barrier is associated with the name. | The brief's "Reinforce the Nasiana" reads backwards. Rename it **Strengthen the Veil** (the barrier). | Brief error |
| Qiyana | Born 976. Youngest Yunalai; crippled Inessa in a duel; plotting for the high seat and an empire. *Fit to Rule* (Tikras) is undated but set around 997. | **About 13 in January 990.** The architecture doc already flags this as unreconciled. Her adult conspiracy is a counterfactual timeline compression. Do not *add* more Qiyana content that assumes Tikras or the duel has happened. | Conflicting (open author decision) |
| Mara | Born 975, prefect of Tikras until she cedes it. | About 14 in 990, yet an active advisor. | Conflicting |
| Inessa | Born 964, heir; crippled by Qiyana. | 25 in 990. The duel's date is unknown, so don't presume it. | OK, with caution |
| Aliay Qunlan | Male initiate from Semchul who studied 23 years under Mivasim, found outside artefacts, and passed the Vidalion trial. Allied with Qiyana afterwards. | Before his trial in 990. He is **not yet Yun Tal**, and his Qiyana alignment is premature. | Conflicting |
| Lupé and Luné | Twins. Luné plotted treason and is imprisoned beneath Ixaocan; Lupé was exiled by "punishment by proxy". Both happened before 985. | **Already happened.** "The Sins of the Family" must be a retrospective review, not a new punishment. | OK, retrospective only |
| Milio | Born 985; leaves for Ixaocan at 12 (about 997); discovers soothing fire. | Age 4–5 in 990. "The Gentle Flame" must be date-gated to 997 or later, or deferred. | Gate |
| Nidalee | Born 966–971; packmother of the kupakaa in the eastern jungle bordering Ixtal and Shurima; not bound to the Yun Tal. | Available. Use an optional encounter with no automatic allegiance. | OK |
| Neeko | Born before 816; Oovi-Kat; one of the few known to have crossed the barrier; lived with Nidalee's pack. | Available, but the crossing date is undated. Use a rumour or suspicion event only, never a confirmed infiltrator. | OK |
| Void | Icathia fell about 3,500 years ago; Ne'Zuk's Monolith. The wiki does not name the Void as Skarner's own fear (that is Shurima and the Rune Wars). | A Void-evidence source is fine as a perceived threat. | OK |

## 6. Phase D–H proposals mapped onto the existing system

### Meter and tiers

- Keep `IXT_paranoia` (0–100), the start value of 15 (already the prompt's value), and engine thresholds 25 and 75. The weekly purge roll depends on them.
- **Add presentation only**: five named tiers (0–24 *The Watchful Guardian*, 25–49 *Growing Suspicion*, 50–74 *A Nation Under Watch*, 75–99 *Protection at Any Cost*, 100 *The Guardian's Ultimatum*), shown in the tooltip with the next threshold.
- **Balance note**: the live weekly drift is **+2** from Convene onward (Skarner trait +1, starting First Warden Xolotl +1), not the prompt's +1. Unmitigated, it reaches 75 in about 30 weeks.

### Protector's Paradox (trust and security)

The architecture doc forbids "a second continuously ticking paranoia meter". It defines trust as bounded progress from distinct witnessed commitments. Recommended:

- **`IXT_yun_tal_trust` (0–100, event-driven only)**: changed only by discrete receipts (prologue witness flags, Shared Watch receipts, accord signatures, council events) and lowered by repressive decisions. It never ticks.
- **National security**: a **derived scripted trigger tier** (`IXT_security_is_{low,medium,high}`), not a stored variable. Inputs: at war or not, Ixaocan (state 35) held, gate closed, `IXT_warden_defence`/`IXT_sealed_arcologies`, forts in core states. It is evaluated only when a decision, event or tooltip asks, so there is no recurring scan.

### Sources (Phase E)

Use `IXT_change_vigilance` as the central `$AMOUNT$` effect the brief asks for (it already exists), and give it a tooltip.

| Source | Value | Hook | Status |
|---|---:|---|---|
| Weekly | +2 live | Traits | Implemented |
| Foreign intrusion | +10/+15/+25 | `IXT_access_granted`, `IXT_tikras_bypass/reprisal` | Implemented |
| Foreign military aggression | +15 | `on_declare_war` when IXT is the target, once per war | Missing |
| Void evidence | +15 | Existing VOI/Icathia events that touch Ixtal (separate trace needed) | Missing |
| Questioning isolation | +5 (live +20) | `IXT_frontier_petition` | Implemented (value differs) |
| Forbidden knowledge | +5 | Option in the prologue Vidalion event (.5) | Missing |
| Qiyana undermining | +5…+30 | Conspiracy decisions | Implemented |
| Unauthorised contact | +10 | `IXT_foreign_contacts` events | Missing |
| Attempt to remove Skarner | +50 live | `.61/.63` bedrock strike | Implemented |
| Credible security work | −5…−10 | Shared Watch, Terms of Entry | Implemented |
| Negotiated accord | Removes the system | Accord route | Implemented |

Anti-farming: repeatable reducers are `IXT_hear_domestic_petitions` (−15 every 42 days for 20 PP) and `IXT_falsify_leyline_logs`. Proposal: no new repeatable reducer; Strengthen the Veil gets a 180-day cooldown.

### Decisions (Phase F), category renamed *The Watcher Beneath Ixaocan* (localisation only; ID `IXT_paranoia_system` kept)

| Brief | Existing equivalent | Action |
|---|---|---|
| Reassure the Primordial Sovereign | `IXT_hear_domestic_petitions` (20 PP, −15) | Keep. Optionally show it in this category too (visibility only) |
| Reinforce the Nasiana | none | **New** `IXT_strengthen_the_veil`: 50 PP, −10, timed `IXT_warden_defence`-style border modifier, 180-day cooldown, requires state 35 |
| Investigate the Prefectures / Question the Yun Tal | `IXT_inspect_yun_tal_magistracy` | Keep and add −trust. Optionally raise the cost to 50 PP (balance) |
| Inspect the Arcologies | `IXT_inspect_arcology_workshops` | Keep |
| Conceal Reports of Outsiders | `IXT_falsify_leyline_logs` (−20) | Keep. Rename the localisation and add "reports unreliable" (it already carries a consumer-goods cost) |
| Present Evidence of Outside Civilization | none | **New**: 50 PP, +10, needs the Vidalion witness flag; +trust, unlocks the reform path |
| Reconcile with the Guardian | `IXT_guardians_promise` (35 PP, <40, three receipts) | Keep. Add trust ≥ threshold as an alternative requirement |

### Events (Phase G)

| Brief event | Existing coverage | Plan |
|---|---|---|
| 1 Echoes Beneath Ixaocan | Design example only; `IXT_listen_to_the_wardens` | **New** `IXT_yun_tal.70`. Can fire from the weekly "no purge" branch at medium or high tier, with a 120-day cooldown. Hidden roll for real versus false alarm, revealed by the investigate option |
| 2 Memories of a Dead World | Prologue `.5` Vidalion | **New** `.71` follow-up gated on `IXT_history_vidalion_*`. Uses an unnamed Semchul initiate and artefacts, **not** a post-trial Aliay |
| 3 Dissension Within the Yun Tal | Purge `.21/.22`; prologue `.4` | **New** `.72` with "convene council", which gives +trust as an alternative to purging |
| 4 The Price of Ambition | Conspiracy `.3/.6/.12` | **No new event**: already covered. Only add a tooltip hook |
| 5 The Sins of the Family | none | **New** `.73`: retrospective review of Luné's imprisonment and Lupé's exile. Options: uphold, commute Lupé's exile, or reopen Luné's case (paranoia +) |
| 6 The Gentle Flame | none | **New** `.74`, `date > 997.1.1` and Skarner regime. **Recommend deferring** until Milio's `VOI_Milio` ownership is decided |
| 7 A Different Kind of Guardian | none | **New** `.75`: Nidalee's protection of the eastern jungle; cooperation, tolerance or a demand for submission |
| 8 A Stranger Among Us | none | **New** `.76`: rumours of a shapeshifter; suspicion is never confirmed as infiltration |
| 9 Protection at Any Cost | `IXT_crackdown_warning` (≥65), `.60` (Qiyana route) | **New** `.77` at 100, Skarner regime, one-time per crossing (re-armed below 75). Grant emergency powers / negotiate limits (+trust) / challenge (opens the existing `IXT_qiyana_challenge` path if available) / refer to Shared Watch. **Also add a second, non-war option to `.60`** (fixes B4) |

### Resolutions (Phase H)

| Outcome | Existing path | Gap |
|---|---|---|
| Skarner consolidates | `IXT_confirm_isolation` (paranoia kept) | Partial: add "transform into doctrine" on `IXT_keep_the_watch` (remove the gauge, add a permanent security spirit) |
| Yun Tal reform | Accord → `IXT_finish_crisis` | Partial: replace the abrupt removal with an oversight spirit |
| Qiyana | `IXT_confirm_qiyana` | Implemented |
| Reconciliation | Shared Watch → `IXT_guardians_promise` | Implemented |
| Civil conflict | `IXT_civil_war.txt` | Implemented |

**[Corrected]** The original sentence here ("No path forces a war at 100") contradicted B4. The full trace:

- Skarner's own route never forces a war. At 65 and above it raises the crackdown mission instead.
- The accord and isolation endings both **keep** the meter (`IXT_accept_accord` and `IXT_confirm_isolation` set `IXT_preserve_paranoia_for_accord`). Only Shared Watch and Qiyana's victory removed it.
- The compulsory war existed only on the **player-opted Qiyana conspiracy**. Above 89, a daily 20% roll fired `.60`, and its single option forced the split. The deliberate `IXT_strike_bedrock_chamber` decision can also lead to war through `.62`/`.63`.

The fix is in §9: `.60` now has a "stand down" option, and the bedrock decisions state the war risk before you commit. No path makes killing Skarner the only solution.

## 7. Proposed change list (in order; each step reversible)

1. **Repairs (no design change)**: B1 advisor name localisation (names only; Aliay as "he"); B8 tooltip on `IXT_change_vigilance`; B2 grant the advanced trait at the first great purge, and `authority_undermined` while Qiyana's army support is ≥50%; B4 a second option on `.60`.
2. **B5 decision needed**: exclude named lore advisors from *random* purge targeting (add `IXT_safe_from_purge_flag`, or restrict to generic advisors), or keep vanilla parity.
3. **Presentation**: five tier names, next threshold, per-source breakdown, cooldown lines; rename the category.
4. **Trust and security**: `IXT_yun_tal_trust` (event-driven) and derived security triggers.
5. **New content**: two decisions and events `.70–.77` per §6.
6. **Art (B3)**: replace the bg, meter and needle (21 frames each, same dimensions: 223×196, 2772×73, 2767×88); the text icon needs checking. Brief: jade and gold, carved stone, geometric elemental glyphs, a seismic-wave needle, Skarner's chamber. Original art is needed: either the author supplies it or it is generated and redrawn.
7. **Bookmarks**: no change unless a spirit becomes active on 1 January 990. Nothing proposed does, so both `IXT` blocks stay as they are.

## 8. Required validation (user-run; the game UI is not operated here)

Fresh IXT 990 start: gauge inactive until Convene, then 15 and +2/week. Force values 24/25/49/50/74/75/99/100 with the console (`set_var IXT_paranoia N`) and check tiers, rolls, the event `.77` single-fire and re-arm. Check clamps at 0 and 100; inspection and veil cooldowns; Qiyana's split, accord, isolation and Shared Watch endpoints; Milio's gate before and after 997; AI observation for 2 years; save and reload mid-inspection and mid-event; two-player OOS check; the country-selection screen.

## 9. Implementation record (8 December 2026)

The approved plan was implemented as an extension of the existing system. No mechanic, event or decision was duplicated, and nothing has been committed or pushed. The new events use namespace `IXT_vibrational` (`.1`–`.9`) instead of the `IXT_yun_tal.70–.77` numbers proposed in §6.

**Status vocabulary.**

| Status | Meaning |
|---|---|
| **Complete** | Implemented and verified. Only documents and static facts qualify so far. |
| **Implemented, untested** | The script is written and passes static validation, but has not run in the game. |
| **Partial** | Some of the item is implemented; the rest is listed under remaining work. |
| **Deferred** | Postponed by decision. |
| **Blocked** | Waiting for an author decision or an asset. |
| **Existing** | Already present before this work. |

**No gameplay item is marked Complete**, because I cannot run HOI4 here.

### 9.1 Checklist

| # | Item | Evidence (path / ID) | Status |
|---|---|---|---|
| A1 | Names for the 8 advisors (B1) | `localisation/english/IXT_paranoia_extension_l_english.yml`: `IXT_mivasim_name` … `IXT_warden_necalli_name` | Implemented, untested |
| A2 | Unused Skarner traits integrated into stages (B2) | `IXT_set_skarner_paranoia_stage` (`common/scripted_effects/IXT_paranoia_extension.txt`). Stage 2 when the great purge counter is ≥2, or from `IXT_vibrational.8.a`. Stage 3 at Qiyana army support ≥0.50 during opposition (falls back below 0.40), or from `.8.c`. Back to stage 1 via `IXT_shared_defense_exercise`, `.8.b`, or a withdrawn challenge | Implemented, untested |
| A3 | Named lore characters protected from random purges (B5) | `IXT_safe_from_purge_flag` on Mivasim, Aliay, Inessa and Mara (`history/countries/IXT - Ixtal.txt`). Old saves get it from `IXT_ensure_paranoia_extension_state`, once, via flag `IXT_named_purge_protection_v1`. Generic `IXT_ind_*` advisors stay eligible | Implemented, untested |
| A4 | Deliberate named removals preserved | `IXT_frame_rival_yunalai` (Mara) and the warden tribunal `.23` are unchanged. Both are explicit, visible choices | Existing |
| A5 | Forced civil war contradiction (B4) | `IXT_yun_tal.60.b` "Stand down" → `IXT_abandon_qiyana_conspiracy` (no war; −3% stability; trust −10; paranoia −10 through the existing `IXT_withdraw_qiyana`). `.60.a` keeps the war option and now has a feedforward tooltip | Implemented, untested |
| A6 | Hidden changes after resolution (B6) | `IXT_change_vigilance` skips when `IXT_paranoia_resolved` is set. `IXT_remove_paranoia_effect` sets the flag; `IXT_initiate_paranoia_effect` clears it | Implemented, untested |
| A7 | Purge events and inspections verified | 13 purge events and 4 inspections read end to end. Comply options now cost trust (−5 regular, −10 great: `IXT_yun_tal.21`–`.58`) | Implemented, untested |
| A8 | Rehabilitation | The three existing rehabilitation decisions remove purge spirits. They do not restore retired characters, which matches vanilla | Existing |
| A9 | Soviet references | No Soviet words remain in the IXT localisation. bg, meter, needle and text icon are byte-identical to vanilla SOV files (see §9.7) | Blocked (author art) |
| B1 | Weekly +2 growth and 25/75 thresholds kept | `on_weekly_IXT` and the purge roll are unchanged | Existing |
| B2 | Named tiers (presentation only) | `IXT_paranoia_tier_*` (`common/scripted_triggers/IXT_paranoia_extension.txt`); `GetIXTParanoiaTierName` | Implemented, untested |
| B3 | Yun Tal Trust (event-driven; never ticks) | `IXT_yun_tal_trust` (start 40, 0–100); `IXT_change_yun_tal_trust` and `IXT_trust_{gain,loss}_*` | Implemented, untested |
| B4 | National Security derived from actual conditions | `IXT_security_threatened`, `IXT_security_contested` and `IXT_security_secure`. Evaluated only on demand; nothing is stored and nothing is scanned | Implemented, untested |
| B5 | Perception kept distinct from danger | `GetIXTPerceptionGap` contrasts the meter with actual security | Implemented, untested |
| B6 | No extra ticking meter; anti-farming | Trust changes only through one-off or cooldown-limited sources. Strengthen the Veil has a 180-day cooldown. The repeatable petitions give no trust | Implemented, untested |
| B7 | New paranoia sources (war declared on Ixtal, Void evidence, forbidden knowledge, unauthorised contact) | Only the real-or-false tremor (`IXT_vibrational.1`/`.2`, `IXT_incursion_confirmed`) was added | Partial |
| C1 | Strengthen the Veil | `IXT_strengthen_the_veil` (`common/decisions/IXT_paranoia_extension.txt`) | Implemented, untested |
| C2 | Present Evidence from Beyond the Barrier | `IXT_present_outside_evidence` | Implemented, untested |
| C3 | Events: Echoes, Wardens' Report, Memories, Dissension, Sins of the Family, Nidalee, Stranger, Ultimatum, Aliay's induction | `events/IXT_vibrational.txt` `.1`–`.9`; weekly picker `IXT_pick_vibrational_story_event` | Implemented, untested |
| C4 | The Gentle Flame (Milio) | Not written (§9.6) | Deferred |
| C5 | The Price of Ambition | Already covered by the conspiracy `.3/.6/.12`. No duplicate was written | Existing |
| D1 | Shared Watch: peaceful reconciliation; Skarner keeps power | `IXT_guardians_promise` now needs trust ≥50 and security not Threatened. The paranoia limit is <40, or <50 after `IXT_outside_world_acknowledged`. Each receipt gives +5 trust | Implemented, untested |
| D2 | Accord: meter becomes council oversight | `IXT_transform_paranoia_to_oversight` in both options of `IXT_political_settlement.1`. Accord +15 trust; crackdown −15 | Implemented, untested |
| D3 | Isolation: meter becomes standing doctrine | `IXT_transform_paranoia_to_doctrine` in both options of `IXT_political_settlement.2`; spirit `IXT_doctrine_of_the_unbroken_watch` | Implemented, untested |
| D4 | Ultimatum at 100 creates a crisis, not an outcome | `IXT_vibrational.8`, once per crossing. Re-armed below 75. Four options; none starts a war | Implemented, untested |
| D5 | Challenge hook | `.8.c` sets `IXT_authority_challenged`, which opens `IXT_can_organize_prefectures`. Cleared by `IXT_withdraw_qiyana` | Implemented, untested |
| D6 | Qiyana victory and civil war | Unchanged | Existing |
| E1 | Category title "The Watcher Beneath Ixaocan"; mechanic still called Vibrational Paranoia | `IXT_paranoia_system` and its `_desc` | Implemented, untested |
| E2 | Panel value text: value and tier; GUI geometry unchanged | `IXT_paranoia_value_text` | Implemented, untested (check width) |
| E3 | Tooltip: tier, next threshold, weekly factors and total, trust, security, perception gap, resolutions | `IXT_paranoia_text_tooltip_default` and `common/scripted_localisation/IXT_paranoia_extension_scripted_loc.txt` | Implemented, untested |
| E4 | Exact paranoia change in focus, decision and event tooltips | `IXT_change_vigilance_tt` (`[?IXT_vigilance_delta\|-=0]`). The step effects already had tooltips. Duplicate vague lines were removed from two council decisions | Implemented, untested |
| E5 | Decision consequences (feedforward) | Inspection outcome, falsified logs, bedrock strike war risk, uprising, veil, evidence and promise requirements | Implemented, untested |
| E6 | Inspection cooldowns shown on the panel | Still visible only on the decisions themselves | Partial |
| F1 | Aliay is male and gated to his Vidalion induction | `gender = male`; advisor `visible` = `date > 997.1.1` or `IXT_aliay_inducted`; induction event `IXT_vibrational.9`. The premature history `IXT_aligned_qiyana_flag` was removed (it was only read for army leaders, so this changes no live behaviour) | Implemented, untested |
| F2 | Lupé and Luné treated as retrospective | `.5` reviews judgements made before 985 | Implemented, untested |
| F3 | Neeko never confirmed; Nidalee optional, with no automatic allegiance | `.7` and `.6` | Implemented, untested |
| F4 | Qiyana (≈13) and Mara (≈14) in active roles in 990 | Not changed (§9.6) | Blocked (author decision) |
| F5 | Milio's ownership investigated | §9.6 | Complete (report) |
| G1 | Exact art manifest | §9.7 | Complete |
| G2 | No placeholder art | None generated. New spirits reuse existing vanilla idea pictures; new decisions use vanilla decision icons | Complete |
| H1 | Static validation | §9.8 | Complete (static only) |
| H2 | In-game testing | §9.9 | Blocked (needs the game) |

### 9.2 Focus integration matrix

| Focus | Paranoia | Trust | Notes |
|---|---|---|---|
| `IXT_convene_yun_tal` | Starts the system (`IXT_yun_tal.1`) | — | Unchanged |
| `IXT_terms_of_entry` | −8 (now shown in the tooltip) | — | Existing value |
| `IXT_hear_the_prefectures` | −15 (shown) | +5 | Required by `.8.c` |
| `IXT_reassert_isolation` | Pauses random purges while in progress; on completion runs `IXT_confirm_isolation` (meter kept) | — | Unchanged |
| `IXT_guardians_shared_watch` | Unlocks the Shared Watch decisions and `.8.e` | — | Unchanged |
| `IXT_a_common_mandate` → `IXT_political_settlement.1` | Meter ends and becomes oversight | +10 | New ending |
| `IXT_keep_the_watch` → `IXT_political_settlement.2` | −10 or +10, then the meter ends and becomes doctrine | — | New ending |
| `IXT_qiyana_challenge` and the conspiracy | Unchanged | — | War risk now stated (E5) |

### 9.3 Decision matrix (category `IXT_paranoia_system`)

| Decision | Cost / timing | Paranoia | Trust | Other |
|---|---|---|---|---|
| `IXT_falsify_leyline_logs` | 25 PP; re-enable after 150 days | −20 | — | Existing; consequence tooltip added |
| `IXT_inspect_*` ×4 | 25 PP; 14 days; re-enable after 120 days | −10/−20 | −5 or −10 if you comply with the accusation | Existing; outcome tooltip added |
| `IXT_strengthen_the_veil` | 50 PP; 60 days; re-enable after 180 days; needs Ixaocan | −10 | — | `IXT_veil_strengthened` for 180 days |
| `IXT_present_outside_evidence` | 50 PP; once; trust ≥30; paranoia <90 | +10 | +15 | Sets `IXT_outside_world_acknowledged` |
| `IXT_listen_to_the_wardens` / `_relief_dispatch` / `_shared_defense_exercise` | 15 PP each | −10 each | +5 each | The exercise also lowers stage 2 to stage 1 |
| `IXT_guardians_promise` | 35 PP | Meter ends | +10 | Trust ≥50; paranoia <40 (<50 after acknowledgement); security not Threatened |
| Council: `IXT_hear_domestic_petitions` | 20 PP; every 42 days | −15 | — | Existing; no trust, to prevent farming |
| Crackdown (`IXT_enforce_crackdown`) | Mission outcome | −10 | −15 | Existing; trust cost added |

### 9.4 Event matrix

| Event | Trigger | Options (paranoia / trust / other) |
|---|---|---|
| `IXT_vibrational.1` Echoes Beneath Ixaocan | Weekly picker; 240-day cooldown. Hidden real/false roll, 30% (×2.5 when not Secure) | Investigate (−10 CP, +5 trust; resolved in `.2`) / Reinforce (−15 CP, −10) / Dismiss (+5, +5 trust; if the threat was real, `.2` adds +15 and −10 trust) |
| `.2` The Wardens' Report | Follow-up to `.1` | Reveals the truth |
| `.3` Memories of a Dead World | Picker; once; Vidalion prologue heard or after 991 | Suppress (−10, −5) / Study (+5, +5, unlocks evidence decision) / Open council (trust ≥40: +10, +10) |
| `.4` Dissension Within the Yun Tal | Picker; paranoia ≥25; Skarner rules; 365-day cooldown | Names (−20, −15, magistracy spirit) / Defend (25 PP, +10, +5) / Council (50 PP, −10, +10, +2% stability) |
| `.5` The Sins of the Family | Picker; once; after 990.6 | Uphold (−5, −5) / Lift Lupé's exile (+10, +10) / Reopen Luné (trust ≥50: +15, +5) |
| `.6` A Different Kind of Guardian | Picker; once; after 990.4 | Coexist (+5, +5, canopy spirit for 2 years) / Drive out (−10, −5) / Leave be |
| `.7` A Stranger Among Us | Picker; once; paranoia ≥25 | Seal villages (−10, −10, −2% stability) / Watch (+10, +5) / Let it be (acknowledged or trust ≥60: +15, +10, +2% stability) |
| `.8` The Guardian's Ultimatum | Weekly at 100; Skarner rules; not opposition; re-armed below 75 | Emergency powers (−30, −20, spirit 365 days, stage 2, routes closed) / Limits (trust ≥40, 75 PP: −20, +10, stage 1) / Challenge (+5 trust, −3% stability, stage 3; no war) / Shared Watch (−15, +5) |
| `.9` Beneath the Vidalion | Weekly after 997.1.1; once | Welcome (+5) / Welcome and watch (−5, −5) |
| `IXT_yun_tal.60` | Existing daily roll (>89, conspiracy, player only) | Fight (existing split) / **Stand down (new)** |
| Purge events `.21`–`.58` | Existing | Comply: trust −5 (regular) or −10 (great) |

The narrative picker runs in `on_weekly_IXT` with a 12% chance. It has a 60-day shared cooldown and never fires within 14 days of a purge. It reads only flags and variables.

### 9.5 Political outcome matrix

| Outcome | Path | Skarner | Meter | War? |
|---|---|---|---|---|
| Reconciliation | Shared Watch → Guardian's Promise | Keeps power | Removed | No |
| Council oversight | Accord → A Common Mandate | Keeps power; can be refused | Removed (oversight) | No |
| Doctrine | Reassert Isolation → Keep the Watch | Consolidates | Removed (doctrine spirit) | No |
| Emergency rule | `.8.a` | Rules by decree for a year | Continues | No |
| Qiyana stands down | `.60.b` | Keeps power | Continues | No |
| Qiyana wins / civil war | Existing | Retired / war | Removed / existing | Only by player choice |

### 9.6 Characters, chronology and Milio

| Character | Change | Status |
|---|---|---|
| Skarner | Three stage traits now reachable | Implemented, untested |
| Mivasim, Inessa, Mara | Safe from random purges; names localised | Implemented, untested |
| Aliay Qunlan | Male; hidden as an advisor until his ≈997 induction (`.9`); unaligned at start | Implemented, untested |
| Bayal | Name localised; dismissed (not removed) if the conspiracy stands down | Implemented, untested |
| Wardens Xolotl, Tezcatl, Necalli | Names localised | Implemented, untested |
| Nidalee, Neeko, Lupé, Luné | Event text only; no characters added | Implemented, untested |
| Qiyana (born 976) and Mara (born 975) | **No change. Author approval requested**: in January 990 they are about 13 and 14, yet they lead a conspiracy and serve as advisor/prefect. The options are (a) keep this as a documented, deliberate timeline compression, (b) date-gate their adult roles, or (c) move their events later. | Blocked |
| Milio | **Finding**: `VOI_Milio` (`common/characters/VOI_characters.txt`, from the first commit 9c9e698) is a dormant definition in the Void champion pool. No history file recruits it, and its name key `VOI_MILIO_NAME` is not localised. Shurima's history line `# recruit_character = SHU_milio` is commented out. It has no live owner; its placement with the Void looks like an early convenience, not a design. **Nothing was changed.** The Gentle Flame stays deferred until ownership is decided (proposed: an IXT character, gated to 997 or later). | Deferred |

### 9.7 Artwork manifest (for the author; nothing was generated)

All panel textures use the same format as vanilla: uncompressed 32-bit BGRA DDS with an alpha channel (A8R8G8B8, no mipmaps). `gfx/` is git-ignored, so the art must be backed up or committed separately.

| File (destination) | Size | Frames | Alpha | Purpose and states | Current state / reference |
|---|---|---|---|---|---|
| `gfx/interface/paranoia/IXT_paranoia_bg.dds` | 223×196 | 1 | Yes | Panel background behind the gauge (Skarner's chamber, carved stone) | Byte-identical to vanilla `gfx/interface/paranoia/SOV_paranoia_bg.dds` (NKVD emblem). **Replace** |
| `gfx/interface/paranoia/IXT_paranoia_meter.dds` | 2772×73 | 21 (132 px each) | Yes | Fill from 0 to 100 in steps of 5 (frame 1 = 0, frame 21 = 100) | Identical to `SOV_paranoia_meter.dds`. **Replace** |
| `gfx/interface/paranoia/IXT_paranoia_needle.dds` | 2767×88 | 21 (≈131.8 px each, as in vanilla) | Yes | Needle position per frame (seismic-wave needle) | Identical to `SOV_paranoia_needle.dds`. **Replace** |
| `gfx/texticons/IXT_paranoia_text_icon.dds` | 17×16 | 1 | Yes | Inline text icon | Identical to `SOV_paranoia_text_icon.dds`. **Replace** |
| `gfx/interface/paranoia/IXT_paranoia_portrait_strip.dds` | 780×67 | 12 (65 px each) | Yes | Generic purge portrait pins | Already Ixtal art. Keep |
| `gfx/interface/decisions/ixtal_red_icon_category.dds` | 52×40 | 1 | Yes | Category icon | Existing Ixtal art. Keep |
| Spirit pictures (optional): `IXT_veil_strengthened`, `IXT_guardians_emergency_powers`, `IXT_doctrine_of_the_unbroken_watch`, `IXT_kashdaji_canopy_watch` | 64×64 (vanilla idea size) | 1 | Yes | They currently use vanilla `generic_fortify_the_borders` and `generic_political_support`. Custom art also needs a `GFX_idea_*` binding in `interface/` | Optional |
| Event pictures (optional) for `IXT_vibrational.1–.9` | 210×176 (vanilla `report_event` size) | 1 | No | Existing IXT events have no pictures either | Optional |

Bindings already exist in `interface/IXT_paranoia.gfx`; replacing the files needs no script change. The GUI geometry in `interface/ixt_paranoia_system_scripted_gui.gui` was not changed.

### 9.8 Static validation (done)

- Brace balance across all 59 IXT script files.
- Every `IXT_*` scripted effect and trigger used is defined.
- Every referenced IXT localisation key exists, including `$nested$` keys and `[Get…]` scripted-localisation names; no duplicate IXT keys.
- Every `country_event` target ID is defined; no duplicate IDs.
- Idea pictures and decision icons resolve to vanilla sprites.
- The validator was negative-tested: it reported a planted missing key, an undefined effect, an unbalanced brace and a dangling event.
- No recursion: the stage effect reaches only the clamp, recalculate and UI effects.
- Syntax checked against `documentation/*_documentation.md` (1.20.1): `has_country_leader`, `has_character`, `has_wargoal_against`, `surrender_progress`, `command_power`, `deactivate_advisor`, `add_timed_idea`, `clamp_variable`.
- `tools/validate_hoi4_mod.py`: no IXT findings; only pre-existing DEM/MRE findings.
- Encoding: new localisation files are UTF-8 with BOM. Each edited file keeps its original line endings (CRLF files stay CRLF).

### 9.9 In-game tests still required (not run)

1. Fresh 990 start: names in the advisor list; Aliay hidden until 997; no error log entries for IXT.
2. Use `set_var IXT_paranoia N` for 0/24/25/49/50/74/75/99/100. Check that the tier text fits the 400 px value line, and that the tooltip renders the trust, security and resolution lines.
3. `.8` fires once at 100, does not fire again until paranoia falls below 75, then fires again at 100.
4. A second great purge triggers stage 2. Qiyana army support at 0.50 triggers stage 3, and 0.40 reverts it. The weekly total changes from +2 to +3.
5. `.60.b`: no war; conspiracy decisions hidden; Qiyana can re-challenge through the council.
6. Shared Watch, accord and isolation endings: the gauge disappears, legacy callers no longer change the hidden value, and the crackdown mission does not reappear.
7. Story events appear at the intended rate over two AI years.
8. Save and reload during the Veil decision and during `.1`/`.2`.
9. Multiplayer OOS check.
10. Signed tooltip formatting (`|-=0`, `|+=0`).

Balance numbers (trust 40 at start, the 12% story chance, all costs) are first estimates for playtesting.

### 9.10 Remaining work

- B7 sources: +15 when war is declared on Ixtal (`on_declare_war`); Void evidence; a forbidden-knowledge option in prologue `.5`; unauthorised contact.
- Trust +3 from prologue witness options (planned, not added).
- Inspection cooldowns on the panel.
- Author decisions: Qiyana and Mara chronology (§9.6); Milio ownership and The Gentle Flame; panel art (§9.7).
- All in-game tests (§9.9).

**Ixtal's paranoia system is not finished.** Items B7, E6, F4 and all in-game tests are still open.
