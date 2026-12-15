# 990 Ionia — Bahrl and Houhjo branches

**Design draft · 12 December 2026.** Proposed additions for author review; no focus, spirit, character role or territorial change is approved or implemented by this document. The common congress is designed separately. Numbers are balancing proposals, not validated HOI4 modifier syntax. A focus costs the days shown (7 days per cost unit); `+2 stability` means two percentage points. All rewards are one-time unless a spirit is named. AND is explicit; `/` means either prerequisite. Each country's root and charter IDs below already exist; all short IDs in the tables are **proposed** with `BHL_` or `HJO_` prefix. Do not silently overwrite an existing ID.

## Existing ground and constraints

Bahrl owns 65–67 and starts with `BHL_ashes_of_wuju` (+5% army XP gain, +3% organization, −5% recruitable-population factor) and `BHL_shadow_of_bahrli_outpost` (+10% entrenchment speed, +5% core defense, +3% consumer goods). Its live six-focus tree is `BHL_province_council` → `BHL_province_open_shelters` → `BHL_province_civilian_register` → exclusive `BHL_province_defensive_charter` / `BHL_province_command_charter` → `BHL_province_keep_the_halls_open`. The last requires no unresolved register breach. `BHL_province_shelter_network` gives +3.5% stability and −5% supply consumption; `BHL_province_shuttered_halls` gives −10% political power gain. Existing breach and restitution are authoritative, including their historical record; do not generate a second reserve.

Houhjo owns 56, 58 and 59; 57 remains Navori's, despite the geographic issue recorded in the ledger. Its ten existing IDs are `HJO_province_houhjo_council`, `_defensive_charter`, `_command_charter`, `_serpentleaf_healers`, `_sudaro_ferries`, `_remember_pallas`, `_rebuild_sudaro`, `_ghetu_caravans`, `_nistaram_hunters`, `_houhjo_accord` (all prefixed `HJO_province`). They and their existing effects remain intact. The Accord currently needs caravans and either rebuilding Sudaro or Nistaram hunters. HJO starts with `HJO_two_island_councils` (+5% navy organization, −5% political power gain); Accord swaps it for `HJO_houhjo_accord` (+5% navy organization, +5% political power gain, +3% stability). Existing poultices, ferries and veterans remain separate: respectively −5% attrition/+2% stability, +3% naval speed/+10% trade opinion, and +6% core defense/+3% war support.

The 990 Five Governments is a proposal, whereas the ledger records earlier approved split decisions and live sources determine implementation. In particular its proposed shorter Bahrl charter timing and altered intergovernmental transaction differ from live values; neither is a license to rewrite the existing opening. All cross-border offers require actual recipient consent; silence, refusal, occupation and a missing tag have local endings. No proposed focus gives ownership of 57 or 68. Construction requires owned and controlled target state and a valid slot; on loss cancel/refund focus progress under ordinary rules, permit a local substitute where specified and never award a building to a foreign owner.

## Bahrl — 30 proposed focuses

The council's argument is over who can keep names, raise a defense, and speak for land when a school and an outpost lie on opposite sides of the frontier. Civil government is available on either charter; defense versus command remains the existing exclusive choice. Wuju is recovery, not a free champion appointment. Any covenant entry is voluntary and interoperates with the common congress rather than creating a second faction or annexation.

