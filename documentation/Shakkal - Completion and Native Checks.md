# Shakkal — implementation and native checks

3 December 2026. **Implemented locally and checked statically; native acceptance remains open.** No commit, push or publication. The author authorized completing the audited gaps, generating the required art and making routine implementation/design choices without further approval pauses. Their subsequent correction required a recognizable Runeterra/Shakkal design rather than generic historical desert-raider art.

## Result in the local checkout

- The tree has **65 SHK focuses plus 16 imported RAI focuses: 81 total**. Twenty new, 35-day focuses extend the existing tree with Shakkal brace-wrights, the hollow-rock refuge, supply trains, expeditions and masked warband captains. Existing route IDs, prerequisite repairs and ordinary rewards remain, with explicit additions to the republican and Icathian endpoints.
- **Sixteen distinct portraits** cover Vuati, Rasha, ten existing civil advisers and four existing military advisers. The latter four receive field-command roles through The Masks at the Head of the Band. Existing adviser IDs, recruitment and military advisory traits are retained. The ten previously identical figurehead traits become distinct practical camp roles.
- **Twenty-one refreshed focus-icon masters** now follow the accepted masked Shakkal cast, differentiated silhouettes and muted textile colors. Three established shared emblems remain, giving 24 focus masters. All 81 focuses retain their country-owned bindings. Existing global/shared source art was not overwritten.
- The twelve leadership spirits, the homeland-watch and rally spirits, new camp/law ideas and all fifteen shared-raider spirits have resolved artwork. The old repeated skull-and-crossed-weapon placeholders in the raider-spirit textures were replaced.
- **Seven generated event scenes** depict the masked assembly, raid preparation, material haul, failed-band retreat, brace-wright workshop, historical reconstruction and diplomatic offer. Fourteen events consume these pictures. The Icathian reconstruction scene replaces the misleading Void battle image.
- **Three SHK economic laws** use the existing economy-law slot: A Camp Economy, The Warband Economy and The Settled Workshop Economy. History explicitly selects the camp economy, limited exports and limited conscription. The last two economic choices unlock through their related focuses. Three mutually exclusive camp policies are chosen through decisions, with a 90-day policy cooldown; they do not create an inaccessible fourth political-law slot.
- The vaulting-drill focus unlocks the **Shakkal Vaulting Band** division template: four infantry battalions and reconnaissance support. It does not silently replace the author's two starting ten-infantry divisions or spawn free equipment.
- Shakkal Republic now establishes an elected government chaired by the existing alternative leader Rasha. Greater Shakkal and Icathian Revival receive cosmetic identities. Icathia Alliance establishes a template-backed **Icathian Heritage Compact**, or opens invitations through the faction SHK already leads. Independent neighboring countries and a living ICA may accept or refuse invitations. VOI/desolation governments are excluded. This does not claim or transfer their land.

## Resource raids

Complete **Rise of the Shuriman Raiders**, then open **Decisions → Raids Beyond the Camp**. Each actual neighboring producer can appear as a target for steel, tungsten, rubber, aluminum, chromium, oil or coal. Names use the effective game's material localization rather than the obsolete comments that relabeled rubber as stone or oil as coal.

| Rule | Implemented behavior |
| --- | --- |
| Preparation | 35 political power and 100 committed manpower; 21 days. |
| Valid targets | Existing land neighbors with an owned, controlled state producing at least two of the selected material. Self, faction partners and subjects of SHK are excluded; SHK must be independent and not capitulated. |
| Defense | The target receives a warning. It may pay 25 political power for 60 days of guarded caravans or retain its usual watch. |
| Outcome | Base success weight 65 versus failure weight 35. Guarding multiplies success weight by 0.45; Sand Scouts and Vault Past Their Spearpoints each multiply it by 1.25. These are weights, not additive percentage points. |
| Accounting | Success applies **−2 to the producing state and +2 to SHK's capital for the same 60 days**. Long-Range Raiders/Bring the Skallashi Home Laden raises both sides to four when the selected source state produces at least four. No permanent deposit is created. |
| Losses | Success returns 80 of the 100 committed raiders; failure returns 30 and grants no material. |
| Repetition | One pending expedition; 90 days between preparations; the victim is unavailable for another 120 days after an outcome. |
| Invalidated expedition | Loss of target eligibility or a valid producing source cancels/refunds the expedition: 100 manpower and 20 political power return, with no material haul. |
| Other consequences | Both countries receive outcome feedback. Attempts apply a −25 opinion grievance lasting 360 days. Raids do not automatically declare war. |

The existing captive-haul/slave-market progression remains separate. These decisions never increment its haul counter or reopen its protected generic abolition route.

## Opening state authority and resources

