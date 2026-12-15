# Enclave Reborn Legacy law samples

12 December 2026 · Static reading of Enclave Reborn Legacy Edition 3718086118 against OWB 5.1.13. No gameplay changes. The Runeterra examples below are proposals.

## How large is the menu?

[Legacy baseline](<E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline/common/ideas>) · [OWB slot definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/idea_tags/00_idea.txt>)

I counted the immediate children of law groups in Legacy's dedicated `zzz*.txt` idea files, excluding hidden currency ideas, ordinary spirits and its replacements for shared OWB files. The 87 entries include forced states, competing branches and unused definitions. For example, the source marks `ENC_officers_purged` as unused. The count measures authored options and states across campaigns. It cannot tell us how many buttons appear on a given day.

| OWB row | Dedicated Legacy definitions by slot | Total |
|---|---|---:|
| Military | Mobilization 25, outsider recruitment 5, undesirables recruitment 1, mutant recruitment 4, officer training 12, army training 4 | 51 |
| Economic | Economy 8, trade 11, army wages 2 | 21 |
| Cultural | Centralization 5, drugs 3, press 7 | 15 |

The following paths are relative to the Legacy baseline. Idea filenames are under `common/ideas`. Focus lines refer to `common/national_focus/erb_nf.txt`. Numbers are selected scripted modifiers. Labels in backticks are script IDs.

## Eight samples worth playing through

### 1. Public Speech — the public remembers a right

Reformer Propaganda and Purist Propaganda each cost 100 PP and 0.10 daily political power. They strengthen different factions. Entertainment Stations costs 100 PP and offers 5 points of stability and 10% army recovery at a consumer goods cost. That gives the player a reason to choose something other than campaigning for their preferred faction.

Free Press is a separate, scripted settlement. The focus *Honor the First Amendment* requires Free Press, calls the legitimacy effect with +0.05 and replaces it with The First Amendment. The production efficiency cap bonus rises from 5% to 10%, but war justification takes 25% longer instead of 20%, and the offensive war stability penalty deepens. The epilogue checks either version to decide which account of the press to show.

**Runeterra proposal:** Let Open Forums unlock a hearing after a contested decree. Upholding the hearing could establish a right of petition. A later emergency council must then hear objections or publicly suspend that right. Let the affected community recall the choice.

Trace — `zzz_enc_gov.txt:348–488`, `common/scripted_effects/enc_scripted_effects.txt:748`, focus 2195–2215, `events/enc_events_epilogue.txt:80–107`.

### 2. Army Training — yesterday's instructors have political loyalties

Navarro Veterans starts in force. It provides 5% organization, adds 10% training time and pushes elite influence by 0.20. Political Indoctrination requires Reform. It pushes intellectual influence by 0.15 but adds 25% training time and cuts organization by 5% and the conscription factor by 15%. Enclave Academy offers 8% organization with 20% longer training and a higher minimum training level. Each costs 100 PP to select. The academy definition has no focus prerequisite.

**Runeterra proposal:** Provincial instructors preserve local support. A ruler seeking a common military identity can accept a difficult transition or retain experienced local teachers. Give a national academy an actual founding requirement.

Trace — `history/countries/ERB - Enclave.txt:268–275`, `zzz_enc_gov.txt:271–347`.

### 3. Officer Corps — a focus can settle a question permanently

Centralized Command supplies 20% organization, 30% maximum planning and 15 command power capacity. Localized Command supplies 10% maximum planning, 25% planning speed and 15% army speed. Neither is an ordinary purchase. Competing army reform branches install them and later focuses replace them with developed versions.

**Runeterra proposal:** A provincial army can plan faster while a unified command can prepare a larger coordinated campaign. Use an existing national reform to install the appropriate law once. Leave the unrelated training choices available.

Trace — `zzz_enc_gov.txt:186–269`, focuses 7485–7610.

### 4. Mobilization — the source of the recruits changes

Three 100 PP options on the segregation branch require separate focuses and exclude Nevada.

| Definition | Conscription | Non-core manpower |
|---|---:|---:|
| `citizenship_for_service` | 7% | +8 points |
| `genetic_testing` | 10% | +5 points |
| `new_age_spartans` | 12% | +2 points |

The country taking in new territory may value the first option more than the last. These two modifiers apply to different populations and should not be added into one percentage.

**Runeterra proposal:** Offer provincial service with political rights, a mixed levy and a smaller recruiting area with heavier obligations at home. In our panel, place eligibility in Recruitment and intensity in Mobilization. Avoid paying the same manpower bonus twice.

Trace — `zzz_enc_manpower.txt:525–615`, focuses 1788, 1802 and 1866.

### 5. Nevada — an emergency law spends future support

`enc_battle_born` costs 150 PP. It requires the Nevada route and state focus, over 20% stability, and either war with an enemy strength ratio above 0.6 or war support over 85%. Its 35% conscription comes with −10% factory output, dockyard output and construction, +20% training time and a weekly loss of 0.5 points of war support.

**Runeterra proposal:** A last muster should have a visible weekly price and an explicit route home after the danger passes. Test its impact on small countries before making it generic.

Trace — `zzz_enc_manpower.txt:912–942`, focuses 4043 and 4199.

### 6. Recruitment — rival routes solve the same shortage differently

Accepted Ghouls and Super Mutants requires an acceptance focus and no expulsion flag. It gives 5% each to conscription factor, factories, dockyards and construction at the cost of 20 stability and 10 war support points. The Purist depot focus instead installs The Steel Backbone in that same slot, cutting support and combat robot production costs by 20% and 10% respectively.

**Runeterra proposal:** A country with a proven construct industry might address a labour shortage through workshops. A different country can extend civic rights and recruit volunteers. Each solution needs its own economic dependency and political consequence. Keep the treatment of communities distinct from the question of what equipment to build.

Trace — `zzz_enc_gov.txt:618–672`, focuses 1655 and 6608–6620.

### 7. Council Authority — choosing a constitution changes the economy

Republic of Nevada and Technate of Nevada share the Nevada route gate and set a 365-day centralization flag. The republic reduces garrison needs by 25% and adds ten weekly manpower. The technate adds 10% research speed, cuts cultural and economic advisor costs by 30% and adds 15 points to minimum exports. Both also block ordinary removal. The timed flag alone does not establish a free switch after one year.

**Runeterra proposal:** Provincial representation should change how much the government needs to spend enforcing decrees. A council of guilds could instead reduce specialist costs while requiring preferential commercial access. Tie the choice to a constitutional settlement.

Trace — `zzz_enc_gov_cultural.txt:168 onward`.

### 8. Trade — two different reasons to open the border

Nevada's `enc_silver_state_legacy` exports 35%, provides 10% factory output and construction, and adds 3% research speed. `enc_nevada_brain_trust_exports` exports 25%, provides 5% output and construction, and adds 10% research speed. The former needs a Silver State idea. The latter checks wartime industrial strength and a shared trade trigger. Both cost 150 PP and check the NCR suspicion flag.

**Runeterra proposal:** A port city might export finished goods for workshop growth or invite foreign scholars for research. Make foreign contact determine which agreements are possible, then let the player choose the trade arrangement.

Trace — `zzz_enc_economic.txt:575–665`.

## What to try first

Start with Public Speech. It already has a place in the [six-slot matrix](<Runeterra Political Laws Overhaul - Proposal.md#9-generic-baseline>). Test the entire sequence from an ordinary law to a political dispute, a binding settlement and a later consequence. Then prototype the officer command fork and the alternative recruiting pools. Keep the six rows. Add depth within the slots and keep contradictory options off the same route.
