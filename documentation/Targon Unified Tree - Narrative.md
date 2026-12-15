# Targon unified focus tree narrative

Design proposal for author review · 990 Runeterra adaptation

> **Status, 8 December 2026:** this document describes the 62/77-ID unified proposal (built once as commit `fd8ba0b`). The live tree is the 55-focus completion of the October hybrid; see [Targon Completion Audit](<Targon Completion Audit.md>) §5 for what was kept, recovered or deferred.

Leona opens the campaign at the head of a Solari government that relies on Rakkor villages for soldiers, supplies and consent. Lunari families survived persecution and can now make claims of their own. The shared mountain gives all three constituencies something to defend. Rakkor is the wider society. Both a devout Solari veteran and a Lunari sanctuary keeper can answer to the same village council. Celestial office and civil authority are different claims. Leona's relationship with Diana creates room for an invitation and makes a broken promise personal. It gives neither of them a predetermined political program.

The following scenes, targets and numeric effects are proposed campaign design unless identified as existing. A promise names its beneficiary, the required action, its deadline and the consequence of breaking it. The player sees those terms in the event and while the promise is active. Balance of power measures Solari against Lunari influence. Village consent is recorded through specific confirmed pledges and supplies the Rakkor outcome gates.

## The common prologue

### Our Past · `TAR_our_past` → `targon.1`

At the first winter muster of the campaign, a village delegate brings a levy roll to the Solari authorities. Iula remembers how communities shared provisions along the passes. Rahvun recalls what temple guards did to keep them open. Leona hears that some of the dead went unrecorded because their households worshipped the moon. The scene introduces common Rakkor origins through the mountain's settlements, duties and memory of survival. The appearance of the two faiths and their subsequent relationship belong in the next scene.

| Choice | Immediate effect | Later consequence |
| --- | --- | --- |
| Organize the temple rolls | +50 political power, matching the live option | Rahvun can offer access to the levy rolls in exchange for a lawful guard commission. Leona gains no purity trait here. |
| Put village testimony on record | +5 percentage points stability, matching the live option | Opens a named village witness in the Rakkor consent hearing. |
| Review the mountain defenses | +25 army experience, matching the live option | Opens a regular-army witness and a supervised garrison option during Eclipse preparation. |
| Convene the pass captains | +20 command power, matching the live option | Opens a local-muster witness and the option to put a pass company under village oversight. |

The four choices identify whose testimony is available in a later hearing. Every candidate and political entry remains obtainable. Preserve Our Past as the existing opening for Rakkor Tenacity.

**Opening repair tracked 4 December 2026.** The live `targon.1.a` option still grants `TAR_purists` to the current leader alongside 50 political power. Remove only the early trait grant and its comment after implementation ownership or phase approval is confirmed. Preserve all opening rewards, Our Origins, Summit, Rakkor Tenacity and Leona’s Purity commitment grant in `TAR_unified_events.txt`. At the existing Targon milestone, compare a fresh 990 run before and after the opening choice, then take Leona’s Purity commitment. Expect 50 political power at the opening, no Purity trait from that choice, and the trait on commitment.

### Our Origins · `TAR_our_origins` → `targon.3`

A temple archivist produces records suggesting that sun and moon were once honored on the same mountain. A Lunari household submits testimony about the loss of a place of worship. Rahvun questions whether an old record authorizes a current rite. Leona must decide what Targon's institutions will admit in public. The scene uses Runeterra Prime's persecuted faiths as its footing and treats the hearing and surviving records as 990 campaign material.

| Choice | Immediate effect | Later consequence |
| --- | --- | --- |
| Admit the testimony | +5 percentage points stability and +25 political power, matching the live option. Apply the temporary tolerance policy. | Enables a public Lunari delegation and reduces the first cost of a protected audience to zero. |
| Publish the condemnation | −5 percentage points stability, +50 political power and +10 percentage points war support, matching the live option. Apply the temporary purist policy. | Gives Rahvun a public case. A later peaceful route must rescind the decree before it can deliver sanctuary. |
| Seal the record until the Summit sits | +10 political power as the proposed third option | Keeps the hearing private. Either acknowledgement or condemnation must be made at commitment before ministers can act on it. |

Expire the temporary policy spirit at Give Your Word and retain the public record until revised. Move the arrest question represented by `targon.10` to Purity's later enforcement sequence. The live event currently follows condemnation and declares success or failure immediately. The proposed sequence lets player actions determine whether an arrest warrant succeeds, expires or is recalled.

