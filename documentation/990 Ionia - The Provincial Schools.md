# Ionia · What the provinces teach

12 December 2026 · Design proposal · [Provincial governments](<990 Five Governments.md>) · [Constitutions](<990 Ionia - Who Signs.md>) · [Starting access](<990 Worldwide Research Access.md>)

Houhjo can keep its own army and still teach Navori how to train healers. If it instead chooses to remember Pallas through the veterans, Navori needs a second discipline of its own. Both routes lead to the same qualification. One ties up instructors in two countries. The other costs Navori time in a research slot.

## Five openings

Use the [technology contracts](<technology-990/990 research contracts.csv>) for node costs, locks and outputs. These are recommended first queues, available to AI and players regardless of attendance at the Placidium. Arrows mean successive orders in one slot. A player can start elsewhere. Keep a project already underway when a focus completes.

| Government | First slot | Second slot | What changes the next order |
|---|---|---|---|
| ION | support_weaponry → med_company_tech_1 | basic_industry_tech → one of the two workshop branches | Use slot three for slingshot_weaponry_tech or melee_weaponry_tech_1. A refusal at Galrin makes logistics_company_tech_1 the next support order. |
| BHL | pre_construction_industry_tech → construction_industry_tech_1 | support_weaponry → logistics_company_tech_1 | Shelter building benefits from the construction route. Reopening Wuju pays the agreed army experience. Its teachers grant no free research. |
| SXN | basic_industry_tech → specialized_industry_tech_1 | support_weaponry → recon_company_tech_1 | A standing watch favors concentrated output. A government changing production frequently may instead take generalized_industry_tech_1. The first workshop choice excludes the other. |
| HJO | support_weaponry → med_company_tech_1 | pre_construction_industry_tech → construction_industry_tech_1 | The defensive charter can teach abroad before Houhjo fields a company. Under the command charter prioritize reconnaissance after Support Equipment. |
| ZHY | pre_construction_industry_tech → construction_industry_tech_1 | support_weaponry → recon_company_tech_1 | Use the rebuilding award on construction. Until ION-06a is settled, display **Reopen the Kotha workshops** and avoid implying that Nanthee has already fallen. Retain the old focus ID. |

All five begin with I, S, T, H and N. Only ION, HJO and ZHY also begin with F. None begins with X. To bring a resource project into reach, spend 25 political power (PP) and 35 days surveying an owned and controlled state under the ordinary X rules. The school project leaves all research slots available. A bonus cannot pay the survey.

## Eight awards

Keep the existing bonus names for saves. Each has one use. The [eligibility sheet](<technology-990/990 provincial bonuses.csv>) defines fresh-game membership for the two categories in the imported contracts. Preserve legacy categories for other consumers. Bind these awards through dedicated categories rt_provincial_industry and rt_provincial_infantry on eligible rows only, retaining the sheet's source categories on the nodes. This narrows the earlier general category wording in the constitution. Register and localize both beside [the existing categories](../common/technology_tags/00_technology.txt).

| Source or condition | Bonus name | Eligible study |
|---|---|---|
| [Navori budget](../common/national_focus/ION_provincial_990.txt) | ION_navori_public_budget | 50% industry |
| [Market roads](../common/national_focus/ION_provincial_990.txt) with ION_bahrl_witness_artisans | ION_bahrl_ferry_repairs | 35% industry |
| [Enduring compact](../common/national_focus/ION_provincial_990.txt) | ION_compact_moots | 50% industry |
| Publication under procurement only | ION_publish_the_ministers_acts | 50% industry |
| Exchange school instructors after either investment | ION_exchange_school_instructors | 50% infantry plus the separate 30 army XP |
| [Caravans](../common/national_focus/HJO_provincial_990.txt) | HJO_province_ghetu_caravans | 50% industry |
| [Settlement review](../common/national_focus/SXN_provincial_990.txt) | SXN_province_settlement_review | 50% industry |
| [Rebuilding](../common/national_focus/ZHY_provincial_990.txt) | ZHY_province_rebuild_kotha_nanthee | 50% industry |

The sheet includes 76 eligible industry nodes, 8 reserved ones and 13 archived ones. The 18 infantry entries include both opening equipment studies and the 992 fork. Unit training, heavy infantry and support studies fall outside the award. Leave the individual prerequisites, years, exclusions and qualifications intact. Use normal research bonus consumption and display the eligible category before starting a study. Never add a second scripted speed modifier. An existing save keeps already-issued bonuses under their original names and categories until spent. Bypassed or previously completed focuses issue nothing on conversion.

