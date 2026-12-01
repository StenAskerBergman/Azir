# Notai focus tree — research and approval handoff

28 November 2026 · Selected country: **NTA, Notai** · **Superseded historical proposal; not approved or implemented.** Use the [consolidated Phase H handoff](Notai%20Consolidated%20Phase%20H.md) for the current proposed design and the [regional technical handoff](Regional%20Technical%20Handoff.md) for the shared source baseline and contracts. The material below remains as a historical record.

## A. Selection and source baseline

The Freljord development reference is `origin/freljord` at `03d9348d9424b77940c7a2553b56f2cab354ec91` in `E:/Local Repo/Runeterra`. It is not the currently selected Azir/Quarior playset. The author's 26 November regional decision places future Freljord implementation on that branch. No checkout, branch switch, game file or shared mechanic has been modified here.

NTA is registered in `Runeterra/common/country_tags/000_runeterra-freljord-00_countries.txt`. Branch state histories give NTA ownership and cores in 248 Greater Ironspike and 249 Naljaag; its history sets capital 249, a generated chiefdom leader, `neutrality_idea`, `NTA_notai_musicians` and regional military access. Its OOB has one seven-battalion infantry escort. The musicians idea grants stability factor 0.10 and democratic drift 0.01. This is scripted capacity, not a canon population estimate. `generic-freljord.txt` selects northern countries at weight 1; no NTA-specific tree was found in the branch focus inventory. Actual assignment is unverified, including a possible equal-weight generic selector. `FRELJORD_embrace_notai` is a joint focus in the existing regional system; it can involve a faction invitation and must not be treated as consent to annexation.

The existing `Neighbors.md` puts NTA within the regional plan; no separate NTA assignment or completed standalone tree appeared in the country owner register, Freljord packets, focus file inventory, or recent chat titles inspected. This is a bounded search, not proof that no unlisted assignment exists. Concurrent Avarosa, Winter's Claw, Frostguard and Ursine design chats are active; no chat was contacted. Their future interfaces may change.

| Candidate | Branch evidence and selection reason | Canon survival/land qualification |
|---|---|---|
| Notai | Landed, apparently independent NTA; selected. | Tribe exists in stories; survival as a sovereign country and ownership of 248/249 in 990 are mod premises, not established canon. |
| Ice Children | ICC owns 252/254; FRO subject, so not an independent opening. | Herding and Frostguard ties have lore support; branch land/status are mod premises. |
| Broken Tooth | BKT owns 257; URS subject, so not independent. | Navigation and conflict with Ashe have lore support; fate and 990 territorial sovereignty unverified. |
| Mourncrow | Mourncrow is state/VP name in FRO, no matching playable tag found. | A historical Frostguard conflict does not establish survival or ownership in 990. |
| Tusk Crow | No matching tag/history found. | Historical losses are recorded; 990 survival/land unknown. |
| Chosen Children | No matching tag/history found. | Historical reference requires source-level confirmation; 990 survival/land unknown. |
| Vargkin | No matching tag/history found. | Winter's Claw conflict is reported; survival/land in 990 unknown. |
| Bryni | No matching tag/history found. | Aamu and the Bryni are established; independent state, ownership and 990 survival are not established. |

