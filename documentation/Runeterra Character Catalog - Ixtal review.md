# Character catalog: Ixtal and Crystal Scar — 28 November 2026

Status: **in progress**. Qiyana and Skarner models were converted and registered later in this record; their gameplay bindings and native verification remain open. This record covers the six champion names requested by the author, not the complete roster. The working checkout is shared and contains concurrent changes; these observations are from the local files as read on this date. Runeterra and Quarior are dependency layers, not proven effective runtime load order.

## Current six-character status — 28 November 2026

All six have registered IXT-labeled models with idle, move, attack and death clips; Nidalee has separate human and cougar entities. The labels do not establish allegiance, and no model below has a confirmed field-unit consumer. Source registration and binary structure checks do not establish complete motion or in-game rendering.

| Character | Current character and model evidence | Remaining route question |
| --- | --- | --- |
| Qiyana | `IXT_qiyana` recruited at IXT start; the civil-war effects transfer or retain her. `IXT_qiyana_champion_entity` is registered. | Her formation availability and transfer/departure behavior remain undecided; native transfer is unverified. |
| Skarner | `IXT_skarner` recruited and promoted at IXT start; the civil-war effects can transfer him. `IXT_skarner_champion_entity` is registered. | A visible field role and what happens to a formation when he leaves remain undecided; native transfer is unverified. |
| Nidalee | Human and cougar entities registered; no IXT character caller found in the inspected layers. They are two forms of one person. | Determine a consensual encounter or recruitment path and whether switching forms is needed. |
| Neeko | `IXT_neeko_champion_entity` registered; no IXT character caller found in the inspected layers. | Determine her relationship to Ixtal, timing and a voluntary path. |
| Malphite | `IXT_malphite_champion_entity` registered; the regional plan describes him as independent and no IXT caller was found in the inspected layers. | Determine a route consistent with his agency and any field role. |
| Milio | `IXT_milio_champion_entity` registered; `VOI_Milio` is a separate existing definition with no active caller found in the inspected layers. | Determine his Ixtal relief appearance, timing, role and the unresolved Icathian claim without duplicating him. |

The later [authored campaign timeline](Master%20Lore%20Collection/Runeterra%20Campaign%20Timeline.md) permits recognizable prime characters to coexist in 990 even when canonical ages do not align. Thus the wiki birth date is not by itself a hard block on Milio's presence; it does not select his specific arrival, relationship or role. The older regional plan's proposed family-first versus adapted-arrival choice remains a character-specific design question until resolved by the author. No native verification is claimed.

The following table is the initial source snapshot, before the later asset registrations; read its model observations together with the dated sections below.

| Person | Initial evidence and entry | Initial unit/model evidence | Next check |
| --- | --- | --- | --- |
| Qiyana | Local `history/countries/IXT - Ixtal.txt` recruits `IXT_qiyana`. `common/characters/IXT_characters.txt` defines her as a country leader. `IXT_play_as_skarner` transfers her to the civil-war opponent; `IXT_play_as_qiyana` retains her and installs her for that side. `IXT_confirm_qiyana` promotes her after the relevant outcome. | Source GLB has 64 animation entries. No named local unit folder found. | Trace civil-war entry, end-state and intended unit access; native transfer not verified. |
| Skarner | Local IXT history recruits and promotes `IXT_skarner`; civil-war effects retain him on the Skarner side and can transfer him to the opponent. Current local CRY history recruits `CRY_ferros_council`; its startup action establishes PLT subject status under the stated conditions. Quarior's legacy CRY history contains a Skarner leader, overridden only if the actual playset loads the local same-path history. | Source GLB has 82 animation entries. No named local unit folder found. | Confirm effective playset and route, prevent duplicate use across split, and establish intended access. |
| Milio | `VOI_Milio` is defined in local `common/characters/VOI_characters.txt`. The Ixtal regional planning record identifies an IXT relief appearance as a proposal and reports no active recruitment caller at its earlier review. This record requires a current full caller trace. | Source GLB has 50 animation entries. No named local unit folder found. | Trace callers and author decisions; the record's earlier age/timing question may be affected by the later 990 continuity decision in Planner. |
| Malphite | The regional record describes an independent character and a proposed inquiry, with no documented unit grant. Character entry not established. | Source GLB has 21 animation entries. No named local unit folder found. | Trace other layers, aliases and relevant author decisions; establish an actual route and consent before binding. |
| Neeko | No exact-name hit in the initial character/history scan of the three layers. This is not proof of absence across other scripts or alternate names. | Source GLB has 47 animation entries. No named local unit folder found. | Research intended affiliation and trace aliases, recruitment and role. |
| Nidalee | No exact-name hit in the initial character/history scan of the three layers. This is not proof of absence across other scripts or alternate names. | Source GLB has 21 animation entries. No named local unit folder found. | Research intended affiliation and trace aliases, recruitment and role. |

