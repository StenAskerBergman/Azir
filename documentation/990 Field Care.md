# Field care in the 990 campaign

Design proposal · 12 December 2026 · Support Companies · [Pallas](<Lore/Ionia/Pallas and the survivor.md>) · [Opening grants](<Lore/Ionia and Noxus - Opening appointments.md>)

The player should be able to answer three questions from the page. Who can train a company? What must the workshops supply? How much does a trained company preserve? The first two armies use the same equipment contract. The people who teach them and the bargains needed to extend that teaching differ.

[Scouts, quartermasters and armourers](<990 Scouts and Quartermasters.md>) use these same support qualifications. That chapter traces the infantry supply requirement, the three army examples and the headquarters variants.

## What the starting grants actually buy

ION, HJO and NOX have `tech_support`. The [startup bridge](../common/on_actions/owb_research_990_on_actions.txt) translates it into `support_tech_level_tribal`. NIO has no such grant in its history. Neither the old key nor the bridge awards the new equipment design. Keep the bridge for old histories. For new games list support access explicitly and grant each tier once. Show **Local practice**, **Training network** and **College** on the access page. Keep the underlying tribal, settler and scientific keys for compatibility.

The [access definitions](../common/technologies/owb_tech_tech_levels.txt) depend on blocked_tech_level. Give the player a decision for each missing qualification, with the exact requirements visible beside the lock. Preserve the [Support Companies page](../common/technologies/owb_support_research.txt) as the sole new route. Do not send missing-access countries to the [older motorized branch](../common/technologies/support.txt). Existing field_hospital templates retain their equipment and modifiers until voluntarily changed. A legacy hospital and its successor must share an exclusion group so a division cannot equip both.

## Research and issue

[The provincial schools](<990 Ionia - The Provincial Schools.md>) specifies the Houhjo exchange, equipment demonstration, interruption refunds and teaching rights on union.

Keep the current order, years, base research cost 1.35 per project and optional 30 army experience for a 0.30 research bonus. Years govern ahead-of-time cost. Qualifications and the immediately preceding project are mandatory. The numbers below are company values before outside modifiers. Every improvement after I adds 0.05 casualty recovery, reduces the experience loss factor by 0.05 and adds 0.03 recovery rate to category_medical_support.

| Project and internal key | Year | Minimum | Result |
|---|---:|---|---|
| Support Equipment · support_weaponry | 990 | Local practice | Enable production of owb_support_equipment_1. Open the medical, logistics, recon, maintenance and other existing support branches. |
| Field Herbalists · med_company_tech_1 | 990 | Local practice | Enable medical_chem_company. Recover 15% of casualties, experience loss factor −15%, recovery rate 0.40. |
| Refined Poultices · med_company_tech_2 | 993 | Local practice | 20%, −20%, 0.43. Improve supplies used by the existing company. |
| Healing Tonics · med_company_tech_3 | 994 | Training network | 25%, −25%, 0.46. Require instructors able to repeat the practice across districts. |
| Field Surgeons · med_company_tech_4 | 996 | Training network | 30%, −30%, 0.49. Train personnel without changing the equipment bill. |
| Numbing Draughts · med_company_tech_5 | 997 | Training network | 35%, −35%, 0.52. Preserve existing companies in the field. |
| Recovery Wards · med_company_tech_6 | 998 | College | 40%, −40%, 0.55. Replace the universal [Healing Magic label](../localisation/english/owb_creature_research_l_english.yml). Use Healing Magic as local wording only where the state has actually authorized magical healers. Secular schools can complete the row. |

**Workshop to division.** [The design](../common/units/equipment/owb_inf_support_eq.txt) costs 5 industrial capacity per kit, with 2 steel and 1 rubber as production resource coefficients. Keep internal keys and use the active resource names in the UI. A [line division’s company](../common/units/owb_support_non_combat_companies.txt) takes 15 people and 15 kits, nominal production cost 75, supply use 0.20 and zero combat width. Four companies require 60 kits and 60 personnel. Research creates no stock. An army without factories can import the same kits. Show equipment shortages in the template preview. Do not promise full performance at partial supply.

With Thunder at Our Gates, I also unlocks the [army headquarters hospital](../common/units/owb_support_research_units.txt). It uses 10 personnel and 10 kits. Keep its separate leader effects and existing exclusion from category_medical_support. Without that DLC, hide this line and leave the normal company available. Remove the imported radiation terrain modifier and sickness_of_soot research hook from this route for Runeterra. Preserve unrelated country recovery systems in their owning content.

## How the armies qualify