**A worked Navori budget.** Complete basic_industry_tech at base cost 1.25. With the budget award available, start generalized_industry_tech_1 at base cost 2.5 using the 50% bonus. The project gives +12% building slots, +9% factory output, +2% recruitable population factor and +3% dockyard output. Its exclusive alternative gives +10% slots, +12% factory output, +4% dockyard output and −3% line change production efficiency factor. A later artisans award can help construction. The instructor award can wait for the 992 fork. Its separate 30 XP can pay for the optional 30% boost to Field Herbalists if still unstarted. It cannot cover a 50 XP infantry boost by itself.

## The Galrin agreement

Follow [Field Care](<990 Field Care.md>) for equipment and company results. The following defines the surviving rights under [union and release](<990 Five Governments.md>).

1. **Ask.** ION_invite_island_healers costs nothing. Require ION at 85, S local with no S network, both support_weaponry and med_company_tech_1, a free school project and proof of 15 usable owb_support_equipment_1 in stock or already issued to a full company. Record that demonstration once. Never debit those kits. Require a peaceful bilateral relationship and HJO holding Galrin (59) with HJO_serpentleaf_poultices. The idea comes from HJO_province_serpentleaf_healers. A generic medical study cannot replace it.
2. **Answer.** Send ion_schools.1 to HJO for 14 days. The question reads “Can the healers leave Galrin for one teaching season?” Retain them locally by default. This is free. On refusal or expiry show the domestic route immediately and suppress another invitation for 14 days. An outstanding letter reserves no funds or slot. Starting another school project withdraws it. AI accepts while at peace with 25 PP in reserve and 59 secure.
3. **Teach.** On acceptance recheck both governments, capitals, 59, the idea, bilateral peace and ION funds. If valid spend 50 ION PP and book its single school project for 70 days. Reserve the Galrin delegation exclusively for that visit. HJO may continue domestic study. If the check fails, close free. Permit withdrawal by either party. On interruption refund the recorded payment once and release the delegation. Wait 14 days to retry. Check invalidation before completion, including union confirmed on the last day.
4. **Finish.** Consume the project record before granting support_tech_level_settler to ION. Award HJO 10 PP once per campaign for successful external teaching. Keep the paid marker through release. ION still needs med_company_tech_2 and the ordinary research time for med_company_tech_3. No transfer of the poultices idea, advisors or equipment. On refusal or isolation, complete logistics_company_tech_1 alongside medicine and spend the same 50 PP over 70 days domestically. A second tier of medicine cannot substitute.

### If the flag over Galrin changes

**Voluntary accession to ION.** Before the final vote, offer HJO a separate free clause while it holds 59 with the poultices idea. Default to keeping the teaching rolls local. Display the clause on both final confirmations. A failed vote discards the draft. A successful vote first cancels and refunds any active external course, then records consent for this accession only. If accepted, allow ION to start the same 50 PP, 70-day course at home after any applicable retry delay. Require both sites, the same student qualifications and the recorded clause. Pay no external stipend. Consent never starts the course automatically.

**Other outcomes.** If HJO survives and absorbs ION, it retains its own queue and needs the ordinary two specialties. A third survivor acquires no clause. Conquest, release or the loss of 59 ends the domestic clause and cancels an unfinished local course. A subsequent voluntary accession needs a fresh vote. Completed knowledge remains with the student. On release restore Houhjo’s stored schools, slots, earned bonuses and paid marker. Do not copy the survivor’s work. A restored active country can negotiate again.

## Acceptance cases

- On a fresh split verify 11 total slots, independent queues and zero X grants. Test each award against a legal next project and an ineligible one. Verify that a locked reserve, retired tribal project or legacy industry study cannot consume a new award.
- Choose procurement and inspection in separate campaigns. Only procurement issues the publication reward. Complete the market roads with and without artisans. Confirm a 35% award only in the former. Verify instructor XP and the one infantry use separately.
- Save with a letter outstanding. Begin the domestic survey before the other player replies. A stale acceptance costs nothing. Repeat with a valid acceptance and disconnect the teacher on day 69. A disconnected player alone does not invalidate a country. Losing Galrin does. Expect exactly one refund in the latter case.
- With 100 ION PP before payment and passive income excluded, compare completion (50 left, HJO gains 10) with union on day 70 (100 after refund, then 50 after the separate union fee). A consenting local course can later consume the remaining 50. HJO’s separate union fee is 25 in either clause outcome.
- Release after training, then reunite. The student keeps S2, the released country receives its own record, and neither a duplicate stipend nor a replacement research slot appears. Repeat under a non-ION survivor and forced annexation.