The older `IXT Regional Prompt Packet.md` describes Qiyana as the opening leader and legacy history. The current local IXT history and later opening section of `Ixtal Regional Planning.md` instead put Skarner in office. Use current source for implementation; check original author decisions and native behavior before calling the conflict resolved. The older Crystal Scar notes likewise predate the current local Ferros history.

Next: inspect the character definitions and recruitment callers in all three layers, retrieve the author decisions for each person, and cross-check conversion tools and intended gameplay presentation. Record exact approved gates, model registration, animation states, source paths, static results and in-game evidence before promoting any row to completed.

## Full-name script search — 28 November 2026

A fresh exact-token search across `common`, `events` and `history` in local Azir, installed Quarior and Runeterra found local IXT recruitment and transfer/promotion references for Qiyana and Skarner. It found `VOI_Milio` definitions in local Azir and Quarior, but no additional exact-token caller in those searched trees. No exact-token Nidalee, Neeko or Malphite references were found. Different IDs, legacy names, localisation-only references, other directories and load order remain unassessed.

The opening contradiction is resolved at the author-record level: the later section of `Ixtal Regional Planning.md` records the author's choice of Skarner as Ixtal's starting leader and Qiyana as challenger, with Crystal Scar as a Ferros-administered Piltover subject. The earlier packet is historical. The current local histories are consistent with that recorded opening; runtime behavior remains unverified.

## Qiyana conversion experiment — 28 November 2026

The source `Qiyana.glb` imports in Blender 5.2.1 with 111 bones, a skinned 8,780-vertex mesh, five material slots and 64 actions. The installed Blender is `E:/Program Files/Blender Foundation/Blender 5.2/blender.exe`. The existing task-local io_pdx_mesh exporter imports under Blender 5.2 when the removed Python `imp.reload` is shimmed to `importlib.reload`; no installed addon was edited.

A diagnostic script in `C:/Users/stena/.codex/visualizations/2026/11/28/01a21f83-df4a-7953-b271-6b80be1e4968/export_qiyana_candidate.py` retains a provisional 49 weighted bones, remaps removed weights to ancestors and adds a common root to join disconnected skeleton roots. It exported a mesh and idle, move, attack and death clips to the adjacent `qiyana_conversion_candidate` folder. Binary readback shows 50 mesh bones and exactly matching bone order in each of the four animation files, with quaternion samples present. These checks establish file structure only.

The candidate is **not production-ready**: the five source materials include alternate weapon appearances and need review and selection; textures are PNGs, whereas the exported mesh refers to DDS paths; the selected attack is not verified as a complete motion; rig reduction, skinning, texture slots, UVs, scale, orientation, transitions and frames need visual inspection. Blender logged packed-image messages. No game files or gameplay bindings were changed. Keep this candidate outside the release package until these issues are resolved and its intended unit/route is established.

### Visual readback and materials

The first idle export failed visual readback with severe deformation. The GLB uses a reflected 0.0085 armature scale; normalizing the armature to unit scale before export, as in the earlier Azir workflow, produced a coherent reimported idle frame. The source contains one body plus four alternative ring materials. The revised candidate removes the three elemental alternatives and retains the body and default ring. Idle, move, attack and death each produced a coherent single-frame Blender render after PDX reimport. This is not full-motion review or an HOI4 render.

Two 512×512 DXT5 DDS textures with ten mip levels were generated and successfully opened. The selected attack export has only six samples at 24 fps; it must not be treated as a finished looping combat motion. Inspect the source attack start, middle and end actions and produce a coherent sequence before binding. Validate all motion over time, texture bindings, HOI4 scale and entity selection. The work remains in the diagnostics folder and is not installed in the mod.

## Qiyana asset registration and open unit gate — 28 November 2026

The converted mesh, two DXT5 diffuse textures and idle, move, attack and death clips are now in `gfx/models/units/ixt_qiyana/`, with `IXT_qiyana_champion_mesh` and `IXT_qiyana_champion_entity` registered in `gfx/entities/ixt_qiyana.gfx` and `.asset`. They have no gameplay consumer yet. `gfx/` is Git-ignored and must be included separately in any release package.

The attack is a 50-frame sequence assembled from source `Attack1_Start`, `Attack1_Mid` and `Attack1_End`. Eight sampled frames after Blender PDX reimport retained a recognizable character and weapon; continuity, loop transition, scale, state switching and native rendering have not been verified. Mesh and all four clip skeletons match at 50 bones; both referenced DXT5 DDS files exist and have ten mip levels. The provisional entity scale follows Azir's existing 0.025 setting and is not measured in HOI4.