| Proposed ID and name | Prerequisite; days | Reward / result |
|---|---|---|
| `BHL_elder_hearings` — Hear the Elders | existing council; 14 | +25 PP; record village testimony. |
| `BHL_hall_accounts` — Accounts in Public | elder_hearings; 14 | +2 stability; first civic spirit stage. |
| `BHL_sealed_copies` — Copies Under Seal | existing civilian_register AND elder_hearings; 21 | +10 PP; privacy guarantee; no duplicate register. |
| `BHL_ward_stores` — Stores for the Wards | hall_accounts; 21 | 80 support equipment; upgrade civic spirit. |
| `BHL_ferry_keepers` — The Ferry Keepers | sealed_copies; 14 | +10 convoys; retain local discretion over traffic. |
| `BHL_moot_review` — Review the Moot | ward_stores AND ferry_keepers; 21 | +25 PP; civic spirit final stage. |
| `BHL_village_schools` — Village Schools | elder_hearings; 21 | 1 × 50% industry research bonus. |
| `BHL_shared_granaries` — Shared Granaries | hall_accounts; 21 | 1 civilian factory in 66, with slot. |
| `BHL_wuju_ruins` — Survey the Wuju Grounds | existing civilian_register; 14 | +5 army XP; record site status; no resurrection. |
| `BHL_memorial` — A Place to Remember | wuju_ruins; 21 | +2 stability; school becomes a memorial if 67 held. |
| `BHL_teacher_invitation` — Ask a Teacher | memorial; 21 | Offer Yi an optional teaching assignment if available; refusal/unavailable retains memorial, +10 PP. No second Yi instance. |
| `BHL_restore_school` — Restore the School | teacher_invitation; 35 | With agreement and 67 held spend 20 PP, replace memorial reward with 10 army XP once; otherwise keep memorial. |
| `BHL_wuju_disciplines` — Disciplines of Wuju | restore_school; 21 | Replace ashes spirit with school stage if teacher accepted; otherwise +5 army XP from local instructors. |
| `BHL_student_volunteers` — Students Choose Service | wuju_disciplines; 21 | +8 army XP; optional Wukong approach requires separate consent and availability; no forced commission. |
| `BHL_wuju_legacy` — A School with Open Doors | student_volunteers AND village_schools; 21 | Upgrade school spirit if teaching active; otherwise +2 stability and maintain memorial. |
| `BHL_epool_witnesses` — Witnesses of Epool | existing civilian_register; 14 | +5 army XP; document invasion and shelter losses. |
| `BHL_hidden_routes` — Paths to the Halls | epool_witnesses; 21 | +50 support equipment; no foreign access. |
| `BHL_veteran_stewards` — Veteran Stewards | epool_witnesses; 21 | +10 command power, +2 war support. |
| `BHL_civilian_watch` — A Watch Answerable to Villages | hidden_routes AND veteran_stewards; 21 | Replace frontier spirit with organized-watch stage. |
| `BHL_stocked_crossings` — Stock the Crossings | civilian_watch; 21 | +100 infantry equipment and 5 army XP. |
| `BHL_returning_families` — Returning Families | hidden_routes; 21 | +2 stability; local refuge remains available if foreign passage fails. |
| `BHL_terms_to_neighbors` — Terms to Neighbors | moot_review; 14 | Open voluntary covenant offer; explicit response, no implied access. |
| `BHL_provincial_voice` — A Voice at the Table | terms_to_neighbors; 21 | Accepted invitation records membership through shared system; +15 PP regardless of refusal. |
| `BHL_local_guarantee` — Guarantee the Halls | provincial_voice; 21 | +2 stability; available even if isolated, no automatic guarantee from another tag. |
| `BHL_covenant_review` — Covenant Review | local_guarantee; 21 | Accepted member gets +5% political power gain for 180 days; isolated alternative +25 PP once. |
| `BHL_outpost_petition` — Petition at Bahrli | existing charter AND epool_witnesses; 21 | Offer NIO if it controls 68, otherwise NOX if it controls 68, a 14-day civilian passage hearing. No automatic military access or transfer. |
| `BHL_inland_route` — The Inland Alternative | outpost_petition; 14 | On refusal, silence or inaccessible recipient, +1 stability and 50 support equipment; no repeated petition payout. |
| `BHL_passage_account` — Account for the Crossing | outpost_petition; 21 | On acceptance, record limited civilian passage, +1 stability; on refusal record inland alternative. One mutually exclusive receipt. |
| `BHL_border_settlement` — A Frontier Settlement | passage_account AND civilian_watch; 21 | Upgrade frontier spirit; if 68 remains foreign, retains unresolved occupation text and no claim of liberation. |
| `BHL_halls_endure` — The Halls Endure | moot_review AND wuju_legacy AND border_settlement; 28 | +30 PP; independent local ending regardless of foreign or covenant reply; report breach/restitution truthfully. |

**Spirit progression, proposed replacement stages.** Keep one spirit per line, not cumulative copies. Civic: `BHL_halls_1` +2% stability/−5% political power gain; `BHL_halls_2` +3% stability/−3% supply consumption; `BHL_halls_3` +4% stability/+5% political power gain/−3% supply consumption. This is separate from the existing shelter network; numbers should be balanced together. Wuju: existing ashes → `BHL_wuju_school_1` +5% army XP gain/+3% organization/−2% recruitable factor → `BHL_wuju_school_2` +7% army XP gain/+3% organization; only when a willing teacher and held 67 support instruction. The memorial branch keeps ashes. Frontier: existing shadow → `BHL_frontier_watch_1` +10% entrenchment speed/+5% core defense/+2% consumer goods → `BHL_frontier_watch_2` +10% entrenchment speed/+7% core defense/+1% consumer goods. The negative is reduced through local organization, not a false claim the outpost is free. On breach, existing shuttering/restitution governs the shelter network; do not erase the breach or let these upgrades restore it.

