# Champion formations: Icathia and Void — source trace, 28 November 2026

This is a partial character-and-unit review. `history/countries/VOI - Void.txt` recruits all seven people below at startup; Kai'Sa is immediately retired to register her for later transfer. `common/characters/VOI_characters.txt` defines their roles. Retaining or regaining a character, completing a focus and creating a model-bound template are distinct steps. The following are static source observations, not proof the decision is reachable or the model works in game.

| Character | Source unit gate | Formation and model | Remaining verification |
| --- | --- | --- | --- |
| Bel'Veth | Embrace, `VOI_our_queen` complete, `VOI_Belveth` present | Royal Host, `VOI_belveth_roster_entity` | Recruit/retain through route, visuals and save/reload |
| Rek'Sai | Embrace, `VOI_shifting_sands` complete, `VOI_Reksai` present | Burrowers, `VOI_reksai_assault_entity` | Recruit/retain through route, visuals and save/reload |
| Kog'Maw | Embrace, `VOI_Voidborn_Soldiers` complete, `VOI_Kogmaw` present | Acid Battery, `VOI_kogmaw_roster_entity` | Recruit/retain through route, visuals and save/reload |
| Cho'Gath | Embrace, `VOI_Open_Void_Gate` complete, `VOI_Chogath` present | Devouring Host, `VOI_chogath_roster_entity` | Recruit/retain through route, visuals and save/reload |
| Kai'Sa | Resistance, `VOI_Kaisa` present | Rift Hunters, `VOI_kaisa_roster_entity` | Return choice, foreign offers, render and save/reload |
| Jax | Resistance, `VOI_The_Man_Without_a_Weapon` complete, `VOI_Jax` present | Vanguard, `VOI_jax_roster_entity` | Route and presence, render and save/reload |
| Zilean | Resistance, `VOI_law_university` complete, `VOI_Zilean` present | Chronoguard, `VOI_zilean_roster_entity` | Recovery and presence, render and save/reload |

Each champion template is locked, permits recruitment and has a one-division cap in `common/decisions/azir_voi_roster_musters.txt` or `common/decisions/azir_voi_reksai.txt`. Those decisions create templates rather than immediately spawning a fielded division. AI decision weights are zero. Categories in `common/decisions/categories/VOI_decision_categories.txt` require original tag VOI; do not infer use by every independent ICA tag. Installed entity, mesh and animation registrations exist under `gfx/entities/voi_*` and `gfx/models/units/voi_*`; package inclusion and actual rendering remain open.

## Targeted departure investigation — 28 November 2026

The installed game's trigger documentation describes `division_has_battalion_in_template`; vanilla `common/national_focus/germany.txt` uses it inside a country-division iterator's `limit`. The effect documentation describes `every_country_division` and `change_division_template`. Each of the seven formations above has a different champion-specific battalion. A local exact-ID search found each battalion in its corresponding muster and in the debug decision file, three entries apiece, with no other template literal in the searched local decisions, focuses, scripted effects, on-actions, events and starting OOBs.

That creates a possible way to select divisions containing a champion battalion, **not a proven exact-template filter**: granting the technology may also let a player put that battalion in another template, and the search does not cover dynamically built templates or all active layers. It also does not determine the author's pending choice about what happens to existing troops when a champion departs. Do not automatically change or remove divisions on this evidence. If that behavior is approved, test custom templates, queued units, equipment and manpower, transfers, save/reload and multiplayer before using this trigger.

## Kai'Sa across countries

Her starting history recruits and immediately retires the same `VOI_Kaisa` identity. The Resistance return event can restore her or send the foreign offers; the hybrid return helper restores her before its news event. Embrace also invokes the foreign offer helper. That helper requires no country currently has her, and sends sequential offers to SHU, NAZ and ZAU when each exists. An SHU or NAZ acceptance calls the shared guarded recruitment helper; ZAU's acceptance sets provisional status, and the rescue-crew commission attempts to restore the character and set the Husk portraits. See `events/azir_kaisa.txt`, `events/azir_kaisa_hiring.txt`, `common/scripted_effects/kaisa_return.txt`, `common/scripted_effects/azir_kaisa_hiring.txt`, and `common/decisions/ZAU_kaisa_rescue.txt`.