**Hand rig revision:** the original reduction reassigned `L_Hand` weights to `L_Elbow`. The revised 49-bone export retains `L_Hand` and trades one `Hair_Top` helper. Idle, move, attack and death were reimported and rendered, as were eight frames of the combined attack. A source-weight audit on the retained body and default-ring materials reported no unmapped weights. Hair motion, complete clip continuity, scale and in-game rendering remain unverified. The previous mesh and clips are backed up under the task visualization folder's `qiyana_before_hand_repair`; this asset revision does not decide her formation gate.

**Author decision pending:** Should a unique Qiyana formation become available from the 990 start while Skarner rules, when she leads her civil-war side or otherwise comes to power, or only after she wins the civil war? This affects who can field her model and whether she may appear under a rival ruler. Her existing IXT character starts recruited; the recorded political design has her as challenger. Until that gate is decided, the model remains registered without a template or muster decision. The independent roster work continues.

### Skinning shader cross-check

The game's `pdxmesh.shader` has separate unskinned and skinned effects: the skinned vertex shader reads four bone indices and reconstructs its fourth weight from the first three. As a convention check, the installed game's `asian_infantry.mesh` and `cavalry_camel.mesh` both have skeletons but store the base material name `PdxMeshAdvanced`, while the shader defines `PdxMeshAdvancedSkinned`; an unskinned weapon stores that same base name. This supports retaining the base material naming convention, but does not prove the engine selects the skinned effect for these converted assets. Test actual joint movement in HOI4. All 179 converted material meshes use four influence slots and their stored fourth weight matches the shader reconstruction within 1e-5; the binary checker now enforces both. Both vanilla examples also use -1 for unused bone slots, so that sentinel alone is not evidence of a defect.

## Skarner asset registration — 28 November 2026

The current IXT start recruits and promotes `IXT_skarner`; the author chose him as the starting ruler. The converted model is registered as `IXT_skarner_champion_entity` in `gfx/entities/ixt_skarner.asset`, with its mesh, four clips and textures in `gfx/models/units/ixt_skarner/`. It has no gameplay consumer. The provisional 0.025 scale follows the existing Azir entity and must be checked in HOI4. These ignored `gfx/` files require explicit release packaging.

The GLB has an 87-joint source skin. The diagnostic export reduces it to 49 bones and omits the optional Stone mesh. Binary readback found that all four installed animations have the same bone order as the mesh: idle 81 frames, move 41, attack 64 and death 99. Both mesh material records refer to the same existing DXT5 diffuse texture, with 11 mip levels. Single frames from each imported animation rendered as recognizable Skarner in Blender; animation continuity, visual quality during movement, ground contact, HOI4 rendering, multiplayer and real gameplay selection remain unverified. The readback images and exporter script are in the diagnostics visualization folder under `skarner_conversion_candidate` and `export_skarner_candidate.py`.

**Leg rig revision:** the first reduction mapped both front-leg chains to `Root`. The revised 49-bone export retains the first three joints in each of the six leg chains and both pincers. It instead reduces three distal joints in the right rear leg and three joints across the side-tail branches; this is a tradeoff, not complete animation fidelity. The retained-material source-weight audit reported no unmapped weights, and one idle, move, attack and death frame was reimported and rendered. Complete leg, pincer and tail motion, ground contact and native rendering remain unverified. The previous mesh and clips are backed up under `skarner_before_leg_repair` in the task visualization folder; the model remains unbound.

His unique formation's access and the effect of the civil-war transfer still require the same gameplay design review as Qiyana's; the existence of this entity does not field him or grant him to both sides. The author's pending Qiyana gate question concerns Qiyana only.

**Open cross-character departure decision, asked 28 November:** when a champion leaves a country, should an existing division keep its troops but lose the champion model, be disbanded, or keep the model? `IXT_play_as_qiyana` transfers Skarner to the civil-war opponent; a template created before that transfer would otherwise remain with its current owner. The question affects Skarner and other champions and is separate from Qiyana's pending initial availability. No Skarner formation has been added while this remains unresolved.


## Nidalee human and cougar asset registrations — 28 November 2026

The archive has both `Champions/Nidalee.glb` and the separately stored `Champions/Base Forms and Companions/Nidalee - Cougar.glb`. Converted human and cougar models are separately registered as `IXT_nidalee_human_champion_entity` and `IXT_nidalee_cougar_champion_entity`, with four clips each. They are two forms of one person, not two recruits. Both are unbound: the Ixtal recruitment/consent path and any in-game form-switching mechanism remain unestablished.