## Houhjo — 30 proposed focuses

The two island governments agree on ferry rules and protection, but control of Pallas and the voices of the people connected with it are separate questions. The maritime league below is a proposed limited commercial arrangement, not a new faction and not an implied annexation. An independent island accord always closes without external consent.

| Proposed ID and name | Prerequisite; days | Reward / result |
|---|---|---|
| `HJO_ferry_delegates` — Delegates by Ferry | existing houhjo_council; 14 | +15 PP; record both island delegations. |
| `HJO_sudaro_charter` — Sudaro's Terms | ferry_delegates; 21 | +2 stability; if 56 unavailable, local substitute at 59. |
| `HJO_galrin_charter` — Galrin's Terms | ferry_delegates; 21 | +50 support equipment. |
| `HJO_common_ledger` — One Ledger, Two Signatures | sudaro_charter AND galrin_charter; 21 | +20 PP; upgrade existing island-council spirit only if Accord not yet complete. |
| `HJO_council_audit` — Audit the Ferries | common_ledger AND existing sudaro_ferries; 14 | +5 convoys; no free sea access. |
| `HJO_public_accord` — Publish the Accord | council_audit AND existing houhjo_accord; 21 | Upgrade Accord spirit; +2 stability. |
| `HJO_healer_stations` — Healer Stations | ferry_delegates; 21 | +75 support equipment; usable on either charter. |
| `HJO_ghetu_wells` — Mark the Wells | existing ghetu_caravans; 21 | 1 × 50% industry research bonus. |
| `HJO_caravan_stores` — Caravan Stores | ghetu_wells; 21 | +100 infantry equipment. |
| `HJO_sudaro_yards` — Sudaro's Yards | existing sudaro_ferries; 21 | 1 dockyard in owned and controlled 56 with slot; if lost, +5 convoys at 59. |
| `HJO_open_routes` — Offer Open Routes | council_audit; 14 | Invite independent neighboring councils to limited commercial talks; no automatic faction membership. |
| `HJO_port_terms` — Terms at Each Port | open_routes; 21 | Recipient may consent, decline or time out; +10 PP regardless, no automatic access. |
| `HJO_maritime_league` — Maritime League | port_terms AND sudaro_yards; 21 | If a partner accepts, both receive 10 convoys once; otherwise establish domestic ferry association, HJO gets 5. |
| `HJO_storm_reserves` — Storm Reserves | maritime_league; 21 | Upgrade ferry spirit; no dependency on foreign membership. |
| `HJO_harbor_compact` — Harbor Compact | storm_reserves AND public_accord; 21 | +25 PP; domestic ending survives partner exit. |
| `HJO_pallas_survivors` — Hear Pallas Survivors | ferry_delegates; 14 | +1 stability; account at 59, no claim of a physical visit. |
| `HJO_grove_wardens` — Wardens of the Grove | pallas_survivors; 21 | +5 army XP and +50 infantry equipment. |
| `HJO_guardian_oath` — An Oath to Protect | grove_wardens; 21 | Add proposed Pallas guardians spirit, irrespective of existing charter. |
| `HJO_witness_request` — Request the Pallas Hearing | pallas_survivors AND existing sudaro_ferries; 21 | Ask owner/controller of 57 for physical visit; 21-day response. Refusal, occupation or timeout leaves home account available. |
| `HJO_names_at_home` — Names Kept at Home | witness_request; 14 | +1 stability once on home account; a visit receipt instead gives both consenting parties +1 stability once. Neither transfers 57. |
| `HJO_guardian_training` — Guardians' Training | guardian_oath AND names_at_home; 21 | +10 army XP; upgrade guardian spirit. |
| `HJO_warded_shores` — Warded Shores | guardian_training; 21 | +5% entrenchment speed for 180 days; no foreign fort built. |
| `HJO_terms_to_neighbors` — Terms to the Provinces | public_accord; 14 | Open voluntary shared covenant invitation; recipient can refuse. |
| `HJO_island_voice` — The Island Voice | terms_to_neighbors; 21 | Accepted member uses shared congress system; +15 PP whether accepted or isolated. |
| `HJO_covenant_review` — Review the Covenant | island_voice; 21 | Member +5% political power gain for 180 days; independent alternative +25 PP once. |
| `HJO_three_voices` — Reports of Three Voices | names_at_home; 14 | Open inquiry into ambiguous reports, not a summon or recruitment. |
| `HJO_family_testimony` — Protect the Household | three_voices; 21 | +1 stability; ask family privately, do not expose identities or claim to know the travelers' location. |
| `HJO_safe_message` — A Safe Message | family_testimony; 21 | Offer a safe channel to the mortal hosts if contact is possible; otherwise record no contact and +10 PP. |
| `HJO_warded_approach` — Ward the Approach | family_testimony; 21 | Alternative precaution: +2.5 war support and 240-day watch, compatible with later existing Spirit Road; no Varus command. |
| `HJO_islands_remember` — The Islands Remember | harbor_compact AND guardian_training AND (safe_message / warded_approach); 28 | +30 PP; local ending records independent or covenant status and whether a visit or home account occurred. |