### The Summit Decides · `TAR_our_leader` → `targon.20`

Leona chairs the first hearing. Rahvun presents the temple mandate, Atreus brings demands from pass captains, and Taric offers protection for any delegation that can reach the meeting. Soraka sends a report from the injured. A sealed Lunari message establishes Diana's potential claim. Her physical absence and possible return are part of the 990 premise even though `TAR_diana` is recruited in the game files. The Summit names who may negotiate a mandate. The commitment event records policy after the player has had a chance to hear the offer.

| Candidate or commission | Immediate proposed effect | Later gate |
| --- | --- | --- |
| Leona remains in office | +10 political power. Retain her current government. | Purity, Reform or a Mending commission. Any purity trait follows an actual pledge. |
| Rahvun receives the temple mandate | +10 percentage points war support. Make him the proposed incoming ruler at commitment. | Purity. His captains can offer disciplined compliance or press for harsher enforcement. |
| Issue Diana a safe-conduct summons | −25 political power. Reserve the Lunari mandate and open the return scene. | Lunari once she accepts and arrives. If she refuses or the summons fails, reopen the commission choice so the campaign can proceed. |
| Atreus receives the captains' mandate | +10 command power. Reserve the civil authority question for commitment. | Rakkor sovereignty. Atreus may instead serve in a limited role on other paths where his terms are kept. |
| Appoint Taric as protector and hear Soraka | +5 percentage points stability. Establish their relief commission. | Mending. Keep the commission's authority provisional until the safe-conduct test. |

The live `targon.20` promotes candidates immediately and calls `targon.9` for Leona or Rahvun and `TAR_reformers.1` for Pantheon or Taric. This proposal moves definitive policy into **Give Your Word**. Leona may hear both Solari offers before committing. When selecting another commission, the Summit hearing stands in place of an immediate ideological switch. The provisional ruler, standing state leader and final settlement should agree in the UI.

### Give Your Word

Open one commitment event after the Summit. Show each eligible offer's named backers, its first obligation and what can cause a crisis. Keep the historic route IDs `TAR_purity`, `TAR_reform` and `TAR_rejectors`. `TAR_pantheon_demands` and `TAR_path_of_mending` are proposed uses of draft IDs. The player selects one entry through this event, then completes that campaign's opening focus. Selecting a ruler's commission alone confers no completed promise or route reward. The Reform audience confirms the precise worship and prisoner terms when One Sky, Two Lights completes. Start its deadlines at that audience.

**Historical scenes proposed for review.** Our Origins has three beats. First, Leona and Diana's shared upbringing and the religious dispute give the archival record a human context. Second, the scene recalls their already completed Ascensions and separation before 990, following the Scope Map premise. Third, the hearing records what the new government publicly recognizes. All choices retell the same past. The player can supply or withhold testimony and protection in the present. The exact ordering of other events around 990, including the attack on Marus Omegnum and Atreus's return, still requires approval. If a beat falls after the opening in that chronology, show it in its campaign scene rather than previewing it as established history.

## 1. The Unclouded Sun · `TAR_purity`

**Opening.** Leona may accept that Solari authority requires coercion. Rahvun sees enforcement as proof that the priests can govern. `TAR_remember_summit` brings public sermons, priestly authority and temple guards into the open. Show a Sunforger whose contracts depend on order and a village captain who fears soldiers being deployed against kin.

**Enforcement and choice.** For the first warrant, name an armed organizer suspected of resupplying a sanctuary raid's defenders. Start a 30-day deadline and disclose the intelligence cost, witness requirements and risk. A targeted inquiry costs 25 political power and can secure surrender with village testimony or lead to a supervised arrest. A broad sweep grants +10 percentage points war support, costs −5 percentage points stability and gives the underground evidence for recruiting. Recalling the warrant costs 25 political power and obliges temple captains to stand down. If the deadline expires without an arrest, negotiated surrender or recall, Rahvun calls for a crusade and the exposed sanctuary mobilizes. That failure is the route's Eclipse pressure. Use `targon.10` as the legacy scene reference and retain the draft material behind `TAR_find_the_heretics`, `TAR_daylights_crusade` and `TAR_leonas_dawn` as possible chapters or outcomes.

