# Whole focus graph and script reference pass

Focus, shared_focus and joint_focus definitions are included. Shared imports expand through descendant shared/joint nodes. A prerequisite block is one alternative group; separate blocks are cumulative. Mandatory ancestors use the intersection across alternatives. Cycles and exclusion conflicts are reported only for unavoidable dependencies. Arbitrary available blocks, bypasses, civil-war inheritance and conditional joint membership require separate semantic or native proof.

| Measure | Count |
| --- | --- |
| focus_definitions_including_joint | 1682 |
| trees | 35 |
| decision_definitions | 1133 |
| decision_call_literals | 138 |
| decision_call_candidates | 3 |
| shared_and_joint_definitions | 314 |
| missing_global_prerequisites | 0 |
| mandatory_cycles | 0 |
| mandatory_exclusion_conflicts | 0 |
| scripted_effect_definitions | 2122 |
| scripted_trigger_definitions | 1390 |
| resolved_custom_script_calls | 12010 |
| custom_name_candidates | 0 |
| idea_call_candidates | 11 |
| event_call_candidates | 376 |
| custom_localization_references | 2021 |
| custom_localization_candidates | 9 |

## Every tree

| Tree | Included nodes | Missing imports | External groups | Graph unreachable | Empty rewards |
| --- | --- | --- | --- | --- | --- |
| `AVA_freljord_focus` | 34 | 0 | 0 | 0 | 0 |
| `BHL_province_focus` | 82 | 0 | 0 | 0 | 0 |
| `CRY_focus` | 18 | 0 | 0 | 0 | 0 |
| `dem` | 95 | 0 | 0 | 0 | 1 |
| `FRO_freljord_focus` | 65 | 0 | 0 | 0 | 0 |
| `frt_focus` | 132 | 0 | 0 | 0 | 0 |
| `HAR_delta_focus` | 97 | 0 | 0 | 0 | 0 |
| `HJO_province_focus` | 84 | 0 | 0 | 0 | 0 |
| `ION_navori_focus` | 128 | 0 | 0 | 0 | 0 |
| `ION_council_focus` | 59 | 0 | 0 | 0 | 0 |
| `IXT_focus` | 83 | 0 | 0 | 0 | 0 |
| `mre` | 63 | 0 | 0 | 0 | 0 |
| `MUD_focus` | 30 | 0 | 0 | 0 | 0 |
| `NIO_politics` | 30 | 0 | 0 | 0 | 0 |
| `NOX_noxus_focus` | 84 | 0 | 0 | 0 | 0 |
| `NTA_focus` | 120 | 0 | 0 | 0 | 0 |
| `PIL_focus` | 19 | 0 | 0 | 0 | 0 |
| `SXN_province_focus` | 91 | 0 | 0 | 0 | 0 |
| `URS_freljord_focus` | 28 | 0 | 0 | 0 | 0 |
| `WIN_freljord_focus` | 32 | 0 | 0 | 0 | 0 |
| `ZAU_focus` | 19 | 0 | 0 | 0 | 0 |
| `ZHY_province_focus` | 91 | 0 | 0 | 0 | 0 |
| `aurma` | 51 | 0 | 0 | 0 | 0 |
| `colonize_focus` | 1 | 0 | 0 | 0 | 0 |
| `azir_freljord_no_generic_focus` | 0 | 0 | 0 | 0 | 0 |
| `generic_focus` | 93 | 0 | 0 | 0 | 0 |
| `nazumah_focus` | 81 | 0 | 0 | 0 | 0 |
| `RT_GES_raider_focus` | 15 | 0 | 0 | 0 | 0 |
| `RT_GWS_raider_focus` | 15 | 0 | 0 | 0 | 0 |
| `RT_JKL_raider_focus` | 15 | 0 | 0 | 0 | 0 |
| `shakkal_focus` | 81 | 0 | 0 | 0 | 0 |
| `shurima_focus` | 187 | 0 | 0 | 0 | 0 |
| `targon_focus` | 55 | 0 | 0 | 0 | 0 |
| `VOI_focus` | 52 | 0 | 0 | 0 | 0 |
| `xerath_focus` | 35 | 0 | 0 | 0 | 0 |

## Evidence boundaries by script family

- Tree selection records complete country-selector blocks and default flags in whole-graph.json. Native evaluation determines weighted selection and dynamic flag gates.
- Focus graphs resolve definition and import edges. Empty rewards remain candidates because transitions and marker focuses can intentionally have no direct reward.
- Decisions and event calls resolve against effective mod and base loose definitions. Scope, timers, refusal, cancellation and repeated execution require country route evidence.
- Scripted effects and triggers record exact defined calls. Unknown custom-name suffixes are candidates because engine commands and dynamically expanded names require manual classification. Macro substitution and arbitrary mod commands are outside this suffix heuristic.
- Idea checks cover scalar add/remove/has calls. Lists, swaps, traits and dynamic values require additional review.
- Localization checks cover custom effect/trigger/cost keys in English mod and base loose files. Dynamic text, language selection, archives and rendered UI remain separate evidence.
- Archive and asset resolution is recorded in archive-evidence.json. Unresolved consumer references require actual consumer and installed DLC eligibility review.

[Machine-readable edges, gates and candidate rows](whole-graph.json)
