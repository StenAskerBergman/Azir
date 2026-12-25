# Targon focus art and political beliefs

Use this guide alongside the [LoR artwork index](<Targon LoR Artwork References.md>) and [approval history](<Targon Completion Audit.md#58-focus-art-approvals>). Start each review by identifying who holds power, who faces the consequences and which choices remain open when the player sees the icon.

## Riot Prime canon

### The priesthood and the historical record

The Rakkor are mountain peoples. Solari devotion is a religious affiliation within that wider society. A clan shield or a mountain home alone says little about its owner's position on temple law. [Leona’s biography](https://universe.leagueoflegends.com/en_US/story/champion/leona/) places the Solari among the Rakkor and describes the discipline expected of their acolytes.

The priesthood teaches the supremacy of the sun and restricts what pupils can learn. Diana finds books with chapters ripped away and references to the moon missing. A hidden mural pairs warriors in gold and silver under the two celestial signs. It gives her evidence of a shared past and reason to reject the inevitability of conflict. It does not specify a constitution for Targon. [Diana’s biography](https://universe.leagueoflegends.com/en_US/story/champion/diana/) and [Night’s Work](https://universe.leagueoflegends.com/en_US/story/diana-color-story/) show her searching for knowledge, including traces of the past that moonlight reveals.

The contradiction has practical consequences. In [You Are the Weapon](https://universe.leagueoflegends.com/en_US/story/aphelios-color-story/), priests deny the moon’s place by day while the hunters the Lunari call the Burning Ones seek out moon worshippers at night. In [Aphelios’s biography](https://universe.leagueoflegends.com/en_US/story/champion/aphelios/), the appearance of the Marus Omegnum draws worshippers out of concealment. The Solari attack the gathering. These accounts establish persecution. They do not establish that Leona ordered the attack or that every Solari knew what the priests concealed.

### People with different reasons to act

**Leona** believes she protects her people. In [The Light Bringer](https://universe.leagueoflegends.com/en_US/story/leona-color-story/) she stands with the Ra-Horak against raiders. Her [biography](https://universe.leagueoflegends.com/en_US/story/champion/leona/) also commits her to maintaining Solari dominance and finding Diana to help her survive the power she carries. A shield can express sincere guardianship. Where temple power is at issue, show whose safety that shield secures and who stands outside it.

**Diana and Leona** loved one another. [Rise with Me](https://universe.leagueoflegends.com/en_US/story/rise-with-me/) gives both women a voice in that relationship. Their affection, their disagreement over authority and Diana’s discovery can coexist. Diana’s belief that the faiths need not remain enemies leaves room for reconciliation without guaranteeing it. Their love does not settle either community’s political choices.

**The Lunari** seek understanding through worship, reflection and discovery. Darkness also gives them cover. Coming together to worship, hiding a route, protecting a household and striking back are distinct acts. The gathering at the temple shows why visibility can be dangerous even during a sacred occasion. There is no basis here for assigning every worshipper a desire for war.

**Alune and Aphelios** act together from different places. Alune trains as a seer, finds paths, enters the temple and directs magic and weapons across the veil. Aphelios trains to defend the faithful and carries out dangerous missions. Noctum brings agonizing pain and takes his voice while it connects them. Alune bears separation in the spirit realm. Their resistance entails sacrifice and lethal force. A guiding light or a weapon crossing the veil can show her agency alongside his. See [the twins’ history](https://universe.leagueoflegends.com/en_US/story/champion/aphelios/) and [their account of a mission](https://universe.leagueoflegends.com/en_US/story/aphelios-color-story/).

## The author’s 990 starting point

The campaign opens shortly after Leona and Diana ascend. This timing belongs to the scenario. Treat the stories above as evidence of beliefs, experience and visual language. Do not silently schedule every story incident before the opening. Diana gives hidden believers reason to hope that their history can be recovered. Being discovered still puts them at risk. Neither public recognition nor a united resistance is assured.

Purist, Reformer, Mending and the Rakkor mandate are campaign routes. Keep Leona’s reform choices distinct from Taric and Soraka’s mediation. Avoid projecting a route’s final settlement onto a champion’s biography or treating the Rakkor as a third church.

## Live choices in Azir

### Enforce Solar Law

In the [focus tree](../common/national_focus/targon_focus.txt), `TAR_enforce_solar_law` follows Strengthen the Solari. It gives 10 percentage points of stability and calls [targon.10](../events/Targon_events.txt). The player decides how far Solari authority reaches into Lunari worship. Even an allowance to worship depends on the authority able to withdraw protection. The changes below are additional to the focus reward.

| Choice | Immediate effect | What remains to be decided |
|---|---|---|
| Grant limited tolerance (`targon.10.b`) | +5 points of stability. Records tolerance and the failed purge flag. | Worshippers may remain. Find the Heretics is bypassed. This does not confer equal standing. |
| Issue a bounded arrest mandate (`targon.10.c`) | +5 points of war support. Sets `TAR_arrest_mandate`. | Find the Heretics can open the 30-day warrant mission. No arrest has yet occurred. |
| Demand war (`targon.10.a`) | −10 points of stability, +15 points of war support and Zealous Crusaders. | Records a cause for the Eclipse council. The demand itself starts no war. |

### Divine Mandate

Later, `TAR_divine_mandate` turns priestly authority into the rule of government. It needs Crusade of Light or Find the Heretics, plus Daylight’s Spear or Leona’s Dawn. The government must be theocratic, with no active arrest warrant and at least one qualifying outcome (tolerance, a closed warrant, a withdrawn war demand or Solari victory).

It gives 5 points of stability, 50 political power and the [Divine Mandate spirit](../common/ideas/targon_ideas.txt) with +10% core attack and −10% resistance growth in occupied home states. [tar_unified.14](../events/TAR_unified_events.txt) announces the charter. The earlier focus determines enforcement. This one formalizes who rules. A decree, red wax and solar signet belong naturally here. A missing lunar illumination can suggest the history the authorities suppressed. The author’s concern is selective enforcement by those who previously disregarded the law. Authorship of a decree alone cannot convey that history.

## Proposed visual reading for Enforce Solar Law

**Brief for review only, 94 × 76 pixels.** The current fist implies force is already inevitable. The previous open-door proposal can look like a sanctuary publicly granted. Both readings give away a decision the player still holds.

1. Make a ceremonial, angular gold Solari sunburst the largest and brightest shape. Borrow the hard rays of [Morning Light](https://dd.b.pvp.net/7_12_0/set3/en_us/img/cards/03MT082-full.png) and the directional light of [Eye of the Ra-Horak](https://dd.b.pvp.net/7_12_0/set4/en_us/img/cards/04MT014-full.png).
2. Let a single sharp ray stop just short of a narrow recess in dark mountain rock. The distance left between light and shrine represents the outstanding question of jurisdiction. Preserve a visible strip of shadow at game size.
3. Keep a living silver crescent and faint blue glow inside the recess. The cool stone of [The Veiled Temple](https://dd.b.pvp.net/7_12_0/set3/en_us/img/cards/03MT219-full.png) is a palette reference. The concealed shrine is an original composition. The remaining light conveys hope after Diana’s ascent. Shadow shelters worshippers. Daylight risks exposing them.

Avoid broad illuminated steps, an open sanctuary, a barred gate, chains, scales, generic oppression symbols or a shattered moon. Each either erases the specific dispute or commits the player to a result. Reserve the signed charter for Divine Mandate. These are proposed readings, not canonical emblems or approved replacements.

## One-focus review

For every rejection, preserve the draft and record the author’s feedback separately from the reviewer’s diagnosis. Identify what worked, which reading conflicts with the live description, and one concrete change to test next. Record the native-size result and remaining risk before seeking approval.

Read the live focus, localisation, event options, national spirits and any later mission or bypass before selecting a symbol. Record the direct reward separately from conditional consequences. Check the [mission definitions](../common/decisions/TAR_unified_missions.txt) and [campaign localisation](../localisation/english/TAR_unified_l_english.yml) when a tooltip compresses several steps.

Show the unchanged original and one proposal at the actual DDS dimensions, then place the proposal in a labeled screenshot mockup at the same zoom as its neighbors. For Enforce Solar Law, retain Purify the Mountains on the left, Side with the Rakkor on the right and Strengthen the Solari above. First check whether the eye sees temple authority, then whether the moon survives in shadow. If the ray touches the shrine at native size, widen the gap. If the crescent disappears, strengthen its edge before increasing the surrounding glow.

Ask what outcome a player would predict without reading the label. Compare that prediction with every live option. Keep diagnostics separate from live art, preserve accepted neighbors and shared sprites, and record approval for the specific focus and version before installation. A screenshot mockup establishes composition only. Record native rendering separately.

## The Rakkor Crusade

[Live description](../localisation/english/_targon_l_english.yml) for `TAR_rakkor_crusade`

> The Rakkor, devoted to the Sun, lead a holy crusade to purge the Lunari heresy.

[Enforce Solar Law precedes this focus](../common/national_focus/targon_focus.txt). Completion grants **10 Army XP**. It does not resolve the conflict. The description expresses the crusaders’ religious position within the campaign.

| Draft | Author feedback | Reviewer diagnosis and next step |
|---|---|---|
| Lone warrior | Looked great but read as one fighter. | A single fighter obscured the collective campaign. Carry the crimson cloth and gold sun onto a war standard. |
| Combined banner | Visually appealing but missed the religious suppression in the description. | The intact, centered sun and crescent could read as unity. Keep the high crimson silhouette and separate the symbols onto standards in unequal positions. |
| Fallen standard | The author read superiority in the fallen flag and asked for a more ominous mood. | The height difference suggests the struggle is over. Move inside the sanctuary and show the danger approaching while the altar remains intact. |
| At the threshold | Three spears threatened one shrine but missed the scale and religious unity of a crusade. | The night hunt from [You Are the Weapon](https://universe.leagueoflegends.com/en_US/story/aphelios-color-story/) conveyed local danger. Repeat the same solar insignia across three marching standards to show a collective purpose. |

**Two proposals for review.** At 94 × 77 the three crimson standards retain three distinct gold suns, with the center raised above the others. The marching column uses a winding trail and diminishing ranks to show the size of the force. The lead standard and switchback remain clear, while distant soldiers merge into points of light. Neither proposal has been approved.

**Marching column B2 feedback.** The author liked B’s warm daylight, palette and execution and requested a change of composition and pose only. B2’s night setting and torches missed that request. B3 returns to B’s daylight and moves the standard bearer to the right, stepping uphill in profile. The ranks recede along the left switchback. At 94 × 77 the diagonal march reads clearly, though the distant ranks blend into the trail. Preview only.

**B3 feedback and new viewpoints.** The author disliked the uphill side view. Our diagnosis is that repeated strides and shield angles made the formation look copied. Three daylight studies vary the gestures and camera. A shows a staggered vanguard cresting the ridge. B follows the turn from above, though the ranks read as one winding file at native size. C looks over the cloaks toward the departing column. The pointing arm and banner frame the trail. All three are previews.

**C equipment critique.** The author liked the rear view and poses but found the soldiers looked like generic medieval knights. The full capes, pointed helmets and heavy plate obscured their identity. The revised C uses Riot’s *Ra’Horak*, *Arms of the Ra’Horak* and *The Rakkor* as equipment references. Keep the exposed upper backs, diagonal wine sashes, single swept shoulder guards, gold cloth panels, crown rays, oval shields and slender spears. At 94 × 77 the gold panels and standard remain clear. The helmet rays and distant equipment are easier to judge enlarged. Preview only.

**C role variation.** The author rejected identical troops. Repeating one kit obscured who leads. The new study keeps C’s valley and uses [Rahvun](https://dd.b.pvp.net/7_12_0/set3/en_us/img/cards/03MT026-full.png) and the infantry moodboard’s *Rahvun complete v4*, *Spearman complete* and *05 - The crossing*. The left spearman carries the tall shield with a circular opening. The commander alone wears a sweeping cloak and directs the march with his spear. The lighter standard bearer retains the bare shoulder and diagonal sash. At 94 × 77 the three roles separate, though the spear blends into the distant trail. Preview only.