Each clip has a sampled Blender reimport pose; for the human attack, the original source and converted mesh move a spear far below the character at the sampled frame, so the diagnostic camera needed a longer clipping range. Engine culling, complete motion, ground contact, scale 0.025 and suitability of that hidden geometry remain unverified. Package and binary texture/skeleton checks pass. These ignored graphics require explicit release packaging.

**Human spear follow-up:** with the source armature at unit scale, both `Weapon` and `Weapon_break` weighted vertex groups move from roughly z=100–145 at the start to roughly z=-990 to -1050 at the midpoint of `Attack1`, `Attack2` and `Crit`, then return by the end. This is source behavior across all three sampled attacks, consistent with hiding geometry out of view; it is not established that HOI4 handles that technique correctly. A different attack name alone does not avoid the excursion. The diagnostic script and measurements are in `nidalee_weapon_motion.py` and its log in the task visualization folder. Do not infer engine culling or complete animation behavior from these three frames.


## Neeko asset registration — 28 November 2026

The exact-name scan found no Neeko character definition or scripted recruitment in the searched local, Quarior and Runeterra `common`, `history` and `events` trees. She is recorded as a regional candidate, not an Ixtal recruit. Her [League Wiki profile](https://wiki.leagueoflegends.com/en-us/Universe:Neeko) identifies her as an Oovi-Kat wanderer and describes her connection to Nidalee; it does not establish allegiance to a civil-war side. A playable role, consent, arrival and timing remain unestablished.

The source `Neeko.glb` was converted and registered as `IXT_neeko_champion_entity`, with idle, run, attack and death clips; its recall-only tree and butterfly material meshes were omitted while the body and head quills were retained. Each clip was reimported and one pose rendered. The entity has no gameplay consumer. Package-reference and binary texture/skeleton checks passed. Full motion, provisional 0.025 scale, in-game rendering, recruitment and multiplayer remain unverified. Graphics are ignored by Git and require explicit release packaging.

**Rig revision:** the first reduction reassigned weighted elbow helpers toward the shoulders and clavicles; its sampled idle arms differed visibly from the source. A revised 49-bone export retains both elbows and their four helper bones. Its sampled idle arms are closer to the original, and idle, move, attack and death poses were reimported and rendered. A source-weight audit for the retained body materials reported no unmapped weights. This revision drops six previously retained face/hair helper bones, so facial and hair motion require review. Both the original and revised candidates leave the source tail's curled idle pose substantially straighter; the tail and full motion are not accepted as verified. The earlier mesh and clips are backed up in the task visualization folder under `neeko_before_arm_repair`. Package checks are structural; gameplay binding and native rendering remain open.

**Tail revision:** a later 49-bone export retains the full 15-bone tail chain as well as the elbow helpers. Its sampled idle tail curls like the source, and idle, move, attack and death poses were reimported and rendered. This trades eight additional tongue, lace and hair helpers for tail motion; source-weight audit on the retained materials found no unmapped weights, but full hair, facial and tail motion, scale and HOI4 rendering remain unverified. The previous arm-revised mesh and clips are backed up under `neeko_before_tail_repair`. The model remains unbound and her recruitment remains open.


## Malphite asset registration — 28 November 2026

Malphite is cataloged as an independent Ixtal-region candidate, not an Ixtal recruit. The [Icathia and Void plan](Icathia%20and%20the%20Void%20Regional%20Plan.md) explicitly says finding ruins does not grant his service. Exact-name scans of modeled local, Quarior and Runeterra scripts did not establish a recruitment or unit path. His eventual encounter, consent and timing remain open.

The source `Malphite.glb` is converted and registered as `IXT_malphite_champion_entity` with idle, run, attack and death clips; each was reimported and one pose rendered. It has no gameplay consumer. Package-reference, binary texture/skeleton and project focus/localization checks passed. Full animation, scale 0.025, engine rendering, recruitment and multiplayer remain unverified. Ignored graphics require explicit release packaging.


## Milio candidate and provisional asset — 28 November 2026

The IXT relief episode remains a proposal; the [regional plan](Ixtal%20Regional%20Planning.md) leaves Milio's 990 arrival timing open. `VOI_Milio` is a separate existing definition with leader, adviser and commander roles, but its associated event has no located caller or recruitment effect; the [Icathian proposal](IcathianPrinceRecoveryProposal.md) marks his royal ancestry as the mod's disputed claim. The catalog records one person with distinct IXT and VOI route leads, not two independent people or automatic transfer. No route, child combat role or new unit was added.

`Milio.glb` was converted and provisionally registered as `IXT_milio_champion_entity` with four clips and no gameplay consumer. The reduced skeleton prioritizes his left elbow and hand. Each clip was reimported and a pose rendered. Source and conversion both place fuemigos far away during the sampled attack, but the converted fuemigo face markings differ from the source render; its materials need correction or native review before acceptance. The `IXT_` asset prefix is an identifier, not proof of exclusive country assignment. Package-reference and binary texture/skeleton checks pass; full motion, appearance, scale 0.025, game loading, routing and multiplayer remain unverified. Ignored graphics need explicit release packaging.


**Both-arm rig revision:** the earlier reduction mapped the right elbow and hand to the shoulder. A later 49-bone export retains both elbow/hand chains and the two companion roots. To fit, it reduces two companion-front bones, two eye bones and one strap bone. Idle, move, attack and death samples were reimported and rendered, and the source-weight audit reported no unmapped weights. This does not settle companion transparency, the far-traveling attack geometry, full companion/eye motion or native rendering. The earlier mesh and clips are backed up under `milio_before_both_arms_repair` in the task visualization folder; the model remains unbound.

### Milio fuemigo transparency investigation — 28 November 2026

In Blender reimport, the prior diagnostic material connected diffuse RGB but ignored alpha. Connecting source texture alpha to the diagnostic Principled shader changes the black rectangular markings to pale markings like those seen in the original GLB render. The relevant DDS textures contain substantial nonopaque alpha; this identifies a diagnostic limitation and a plausible game-material issue, not a verified HOI4 repair.

Inspection of the GLB material declarations establishes a concrete mismatch: `FireBuddy_Eye_Right`, `FireBuddy_Eye_Left`, `FireBuddy_Mouth`, `BuddyA_Eyes`, `BuddyB_Eyes` and `Backpack` specify `BLEND`, whereas `Body`, `BuddyA` and `BuddyB` are opaque. The conversion script sets every material to `PdxMeshStandard`. The game also defines `PdxMeshAlphaBlendSkinned`, but whether its blending, depth ordering and shadow handling reproduce the source requires a native comparison.

The installed game's `gfx/FX/pdxmesh.shader` defines `PdxMeshStandard`, `PdxMeshAlphaBlend`, and `PdxMeshAdvancedSkinnedAlphaTest`; inspection shows their alpha behavior differs and the alpha-test variant clips diffuse alpha. Selecting a different engine effect and how it handles lighting, sorting, shadows and the partially transparent pixels requires a controlled native check. The live mesh still uses `PdxMeshStandard`; no speculative shader or asset alteration was made. The companion's face and in-game materials remain unresolved.

**Shader follow-up:** in the installed shader, the blend state used by `PdxMeshAlphaBlend` sets `BlendEnable = no` and `AlphaTest = yes`; the ordinary `PixelPdxMeshStandard` return uses emissive/minimum mesh alpha rather than `vDiffuse.a`. The `ALPHA_TEST` define explicitly clips on diffuse alpha, but `PdxMeshAlphaBlend` does not declare that define. Thus its name alone is not evidence that it reproduces the GLB's `BLEND` materials. The separate train effect enables blending but derives alpha from train-specific state, so it is not an established replacement either. Engine-side alpha-test behavior, render ordering and shadows still need native evidence or an independently validated compatible shader; do not switch the live mesh based solely on the effect name. The source GLB declares nine materials, six with `BLEND`; the converted mesh has nine material surfaces, but its DDS filenames are shared across some surfaces and a filename by itself does not identify the source material.

## Rengar and Zyra regional source leads — 28 November 2026

The [League Wiki Ixtal index](https://wiki.leagueoflegends.com/en-us/Ixtal) lists Rengar and Zyra alongside the six champions previously reviewed. [Rengar](https://wiki.leagueoflegends.com/en-us/Universe%3ARengar) is a roaming Kiilash hunter; [Zyra](https://wiki.leagueoflegends.com/en-us/Universe%3AZyra) is an independent plant-like predator associated with the jungle. This is regional association, not an IXT government recruitment or consent path. Searches for the exact names in the inspected local and dependency scripts found no character or recruitment call; aliases and other layers remain open. Both are now candidate records in the country ledger, with no gameplay change.

`Rengar.glb` imports with an 80-bone rig, one skinned mesh material and 33 actions, including `Idle1_Base`, `Run`, `Attack1` and `Death`. `Zyra.glb` imports with 84 bones, one skinned mesh material and 23 actions, including `Idle1`, `Run1`, `Attack1` and `Death`. The counts establish source contents only. Neither model is converted or bound; default appearance, material selection, full animation, 990 arrival, consent, unit role, scale and native behavior remain open.

### Rengar diagnostic conversion — 28 November 2026

The source GLB was exported to the session diagnostics as a reduced-rig mesh with idle, movement, attack and death clips. The source/receipt audit reports no unmapped source weights; each clip reimported and one pose rendered. A wider idle view shows the full figure; the attack view still crops portions of the weapon and tail. The material is named `Rengar_Base_MD_Material`, a source-name lead rather than proof of the intended appearance. The candidate is not installed, bound to a unit or packaged. His independent recruitment/consent path, departure behavior, complete animation, material appearance, scale and HOI4 rendering remain open.


### Rengar provisional asset registration — 28 November 2026

The diagnostic candidate is now registered as `IXT_rengar_champion_entity`, with a 512×512 DXT5 diffuse texture and idle, move, attack and death clips. The GLB's single material declares `OPAQUE`; its source name is `Rengar_Base_MD_Material`. Package reference and binary texture/skeleton checks pass. Single sampled frames and the no-unmapped-weights audit are the available conversion evidence; the attack diagnostic crops weapon and tail. This is an unbound asset, not a recruited character or Ixtali field unit. The source appearance, full motion, scale, engine rendering, independent recruitment and departure remain unverified. The IXT prefix is an asset identifier, not an allegiance decision.


### Zyra provisional asset registration — 28 November 2026

The archived `Zyra.glb` was converted and registered as `IXT_zyra_champion_entity`, with idle, run, attack and death clips. Its one GLB material declares `OPAQUE`; the source material name `lambert2` does not establish the intended appearance. The reduced-rig conversion reports no unmapped source weights, and one frame of each clip was reimported and rendered. Package references and binary texture/skeleton checks passed. Full motion, source appearance, scale 0.025 and native rendering are unverified. This is an unbound asset for an independent regional candidate, not an Ixtali recruitment or unit; the prefix is an asset identifier only. Ignored graphics need release packaging.

### Nidalee human spell-action comparison — 28 November 2026

The source GLB contains `Spell1` through `Spell4`. Measuring the source `Weapon` and `Weapon_break` vertex groups at the start, midpoint and end of each action found `Spell1` taking them to about z=-1900 at its midpoint; the other three sampled actions kept those groups near the character at those points. Midpoint source renders show `Spell2` in a low, forward-reaching pose and `Spell3` with an arm raised. These are spell actions, not proven substitutes for a combat strike, and three measured frames do not establish that any full clip avoids far-moving geometry. The diagnostic script `nidalee_spell_weapon_motion.py` and `nidalee_source_Spell2.png` / `nidalee_source_Spell3.png` are in the task visualization folder. The existing attack clip was not changed; source action suitability, culling and gameplay remain open.

### Milio companion alpha distribution — 28 November 2026

The source material order maps the companion eye textures to `milio_material_2`, `_3`, `_6` and `_8`; each installed 512×256 DDS has 2,299 fully transparent, 106,721 partially transparent and 22,052 fully opaque pixels. The 256×128 mouth texture `_4` has 27,356 transparent, 1,281 partial and 4,131 opaque pixels; backpack `_1` is fully opaque in its installed texture despite the source material's `BLEND` declaration. Source-to-DDS checks for an eye and mouth reported mean alpha errors of 0.069 and 0.007 on a 0–255 scale, respectively, so these samples do not indicate substantial alpha loss during DDS conversion.

The installed `pdxmesh.shader` defines `PdxMeshAlphaBlendSkinned` using a state with blending disabled and alpha testing enabled; `PdxMeshAdvancedSkinnedAlphaTest` defines an alpha clip against 1.0. The eye textures' extensive partial alpha makes a blind alpha-test substitution especially risky. `PdxMeshTrainSkinned` does use a blending state, but its `TRAIN` path substitutes train-specific alpha and clipping inputs, so its name and blend state alone do not establish suitability. These are static observations, not a rendered shader test. No live material was changed; appropriate transparency, sorting, lighting and shadows still require a controlled engine check.


### Institutional leads — 28 November 2026

The country ledger separately records the Yun Tal, questioning Yun Tal, prefects and wardens from the local focus, decision and localisation files. These are institutions or groups, not evidence for individual named characters or automatically recruitable units. Their membership and appointment paths remain to be traced. The country roster remains partial, and the effective playset and native behavior remain unverified.

### Skarner public map appearance — decision open, 28 November 2026

The author was asked whether Skarner may have a visible map formation while ruling Ixtal, or should remain beneath Ixaocan. The established opening places him beneath the city, and `Ixtal Regional Planning.md` says a public role change must settle Crystal Scar continuity. Await the answer; the separate question about existing formations after a character departs also remains open. The registered model is not a gameplay formation.


### Milio attack update — 28 November 2026

The installed attack now uses source `Attack4` instead of `Attack3`. The selected source clip has no detected non-uniform scale channels; the installed mesh and candidate clip have matching bone order, parents and bind transforms, and binary checks pass. A sampled source and converted pose both show the fuemigos away from Milio. Complete motion, culling, visual appearance and native behavior remain unverified; idle, movement and death still carry source non-uniform scale concerns. The old attack and comparison evidence are in `output/milio-attack4-replacement-evidence-2026-11-28.zip`. No character, recruitment or formation has been added.


Milio Attack4 follow-up: five sampled keyframes matched the source’s 49 retained bone-head positions within about 0.00015 rig units, but 47 sampled mid-frames reached 22.49 rig units of difference. This is a Blender source/readback finding; native HOI4 interpolation, complete surface motion and culling remain unverified. See `output/milio-attack-interpolation-comparison-2026-11-28.zip`.


The current Milio Attack4 is a subsequent 60-fps export. The 22.49-unit worst sampled half-frame difference above describes the prior 24-fps clip; the same samples yielded 5.05 units with the 60-fps candidate. This is Blender bone-head comparison only, not native playback evidence. The previous clip and comparisons are archived in `output/milio-attack4-60fps-evidence-2026-11-28.zip`.


### Skarner attack update — 28 November 2026

The installed Attack1 now uses a 60-fps export that includes the source endpoint. Over 63 matched-time half-frame samples in Blender, the largest retained bone-head difference from source fell from 46.39 to 6.69 rig units. This is not a native test and does not resolve field-unit access, departure, full mesh motion or in-game rendering. Previous clip and evidence: `output/skarner-attack-60fps-evidence-2026-11-28.zip`.


### Neeko attack update — 28 November 2026

The installed Attack1 now uses a 60-fps export that includes the source endpoint. Over 75 matched-time half-frame samples in Blender, the largest retained bone-head difference from source fell from 16.33 to 4.07 rig units. This does not verify full mesh motion, native rendering, recruitment or a field role. Previous clip and comparison: `output/neeko-attack-60fps-evidence-2026-11-28.zip`.


### Malphite attack update — 28 November 2026

The installed Attack1 now uses a 60-fps export that includes the source endpoint and holds its final pose for approximately 0.012 seconds. Over 20 matched-time half-frame samples in Blender, the largest retained bone-head difference from source fell from 16.80 to 3.48 rig units. This does not verify full mesh motion, native rendering, recruitment or a field role. Previous clip and comparison: `output/malphite-attack-60fps-evidence-2026-11-28.zip`.


### Nidalee human attack update — 28 November 2026

The installed human Attack1 now uses a 60-fps export including the source endpoint. Across 38 matched-time Blender half-frame samples, the largest retained bone-head difference fell from 190.52 to 102.81 rig units, both on the spear as it travels far out of view. Among the five worst bones per sample, the largest non-weapon difference fell from 49.58 to 3.82 rig units. The remaining spear discrepancy, culling, full mesh motion, native rendering and recruitment remain unverified. Previous clip and comparison: `output/nidalee-human-attack-60fps-evidence-2026-11-28.zip`.


### Nidalee spear interpolation follow-up — 28 November 2026

All 225 source Attack1 samplers report linear interpolation. The Blender PDX importer creates Bezier keys; changing the readback curves to linear lowered the largest difference among the same 38 sampled half-frame bone-head comparisons for the installed 60-fps clip from 102.81 to 10.68 rig units. The previous 24-fps clip measured 301.08 under the same linear readback. This identifies a significant readback-method contribution; it does not establish how HOI4 interpolates the animation or handles the spear outside the normal model bounds. Full surface motion, culling and native playback remain open. Scripts and per-frame measurements: `output/nidalee-human-attack-linear-readback-2026-11-28.zip`.

### 28 November 2026 — Qiyana movement conversion

The installed `Run_Base` movement clip is sampled at 60 fps with all 57 samples through the 0.9333-second source endpoint. The prior 24 fps clip ended at 0.9167 seconds. A 22-pose Blender source/readback comparison reduced the largest sampled bone-position difference from 2.89 to 0.76 rig units; the exported skeleton and inverse binds match the installed mesh. This is a sampled structural comparison, not verification of skinned appearance or HOI4 playback. The original clip, candidate, scripts, and measurements are retained in `output/qiyana-move-60fps-evidence-2026-11-28.zip`. The pending field-unit availability decision and attack ring-scale limitation remain open.

## Ixtal model diagnostics — 29 November 2026

The existing debug-only Azir Unit Tests category now permits original IXT. `common/decisions/IXT_champion_debug.txt` adds one one-time, human-only debug decision each for Qiyana, Skarner, Neeko, Malphite and Milio and two for Nidalee (human and cougar). Each creates a single diagnostic infantry division with the registered model in a controlled capital. The decisions bypass all story, character and recruitment requirements; they do not appoint, transfer or recruit anyone, and do not establish a normal gameplay route. Use a disposable debug save. The category and each decision require debug mode, and `tools/check_ixtal_model_debug.py` checks the seven names, entity links, gates and localization. Source checks pass; the decisions and rendering have not been tested in HOI4.

Prepared only, not sent: `PT REQUEST: current local Azir checkout and fresh catalog checkpoint, including uncommitted Ixtal debug decisions and ignored graphics — confirm HOI4 version/checksum and Runeterra/Quoriar/Azir playset — visual smoke test of seven Ixtal model diagnostics — fresh 990 IXT in game debug mode, disposable save; open Azir Unit Tests, spawn each model once in controlled capital, inspect idle, movement, combat and death separately and save/reload — one scheduled session, record screenshots/video and errors; these forced spawns do not verify recruitment, balance, ordinary access or civil-war transfer — character catalog work.` Cross-chat contact requires the author's permission in the current chat. For the staged split-ring Qiyana comparison, establish a separate exact overlay and fingerprint before testing; the current decisions reference the installed model, not that candidate.

Validation and recovery: the project-wide `tools/validate_hoi4_mod.py` returned 137 findings, all attributed to the local Demacia focus file; it checks focus/localization consistency, not decision execution, so it is not an Ixtal runtime check. The debug-decision-specific checker passed separately. `output/character-catalog-local-source-snapshot-2026-11-29-ixt-debug.zip` contains 998 checkpointed local text files, including the Ixtal decisions, category, localization and checker; SHA-256 `c51ff7a704e687c99197dc90182f34257f8e628ef0e90ac7787489cdc8feb915`. This partial snapshot predates this note and does not include graphics or dependencies.

### Milio alpha comparison candidate — 29 November 2026

Prepared `output/milio-alpha-blend-diagnostic-2026-11-29.zip` (SHA-256 `045d4472a616e6b12e728cd9ff5c2fb2cbf43c15a0027a1b609a125aab62258d`) with a single mesh overlay and hash manifest. It changes only the shader names of five eye/mouth material surfaces from `PdxMeshStandard` to `PdxMeshAlphaBlend`; body and backpack surfaces remain unchanged. The tool checks the exact expected texture layout, reads the candidate back, compares all non-shader mesh data, verifies the ZIP, and confirms the live mesh remains unchanged. This is a diagnostic, not a proposed accepted fix: the game shader uses a state with blending disabled, and visual output, alpha behavior, sorting and shadows are unknown. `tools/stage_milio_alpha_probe.py` creates the candidate only at a new path and refuses changed baselines.

For a separately authorized test, use the existing Milio debug spawn in a disposable save and compare the current baseline with this exact overlay in a separate controlled session, keeping game version, playset, camera, light and animation state fixed. Record face visibility, clipping, shadow and motion and restore the baseline afterward; do not treat the diagnostic as a normal unit or assume the candidate improves it. The candidate is not installed and has not been tested in HOI4.

**Installed-mesh precedent check — 29 November 2026:** inspected 260 `.mesh` files under the installed base game `gfx/models/units`, 437 under its broader `gfx/models` tree, and six in the installed Runeterra `gfx` tree. Raw byte searches found no `PdxMeshAlphaBlend` material string in those sets. Binary material parsing succeeded for all 260 unit meshes and all six Runeterra meshes; one of the 437 broader base-game files (`anim_blend_test_char.mesh`) had an unsupported header, so its materials were not parsed. The parsed base unit materials used `PdxMeshAdvanced`, `PdxMeshAdvancedAnim`, `PdxMeshStandard`, `PdxMeshSnow`, `PdxMeshTrain`, and collision records. DLC archives, other mods and engine-generated effects were not surveyed. This limits evidence for the candidate; it does not prove the shader is unsupported or describe its native output. The baseline and candidate still need the controlled test described above.

### Ixtal bound diffuse texture comparison — 29 November 2026

A repeatable comparison now inventories the bound diffuse textures on Qiyana, Skarner, Milio, Malphite, Neeko, and Nidalee's human and cougar models. Across the 12 distinct bound DDS files, the closest embedded source image in the reviewed mapping is unflipped; the resized mean per-channel RGBA differences range from 0.061 to 0.957 on a 0–255 scale. This supports the source-image associations but is not a calibrated visual acceptance threshold. Neeko's shared material and Skarner's shared body/claw texture agree with their inspected source material associations. Milio's stored eye and mouth alpha is present; shader blending and native appearance remain open. The [evidence record](Runeterra%20Character%20Catalog%20-%20Ixtal%20diffuse%20evidence.json) records input hashes and nearest-image results; `tools/report_ixtal_texture_evidence.py --check` and the catalog checkpoint detect changes. This does not verify UVs, materials, full motion, recruitment, in-game rendering or complete model fidelity.