These are proposals for the worldwide support tiers. Completing a qualification unlocks eligibility across the support page. It awards no technology in any row. Use a single country-level project at a time. Always offer a domestic route so that an independent country cannot be locked out by a foreign refusal.

| Access earned | Domestic decision | Rule on completion |
|---|---|---|
| Local practice | **Train a company quartermaster** costs 25 political power and 35 days. Require control of an owned capital and one deployed division. | Grant basic support access. A country without a deployed division may instead spend 50 political power over 70 days to train civilian stewards at the capital. |
| Training network | **Publish a common register** costs 50 political power and 70 days. Require Local practice, Support Equipment and any two different first support specialties. | Grant intermediate access. Count only the first medical, logistics, maintenance, reconnaissance, fireteam, demolition, anti-tank and animal support nodes. A higher medical tier never counts as a second specialty. |
| College | **Endow a permanent school** costs 75 political power and 105 days. Require Training network, tier IV in medicine, logistics, maintenance or reconnaissance and at least two active research slots. | Grant advanced access. A one-slot country may instead spend 100 political power for a 140-day apprenticeship with the same project requirement. |

**ION.** Start at Local practice. Research Support Equipment, produce 15 kits and research Field Herbalists. Once both are complete, offer **Invite the island healers** if HJO has serpentleaf poultices, the countries are at peace with each other and HJO controls Galrin. HJO can consent or retain its teachers for 14 days. Consent replaces the second-specialty requirement for the Training network decision with a 70-day exchange at the same price. HJO receives 10 political power on successful completion once. Refusal or expiry permits the domestic route immediately. If HJO has joined Ionia, require a recorded teaching agreement from integration or use the domestic route. The [local idea](../common/ideas/ION_provinces_east_ideas.txt) remains Houhjo’s. Kai’s knowledge of serpentleaf gives no universal military qualification.

**NOX.** Start at Local practice. Research the same two nodes and supply four companies from 60 kits. **Compare the legion rolls** requires Field Herbalists and substitutes a training reserve of 60 support kits for the second specialty. Set aside those kits from stock at start. Return them on completion or cancellation once. The reserved kits stay unavailable for deployment while instructors train the next intake. Never remove equipment from deployed divisions. Charge 50 political power for 70 days and require no fresh invasion. The common domestic route stays available.

**NIO.** Start without the bridge grant. While subject to NOX, request an instructor from a NOX that knows Support Equipment. The empire may spend 15 political power within 14 days. Acceptance begins 21 days of instruction at the colonial capital, granting Local practice only. NOX may separately transfer stock through ordinary equipment transfer rules. NIO must learn both nodes to train its own company. Independence during instruction cancels it. Independence after completion preserves knowledge. The domestic alternatives remain available after refusal, withdrawal or collapse of the empire.

**Lifecycle and AI.** Check ownership and control of the capital, continued existence and any required partner relationship on start and completion. Cancel on interruption, clear reservations, refund paid political power once and wait 14 days before retry. Completion consumes the project before granting the tier. Repeated grants, annexation and reload cannot duplicate a benefit. Keep the root AI weight of 10. Set a base of 1 on eligible medical nodes, correcting the zero on Field Herbalists, multiply by 3 when at war and by 2 when at least four divisions exist. Reduce to one tenth more than one year early. Give the domestic qualification priority when a current-year node is locked and the treasury covers its price plus 25. Peaceful cooperating AI accepts invitations with that reserve. With no valid partner use the domestic route. Teach the production AI to target 15 kits per planned company plus the unmet needs of other support units before adding a company. Never assign the HQ unit without its DLC.

## Acceptance cases

- On a fresh 990 start compare ION and NOX with NIO. Verify actual research availability, production selection and the 15-kit demand after template editing. Count imported and legacy stocks separately.
- For HJO, make the exchange fail on day 69, save, reload and verify the single refund and absence of a bonus to either party. Repeat with successful consent. The two countries retain distinct ideas.
- Have NOX refuse NIO, then allow NIO to qualify domestically. On a second run end subject status on the last day of instruction. Neither result transfers a technology silently.
- At tier II verify one specialty cannot qualify twice. At III and VI verify the access locks even when ahead-of-time penalties are affordable. Confirm that researching VI changes the ordinary company’s totals and leaves the headquarters unchanged.
- In multiplayer have an invitation lapse while acceptance is queued. A late reply must fail without spending anything. Compare both clients after reload for the same access, kits, ideas, projects and timers.

Static inspection establishes definitions and starting history only. The decisions, weights, localization changes and tests above await design approval and implementation.