**Resolution.** Firm control can satisfy hardliners and permit a coercive peace. Recalling the warrant requires a Solari stand-down and a credible sanctuary guarantee before peaceful rebuilding. Rahvun may govern if his commission and officers hold. Leona can retain command if the captains honor her terms. After Eclipse, a Solari victory opens the Solari institutional settlement. Reconciliation requires both sides' standing and an explicit repeal of coercive decrees. Represent the effects of exclusion on families and recruitment in the version eligible for the Purge the Lunari settlement.

## 2. One Sky, Two Lights · `TAR_reform`

**Opening.** Leona uses her position to offer legal worship and take testimony from Lunari families with relatives held by the Solari. Rahvun and temple custodians argue that opening the temples weakens their authority and that releases threaten their guards. Diana needs safe return and evidence that the government's promises matter. The proposal places Aid the Moon's Faithful (`TAR_help_our_allies`) under the Lunari hearing, while Reform delivers protected worship and prisoner release through its own focuses. The live `targon.12` is a triggered-only compromise template without the fulfillment mechanism.

**Promises.** On 27 November, Sten confirmed three choices for Leona to address Lunari families. The suggested placement is the completion of One Sky, Two Lights.

| Offer | Proposed fulfillment |
| --- | --- |
| Promise safe worship, then promise to free Lunari prisoners | Complete both Open the Temples and Free the Prisoners. |
| Promise safe worship only | Complete Open the Temples. |
| Promise prisoner release only | Complete Free the Prisoners. |

Open the Temples lifts prohibition and allows the first protected rite. Free the Prisoners releases Lunari held for faith or association, confirmed by families receiving the first released prisoners. Proposed breach handling gives each promise 90 days from the hearing. A 30-day warning identifies the unfinished focus and outstanding action. A missed deadline records a breach and applies −5 percentage points stability and −5 percentage points war support once per pledge. One missed deadline gives a single 30-day cure period to complete the outstanding action. At the end of the cure period, any unfulfilled pledge sends the case to Eclipse. Deliberately reversing a fulfilled pledge records its breach immediately and starts the same 30-day cure.

Atreus can spend 25 political power to carry terms to Diana. Initial reports establish that she sought support away from the mountain. If his route is blocked, he can return with her testimony by proxy or pay another 25 political power for a further audience. The authored encounter with Xerath can be a later optional event subject to location and Shurima state. Diana accepts a Reform delegation when all promises Leona actually made have been delivered and safe conduct stands. While promised terms are outstanding she can return independently and withhold support. A failed invitation lets her return as a Rejector. Cygnus remains a possible representative whose acceptance depends on the same protections and his response to the actual offer. `targon.13` is a legacy anchor for Diana's public response.

**Resolution.** Honor the Accord requires all chosen promises fulfilled and voluntary acceptance from at least one recognized Lunari delegate and one Solari institutional delegate. The optional Road to Diana provides another way to gain Lunari acceptance. This delivers stable authority without a civil-war victory reward. If the bargain collapses, the player chooses the eligible faction to follow under the shared Eclipse rules. A restored coalition can reconcile if it has kept its guarantees. A claimant with coercive authority can entrench a faith instead. The older concept of a Lunari takeover within a victorious coalition remains deferred.

## 3. Return of the Lunari · `TAR_rejectors`

**Opening.** In Remember Us (`TAR_remember_us`), Alune reads names preserved in hiding. Aphelios escorts witnesses and leaves the political offer to their delegates. Recovering the path to Marus Omegnum and the attack on its defenders explain the underground network. Diana returns to organized communities under Cygnus, confronting the aftermath of Lyra's persecution. A Moonlit delegation can seek recognized sanctuaries or set a deadline for the surrender of Solari command.

**Defectors and village support.** Keep the existing shelter/exile verdict and give it a stated consequence. Sheltered defectors sign a 30-day pledge of protection and accept review of individual conduct before receiving active command. Exile removes the recruits and makes the sanctuary easier to defend politically inside the movement. The proposed honest route opens a Solari civilian witness after protection is honored. A limited deception option can temporarily add defecting officers, with a public exposure event removing those officers and triggering a −10 percentage point stability penalty. Reserve the authored expanded deception system, wartime faction breakaways and second civil war for later review. The draft `TAR_into_the_shadows`, `TAR_aphelios_silent_assault` and `TAR_pantheon_lies` supply scene material for hiding, resistance and internal criticism.

