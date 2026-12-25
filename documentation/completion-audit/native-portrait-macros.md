# Native generated-portrait repair — 18 December 2026

## Confirmed engine error and repair

The 18 December native session reached history at 23:13:13. Parameterized portrait helper calls were interpreted as effects containing invalid CIVIL/ARMY arguments. The repair expands the finite routing already authored in history/general/generic_advisors.txt into 180 concrete effect definitions in common/scripted_effects/rt_faction_portraits.txt and changes 180 calls to `= yes`. Each expanded effect body is byte-identical to the original body after substituting its original parameters. Token bases, gender, adviser slots, traits, AI weights, gates, order and portrait selections are preserved. No named character or canonical role changes.

The routing covers 59 original tags through 36 civil/army routing combinations per helper. FRO keeps FRC civilian portraits and FRO army portraits. The finite effects resolve 259 existing regional sprite bindings and DDS resources. See native-portrait-macros.json for all call mappings and before/after hashes.

## Effective pool coverage and approved fallback

Before this repair the effective portraits folder contained seven local files. Same-path local files shadowed the vanilla files; Workshop Runeterra supplies no portrait files. Local 00_portraits.txt supplies BLG male/female army/navy/operative and four political groups (14 references). azir_twin_cities_officers.txt supplies PLT/ZAU male/female army/navy pools (16 references). Four extension files deliberately exclude Earth portrait pools. 998_scientist_portraits.txt supplies 222 scientist references across Valoran, Camavoran, Arctic, Shuriman and Oceania continent blocks and GWS/GES/GSD/ICA/IXT/NAZ tag blocks. Scientist selection is preserved. No default army/navy/political pool existed.

Author decision, 18 December 2026: “Use the existing neutral silhouette as a fallback.” Implemented portraits/azir_generic_fallback.txt as a separate default block. It supplies both genders for army, navy, operative, generic male/female and all 11 effective political groups: absolutists, chiefdom, communism, democratic, desolation, fascism, mages, neutrality, oligarchy, royalist, theocracy. Existing tag and continent pools remain unchanged and more specific selections retain precedence. The fallback covers missing selections only, rather than replacing BLG/PLT/ZAU art or the explicit regional adviser small portraits.

The local interface/_leader_portraits.gfx shadows the vanilla same-path file, removing its canonical unknown sprite definitions. interface/azir_generic_fallback.gfx restores the three existing bindings to leader_unknown.dds, leader_unknown_female.dds and operative_unknown.dds in the installed game. No image is added or changed. Both new files have unique paths and survive tools/generate_character_portraits.py, which only rewrites portraits/00_portraits.txt and interface/_random_portraits.gfx.

## Verification and limits

Concrete calls resolve, effect bodies are expansion-equivalent, all regional sprite resources resolve, brace checks and touched tracked-file whitespace checks pass. Existing validate_rt_faction_art.py is unchanged. It fails first on unrelated unregistered ION_navori_fighting_pits.dds and contains additional obsolete assumptions about the former five parameterized helpers. It is not evidence that the new concrete helpers were tested by that validator.

The current native log predates these fixes and contains 5,527 generation errors (5,475 political, 50 army, two navy), with repeats included. The archived 12 December verified log has 5,348 (5,293 political, 53 army, two navy). The previous 15 December baseline of 66 belongs to its own session and is not interchangeable with these snapshots. Native confirmation requires a fresh campaign after integration: no invalid CIVIL/ARMY effect errors, no missing generated portraits, existing regional adviser art preserved, and specific BLG/PLT/ZAU pools still selected where applicable. Save/reload and multiplayer are unproven.
