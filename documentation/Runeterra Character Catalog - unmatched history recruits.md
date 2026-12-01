# History recruits without an exact country and character ID record

Generated from the existing history-lead and reviewed-path ledgers. A row is a source lead, not proof of effective load order, an active recruit, a distinct person, or a missing unit. This scan does not cover dynamic scripted recruitment or unscanned files. ID spelling is compared with case preserved; a case-only difference is a lead, not proof of engine behavior.

Refresh with `python -B tools/report_unmatched_character_recruits.py`; check freshness with `--check`. The broader checkpoint verifies source snapshots separately.

## FRO

| ID | Layer and source | Review |
| --- | --- | --- |
| `FRO_lissandra` | Freljord add-on: E:\SteamLibrary\steamapps\workshop\content\394360\3475789614\history\countries\FRO - Frostguard.txt:28 | The installed add-on history recruits FRO_lissandra; it is the same named person as the existing Lissandra legacy/add-on record, not a separate person. The add-on was not in the inspected saved playset; effective precedence and native behavior remain unverified. |
| `FRO_lissandra` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\FRO - Frostguard.txt:28 | This integrated history recruits FRO_lissandra; it is the same named person as the existing Lissandra legacy/add-on record, not a separate person. Effective file precedence, current recruitment and native behavior remain unverified. |

## NAZ

| ID | Layer and source | Review |
| --- | --- | --- |
| `NAZ_council_of_Elders` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\NAZ - Nazumah.txt:31 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No exact definition found; relationship to the local council is unproven. |
| `NAZ_council_of_Elders` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\NAZ - Nazumah.txt:31 | Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No exact definition found; relationship to the local council is unproven. |
| `NAZ_elders` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\NAZ - Nazumah.txt:32 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No exact definition found; relationship to the local council is unproven. |
| `NAZ_elders` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\NAZ - Nazumah.txt:32 | Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No exact definition found; relationship to the local council is unproven. |
| `NAZ_nami` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\NAZ - Nazumah.txt:27 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No NAZ_nami definition found in inspected local, Quarior and Runeterra character files. |
| `NAZ_nami` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\NAZ - Nazumah.txt:27 | Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No NAZ_nami definition found in inspected local, Quarior and Runeterra character files. |
| `NAZ_tribal_council` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\NAZ - Nazumah.txt:30 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No exact definition found; the local council is NAZ_Tribal_Elder_Council, not a proven separate institution. |
| `NAZ_tribal_council` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\NAZ - Nazumah.txt:30 | Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. No exact definition found; the local council is NAZ_Tribal_Elder_Council, not a proven separate institution. |
| `SHU_ksante` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\NAZ - Nazumah.txt:35 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. Local SHU_ksante definition exists; its relation to NAZ_ksante must be reconciled as one person. |
| `SHU_ksante` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\NAZ - Nazumah.txt:35 | Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. Local SHU_ksante definition exists; its relation to NAZ_ksante must be reconciled as one person. |
| `SHU_nami` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\NAZ - Nazumah.txt:36 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. Local SHU_nami definition exists and local SHU history recruits it; simultaneous availability and movement are unverified. |
| `SHU_nami` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\NAZ - Nazumah.txt:36 | Quarior same-path history differs from local Azir history; effective load order unverified. Local NAZ history recruits NAZ_ksante, NAZ_tope and NAZ_Tribal_Elder_Council only. Local SHU_nami definition exists and local SHU history recruits it; simultaneous availability and movement are unverified. |

## TAR

| ID | Layer and source | Review |
| --- | --- | --- |
| `TAR_alune` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\TAR - Targon.txt:62 | Case-only country-ledger ID match: TAR_Alune. Check effective source and engine identifier case handling; not a separate person by itself. |
| `TAR_alune` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\TAR - Targon.txt:62 | Case-only country-ledger ID match: TAR_Alune. Check effective source and engine identifier case handling; not a separate person by itself. |
| `TAR_aurelion_sol` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\TAR - Targon.txt:70 | Integrated and Quarior same-path history files were byte-identical in this review. Quarior same-path history uses TAR_aurelion_sol; local TAR history recruits TAR_aurelionSol, which has a local definition and existing reviewed record. Effective load order unverified; no exact TAR_aurelion_sol definition found in inspected character files. |
| `TAR_aurelion_sol` | Quarior: E:\SteamLibrary\steamapps\workshop\content\394360\3297129305\history\countries\TAR - Targon.txt:70 | Quarior same-path history uses TAR_aurelion_sol; local TAR history recruits TAR_aurelionSol, which has a local definition and existing reviewed record. Effective load order unverified; no exact TAR_aurelion_sol definition found in inspected character files. |

## URS

| ID | Layer and source | Review |
| --- | --- | --- |
| `URS_volibear` | Freljord add-on: E:\SteamLibrary\steamapps\workshop\content\394360\3475789614\history\countries\URS - Ursine.txt:28 | The installed add-on history recruits URS_volibear; it is the same named person as the existing Volibear legacy/add-on record, not a separate person. The add-on was not in the inspected saved playset; effective precedence and native behavior remain unverified. |
| `URS_volibear` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\URS - Ursine.txt:28 | This integrated history recruits URS_volibear; it is the same named person as the existing Volibear legacy/add-on record, not a separate person. Effective file precedence, current recruitment and native behavior remain unverified. |

## WIN

| ID | Layer and source | Review |
| --- | --- | --- |
| `WIN_sejuani` | Freljord add-on: E:\SteamLibrary\steamapps\workshop\content\394360\3475789614\history\countries\WIN - Winter's Claw.txt:28 | The installed add-on history recruits WIN_sejuani; it is the same named person as the existing Sejuani legacy/add-on record, not a separate person. The add-on was not in the inspected saved playset; effective precedence and native behavior remain unverified. |
| `WIN_sejuani` | Integrated Runeterra: E:\Local Repo\Runeterra\Runeterra\history\countries\WIN - Winter's Claw.txt:28 | This integrated history recruits WIN_sejuani; it is the same named person as the existing Sejuani legacy/add-on record, not a separate person. Effective file precedence, current recruitment and native behavior remain unverified. |

