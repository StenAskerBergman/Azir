# Scripted recruitment leads and catalog matches

This lists literal recruit calls in the existing script scan and case-preserved exact ID matches anywhere in the country ledger. A case-only match is a separate lead, not proof of engine case handling. A match does not prove the caller recruits for that country: inspect scope, conditions, layer precedence and reachability. Same-name aliases do not match automatically. Block-form or dynamic effects and unscanned directories may be missing.

Refresh with `python -B tools/report_scripted_recruit_matches.py`; check freshness with `--check`. The catalog checkpoint hashes the source scan and its input files.

Same-path files are evidence of a competing layer, not proof of the active playset or effective load order.

| Character ID | Script source | Exact country-ledger matches | Other same-path files |
| --- | --- | --- | --- |
| `cithria` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\DEM.txt:1073 | DEM: Lady Cithria (person); MRE: Lady Cithria (person); TRB: Lady Cithria (conditional transfer lead) | Same path exists in Quarior and Azir |
| `cithria` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\MRE.txt:398 | DEM: Lady Cithria (person); MRE: Lady Cithria (person); TRB: Lady Cithria (conditional transfer lead) | Same path exists in Quarior and Azir |
| `j4` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\DEM.txt:2978 | DEM: Jarvan IV (historical layer identity lead) | Same path exists in Quarior and Azir |
| `NIO_kalan` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\on_actions\NIO_startup.txt:9 | NIO: Kalan (person) | Not checked by this lower-layer comparison |
| `PIL_academy_delegation` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\decisions\PIL_bop.txt:196 | PLT: Academy Delegation (institution) | Not checked by this lower-layer comparison |
| `PIL_ferros_delegation` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\decisions\PIL_bop.txt:259 | PLT: Ferros Board Delegation (institution) | Not checked by this lower-layer comparison |
| `poppy` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\events\Demacia.txt:340 | DEM: Poppy (person); MRE: Poppy (conditional transfer lead) | Same path exists in Quarior and Azir |
| `VOI_Kaisa` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\scripted_effects\azir_kaisa_hiring.txt:93 | VOI: Kai'Sa (person); SHU: Kai'Sa (person); NAZ: Kai'Sa (person); ZAU: Kai'Sa (person) | Not checked by this lower-layer comparison |
| `wisteria` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\DEM.txt:1658 | DEM: Wisteria (historical layer identity lead) | Same path exists in Quarior and Azir |
| `wisteria` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\DEM.txt:3237 | DEM: Wisteria (historical layer identity lead) | Same path exists in Quarior and Azir |
| `wisteria` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\MRE.txt:713 | DEM: Wisteria (historical layer identity lead) | Same path exists in Quarior and Azir |
| `xinzhao` | Runeterra: E:\SteamLibrary\steamapps\workshop\content\394360\3032467701\common\national_focus\DEM.txt:1416 | DEM: Xin Zhao (person); ION: Xin Zhao (person); MRE: Xin Zhao (conditional transfer lead) | Same path exists in Quarior and Azir |
| `ZAU_glasc_purchasing_office` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\decisions\ZAU_bop.txt:206 | ZAU: Glasc Purchasing Office (institution) | Not checked by this lower-layer comparison |
| `ZAU_renata` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\national_focus\ZAU_focus.txt:205 | ZAU: Renata Glasc (person) | Not checked by this lower-layer comparison |
| `ZAU_ward_engineer_delegation` | Azir: C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir\common\decisions\ZAU_bop.txt:166 | ZAU: Ward Engineer Delegation (institution) | Not checked by this lower-layer comparison |

15 scanned literal calls; 0 lack any exact ID match. These are source-lead counts, not completeness or runtime counts.