**Resolution.** Protected worship, the defector verdict and a binding Solari stand-down permit a peaceful change of power through Recognize the Moon. If the Solari remain organized and refuse the terms, the Lunari can try mediation, remain in opposition, or convene Eclipse. `TAR_eclipse.1` already offers fighting as Diana or Rahvun and an optional village rally. Victory brings the question from Change of Hearts into the settlement scene. Reconcile Sun and Moon and Let the Moon Govern carry the two answers. Accountability is directed at named officials and documented conduct. Review harsher judicial or punishment options separately.

## 4. Pantheon's Demands · `TAR_pantheon_demands`

**Opening.** Atreus does not speak for the fallen Aspect's right to rule. He argues that villages owe duties to their neighbors and must have authority over their musters. Iula brings testimony from households that provided fighters to rival priesthoods. Village commanders want supply and paid service. Rahvun wants to retain the temple's levy and Diana wants guarantees that decentralization will protect minority worship.

**Mustering test.** Atreus asks both shrines for a handover of levy rolls and pass stations. Choose Pantheon's Warning to offer a limited temple guard and a 30-day negotiation window, or Pantheon's Threat to set a 30-day ultimatum. The two focuses are exclusive. Spend 25 political power to convene the first village assembly. Winning two distinct village pledges and putting one pass company under civilian oversight establishes a popular mandate. Promise to keep the shrines' worship unmolested and enforce it when a captain proposes seizure of a temple or a sanctuary. Acceptance reaches Rakkor Sovereignty. Refusal can open Split Summits, followed by Rise of Pantheon if the clans grant their mandate. A refusal to demobilize coupled with a forced occupation or attempted seizure supplies an Eclipse cause. Restoring a disputed guard post and reopening the handover can still reach sovereignty peacefully.

**Resolution.** A peaceful transfer opens Rebuild Targon and Entrust the Mountain to the Tribes. Eclipse can open Rakkor command only if enough villages have pledged and the shared design supports that claimant. A defeated civil mandate is represented by the loss of muster control and a narrower eligible settlement. Keep Fall of Pantheon deferred until the successor and consequences are defined.

## 5. Path of Mending · `TAR_path_of_mending`

**Opening.** Taric protects a relief convoy and Soraka treats wounded from rival communities. Two settlements ask for security along one route before any national settlement. Leona may support the effort while keeping the Summit in office. This route tests whether an authority grounded in shared service can earn a wider mandate. The draft arc runs from `TAR_healers_of_targon` through `TAR_rakkor_mediation`, `TAR_tarics_shield` and `TAR_sorakas_gift`.

**Protection test.** Approve a 30-day neutral relief corridor for 25 political power. Appoint mixed escorts and publish equal access to treatment and shrine refuge. Complete two deliveries and seat one witness from each faith at the mediation. Delaying the mission preserves supplies but risks one village withdrawing its pledge. If a party violates safe conduct, make the breach public and give it 15 days to release detainees or offer a supervised replacement escort. If authorities repudiate the agreement while the offending force continues mobilizing, forward pressure to Eclipse. Reopening the corridor with an accepted escort and returned detainees restores the peaceful option.

**Resolution.** Protecting the corridor and restoring the mediation allow Celestial Alliance, the draft name for the pact that binds the protectors and clans to neutral relief. Balance Restored then enters Rebuild Targon. Relief may continue under a shared charter, or villages can take administration with protection for both faiths. If fighting starts, Taric and Soraka remain associated with civilian protection. A claimant only receives Mending's legitimacy at reconstruction if it kept the relief guarantees. The separate hidden celestial intervention remains deferred.

## One Eclipse and one reconstruction

Collect causes from the route tests in a shared crisis decision. Display the specific treaty breach, failed arrest, armed uprising, forced muster or repudiated corridor alongside the current commanders and observable village pledges. With a remedy available, retain an adjourn option and show the steps that can prevent war. Provide a preparation choice that spends 30 days rallying pledged villages. During preparation, disclose what Rakkor support does to the force split. If remedy fails or the player commits to fighting, use one crisis start and one winner handler. Existing `TAR_can_begin_eclipse` requires independent TAR, peace, the capital and another owned and controlled core, both incumbent commanders, Remember Us and rebuilding still open. Generalizing origin eligibility and commanders is a proposal. Keep one validated split, one player command decision and one settlement result. Current Diana/Rahvun war is the implementation reference.

