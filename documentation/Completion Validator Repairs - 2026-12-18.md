# Completion validator repairs — 18 December 2026

## Scope and baseline

The author authorized migration of the three outdated source checks and the faction-art failure, explicitly preserving validation strength. Original files and complete run output are retained in [the migration baseline](completion-audit/checker-migration/before-results.json). The current Ionia checker already passed at task entry due concurrent changes; those changes were preserved. Naval, dependency and faction-art reproduced their reported failures.

This batch edits validation tooling and evidence only. No gameplay, artwork, author decisions or character roles were changed. No game was launched and native acceptance remains separate.

## Protection mapping

| Checker | Repair and retained coverage |
| --- | --- |
| check_ionia_united_defense.py | Preserved concurrent five-seat, declaration/peace, voluntary response, reply/aid bookkeeping, successful-war penalty, relief and 26 English-key checks. Replaced the helper regex with balanced top-level parsing, rejecting duplicate/unclosed helpers. Added all seven invader variants' existence/capitulation/civil-war/seat exclusions, attacked PREV scope and the remaining fight diplomacy guards. |
| check_990_naval_start.py | [Detailed naval mapping](completion-audit/checker-migration/naval.md). Resolve nineteen ordinary calls to sixteen concrete effects; retain every original exact opening roster, recipient, tier, dependency, unlock and CSV assertion. Also reject extra grants/calls, wrong flags, names, parent versions or any of the three module slots. |
| check_focus_event_dependency_repairs.py | Retain Ixtal reward/art/cost/position/prerequisite isolation, all three shared event links and types, both wound callers, both five-day Marai chains, free choices, cost, AI, modifier values, durations, XP and English keys. Require documented has_political_power with inclusive NOT-less-than-35 guard, exact option names and exactly one 35 PP charge. The rejected political_power spelling is no longer an expected source string. |
| validate_rt_faction_art.py | [Detailed faction-art mapping](completion-audit/checker-migration/faction-art.md). The fighting-pits texture already has a real registration in interface/azir_navori_fighting_pits.gfx and an idea consumer. Follow effective registrations instead of a two-file catalogue. Preserve the complete original 39-by-10 Delta manifest, binary/header/dimensions/alpha requirements, adviser routes and payloads, officers, idea pictures and ideology bindings. Validate additional authored assets and their consumers, rather than deleting or ignoring them. |

## Sensitivity checks

[Ionian/dependency probes](completion-audit/checker-migration/ionia-dependency-probes.json) reject 25 independent in-memory corruptions through the production checker entry points. Positive controls pass first. Mutations never write gameplay or artwork, and report writes are suppressed during probes. Cases cover callback/target identity, civil-war gating, missing/duplicate helpers, timers, reply/war choice, aid bookkeeping, failed-entry penalty, event/localization targets, invalid PP spelling, exclusive/wrong boundaries, wrong/extra charges, gated free choices, durations, dockyard output, naval XP and dispatch type.

[Naval probes](completion-audit/checker-migration/naval-probes.json) reject 22 independent corruptions. [Faction-art probes](completion-audit/checker-migration/faction-art-probes.json) reject fifteen corruptions, including missing registrations/original assets, damaged DDS data, changed route/payload/trait/gender/gate/sprites, duplicate effects/registrations, the missing superseding ideology binding and broken officer pairs. **All 62 corruption probes reject their mutation.** The live checker success and these rejection tests are complementary; assertion counts alone are not evidence of equivalent protection.

[Final run output](completion-audit/checker-migration/after-results.json) preserves the actual command results. The four selected checkers pass.

## Separate current conditions

The general repository validator now reports 94 findings. Its previous 92 remain, with two additional repository-only duplicate-key reports for owb_infantry and owb_infantry_desc between owb_doctrine_dependencies_l_english.yml and replace/rt_men_at_arms_l_english.yml. This batch does not alter those localization files or the general validator.

The snapshot-specific native repair checker correctly rejects a changed ION_provincial_990.txt hash against its earlier Standing Army receipt. It is not weakened to accept a different snapshot. That source/evidence reconciliation remains separate from these four migrated validators. Its exact failing line and all current output are included in after-results.json.

No new native test is necessary for tooling-only changes. The existing native repair request remains pending and is not promoted to acceptance by passing static checks.


[Combined verification](completion-audit/checker-migration/verification.json) records final hashes, results, original/final assertion counts and all probe totals. Counts are supplementary; the protection mapping and negative probes establish what is checked. No validation suppression or gameplay/art change was introduced. No author design decision was needed.
