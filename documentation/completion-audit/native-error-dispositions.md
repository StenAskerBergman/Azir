# Native error signature disposition — 18 December 2026

Every timestamped message in the preserved snapshot appears once in native-error-baseline.json. Multiline continuations belong to their timestamped message. Repeated occurrences are not distinct defects. Counts do not predict the number of messages after repair.

| Family | Messages | First baseline line | Disposition |
| --- | ---: | ---: | --- |
| External inactive descriptors | 3 | 1 | Outside Azir or diagnostic summary |
| Kumangra voice collisions | 8 | 4 | Source repaired; fresh native evidence pending |
| Single-sample animations | 6 | 12 | Retained; no demonstrated player-facing defect |
| Duplicate model texture names | 678 | 18 | Native attribution or rendering proof required |
| French infantry entity registration | 3 | 696 | Native attribution or rendering proof required |
| Missing aircraft minigun particle | 3 | 699 | Source repaired; fresh native evidence pending |
| Missing aircraft rocket particle | 12 | 701 | Source repaired; fresh native evidence pending |
| Naval unsupported argument calls and parser cascades | 125 | 714 | Source repaired; fresh native evidence pending |
| Research XOR renderer limit | 3 | 874 | Retained; no demonstrated player-facing defect |
| Ionian unsupported argument calls | 282 | 877 | Source repaired; fresh native evidence pending |
| Runtime character recruitment warnings | 6 | 899 | Native attribution or rendering proof required |
| Default country style notice | 1 | 900 | Retained; no demonstrated player-facing defect |
| Winterspike unsupported argument calls | 19 | 955 | Source repaired; fresh native evidence pending |
| Missing equipment-stat enum entry | 1 | 1092 | Source repaired; fresh native evidence pending |
| Marai invalid affordability trigger | 4 | 1139 | Source repaired; fresh native evidence pending |
| Parser summary markers | 2 | 1271 | Outside Azir or diagnostic summary |
| Generic adviser unsupported argument calls | 5 | 1273 | Source repaired; fresh native evidence pending |
| Missing generated portrait coverage | 5542 | 1280 | Source repaired; fresh native evidence pending |
| Demacia occupation-law eligibility | 1 | 1338 | Source repaired; fresh native evidence pending |
| Research shared-grid ambiguity | 16 | 17772 | Native attribution or rendering proof required |
| Naval parser-generated pseudo technology grids | 16 | 17788 | Native attribution or rendering proof required |
| Connected naval technology grid requires fresh parser | 1 | 17803 | Native attribution or rendering proof required |
| Missing focus-cycle controls | 2 | 17805 | Source repaired; fresh native evidence pending |
| Missing native focus minimap | 1 | 17807 | Source repaired; fresh native evidence pending |
| Disabled Twin Cities focus backdrop parent | 2 | 17808 | Retained; no demonstrated player-facing defect |
| Belgian startup eligibility | 2 | 17813 | Source repaired; fresh native evidence pending |
| Great Wall startup eligibility | 16 | 17815 | Source repaired; fresh native evidence pending |
| Siam startup eligibility | 4 | 17831 | Source repaired; fresh native evidence pending |
| Regional resource empty startup scope | 1 | 17835 | Source repaired; fresh native evidence pending |
| Missing unit-category texticon aliases | 2 | 17842 | Source repaired; fresh native evidence pending |
| Ionian Standing Army reward state scope | 2 | 17844 | Source repaired; fresh native evidence pending |

Coverage: 17,845 lines across the original snapshot and its four-message append, 6,769 timestamped messages, 31 classified families, zero unclassified messages.

## Exact remaining proof

- Model texture warnings: 678 pairs were rehashed against current local files. 205 are byte-identical; 473 differ. Different files share names, including texture_00.dds through texture_10.dds and Kayn/Xayah material maps. This is a potential renderer collision, not proof that changing accepted art is necessary. Preserve original models and materials; compare existing Kayn/Rhaast and Xayah forms plus two texture_00 models in the native renderer before a mass namespace/binary-material migration. See native-texture-comparisons.json.
- French infantry: three duplicate-registration messages, but only one definition per ID in the effective same-path asset. Existing Belgian clones require these parents. Removing the local definitions would erase required actors under ordinary VFS behavior. Need native registration/source attribution; see native-voice-entities.md.
- Shared research grids: sixteen warnings across warrior/longbow/infantry/ballistic/prewar/vision technologies. Current authored links permit multiple roots; native selection, positioning and click behavior must identify an actual rendering defect before editing branches or art.
- Naval: sixteen enable_equipments pseudo-technology grid messages arise in the malformed technology parse; they need a fresh parser after the repaired calls. The real naval_wonders_of_the_past_tech has a path from heavy_navy_hull_tech_4 and onward to super_heavy_navy_hull_tech_1. It belongs to the intended naval root graph. Do not invent a duplicate grid before checking the clean parse.
- Runtime recruitment: six warnings cover ZAU focus, three Mudtown event calls and Kai'Sa hiring (twice parsed). They flag a mechanism whose route behavior must be exercised with exact recruitment/retirement/ownership state. Existing named-character roles and prior decisions are preserved; no speculative role/transfer rewrite. See baseline messages for exact call locations.
- Six single-sample animations retain their original intended poses. Three XOR warnings describe the legacy renderer highlighting only the first outgoing exclusive path. Neither demonstrates a broken reward.
- Two Twin Cities backdrop parent warnings come from deliberately invisible scripted windows, already parked after their map-overlay problem. They remain disabled; no accepted artwork or closed design is reopened.
- Three invalid supported_version warnings belong to inactive Workshop descriptors outside this task. The automatic default-style notice and two parser summary markers are not new gameplay defects.

[Repair report](<../Native Error Repairs - 2026-12-18.md>) · [Every original message](native-error-baseline.json) · [Targeted checks](native-targeted-checks.json) · [Original regression results](native-regression-results.json).
