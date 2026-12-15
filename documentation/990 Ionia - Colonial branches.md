# Noxian Ionia: colonial branches

12 December 2026 · Design proposal for author review; no implementation or approval is implied. Read alongside [The Three Ports](<990 The Three Ports.md>), [Two Crises](<990 Ionia - Two Crises.md>) and the [Ionia ledger](<Ionia Development Ledger.md#decision-register>). The existing [30-focus tree](../common/national_focus/NIO_politics.txt) and [spirits](../common/ideas/NIO_politics.txt) are live; this document proposes 50 additional focuses and amendments, not replacement of that authored tree. The Three Ports itself proposes changes to existing effects; those changes remain subject to review. Where they differ, current code is current behavior. No art, character role, or territorial change is authorized by this draft.

## Reading the graph

All short IDs below take prefix `NIO_`; existing IDs are italicized and also take that prefix. Days assume one focus cost unit equals seven days. A comma in prerequisites means ALL, `or` means either; the named original focus must actually be completed. All rewards are one-time unless a spirit is named. PP is political power, XP army experience; stability and war support are percentage-point changes, while spirit percentages are factors. State-specific building rewards require ownership and control both at start and completion; cancel on loss, keep completed buildings with the state. If a target is missing, choose another held port only where explicitly stated. No focus generates an automatic release, war, province transfer, treaty or foreign consent. The focus tree is a proposal; exact HOI4 modifier support, balance and costs require validation.

Existing common anchors are *audit_the_settlements*, *repair_crews*, *municipal_workshops*, *bulk_purchase*, *remuster_garrison*, *build_interior_stores*, *supply_officer_school*, *inspect_faelor_harbor*, and *expand_convoy_patrols*. Imperial anchors are *retain_imperial_charter*, *prove_the_commissariat*, *hold_the_existing_posts*, *petition_for_renewed_campaign*, *assemble_expeditionary_command*. Officer anchors are *instate_military_directorate*, *separate_the_payroll*, *garrison_courts*. Rose anchors are *admit_rose_patronage*, *write_the_closed_ledger*, *limit_the_countersignature*. Council anchors are *seat_settlement_council*, *guarantee_households*, *propose_reunification*, *propose_ionian_compact*. Shared endgame anchors are *fund_local_administration*, *petition_for_independence*, *keep_the_payroll_running*, *ratify_separate_charter*, *coordinate_coastal_defence*, *settle_disputed_claims*. These are all 30 live IDs. Four ministries remain exclusive. This draft does not change their exclusivity or assume proposed Three Ports overrides have been enacted.

## Shared life of the ports (12)

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `port_accounts` · Port Accounts | *audit_the_settlements* | 35 | 25 PP; create Port Ledger I. |
| `repair_quays` · Repair the Quays | `port_accounts` | 35 | 1 infrastructure in chosen owned and controlled 68, 69 or 70; 5 convoys. |
| `storm_reserve` · Storm Reserve | `repair_quays` | 35 | 100 support equipment; upgrade Ledger I to II. |
| `civilian_cargo` · Civilian Cargo | `storm_reserve` | 35 | 10 convoys; 2 stability. No treaty implied. |
| `shop_contracts` · Workshop Contracts | *municipal_workshops* | 35 | 150 infantry equipment; 10 PP. |
| `common_tools` · Common Tools | `shop_contracts` | 35 | One 50% industry research bonus, one use; 2 stability. |
| `medical_stores` · Medical Stores | *build_interior_stores* | 35 | 100 support equipment and 10 XP. |
| `rotation_lists` · Rotation Lists | `medical_stores` | 35 | 400 manpower; replace Ledger II with III if present, otherwise queue upgrade until II is gained. |
| `family_correspondence` · Family Correspondence | *audit_the_settlements* | 35 | 2 stability, 15 PP. Letters are domestic; do not mark a foreign agreement. |
| `claims_clerks` · Claims Clerks | `family_correspondence` | 35 | 20 PP; enable voluntary household registration under Three Ports, without granting its completed record. |
| `harbor_lookouts` · Harbor Lookouts | *expand_convoy_patrols* | 35 | 10 convoys and 10 naval XP. Requires continued ownership and control of 69. |
| `alternate_berths` · Alternate Berths | `repair_quays` | 35 | One dockyard and slot in owned and controlled 68 or 70, selected by player; neither available means focus unavailable. |

## The commissariat (8)

These extend the two existing mutually exclusive promises. A warrant is issued only through the existing joint procedure and expires under its terms. Preparations never themselves create a war goal.

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `imperial_auditors` · Imperial Auditors | *prove_the_commissariat* | 35 | 20 PP; upgrade Commissariat I to II while subject of NOX. |
| `station_pay` · Station Pay | `imperial_auditors`, *hold_the_existing_posts* | 35 | 2 stability, 400 manpower. |
| `coastal_blockhouses` · Coastal Blockhouses | `station_pay` | 35 | Two coastal forts in one owned and controlled 68, 69 or 70. |
| `permanent_station` · Permanent Station | `coastal_blockhouses` | 35 | 25 PP and +5% entrenchment speed through Commissariat III; the Three Ports 90-day peaceful ending remains separate. |
| `campaign_manifest` · Campaign Manifest | *petition_for_renewed_campaign* | 35 | 150 infantry equipment and 10 XP. Requires subject status and valid petition. |
| `joint_signal` · Joint Signals | `campaign_manifest`, *assemble_expeditionary_command* | 35 | 10 XP; +5% planning speed while the joint warrant remains valid. |
| `forward_medics` · Forward Medics | `joint_signal` | 35 | 100 support equipment; 2 war support. |
| `return_the_stores` · Return the Stores | `campaign_manifest` | 35 | Requires refusal, expiry or discharge; 3 stability and closes renewed petitions for this ministry. Use the same single receipt as the Three Ports decision, not both payouts. |

## The directorate (7)

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `officer_roster` · Officer Roster | *separate_the_payroll* | 35 | 15 XP; replace Directorate I with II. |
| `reserve_drills` · Reserve Drills | `officer_roster` | 35 | 500 manpower and 10 XP. |
| `supply_discipline` · Supply Discipline | `reserve_drills` | 35 | 100 support equipment; Directorate III. |
| `public_verdicts` · Public Verdicts | *garrison_courts* | 35 | 2 stability; records published judgments. Requires the public choice; never overrides an officer privilege choice. |
| `appeals_board` · Appeals Board | `public_verdicts` | 35 | 20 PP; civilian claims registry becomes admissible, subject to registration. |
| `shore_exercises` · Shore Exercises | `officer_roster` | 35 | 15 XP; 180 days +10% entrenchment speed. |
| `civilian_review` · Civilian Review | *garrison_courts* | 70 | If privilege remains, pay 40 PP at completion and require peace throughout; opens registration and public judgments. Shares one resolution with Three Ports' review decision. |

## The closed ledger (7)

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `patron_accounts` · Patron Accounts | *write_the_closed_ledger* | 35 | 20 PP; replace sealed appointments I with II while ledger remains closed. |
| `quiet_procurement` · Quiet Procurement | `patron_accounts` | 35 | 250 infantry equipment; lose 2 stability. |
| `private_instructors` · Private Instructors | `patron_accounts` | 35 | 15 XP; lose 1 war support. No character is recruited. |
| `merchant_debts` · Merchant Debts | `quiet_procurement` | 35 | 35 PP; add 90-day +3% consumer goods factor. |
| `open_redactions` · Open Redactions | *limit_the_countersignature* | 35 | 2 stability, 15 PP; mark the redacted office account available to NOX and ION without proving patron identity. |
| `new_auditors` · New Auditors | `open_redactions` | 35 | 25 PP; civilian claims registry becomes admissible after registration. |
| `public_contracts` · Public Contracts | `new_auditors` | 35 | 150 infantry equipment and 2 stability; remove any remaining sealed-appointments upgrade. |

Closed-ledger focuses that require sealed accounts are unavailable after the countersignature is limited. An unfinished closed focus cancels on publication. Public accounting and patron funding cannot both pay from the same ledger.

## Settlement delegates (7)

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `household_census` · Household Census | *guarantee_households* | 35 | 2 stability and 15 PP; household registry admissible. |
| `requisition_receipts` · Requisition Receipts | `household_census` | 35 | 20 PP; enable existing compensation decision, without paying its reward twice. |
| `schools_and_homes` · Schools and Homes | `household_census` | 35 | 2 stability; replace Municipal Council I with II. |
| `open_forum` · Open Forum | `schools_and_homes` | 35 | 25 PP; upgrade Council II to III. |
| `terms_of_return` · Terms of Return | *propose_reunification*, `requisition_receipts` | 35 | 20 PP; unlock a voluntary offer, not a transfer. Requires no war with ION. |
| `shared_rescue` · Shared Rescue | *propose_ionian_compact*, `household_census` | 35 | 8 convoys; opens an offer for civilian rescue coordination, requiring an actual compact for its bilateral effect. |
| `joint_coast_watch` · Joint Coast Watch | `shared_rescue`, *coordinate_coastal_defence* | 35 | 10 XP and 180 days +5% entrenchment speed, suspended on war or compact lapse. |

## Island vigilance and its crisis (6)

These do not schedule Syndra's escape. ION-06 remains open. Kalan's physical presence is distinct from his paid adviser appointment. Every island focus requires NIO ownership and control of 69 at start and completion, and cancels on loss. None recruits or changes a character. The crisis is conditional on the separate approved timing and existing hearing, not a focus timer.

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `island_watch` · Island Watch | *audit_the_settlements* | 35 | 10 PP; enable the Island Vigil I while the seal and vigil remain intact. |
| `guardian_census` · Guardian Census | `island_watch` | 35 | Record the displaced guardians' testimony once; shared receipt with Two Crises' census decision. No discovery or stat reward. |
| `vigil_supplies` · Vigil Supplies | `island_watch` | 35 | 100 support equipment; Island Vigil II. |
| `ward_custody` · Ward Custody | `guardian_census`, `vigil_supplies` | 35 | 15 PP; Island Vigil III; permit a custody report on handover. |
| `shelter_routes` · Shelter Routes | `guardian_census` | 35 | 2 stability and 5 convoys; no forced relocation. |
| `after_the_inspection` · After the Inspection | `ward_custody` | 35 | Requires actual concluded inspection: containment grants 15 PP; actual breach grants 10 XP and opens the report procedure. Neither forces the outcome or authorizes expedition. |

## Independent continuity and endings (3)

| ID · focus | Prerequisite | Days | Proposed completion |
|---|---|---:|---|
| `local_credit` · Local Credit | *fund_local_administration* | 35 | 25 PP; upgrade Domestic Revenue I to II. Available whether subject or independent. |
| `port_defence` · Port Defence | `local_credit`, *keep_the_payroll_running* | 35 | 10 XP; 400 manpower; Domestic Revenue III. |
| `recognised_port` · Recognised Port | *ratify_separate_charter*, `port_defence` | 35 | 3 stability and 25 PP; records a self-financed independent port ending, without creating recognition or a compact. |

For an imperial ministry that loses its overlord, Three Ports proposes opening *fund_local_administration* after the audit, with existing ministry and local funding retained. End warrants, remove subject-only modifiers and revalidate all queued focuses. Actual independence from any lawful path qualifies for the charter only with recognition, elected separation, or documented imperial collapse. If ION is absent or refuses, the local credit and defence line still works; it never invents recognition. The player may also remain independent without ratifying. If NIO ceases to exist on a final voluntary handover, preserve completed receipts for the successor; do not execute remaining NIO focuses.

## National spirits and lifecycle

These are proposed replacement tiers, not additive copies. Existing base numbers below are copied from live definitions; applying proposed tier II or III means replacing that tier, not stacking it. Existing unrelated spirits continue unless a specific termination is stated. Effects can be adjusted after balance review.

| Spirit | Tier I | Tier II | Tier III / end |
|---|---|---|---|
| Port Ledger, new | +3% infrastructure construction, −2% PP gain | +5% infrastructure construction, −1% PP gain | +5% infrastructure construction, +3% supply efficiency; remove when no port remains. |
| Imperial Commissariat | Existing +10% factory output, −7.5% PP gain | +10% factory output, −5% PP gain | +10% factory output, −5% PP gain, +5% entrenchment speed. Remove on loss of NOX subject status; never recreate dependency. |
| Officers Directorate | Existing +5% army organization, +15% mobilization speed, −5% stability factor | +6% organization, +15% mobilization speed, −5% stability factor | +6% organization, +15% mobilization speed, −4% stability factor, −3% supply consumption. Existing Shore Reserve remains separate. |
| Sealed Appointments | Existing +10% PP gain, −10% arms-factory construction | +12% PP gain, −10% arms-factory construction, −2% stability factor | No third tier; remove both this and Closed Ledger on countersignature limitation as proposed by Three Ports. |
| Municipal Council | Existing +7% stability factor, −12% conscription factor | +8% stability factor, −10% conscription factor | +9% stability factor, −10% conscription factor, +3% PP gain. Protected Households remains separate. |
| Island Vigil, new | −2% PP gain, +3% core defence | −2% PP gain, +4% core defence | −1% PP gain, +4% core defence. Suspend while 69 is not owned and controlled; retire permanently when the vigil ends. Do not duplicate Kalan's existing ward, bargain or paid office. |
| Domestic Revenue | Existing +5% PP gain, +10% civilian-factory construction | +6% PP gain, +10% civilian-factory construction | +6% PP gain, +10% civilian-factory construction, +3% core defence. Independent or subject; separate charter remains separate. |

On island loss suspend the paid office, its ward and bargain, and this proposed island spirit; record prior paid entitlement and restore only if the seal and vigil survive, without another appointment fee. Handover defaults Kalan to departure unless both parties consent to continued local vigil. Breach retires the vigil. Report facts according to witnesses: Kalan's imprisonment is established only in the witnessed confrontation with him present; pressure alone cannot establish the guardians' or Kalan's fates. An independent keeper may publish or withhold the report; a subject sends the imperial report as proposed in Two Crises. No automatic military response.

## Review and verification

**Open design decisions:** approval of all 50 new focuses, their routes and numbers; whether the shared island and ledger bonuses fit the desired power budget; the proposed existing-focus amendments in Three Ports; and ION-06's crisis chronology. Character outcomes and art remain under their own author approval boundaries. The story is not a date mandate. The permanent station, recognized independent port, actual compact and phased handover are distinct possible endings; refusal or timeout must leave domestic play available. A campaign warrant is a separate bilateral decision and does not guarantee war.

Before implementation, trace each existing focus, event, modifier and decision across the active dependency stack, verify compatible modifier names and existing save migration, identify any shared receipt and validate all exclusivity and target-state scopes. Static checks must count 50 new IDs, unique localization and prerequisites, detect cycles and duplicate rewards, and verify every branch remains reachable under its stated conditions. Simulate loss of each port mid-focus, denied or expired warrants, subject collapse, a public or sealed ledger, refusal by ION, and actual independence by another route. Check that completed buildings stay with transferred states and no release, war or foreign signature fires from a focus.

Native tests after approval and implementation: fresh NIO with and without the relevant autonomy DLC; each of four ministries and both imperial promises; a held and lost 69, interruption during inspection, containment, witnessed breach and an unwitnessed breach; independent fallback after NOX collapse; failed talks and actual partial/final handover; save/reload at each timed boundary; and multiplayer with ION and NIO making simultaneous offers. Check visible focus availability, spirit replacement and removal, stockpiles, ownership, notification recipients and exactly-once payouts. Route a concrete build and playset through the project playtest process; static results cannot establish gameplay, AI balance, interface rendering or synchronization.