Eight root records retain SHK ownership: **124, 125, 126, 127, 128, 129, 142 and 312**. Capital 125 remains the Valley of Song. Root 137 remains XER-owned; this task did not award Dormun to Shakkal.

Nineteen obsolete duplicates of those nine IDs were copied outside the game's loaded directories and removed from the `shakkal`, `Shurima`, `raid` and `xerath` draft subfolders. Every retired copy had the same province set as its retained root record. The retained root records include the later 1.17 map update and separate-coal conversion; the older Shurima drafts date to the initial 2024 import. No root ownership, core, province, building or resource value was rewritten for this task.

Two comment-only compatibility overrides suppress the base mod's apostrophe-named files for states 142 and 312. Without these, the differently named local underscore files would leave inherited duplicate IDs active. The focused checker verifies exactly one definition for all nine affected IDs across the effective Runeterra → Quarior → Azir file stack, not just this repository.

The eight retained SHK states contain these **base scripted totals**, before infrastructure, extraction and other in-game modifiers:

| Material ID | Base amount |
| --- | ---: |
| steel | 8 |
| tungsten | 10 |
| rubber | 18 |
| aluminium | 3 |
| chromium | 0 |
| oil | 3 |
| coal | 13 |

Backups and the retirement ledger are under `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/before-completion/` and `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/archived-state-duplicates.json`.

## Lore and art authority