Candidate lore baseline: [Freljord wiki](https://wiki.leagueoflegends.com/en-us/Freljord). This is a selection audit, not a country design for the other candidates. Native playability of the branch and effective map owners still require a fresh build.

## B–C. Lore, timeline and geopolitical evidence

**Confirmed source material:** The [Notai index](https://wiki.leagueoflegends.com/en-us/Universe%3ANotai) identifies mobile storytellers, musicians and Anivia worship. Riot's [Frozen Hearts](https://universe.leagueoflegends.com/en_US/story/frozen-hearts/) shows Layka and Nunu in a caravan, sharing songs and a knotted heart-song, and describes moving as the snows settle. It provides a personal voice rather than a constitution or territorial claim. The [Nunu profile](https://wiki.leagueoflegends.com/en-us/Universe%3ANunu) and [Layka entry](https://wiki.leagueoflegends.com/en-us/Universe%3AMinor_Characters/Freljord) connect the pair to the tribe and cite *The Boy and His Yeti*, *Frozen Hearts*, *Stone Cold*, the comics and *Song of Nunu*. The [Anivia entry](https://wiki.leagueoflegends.com/en-us/Universe%3AAnivia) connects the Notai's stories to her; [Notai Puppeteers](https://wiki.leagueoflegends.com/en-us/Universe%3ANotai) is a card-art lead, not proof of a political institution.

**Chronology and source conflict:** The wiki's [recent-history chronology](https://wiki.leagueoflegends.com/en-us/Universe%3ARecent_History) places the flute and caravan attack in 991; its 988 birth date would make Nunu a small child in 990. The project's [campaign timeline](../Master%20Lore%20Collection/Runeterra%20Campaign%20Timeline.md) explicitly permits prime character appearances to coexist at the 990 start. It does not settle the exact status of this particular family or mandate retelling the attack. The current Notai and Nunu wiki summaries differ in the account of Frostguard involvement, and later *Song of Nunu* material changes what is known about Layka. Do not portray a confirmed attacker, assign Layka a death/rescue outcome, force Nunu's separation, or put Nunu/Willump into military command based on this unresolved synthesis. They can be mentioned in optional, non-determinative family stories only after character-lore review. Anivia is an object of living belief, not a guaranteed recruit, event speaker or military weapon.

**990 mod premise:** a neutral NTA exists with two mapped states. The states represent a gameplay administration for mobile camps; the map does not establish exclusive Notai ownership of the entire historical migration network. Relations and exact borders must be read from the branch's actual state map and diplomacy, not guessed from names. WIN touches NTA in the regional border audit. AVA's shared influence can target NTA. The Frostguard is relevant to stories but direct borders, knowledge of its hidden motives, and a binding starting relationship are unproven. There is no demonstrated ancient Notai claim against any neighbor.

**Inference and inventions:** Population counts, institutions, named rulers, a permanent capital in lore, tribute agreements, a state army, mines or farmland are not established by the cited sources. For the proposed campaign, a temporary **camp gathering** is an invented decision forum, not a canon permanent council. Traveling escorts, exchanged food and repairs are modest design inferences from a caravan and its branch OOB. Do not create named characters. Outcomes and political pacts below are alternate history, not Riot canon or approved project history.

**Research boundary:** The requested Riot pages for the Freljord, *The Eye in the Abyss* and *Warmother* issue 1 were opened but supplied only a script shell to the reader. The wiki's Spirit page was blocked. Search-index excerpts are not a full reading. The wiki lists additional stories and comics; a source-by-source complete reading, the card text and any precise account of the attack remain outstanding. Consequently the lore phase is a sourced draft, not a claim of exhaustive research.

## Reference study

All eight supplied files were inventoried and sampled as reference code, not instructions. `erb_nf.txt` couples introductory focuses to events and conditional rewards; `enc_events.txt` offers opening choices; `enc_events_reformers.txt` contains long character-led branches; `enc_events_epilogue.txt` sequences triggered epilogue events with state-dependent effects; `enc_events_purists_llw.txt` is a short triggered shell. `targon_focus.txt` and `Targon_events.txt` similarly link an opening focus to a choice event. `testing_focus.txt` illustrates mutually exclusive branches and layout refresh. They are drafts or another mod's examples, not proof of working syntax or a demand to copy scale. Apply the narrative lesson—visible choice, later consequence and state-aware endings—while checking every implementation against this branch and installed engine documentation. Exhaustive review of the 11,409-line reformer reference was not performed.

## D–F. Proposed complete focus graph

All titles, numerical rewards, flags and institutions below are proposals for approval. Target: 27 focuses, most 35 days, with a small number of 70-day political commitments. Rewards are intentionally expressed as bounded effects rather than unvalidated numbers; implementation must calibrate against generic tree and existing spirits. Each arrow means prerequisite; alternatives are explicitly marked. Historical storytelling is an event or tooltip, never an invented player-selected rewriting of canon.

### Shared opening (7 focuses)

1. **Songs Carried South** — first stories and Anivia; modest stability.
2. **The Thread Between Camps** — Songs → document kinship through an invented camp gathering; political power.
3. **When the Snows Settle** — Thread → explain seasonal movement; small supply preparation.
4. **The Burden of the Road** — Snows → event presents threatened routes and stores; no fixed perpetrator.
5. **Call the Caravans Together** — Burden → select a winter priority; political power or stability, balanced rather than free large bonuses.
6. **Guard the Winter Camps** — Call → escort preparedness; small defensive army experience.
7. **A Road of Our Choosing** — Guard → unlock one of three mutually exclusive political directions; no automatic loss of sovereignty.

### Political directions (9 focuses, three per route)

- **Keep Our Own Counsel → Safe Passage by Agreement → The Road Remains Ours**: independent route. Request reciprocal passage or non-aggression where the recipient exists and is eligible; refusal preserves the independent route and grants a domestic alternative. Finale requires NTA independent and surviving.
- **Ask for Avarosan Shelter → Terms at the Hearth → Protection with a Voice**: request AVA protection; AVA must explicitly accept or refuse. On acceptance, player chooses a non-subject agreement or a documented subject arrangement only if mechanics support genuine autonomy. Refusal opens a self-reliance alternative. This proposal does not automatically annex NTA or create a new faction. AVA availability and response belong to the shared interface and need review with its existing tree.
- **Invite the Traveling Neighbors → A Compact of Open Roads → No Hearth Stands Alone**: invite one eligible independent nearby tribe, with an explicit recipient and right of refusal. Each acceptance creates a bilateral defensive or access arrangement using supported existing mechanics; if none accepts, the player can finish as independent with a small domestic reward. A faction or confederation is optional only if existing faction rules allow it; membership must not transfer land or absorb countries automatically.

The Winter's Claw is a real neighboring risk or negotiating partner, but a diplomacy offer is a conditional event/decision, not a fourth mandatory political route. No bargain asserts WIN will respect terms without a response. Frostguard religious submission and conquest are omitted: evidence for the opening relationship and player agency is insufficient, while worship of Anivia already gives the country a distinctive religious theme. Reconsider only with supported interface and author direction.

### Side branches (11 focuses; available after Call unless noted)

- **The Heart-Song Knots → Teach the Next Verse → The Stories We Keep**: preserve oral traditions, train traveling storytellers and hold a small festival. Reward stability/political power; no claim a written archive is canon.
- **Follow the Frost → A Place by the Fire → Repair the Traveling Carts**: seasonal passage, temporary winter hospitality and portable repair. Small supply/logistics and industry rewards, subject to the actual terrain and engine effect vocabulary; no invented permanent national infrastructure.
- **Food for the Next Crossing → Trade at the Hearths**: modest supplies and trade access. Resource grants and building slots must be validated against actual branch economy; no large factory windfall.
- **Eyes Along the Road → An Escort, Not an Army → Shelter the Scattered**: scout routes, improve the existing escort's defense, and provide recovery for displacement. Small recon/defense and stability rewards; no forced militarization or invented ancestral reconquest. The final focus also enables the survival epilogue when at peace and not capitulated.

Exactly 27 focuses: 7 shared, 9 political, 11 side. Side branches are not locked to any political choice, although effects requiring a foreign country are conditional. A true state capture or invasion does not teleport caravans or silently restore territory. No design requires every focus to finish before an ending.

## G. Endings and epilogues

A triggered event is proposed once per campaign when the selected political finale completes and NTA exists, is not capitulated, and is at peace. Defer while at war and reevaluate later; a missing recipient or refusal must have a reachable domestic outcome. If NTA is annexed, a country event cannot fire for a nonexistent tag; a separate surviving-recipient epilogue is **not yet designed**, and no annexation epilogue is promised. For an extant NTA, condition short passages on political choice, accepted terms, cultural preservation and loss/recovery of starting states. The text must say if protection was refused or a compact had no partners. At most one ending fires; no timed assumption about neighboring survival. Voluntary integration is deferred until a reliable handoff of player control, consent and a recipient-side epilogue is designed and approved.

## H–J. Phase status, acceptance and dependencies

| Phase | Deliverable / evidence | Acceptance criterion and status | Dependency or blocker |
|---|---|---|---|
| A | Selection and candidate table above; branch scripts and current owner records. | **Provisional pass**: one landed independent tag and no dedicated tree/assignment found within named search. | Verify effective playset and additional assignment records; native tree assignment. |
| B | Sources, timeline and research boundary above. | **Open**: resolve/attribute conflicting attack accounts, inspect listed stories/comics and card, read primary sources where available. | Source availability and chronology synthesis. |
| C | NTA start, WIN border, AVA/shared focus and uncertain FRO interface. | **Open**: trace actual NTA borders, access direction, influence/annexation and wars in the target build. | Concurrent country and shared-system designs. |
| D | Three introductory focuses above. | **Draft**: check each line against canon and 990 character decisions. | B. |
| E | Complete 27-node graph, exclusions, refusal fallbacks and non-annexing protection. | **Draft**: map every recipient, exact consent, unavailable/war/death/faction fallback and total costs. | C, existing shared systems and author approval. |
| F | Eleven culture, economy and defense focuses. | **Draft**: verify actual supported modifiers and bounded balance relative to generic tree. | Branch economy, selected DLC and native tests. |
| G | Conditional epilogue contract above. | **Open**: specify reliable deferred firing, reload behavior and whether/how an annexation ending is presented. | HOI4 implementation evidence and author direction. |
| H | This packet for review. | **Awaiting author approval** of direction and scope. Approval does not make the open evidence checks pass. | Author decision. |
| I | No production changes made. | Implement only after H and resolve open source/interface work without reopening unrelated accepted content. | Author approval, target checkout and shared ownership. |
| J | Source observations only; no native, save/reload, balance, AI or multiplayer test. | Validate tree selection, all paths, refusal, lost tags, war, saved/reloaded epilogues and multiplayer in the exact build. | Implemented approved build and project playtest procedure. |

### Follow-up when resumed

Complete B/C and epilogue conditions against the target branch; load `hoi4-character-lore` before proposing any role or status change for Nunu, Layka, Anivia or other characters. Preserve current access, `NTA_notai_musicians`, and shared `FRELJORD_embrace_notai` until their interactions are fully traced. Map AI selection and historical/default behavior explicitly. The project requires author permission before contacting another Codex chat; no messages were sent. Native launch evidence must follow the current project's playtest and user-control instructions. No art replacements or commits are authorized by this packet.