The model-bound Rift Hunters decision is in the original-VOI Resistance category. A foreign commander offer is therefore not evidence of a foreign Rift Hunters unit. Trace the authored intended unit for each foreign country before adding one; check she cannot be simultaneously fielded on incompatible routes. Normal path, timing, transfers, portrait change, and model selection still need native verification.

## Base training requirements — source check, 28 November 2026

Each of the seven decisions grants a technology that enables its corresponding inactive subunit and creates a template with three of that battalion. The battalion definitions specify the following base totals before modifiers or equipment substitutions. The decisions do not provide these troops or equipment. Actual production availability, training UI, effects of laws/modifiers, and engine loading remain unverified.

| Formation | Base manpower | Infantry equipment | Support equipment |
| --- | ---: | ---: | ---: |
| Bel’Veth | 1,950 | 255 | 60 |
| Rek’Sai | 1,350 | 210 | 0 |
| Kog’Maw | 1,350 | 195 | 45 |
| Cho’Gath | 2,100 | 300 | 60 |
| Kai’Sa | 1,500 | 210 | 30 |
| Jax | 1,800 | 240 | 30 |
| Zilean | 1,650 | 210 | 45 |

The local VOI history sets infantry and support technologies at the start. These seven battalion requirements do not use the separately defined Xer’Sai seismic kit; that kit belongs to a different subunit path. A source check matched each decision’s granted technology to its `enable_subunits` entry and counted three matching regiment entries. No native production, equipment allocation or training was tested.

## Zilean startup and recovery dependency — 28 November 2026

Local VOI history registers `VOI_Zilean`. The unoverridden Quarior `common/on_actions/00_runeterra-startup-on_actions.txt` then attempts to move him from VOI to ICA and promote him without an `ICA exists` condition. Whether that succeeds when ICA is not an existing country, and the actual startup ordering, require engine verification.

The local Resistance `VOI_Zilean` focus requires the Resistance flag and either Zilean already present and not flagged `dead`, or an absent (`exists = no`) country with original tag VOI or ICA holding him and the same alive check. Its completion attempts recovery only from such an absent country. `VOI_law_university` requires the focus and Zilean present; `VOI_muster_zilean` requires that university focus, Resistance and the same character present. An existing independent ICA holding him is not the absent-holder recovery case. The formation uses a locked capped template, which remains after later departure under current behavior. Do not force-transfer him from an independent ICA or claim the described source scopes have been verified in play.

## Kai’Sa recruitment repair — 28 November 2026

The installed game documents `retire_character` as unassigning the character from the country; `set_nationality` transfers a character from an origin country. The shared grant helper now calls `recruit_character = VOI_Kaisa` in the recipient country when no country has the character, instead of transferring from VOI after retirement. This affects the existing Icathian return, SHU/NAZ offers and ZAU commission without changing their choices or the single-holder guard. Whether a previously retired character is successfully restored with all roles, and how simultaneous events resolve, still require native testing.

## Kha’Zix and Malzahar — source follow-up, 28 November 2026

Both characters are registered in local VOI history. `VOI_organize_khazix_hunt` requires Embrace, Kha’Zix and Apex Hunter; the focus follows Void Invasion and grants his adviser flag. Void Invasion lists Shadow War and Rift Rapture as separate prerequisites. `VOI_organize_malzahar_followers` requires Embrace and Malzahar. Both decisions create capped, locked infantry templates with the corresponding model; they do not immediately field a division. Their shared decision category also requires original tag VOI and completed Embrace. AI weights are zero.

The local civil-war eligibility trigger for both characters checks whether the recipient has desolation government. The event preserves the player’s chosen side while creating the opposing dynamic country. Whether the engine assigns either character as intended and permits the relevant category to the resulting country needs native testing. The Resistance silence decision sets `silence_malzhar` but does not remove Malzahar. The separate `VOI_malzahar_imprisoned` flag is read in the speech event; no setter was found in inspected local common, event and history scripts. Its intended use and mission behavior remain open. Neither a registration nor this static trace establishes an actual available field unit.
