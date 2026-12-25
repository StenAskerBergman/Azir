# Voice and infantry-entity native findings — 18 December 2026

## Kumangra voice collision repaired statically

The latest startup baseline reports four `Sound effect ... already added` messages and four duplicate Voices-category assignments for KUM infantry idle, neutral combat, positive combat and move out. The effective custom definitions are [frontier_garrisons_shared_vo.asset](<../../sound/frontier_garrisons_shared_vo.asset:131>), with their four category references at line 14. They use the authored local Kumangra guard/scout voice recordings. The conflicting historical Kumul definitions reside in installed `integrated_dlc/dlc018_together_for_victory/sound/vo.asset` at lines 8997, 9035, 9067 and 9131; its category references are lines 133–137.

Added the same mounted-path override [sound/vo.asset](<../../sound/vo.asset:1>) from the installed integrated TFV bank. Removed only those four historical soundeffect blocks and the matching four category references. The existing custom bank remains byte-identical. The vanilla KUM retreat definition, its category reference and every other voice/sound declaration are retained. The complete remaining bank is necessary because the same-path override replaces the file; a four-entry empty file would discard unrelated voices. No sound ID was renamed and no playback or voice-selection redesign was introduced.

[Receipt](native-voice-bank-receipt.json) retains the source path and hash, after hash, eight exact removed spans and offsets. Re-inserting them restores the installed source bytes exactly. [Verification](native-voice-entity-results.json) confirms one custom definition for each of the four IDs, absence of their competing bank definitions, preservation of retreat and all unrelated bank bytes. This copied bank must be reconciled against future TFV updates. No DLC/game installation file was edited.

Native review remains necessary to confirm same-path sound-bank mounting and absence of all eight collision messages. In a fresh KUM campaign, select and order ordinary infantry and exercise combat to confirm existing custom playback. No audio or UI was operated by this repair.

## French infantry duplicates retained pending native attribution

Startup reports one duplicate each for FRA_infantry_entity, FRA_infantry_2_entity and FRA_infantry_3_entity. Each has exactly one explicit definition in the local effective [units_infantry.asset](<../../gfx/entities/units_infantry.asset:882>), at original lines 882, 900 and 917. Installed vanilla and Workshop each contain semantically identical same-path definitions; an exhaustive loose .asset/.gfx search across local Azir, Workshop Runeterra and installed game/DLC layers finds no distinct second file defining these IDs.

Same-path inheritance alone does not prove that multiple copies are loaded. Removing the local definitions under normal file override semantics would remove the effective parents of Belgian clones at lines 1007, 1011 and 1015. The existing historical compatibility record documents restoration/reordering of missing infantry parents after PT-011. The inherited French rifle/machine-gun meshes and attachment entities are still referenced by these actors. Therefore `gfx/entities/units_infantry.asset` was left unchanged.

Blocker: establish the actual native duplicate registration source (including whether a repeated asset reload or clone registration causes the messages) before removing any actor. No current evidence demonstrates a wrong rendered model. A fresh fixed-build startup and confirmation that Belgian clones and French-derived artillery attachments remain rendered is needed. This is a runtime attribution issue, with no art or design decision inferred.