- [Riot's Shurima gallery](https://universe.leagueoflegends.com/en_US/region/shurima/?mv=image-gallery-2) establishes the agile Shakkal with hardened bone braces and vaulting polearms.
- [Current League Wiki Shurima page](https://wiki.leagueoflegends.com/en-us/Shurima) was the lore lookup starting point. Riot's gallery is the primary reference.
- [Riot's full-resolution Shakkal reference](https://cmsassets.rgpub.io/sanity/images/dsfx7636/universe_live/95c370f1984b5bdab922a6220d89ec048d639f09-1458x1080.jpg) supplied the sharp mask, pointed hood, projecting bone collar, white wraps, orange bindings and recurved foot-support silhouette used in the installed generations.
- [Riot's Valley of the Song illustration](https://cmsassets.rgpub.io/sanity/images/dsfx7636/universe/7e56b44f8e56b898c87f8194bc419e687158a16f-1800x1080.jpg) supplied the hollow-rock environment. Shakkal's ownership of the valley is the mod's 990 map premise, not a claim that published lore makes all valley marauders Shakkal.
- Local references include `E:/Downloads/League Universe/Focus Icons hoi4/Dune_Raider.png`, `Dune_Raider_again.png`, the Shuriman world-art collection, and the historical `Void_The_Fall_Of_Icathia.webp` scene.

Vuati, Rasha, the existing advisers, the republic and Icathian political aspirations are retained or developed as **mod authorship**. The portraits and institutional scenes are original adaptations, not recovered official character biographies. Horse Lords remains an authored cavalry concept; its new icon illustrates that existing reward rather than asserting published mounted-Shakkal lore.

The initially generated historical-portrait/ordinary-nomad batch was rejected as a direction and was **not installed**. The live portraits and scenes were regenerated using the actual Shakkal reference. Unrelated real-world crests discovered in candidate reuse files were also excluded from the final allocation.

`Shakkal - Runtime Art Manifest.json` records every one of the **87 runtime textures**, consuming role, source, dimensions and SHA-256. Generated sources and diagnostics stay outside runtime folders. The runtime art must accompany any future package; a scripts-only Git commit is insufficient.

## Production files

| Area | Owning files |
| --- | --- |
| Tree and shared branch | `common/national_focus/shakkal_focus.txt`, `common/national_focus/raider_focus_shared.txt` |
| Raids and policies | `common/decisions/SHK_campaign.txt`, `common/decisions/categories/SHK_campaign.txt`, `common/scripted_triggers/SHK_raids.txt`, `common/scripted_effects/SHK_raids.txt` |
| Laws and spirits | `common/ideas/SHK_campaign.txt`, `common/ideas/shakkal_ideas.txt` |
| Characters and command | `common/characters/SHK_characters.txt`, only the SHK portrait blocks of `common/characters/azir_generic_high_command.txt`, `common/country_leader/SHK_camp_traits.txt`, `common/scripted_effects/SHK_captains.txt` |
| History and unit template | `history/countries/SHK - Shakkal.txt`, `history/units/SHK_vaulting_bands.txt`; nineteen archived duplicate drafts plus the two comment-only state compatibility overrides described above |
| Events and diplomacy | `events/SHK_campaign.txt`, `common/opinion_modifiers/SHK_raids.txt`, `common/factions/templates/SHK_compact.txt`, `common/factions/goals/SHK_compact.txt` |
| Art bindings | `interface/new_shakkal_characters.gfx`, `interface/SHK_campaign.gfx`; the pre-existing raider-spirit bindings retain their IDs and texture paths |
| Text | `localisation/english/SHK_campaign_l_english.yml`, the ten adviser titles in `localisation/english/new_characters_l_english.yml` |
| Runtime art and checks | Exact texture paths in `documentation/Shakkal - Runtime Art Manifest.json`; `tools/check_shakkal_completion.py` |

The before/after comparison confirms that non-SHK high-command character content was preserved. The audit, this implementation record, the country checklist and Planner point to the current source/native distinction.

## Static verification

Run from the Azir checkout:

```powershell
python -B tools/check_shakkal_completion.py
```

This verifies the 81 focus IDs and text pairs, imported selectors, focus references and rewards, unique country-owned sprite bindings and files, paired resource debits/credits and durations, invalid-target refunds, raid throttles, warning/defense wiring, fourteen event definitions and their consumers, compact membership/refusal, unique local definitions for the nine affected state IDs, and all runtime texture dimensions/hashes.

The repository-wide validator reports **260 findings outside Shakkal and zero findings in the checked SHK/RAI scope**. Those are not converted into a claim that the entire mod is clean. The focused checks are source evidence, not the native parser or proof of engine timing, rendering or synchronization. The whitespace check passes when the checkout's existing CRLF line endings are recognized.

## User-run native checks

The fresh-start preview has been checked and selects **SHK**, not the launcher's default VOI save. With HOI4 closed and the intended Runeterra + Quarior + local Azir playset selected:

```powershell
pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country SHK -GameDebug
```

1. **Opening and art:** confirm Vuati, the ten distinct adviser slots, the four military advisers, the three selected starting laws and ownership of the eight SHK states. Inspect the 81-focus tree and its new right-hand branch. Check that icons, idea art and event strips have no blank textures or clipped UI bounds.
2. **Camp policies and economy:** complete The Voices Behind the Masks; choose each initial policy in separate saves. Changing a policy must remove the previous one and enforce the 90-day cooldown. The warband and settled economic laws must unlock only through their stated gates.
3. **Successful raid:** after the original raider root, select a real producing neighbor and material. Confirm the 35 PP/100-manpower commitment, target warning and 21-day preparation. On success, compare source and capital resource tooltips: matching −2/+2 for 60 days, with exactly 80 manpower returned. Save before resolution if needed to inspect each possible outcome.
4. **Defense and failure:** guard the target's caravans and inspect a failed expedition. Failure grants no resources and returns only 30 manpower. The grievance and both recovery windows must appear as expected.
5. **Upgrade and invalidation:** complete Bring the Skallashi Home Laden and inspect a source with at least four units: matching −4/+4. Remove the border, change faction eligibility or exhaust the source before another expedition resolves; no free haul may occur, and committed manpower plus the partial PP refund must return.
6. **Expiration and reload:** save/reload during preparation and during the 60-day material diversion. Both sides must expire together, and no pending-raid flag should strand the system after cancellation.
7. **Military:** the vaulting focus adds the four-infantry/recon template. The captain focus gives the four existing advisers usable field commands with their SHK portraits, without duplicating their adviser identities.
8. **Political routes:** Shakkal Republic installs Rasha's elected government; Greater Shakkal and Icathian Revival display their cosmetic names. Icathia Alliance creates/uses the compact, displays its logo/goals, and lets an eligible recipient both accept and refuse. The Void government must never be invited by this route.
9. **Preserved paths:** test the existing slave pens, captive-haul progression and final market separately. Enter a war on either side and confirm the preserved `True_Enemy` → The Bell Tolls → Graveyard of Empires route and Our Lands homeland-watch reward.
10. **Multiplayer:** with identical packages, use SHK and a bordering producer. Exercise warning/guarding, resolution and resource expiry, then save/reload and inspect synchronization and `error.log`. This has not been performed by this chat.

No native game session or computer control was used in this implementation.

## Vuati portrait correction — 3 December 2026

The author accepted the original full-body, masked Vuati concept portrait shown in their screenshot and requested a background only. The generated bust was replaced with a background edit of the accepted original figure: muted hollow-rock Shuriman scenery behind the existing pose, mask, polearm and curved braces. No invented face or new character design was requested. Further portrait work must preserve the author's chosen character artwork and avoid generic face reinterpretations. The runtime binding remains unchanged, and the 156 × 210 DDS and art manifest were updated. The superseded runtime portrait is backed up under `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/before-vuati-background-2026-12-03/`. Native display still needs the game to reload its textures.

## Rasha and full-body cast correction — 3 December 2026

The author requested the same background-only treatment for Rasha's original gray full-body portrait, and more images like the accepted original artwork to replace the earlier face/bust portraits. Rasha now uses her original design with a cool hollow-rock background. All fourteen earlier adviser/commander bust portraits have been replaced with full-body Shakkal variants derived directly from the original gray/orange character artwork, retaining the established masks, polearms and curved bone supports. Setting and small cloth details distinguish the variants; new human faces were not the design brief. Vuati's accepted background edit is retained.

The replacement updates 29 runtime textures: Rasha's large portrait and both sizes for fourteen advisers/commanders. The square small portraits preserve the full figure with narrow dark side margins instead of cropping to a face. Existing character IDs, sprite bindings and gameplay remain unchanged. Backups are under `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/before-fullbody-portrait-replacement-2026-12-03/`; the runtime manifest records the replacement sources and hashes. The native-size overview is `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/finished-fullbody-portraits.png`.

## Distinct silhouettes — 3 December 2026

The author found the first full-body replacements too similar and explicitly requested different poses, clothing and equipment, with the Shakkal masks and full-body style retained and no new faces. All fourteen advisers/commanders were revised around distinct role-specific silhouettes: crouching, pointing, planted-pole stance, brace repair, seated speaking, weighing stores, a training lunge, stepping down a ledge, carrying a pack, a shielded guard, a saddle-equipped captain, a kneeling route scout, a striding infantry captain and a seated tally keeper. Clothing, silhouettes and equipment differ; the fully concealing Shakkal mask design remains the common visual anchor. These are mod-original role illustrations, not official character biographies.

The 28 large/small textures were updated after visual review. Vuati and Rasha were preserved byte-for-byte, as were all character definitions, traits, roles, bindings and gameplay. Portrait sources and pose/gear briefs are recorded in the runtime art manifest. Previous textures are backed up under `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/before-distinct-poses-2026-12-03/`. Review gallery: `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/finished-distinct-portraits.png`.

## Accent-palette variation — 3 December 2026

After accepting the distinct full-body portraits, the author requested more variation in the orange accents around the masks. Eight portraits received targeted textile/binding color edits: slate blue for the pathfinder, muted plum for the elder, cool gray-blue for the night watcher, sea-green for the storekeeper, deep teal for Raza, muted crimson for the pole trainer, olive for the guard and wine-red for Bakar. Six retain the existing warm accent palette. The accepted poses, outfits, equipment, natural bone masks and backgrounds were the edit invariants; no human faces were requested or introduced.

Both runtime sizes were updated for the eight edited portraits (16 textures). The other 71 runtime textures, including Vuati and Rasha, were verified unchanged. Sources and palette choices are recorded in the art manifest; backups are under `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/before-accent-palette-2026-12-03/`. Palette gallery: `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/finished-palette-portraits.png`.

## Focus and event art quality update — 4 December 2026

The author accepted the distinct fully masked portraits and their varied accent colors, then requested focus and event art at the same standard. Built-in image generation produced 21 separate transparent icon masters and seven separate panoramic event illustrations, anchored to the official Riot Shakkal concept and accepted cast gallery. Sources, exact prompts and subject briefs: `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/quality-art-results.json`; stable source copies: `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/quality-art-2026-12-04/`.

The 21 focus textures and their applicable idea-size companions were installed. Three established shared emblems and faction heraldry remain intact. Failure events 3 and 5 now use the retreat picture; diplomacy events 103, 110, 111 and 112 use the neutral offer scene, suitable for acceptance or refusal. Event 104 shows reconstruction rather than a Void invasion. Only event picture references changed in scripts; focus definitions, effects, timing, routes and portrait bindings did not change.

Static verification passed for all 81 focuses, seven resource raids, 14 events and 89 manifested textures. Fifty runtime textures were installed, including two new event textures; the other 39 existing textures were verified unchanged, including all 30 portrait files for the 16 characters. All texture dimensions match the manifest; the new focus DDS assets retain transparent edges. Event script comparison against the dated backup confirms only picture identifiers changed. Scoped whitespace checks passed. Native rendering remains user-run.

Native-size review galleries: `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/quality-icon-review.png` and `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/quality-event-review.png`. Recoverable backups: `C:/Users/stena/Documents/HOI4 Shakkal Diagnostics/before-quality-art-2026-12-04/`. The [focus/effect trace](Shakkal%20-%20Focus%20and%20Event%20Art%20Trace.md) records each live consumer and completion effects.

Restart HOI4 to clear cached textures. In a Shakkal campaign, inspect the leadership, heritage and shared-raider focus branches and their idea icons; inspect camp assembly, raid success/failure, brace-wright, reconstruction and compact events as they occur. Expected: clear ivory/bone silhouettes, varied muted cloth colors, fully concealed Shakkal masks, and a scene that matches the event outcome. No native launch or manual UI operation was performed by this chat. Fresh-start launch preview confirms SHK with arguments `-debug -start_tag=SHK`.