**Spirit progression, proposed replacement stages.** Existing Two Island Councils → `HJO_councils_2` +5% navy organization/−2% political power gain; existing Accord replaces either council stage → `HJO_accord_2` +5% navy organization/+7% political power gain/+4% stability. Completing common ledger after the Accord must never downgrade it. Existing ferries → `HJO_ferries_2` +5% naval speed/+10% trade opinion/−3% convoy raiding losses (validate modifier). New `HJO_guardians_1` +3% core defense/+5% entrenchment speed → `HJO_guardians_2` +5% core defense/+10% entrenchment speed. They stack with existing Pallas veterans on the command charter; check the resulting +11% core defense and balance before implementation.

## Character and continuity gates

Yi and Wukong are already recruited in BHL's history; an assignment is not recruitment, and must respect existing availability and unique teacher reservations. Yi's school and Wukong's service each require their own agreement; if unavailable or declining, the memorial and local instructors provide an ending. This is a proposed character-role change, subject to the full character-lore check before implementation.

Kai and Valmar loved and protected one another and opposed Varus's indiscriminate vengeance; Varus has his own agency and aims. [Pallas and the survivor](<Lore/Ionia/Pallas and the survivor.md) traces the two comics, the invasion-era release and the unresolved 990 whereabouts; [Spirit Road](ION_spirit_road.md) already supports safe communication or a watch. The proposal does not locate, recruit, split, cure or command any of the three. `safe_message` and `warded_approach` are alternative local approaches, and the latter must not block existing Twilight eligibility. A physical visit requires permission and reachability; a home account is not a Spirit Road visit. Any expanded encounter needs independent lore and existing-callers review before adoption.

## Acceptance and tests after approval and implementation

- Fresh BHL and HJO: verify live trees and starting ideas, each charter, actual timings, tooltips, graph and each spirit swap without stacking old stages; test both early and late Accord ordering.
- BHL: refuse, time out and accept the 68 petition; repeat with NIO, direct NOX, foreign occupation and a missing respondent. Confirm a single receipt, inland ending and no transfer/access. Seize register, interrupt and retry restitution, then reload: no second manpower award, breach history retained, shelter network restored only by valid restitution.
- Wuju: held/lost 67, Yi accepts/refuses/unavailable and Wukong separately accepts/refuses; memorial remains playable, no duplicated character or assignment, and school spirit requires a real teacher. Recheck save/load and the existing ION school reservation.
- HJO: all 57 responses, including lost access and a non-ION owner; verify physical visit versus home receipt, no ownership change, no foreign-side payout on refusal, and one payout across reload. Test league invitation refusal, expiry, partner departure and independent ending.
- Both: lose a building target during focus, lose capital, or reload while a decision is pending; no foreign construction, duplicate payment or dead end. Confirm covenant participation requires actual agreement and compatible shared-system conditions, and withdrawal stops shared eligibility without deleting local progress.
- Character reports: neither option creates or controls Varus, Kai or Valmar; home account does not fulfill the physical Spirit Road; existing later Twilight and watch behavior remain available. Audit source IDs, event scopes, flags, localization and modifier validity; then request native single-player progression, visual and multiplayer/reload tests under project rules. Static checks do not prove these outcomes.