All five paths reach **Rebuild Targon** (`TAR_victory_speech`) through peaceful resolution or registered victory. A peaceful route resolves its specific commitments and retains its undamaged economy. A victory route restores political and economic functions lost to fighting before it gains a permanent charter. Reconciliation, Solari authority, Lunari authority and tribal administration depend on the actual mandate and guarantees still in force. Existing Sunward, Moonlit and Rakkor charter terms belong under the appropriate eligible settlements.

### Council choices for review

| Cause recorded | How the player can resolve it peacefully | When fighting becomes available |
| --- | --- | --- |
| Deliberate tolerance | Enforce Solar Law records that worshippers can remain. The temple accepts a stand-down. | A later repudiation requires a fresh qualifying cause. |
| Arrest mandate completed | A supervised arrest or negotiated surrender closes the warrant. The player may also recall it and obtain a stand-down. | Expiry with no resolution records a failed arrest and opens a warning. The warning still allows negotiated withdrawal. |
| Reform pledge breached | The cure completes or restores the promised protection or release. If the pledge is fulfilled but a delegate refuses ratification, reopen talks, try a substitute delegate, or offer supervised guarantees. | A breach left outstanding at cure expiry qualifies. Opposition can force the crisis if it has a fieldable claimant and refuses adjournment. An unratified accord alone remains a political impasse. |
| Lunari political challenge | Clan recognition and a Solari stand-down secure Recognize the Moon. The player can adjourn an open council to pursue those terms. | Shadow Uprising qualifies the Rejector mandate to convene. The player can proceed with the existing Diana/Rahvun side choice or seek additional Rakkor support. |
| Rakkor ultimatum or repudiated relief corridor | Return control of a disputed post or restore safe conduct and reopen talks. | Escalation needs an armed claimant and an attempted seizure, continued mobilization or explicit demand for war as appropriate to the route. |
| Deliberate war demand | Withdraw the demand before launch if the opponent accepts. A failed withdrawal can leave the crisis open. | The council gives the player a separate confirmation. The original government, opposing command, and pledged forces are shown before the choice. |

The council requires independent TAR, a controlled eligible capital and another controlled owned core, two available opposing commands, no active external war, and a still-open domestic resolution. If the split is temporarily ineligible, the crisis remains visible with the reason and any remedy. The current Diana/Rahvun split is the first supported pairing. Proposed additional pairings are Leona or Rahvun against an available Diana-led opposition, and Atreus against the organized command that rejects the clans if Rakkor muster consent has been recorded. In a Mending crisis, the player follows an eligible armed claimant and the healers retain their civilian role. A missing commander keeps the split unavailable and leaves mediation or stand-down reachable. Cygnus as a rival national commander remains a separate decision. The 30-day optional rally uses the existing 35% to 50% Lunari-share precedent for Diana/Rahvun. Other splits require their own force allocation review.

The council launches war once. The Eclipse War focus records the launch and can still be recognized if the battle ends before the player completes the focus. The War Is Over then acknowledges the result once, using the same result for reconstruction. If the council adjourns or a cure succeeds, the peaceful branch resumes and the war card stays closed. Peaceful reconstruction locks this domestic crisis. During war only in-war focuses are eligible. The winner gets settlement access based on actual allegiance and commitments. Each legal outcome must have a settlement available even if its charter's Balance of Power threshold is still unmet.

### What Targon does afterward

- **Solari:** a peaceful government can exercise the Sunward Charter and offer Ra’Horak escorts where its settlement permits. A Solari war victor can rebuild, rearm and pursue Crusade of Light against a defined external objective if approved. A partner's refusal must have its own visible result before any further escalation.
- **Reform:** reconstruction funds the Workshops of the Mountain, then Beyond the Passes asks a neighboring partner for transit or mutual protection. Acceptance opens cooperation. Refusal leaves rebuilding intact and the partner independent.
- **Lunari:** a peaceful transfer or victory can put the Lunari councils in government or reconcile both faiths. The Moonlit Compact extends research, refuge and a conditional diplomatic offer. If Shurima petitions for the Moonstone while Diana is eligible, TAR can still answer on its own terms.
- **Rakkor:** the tribes rebuild and the Oath of the Ranges offers mountain companies and joint pass drills. Clan representatives retain local oversight.
- **Mending:** reconciliation opens pilgrimage and the government can keep neutral relief and pursue the Oath where eligible. The final report shows which villages kept their corridors open and whether both faiths could use them.
- **Closing report:** The Other Side of the Mountain reflects the government's actual record, including recognised worship, arrests or releases, honored or broken guarantees, and the treatment of defectors. It remains reachable after any eligible settlement even if the player declines every charter and foreign commitment.

Keep a negotiated divided mountain, competing governments, the expanded defector intrigue, second war, celestial judgment and liberation, cosmic weapons and Darkin or Void campaigns hidden from this proposal's playable tree until their own prerequisites and outcomes are approved. The one-war proposal still preserves scene space for their later development.

## How the ENC reference maps to Targon

The supplied copies of `targon_focus.txt`, `testing_focus.txt`, and `Targon_events.txt` match the live and archived files byte for byte. The focus inventory and graph use those same definitions. The ENC files clarify when to present political choices and when to show their consequences.

| What the ENC scripts do | What the Targon proposal takes from it |
| --- | --- |
| *Our Escape → Our Choice → Our President* calls `enc.1`, `enc.3`, and `enc.9`. The opening establishes circumstances, political direction, and leadership. | Use the same sequence of jobs for *Our Past → Our Origins → Our Leader*. Give Your Word then states what the chosen mandate expects. |
| *Reach the Centrists* calls `enc_reformers.26`. Subsequent hearings can follow different event sequences based on prior answers. Later focuses check the specific promise and show a consequence if the player honors or breaches it. | Leona's formal three-offer hearing belongs at *One Sky, Two Lights*. A pledge names its beneficiary and displays the action that fulfills it. Completing the act visibly records fulfillment and makes the beneficiary eligible to endorse *Honor the Accord*. A breach shows who withdraws support and what the player can do during the proposed cure period. |
| `enc.2` offers several concessions or delays before exposing the crisis to the NCR. `enc.41` then gives the other side a response. In this example, its AI always chooses immediate war. | Give Targon two distinct moments. First show the warrant, pledge or incident that brought the crisis to the council, along with available remedies. Then show what the opposition accepts or refuses before the split. Targon's AI should be able to honor a stand-down where the route has earned one. |
| The provided `enc_events_epilogue.2–7` chain reads flags for earlier policy decisions and shows their effects through successive scenes. The supplied files leave its first dispatch unconfirmed. | *The Other Side of the Mountain* is Targon's proposed dispatch after an eligible settlement. It reports worship, custody, allegiance and defector treatment from the campaign record. It can show that a pledge was honored, broken and repaired, or still broken when the government settled. |

The supplied Purist ENC file contains one event with a single acknowledgment and no scripted consequences. The Targon arrest objective, remedies and deadlines still come from the Targon design and the proposals above.

**Example for review.** Leona promises safe worship and prisoner release. A protected rite earns a visible endorsement from the Lunari witnesses, while the prisoner pledge remains open. If the deadline for release expires, the next event names the families still waiting, identifies what would restore their support and starts the proposed cure period. Delivering the release in time keeps ratification open. If the cure expires and an eligible opposition refuses to stand down, the Eclipse council uses that breach as its cause. Either way, the final report can show the late release or the broken pledge alongside the outcome.

## Sources

- [Author's Targon lore notes](<C:/Users/stena/Documents/hoi4 TARGON LORE.txt>)
- [November 24 Targon handoff](<C:/Users/stena/Documents/ChatGPT/Coding Hoi4 - Shurima/Targon HOI4 conversation handoff 2026-11-24.md>)
- [Live Targon events](../events/Targon_events.txt) · [Live tree](../common/national_focus/targon_focus.txt) · [Live Eclipse trigger](../common/scripted_triggers/TAR_eclipse.txt)
- [Targon focus draft](focus_drafts/testing_focus.txt) · [Local lore index](Lore/Targon/README.md)
- [ENC focus tree](<focus_drafts/ENC Example/Events/erb_nf.txt>) · [Opening and crisis events](<focus_drafts/ENC Example/Events/enc_events.txt>) · [Reformer hearings](<focus_drafts/ENC Example/Events/enc_events_reformers.txt>) · [Purist sample](<focus_drafts/ENC Example/Events/enc_events_purists_llw.txt>) · [Epilogue scenes](<focus_drafts/ENC Example/Events/enc_events_epilogue.txt>)
