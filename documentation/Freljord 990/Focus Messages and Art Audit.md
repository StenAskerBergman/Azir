# Freljord 990 · What each focus should say

12 December 2026 · Azir local checkout `c93be93` · Design and static audit · 125 focuses · 34 installed Avarosan icons and 9 other previews

[**Avarosa · 34**](#ava) · [**Winter’s Claw · 32**](#win) · [**Frostguard · 31**](#fro) · [**Ursine · 28**](#urs) · [Reading map](#sources)

The four opening sequences should answer four different questions. **Who can become family? Who eats first? Who must know? What remains human?** Keep the viewer close enough to see the person affected. A full grain sack says little until a family makes room for a stranger. A trophy Cauldron would tell the wrong story when another player still has the right to refuse.

The numbered rows follow the order of the four current files. Branch headings are editorial. Each row gives the image I would show, the thought the player should take away and the main outcome they can count on. All 34 Avarosan rows describe the [complete preview set](<E:/Local Repo/Runeterra-diagnostics/Freljord 125/Avarosa complete/Avarosa.html>). The opening three retain version 2. Other countries’ first three rows describe their previews. Other images are directions only. PP means political power. XP means army experience unless qualified. Stability and war support changes are percentage points. The route column lists direct prerequisites by row number. **+** requires both groups, **/** allows either. The linked name opens the script. Earlier choices can further restrict a branch.

## Findings to resolve before more art

1. **Who actually made peace?** In [the Avarosan events](../../events/AVA_freljord_events.txt), `ava_freljord.10` sets `AVA_route_peace` on sending terms or lacking a counterpart. Refusal in .50 or expiry in .59 adds `AVA_peace_refused` without clearing that route. Both mutually exclusive follow-ups can therefore qualify after refusal. [WIN](../../events/WIN_freljord_events.txt) similarly sets `WIN_route_peace` at the initiative in `win_freljord.8`. Neither peace focus requires acceptance. Each side’s .53 follow-up checks the other still exists and is at peace after 180 days. The two initiatives use separate flags. A picture of two signatures belongs at acceptance. Keep the focus on the political risk at home.
2. **How far does the compact extend?** Row 7 permits submission after Iron Justice despite its title. The council intent bars row 8, but subordination still qualifies for federation. The [ratification decision](../../common/decisions/FRE_freljord_decisions.txt) costs 75 PP and after 120 days cores a random eligible owned non-core. Row 34 requires neither ratification nor a willing neighbour. Decide whether the ending means a model of government or an accomplished union before depicting a united map.
3. **Which choices paid for survival?** Row 40 always sets preparation on the ordinary path to 41, leaving the unprepared hunt penalty outside that path. Row 44 shares a parent with 43 and can finish before the expedition. Relief or successful borrowing must already be recorded for the better reward. Row 65 needs only the Winter Council. Without the policy set by row 49, it gives the same 5% war support as raiding and can still honour the restraint pledge. Compare an early 65 with 49 → defend → 65. Row 50 separately checks Noxus, adjacency and faction membership, without checking the raid policy.
4. **Who is protecting Nunu?** Rows 27–28 and 89–93 can tell independent versions. The AVA protection, FRO sanctuary, pursuit and release global flags have writers but no coordinating reader in the checked focus and event scripts. Even the missing-travellers answer at `fro_freljord.7` leaves row 90 available. Keep the travellers moving. Never depict a transfer of custody. The pursuit route gives the larger tangible seal reward for eventually releasing him.
5. **How much defence is shared?** [Frostguard .10 and .100](../../events/FRO_freljord_events.txt) separate reinforcing the seal from inviting eligible AVA, WIN and URS. Acceptance records goodwill and a flag. Row 96 checks the absence of the ascendant route and requires the reserve, with no acceptance test. Its effect is domestic. The [seal](../../common/scripted_effects/FRE_freljord_effects.txt) enters crisis below 25 and clears above 39. The harvest pair costs 15 points in total. Starting at 60, that pair alone cannot trigger the crisis. Show cumulative strain.
6. **Did the Bear answer?** Rows 108–111 can finish without any WIN request. `WIN_winter.30` handles the river offer. `WIN_winter.20` and `URS_winter.1` handle approaches to the relic. Successful return in `WIN_winter.25` gives WIN 180 days of relief and .26 records the loan for URS. Row 111 can satisfy restraint even if nobody asked. Row 112’s title promises Udyr’s warning while [urs_freljord.6](../../events/URS_freljord_events.txt) actually decides Aurora’s access. Row 120 gives PP and XP. The 60-day storm rite belongs to row 104. Row 124’s negotiated frontier option has no foreign reply.
7. **What to keep visible.** Before the Avarosan installation, all four trees reused the same National Unity clasp across three consecutive steps. It collapses memory, choice and duty into one gesture. Across the original 125 focuses there were 12 generic sprite keys, all with texture candidates. One key, `GFX_goal_generic_propaganda`, has competing paths in [goals.gfx](../../interface/goals.gfx#L531), [custom icons](../../interface/focus-generic_customicons.gfx#L900) and [shine](../../interface/focus-generic_customicons_with_shine.gfx#L953). Verify the five affected Frostguard icons visually before judging them. Shared art elsewhere remains in place.

## Scope and evidence

The [990 bookmark](../../common/bookmarks/990.txt) and current histories give the four starts below. Each dedicated selector adds 10 for its original tag against the [empty fallback’s 5](../../common/national_focus/freljord_no_generic_focus.txt). The launcher file listed Runeterra, Quarior, Azir and Runeterra Radio. The separate Workshop Freljord and proposed longer trees are outside this count. The [regional notes](README.md) include older branch assumptions. The [v2 plan](v2%20Handoff%20Implementation%20Plan.md) and [production brief](<E:/Downloads/Freljord_990_Complete_Production_Handoff_v2.md>) inform intent. Current [English titles](../../localisation/english/focus_FRE_freljord_l_english.yml), [events](../../localisation/english/FRE_freljord_events_l_english.yml), [spirits](../../common/ideas/FRE_freljord_route_ideas.txt), [categories](../../common/decisions/categories/FRE_freljord_categories.txt) and scripts determine the payoff.

Static checks covered names, descriptions, graph references, cycles, direct event targets against 97 regional event definitions, and sprite candidates. Event weights describe preferences. Historical mode suppresses several alternatives, including iron justice, the spiritbound and peace routes, ice harvesting and the Bear’s balance path. No campaign, save, multiplayer or engine art test was run. No gameplay or live art change is implied by these recommendations.


<a id="ava"></a>
## Avarosa · The cost of calling someone kin

Capital 250 · Ashe, Tryndamere, Braum and Gragas are already recruited. [National art chat](codex://threads/01a2162f-df95-7da1-904f-d5bb3c0b4bb4)

[Ashe’s biography](https://universe.leagueoflegends.com/en_US/story/champion/ashe/) makes the bow a political burden. She has reason to doubt the prophecy others need her to embody. In [The Harder Path](https://universe.leagueoflegends.com/en_US/story/ashe-color-story/) Hildhur stands within reach of vengeance. Returning her axe makes a former enemy family, yet Ashe walks away grieving. That private moment should govern the whole tree. The 990 summit adapts the dilemma. Its name, voting rules and alternative punishment are campaign choices. The toughest question for the federation is whether the next clan can keep its own name.

**Pledge payoffs** · Hearth 10 · Council 11 · Provision 17 · Defence 23. The militia and Bloodsworn converge at 23. The forge is optional. The broken oath waits for government, stores, defence and the travellers.


### Avarosan art direction · 12 December 2026

**Author correction.** Ashe’s bow is True Ice. Withdraw the gold-brown draft of *The Heir of Avarosa* from consideration. For every AVA illustration, identify the particular source scene, person or custom, check the material against a primary visual reference when available, and compare the symbol to the actual reward at native size. If the image could move unchanged to any northern tribe, revisit the source. Keep artistic interpretations distinct from established heraldry. The three opening 94 × 86 previews reuse the supplied crest as a visual motif. Its placement on the mantle, sail and bowl is an artistic interpretation. The [Avarosa entry](https://wiki.leagueoflegends.com/en-us/Universe:Minor_Characters/Freljord#Avarosa) presents reincarnation as a belief. On 12 December the author approved installing all 34 Avarosan icons for now. The local tree uses [dedicated sprites and shine](../../interface/focus-AVA_customicons.gfx) with lossless DDS exports. The previous art is preserved in the comparison viewer. In-game verification is pending.

- **Ashe** · [Warmother issue 2, local panel](<E:/Downloads/League Universe/Champions/Ashe/Warmother - Issue 2 - Ashe Draws the True Ice Bow.jpg>) shows the ice itself. [Her biography](https://universe.leagueoflegends.com/en_US/story/champion/ashe/) establishes the material while leaving the legend of Avarosa open. [The Harder Path](https://universe.leagueoflegends.com/en_US/story/ashe-color-story/) provides both the frozen harvest fire for unity and the returned axe for mercy. Reserve each for its own beat.
- **Ebrataal and Sejuani** · [Issue 4](https://universe.leagueoflegends.com/en_US/comic/ashewarmother/issue-4/4/) and the [Avarosan account](https://wiki.leagueoflegends.com/en-us/Avarosan) distinguish the survivors Ashe takes responsibility for from the destruction of Grena’s group. The crossing is a proposed composition based on the account. The existing focus description conflates the two losses. No localisation edit made.
- **Tryndamere** · [His biography](https://universe.leagueoflegends.com/en_US/story/champion/tryndamere/) grounds the oath in refuge for his people. [A Smoldering Coal](https://universe.leagueoflegends.com/en_US/story/tryndamere-color-story/) gives two different motifs, the banked embers of his temper and the empty places in the fields when Ashe calls up farmers. Use the latter to show the price of levies.
- **Braum** · [His biography](https://universe.leagueoflegends.com/en_US/story/champion/braum/) makes him an independent friend. [Tomb of the Troll Boy](https://universe.leagueoflegends.com/en_US/story/braum-color-story/) gives the door its meaning through the child he rescues. Show the person sheltered by it. Avoid an oath of service.
- **Gragas** · [His biography](https://universe.leagueoflegends.com/en_US/story/champion/gragas/) connects his brew to Ashe salvaging negotiations after a brawl. [A Well-Earned Tip](https://universe.leagueoflegends.com/en_US/story/gragas-color-story/) grounds his generosity in a pass inn. Use shared drink for a specific reconciliation, never as a universal tribal emblem or evidence of a permanent diplomatic post.

### Grena’s legacy

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 1 · **[The Heir of Avarosa](../../common/national_focus/AVA_freljord_focus.txt#L18)**<br>`AVA_heir_of_avarosa` | Start | Ashe’s True Ice bow, luminous glacial blue across the entire arc. Keep the mantle secondary. | The clans see Avarosa’s heir. Ashe wonders whether they would follow her without the relic. | 50 political power (PP). Ashe already rules.  |
| 2 · **[Remember the Ebrataal](../../common/national_focus/AVA_freljord_focus.txt#L29)**<br>`AVA_remember_the_ebrataal` | 1 | Ebrataal families sailing south across the Ice Sea under a blue sail bearing the supplied crest. | Ashe chose to protect these people at the risk of losing Sejuani. What promise will she keep to them? | Choose a pledge to shelter, provision, defend or share authority. `ava_freljord.1` |
| 3 · **[One Tribe, One People](../../common/national_focus/AVA_freljord_focus.txt#L41)**<br>`AVA_one_tribe_one_people` | 2 | The harvest brazier with the shapes of its flames still visible inside clear blue ice. | Clans who arrived separately now celebrate as kin. Ashe has to make that public promise last. | 3% stability and access to the Hearth Compact category.  |

### Judgment at Rakelstake

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 4 · **[The Rakelstake Summit](../../common/national_focus/AVA_freljord_focus.txt#L53)**<br>`AVA_the_rakelstake_summit` | 3 | Hildhur’s surrendered axe between two clan tokens on a round council table. The decision still lies with Ashe. | Every guest is watching to learn whether an enemy can safely approach Ashe. | Choose mercy, exemplary punishment or a 30-day adjournment. `ava_freljord.2` |
| 5 · **[Mercy at Rakelstake](../../common/national_focus/AVA_freljord_focus.txt#L65)**<br>`AVA_mercy_at_rakelstake` | 4 · excludes 6 | An open blue glove offers the axe back with a flowering sprig, echoing Ashe’s welcome to the Snow Followers. | The person who hurt us can become kin. Ashe still carries the grief. | Stability and political power gain through mercy.  |
| 6 · **[Iron Justice](../../common/national_focus/AVA_freljord_focus.txt#L79)**<br>`AVA_iron_justice` | 4 · excludes 5 | A clenched iron gauntlet on the judgment block. Red cloth marks the harsher alternative. | Fear can raise a host quickly. It makes the next petitioner think twice. | War support and recruitment at a stability cost.  |

### Terms of belonging

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 7 · **[Adopt, Not Conquer](../../common/national_focus/AVA_freljord_focus.txt#L96)**<br>`AVA_adopt_not_conquer` | 5/6 | Two differently patterned tents sharing one warm entrance under the Avarosan crest. | Admission forces Ashe to say which customs a newcomer may keep. | Choose local customs, joint rule, submission after Iron Justice, or delay. `ava_freljord.3` |
| 8 · **[The Federated Clans](../../common/national_focus/AVA_freljord_focus.txt#L115)**<br>`AVA_the_federated_clans` | 7 · excludes 9 | Five distinct clan pennants held together by one gold knot. | Clans stay willingly when they retain a home of their own. | Higher stability with a smaller recruitment pool.  |
| 9 · **[The Warmothers' Council](../../common/national_focus/AVA_freljord_focus.txt#L132)**<br>`AVA_the_warmothers_council` | 7 · excludes 8 | Four equal wooden seats with distinct woven mantles around one fire. The gathering has no head seat. | Each clan keeps its own authority and takes a seat when the coalition decides how to raise its host. | The council spirit adds 1.5 percentage points of recruitable population and 5% political power gain.  |
| 10 · **[The Law of the Hearth](../../common/national_focus/AVA_freljord_focus.txt#L151)**<br>`AVA_the_law_of_the_hearth` | 8/9 | A crest carved into a hearthstone beside a quill and banked embers. | A guest’s protection should survive the death of the host. | 3% stability. Ratification becomes visible and needs eligible land. `ava_freljord.200` |
| 11 · **[A Voice for Every Clan](../../common/national_focus/AVA_freljord_focus.txt#L173)**<br>`AVA_the_tribal_assembly` | 10 | A carved speaking staff passes between different clan sleeves. Each clan can raise an objection. | A small clan can call the Warmother to account for a promise. | 75 PP and the council pledge check. `ava_freljord.200` |

### Food, refuge and exchange

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 12 · **[Granaries of the South](../../common/national_focus/AVA_freljord_focus.txt#L194)**<br>`AVA_southern_granaries` | 3 | Southern grain tied in blue beside a raised timber storehouse. | The south gives the coalition a surplus it can move and share. | Civilian factory and infrastructure on eligible cores.  |
| 13 · **[Shelter for the Displaced](../../common/national_focus/AVA_freljord_focus.txt#L216)**<br>`AVA_shelter_for_the_displaced` | 12 | Travel boots drying at the threshold of a warm longhouse. | Taking people in gives the community more hands as well as mouths. | 2,500 manpower and 2% stability.  |
| 14 · **[The Harvest Roads](../../common/national_focus/AVA_freljord_focus.txt#L228)**<br>`AVA_the_harvest_roads` | 12 | A grain sled passing the blue markers on a cleared winter trail. | A harvest feeds the north only if it can get through the passes. | Two infrastructure attempts on eligible cores.  |
| 15 · **[A Seat at the Hearth](../../common/national_focus/AVA_freljord_focus.txt#L253)**<br>`AVA_a_seat_at_the_hearth` | 13 | A fur-covered seat and a hot bowl waiting for a newcomer. | The real test of hospitality comes when somebody has to split a ration. | Choose expansion, trade priority or reservation of stores. `ava_freljord.4` |
| 16 · **[Trade Across the Snow](../../common/national_focus/AVA_freljord_focus.txt#L265)**<br>`AVA_the_southern_trade` | 14 | Wool and grain balanced on a merchant’s scales. | A trading partner has its own winter to consider. | Demacia can answer an offer. Without a partner, improve a road if possible. `ava_freljord.41` `ava_freljord.49` |
| 17 · **[Stores Against the Winter](../../common/national_focus/AVA_freljord_focus.txt#L301)**<br>`AVA_winter_reserves` | 16 + 15 | A snowbound supply chest with a crystal clasp keeps food for the lean months. | Saving food now gives the clans a choice when the weather turns. | 2% stability and a repeatable, paid release of stores. `ava_freljord.200` |

### Bloodsworn and village defence

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 18 · **[The Bloodsworn Pact](../../common/national_focus/AVA_freljord_focus.txt#L324)**<br>`AVA_the_bloodsworn_pact` | 3 | Ashe and Tryndamere face one another as equals, their blue and crimson mantles overlapping. | Ashe gave his people a home. What does their existing oath mean for his warband? | Renew protection for 15 army XP or retain independent command for 1,500 manpower. Only if Tryndamere is absent, local captains grant 10 army XP. `ava_freljord.5` |
| 19 · **[Defenders of the Weak](../../common/national_focus/AVA_freljord_focus.txt#L336)**<br>`AVA_defenders_of_the_weak` | 18 | A parent and child take shelter under the tilted ram-marked door from Braum’s story. | Braum’s example can travel even when Braum moves on. | Ask Braum to teach or support his travels. Train locally if he is absent. `ava_freljord.6` |
| 20 · **[The Hearth-Shield Militia](../../common/national_focus/AVA_freljord_focus.txt#L348)**<br>`AVA_hearth_shield_militia` | 19 | Three overlapping village shields carry the hearth flame. | People with homes here can learn to hold the line themselves. | Militia template and defensive spirit. Teaching adds experience.  |
| 21 · **[The Bloodsworn Vanguard](../../common/national_focus/AVA_freljord_focus.txt#L380)**<br>`AVA_bloodsworn_vanguard` | 18 | The warband moves in formation beneath one red standard, echoing the crimson of the Pact. | The personal oath now shapes how a whole company serves the coalition. | Renewed oath gives +5% army attack and +3% organisation. Independent command gives +5% recovery rate and +0.5 percentage points of recruitable population. Local captains give 25 army XP.  |
| 22 · **[Hold the Mountain Passes](../../common/national_focus/AVA_freljord_focus.txt#L402)**<br>`AVA_hold_the_passes` | 20 + 14 | A closed gate above the supply route between two snowy peaks. | The road to food is also the road an enemy can close. | Border forts on eligible cores and a possible road upgrade.  |
| 23 · **[A Shield for the North](../../common/national_focus/AVA_freljord_focus.txt#L435)**<br>`AVA_a_shield_for_the_north` | 22 + 21 | Village planks and a sworn guard’s metal rim united in one mountain shield. | Neither distant champions nor villagers can cover the whole frontier alone. | Upgrade the militia spirit and check the defence pledge. `ava_freljord.200` |

### Worship, travellers and the forge

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 24 · **[Songs of the Old Gods](../../common/national_focus/AVA_freljord_focus.txt#L461)**<br>`AVA_songs_of_the_old_gods` | 3 | A ritual horn and votives for the ram, the Cryophoenix and the bear. | A shared song can leave room for several gods. | Choose a vigil or freedom of worship. `ava_freljord.7` |
| 25 · **[Blessing of the Cryophoenix](../../common/national_focus/AVA_freljord_focus.txt#L473)**<br>`AVA_cryophoenix_blessing` | 24 | A crystalline feather over new growth in melting snow. Anivia’s promise is renewal. | Anivia represents the hope of renewal. Each hearth may understand that differently. | Vigil or Many Hearths spirit according to the earlier choice.  |
| 26 · **[Guard the Caravans](../../common/national_focus/AVA_freljord_focus.txt#L491)**<br>`AVA_guard_the_caravans` | 7 | An escorted covered wagon continues along its own route. | An escort keeps the way open without deciding where a family belongs. | Experience, PP and possible infrastructure. No Notai transfer.  |
| 27 · **[A Song in the Snow](../../common/national_focus/AVA_freljord_focus.txt#L512)**<br>`AVA_a_song_in_the_snow` | 26 | An icy flute across a great paw print recalls Nunu and Willump’s journey. | Nunu and Willump have somewhere of their own to go. | Offer direct protection or keep watch from a distance. `ava_freljord.8` |
| 28 · **[Guardians of the Blue](../../common/national_focus/AVA_freljord_focus.txt#L524)**<br>`AVA_guardians_of_the_blue` | 27 + 19 | A huge yeti track and small bootprints follow a free path through the snow. The scarf marks the route. | The measure of a guardian is whether the travellers can leave. | Heart spirit if protected, otherwise stability and experience.  |
| 29 · **[The Forge Beneath the Mountain](../../common/national_focus/AVA_freljord_focus.txt#L543)**<br>`AVA_the_forge_beneath_the_mountain` | 25 + 14 | An orange ingot on an anvil beneath curling ram horns recalls Ornn’s forge. | Craft is worth rebuilding even if Ornn never answers. | Request guidance with uncertain reception or cultivate local craft. `ava_freljord.9` |

### The broken oath and the northern settlement

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 30 · **[The Broken Oath](../../common/national_focus/AVA_freljord_focus.txt#L556)**<br>`AVA_the_broken_oath` | 11 + 17 + 23 + 28 | Blue and red oath cords torn apart over fractured ice recall the battlesisters’ promise. | Ashe must decide what she still owes Sejuani after the raids. | Offer terms, secure the frontier or acknowledge an absent rival. `ava_freljord.10` |
| 31 · **[A Peace Worth Keeping](../../common/national_focus/AVA_freljord_focus.txt#L572)**<br>`AVA_a_peace_worth_keeping` | 30 · excludes 32 | A clear bridge with watchfires at both ends leaves a path open for negotiation. | Keeping the crossing quiet takes restraint from Ashe, even while she waits. | 5% stability and 50 PP. Acceptance is not required.  |
| 32 · **[The Price of Division](../../common/national_focus/AVA_freljord_focus.txt#L586)**<br>`AVA_the_price_of_division` | 30 · excludes 31 | Two watchtowers facing one another across a chasm where the bridge could have been. | A failed approach leaves families on both sides exposed. | Guarded Border spirit on defence or refusal.  |
| 33 · **[The Covenant of the North](../../common/national_focus/AVA_freljord_focus.txt#L602)**<br>`AVA_the_covenant_of_the_north` | 31/32 | Distinct clan seals on the same compact beneath the Avarosan crest. | The coalition can keep its own word even if the Claw stays outside. | 5% stability, 50 extra PP for acceptance and a ratification reminder.  |
| 34 · **[The United Freljord](../../common/national_focus/AVA_freljord_focus.txt#L621)**<br>`AVA_federation_of_the_north` | 33 | A single blue standard supported by different clan shields. The coalition retains its many identities. | The federation offers a model of northern unity. Its reach remains open. | National spirit only. No territorial or diplomatic union.  |


<a id="win"></a>
## Winter’s Claw · A Warmother owes the camp a winter

Capital 253 · Sejuani, Olaf and Udyr are already recruited. [National art chat](codex://threads/01a2162f-e619-7fc1-924d-1be153c13be5)

[Sejuani](https://universe.leagueoflegends.com/en_US/story/champion/sejuani/) also remembers Grena as a model. Where Ashe sees the possibility of adoption, Sejuani can see surrender. [Silence for the Damned](https://universe.leagueoflegends.com/en_US/story/silence-for-the-damned/) gives Udyr a very personal reason to resist Najak’s terms. [Dead of Winter](https://universe.leagueoflegends.com/en_US/story/dead-of-winter/) links a ruined hunt, Gunnak’s opposition to peace and Kriek’s tale. It ends with an intention to take the vessel. The [regional research ledger](URS%20Focus%20Tree%20Research.md) puts the river, hunt and expedition after the campaign begins. A negotiated loan is a playable divergence. [The Shackles of Belief](https://universe.leagueoflegends.com/en_US/story/shackles-of-belief/) gives Vrynna and Thorva agency in Sylas’s reception. Preserve their leverage in any later illustration.

**Pledge payoffs** · Stores 44 · Strength 47 · Spirits 53 · Restraint 65. The expedition, Sylas and Noxian border are optional. The end requires food, winter warfare and the border decision.


### Who eats when the hunters fail?

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 35 · **[Serylda's Iron Birthright](../../common/national_focus/WIN_freljord_focus.txt#L18)**<br>`WIN_seryldas_birthright` | Start | An iron standard bound with hide and flanked by tusks. | Sejuani must earn the right to invoke Serylda on every march. | 50 PP and 10 army experience (XP).  |
| 36 · **[The Raid That Made Us](../../common/national_focus/WIN_freljord_focus.txt#L29)**<br>`WIN_the_raid_that_made_us` | 35 | A battered round shield with a faded red pennant from the raid. | The raid that made Sejuani a leader taught the survivors a lesson. Which one? | Pledge strength, provisions, counsel or restraint. `win_freljord.1` |
| 37 · **[No One Starves Alone](../../common/national_focus/WIN_freljord_focus.txt#L41)**<br>`WIN_no_one_starves_alone` | 36 | Wrapped hands sharing a warm loaf over the brazier. | Even the last tent in the line has a claim on the kill. | 3% stability and the survival category. Individual actions have later gates.  |

### Winter stores and the mountain

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 38 · **[Stores Before the Storm](../../common/national_focus/WIN_freljord_focus.txt#L53)**<br>`WIN_winter_stores` | 37 | A half-filled rack with a ration tally scored into its post. | Who will bear the risk of feeding the camp this year? | Prepare a raid, ration supplies or seek Avarosan relief. `win_freljord.2` |
| 39 · **[The Wolfships](../../common/national_focus/WIN_freljord_focus.txt#L65)**<br>`WIN_the_wolfships` | 37 | A wolf-headed prow taking shape on a frozen slipway. | The coast offers another way out when the inland herds fail. | 25 naval XP and a dockyard if a suitable coast exists.  |
| 40 · **[The Hunting Parties](../../common/national_focus/WIN_freljord_focus.txt#L84)**<br>`WIN_the_hunting_parties` | 38 | Mammoth tracks beside a neatly packed return sledge. | Sending good hunters means planning to bring them home empty-handed. | 15 army XP and the preparation flag.  |
| 41 · **[The Failed Mammoth Hunt](../../common/national_focus/WIN_freljord_focus.txt#L96)**<br>`WIN_the_failed_mammoth_hunt` | 40 + 52 | An empty harness trailing into an avalanche scar. | Even a Warmother cannot order a dying mammoth to feed her people. | Face Urkath’s loss or pay to withdraw if prepared. `win_freljord.6` |
| 42 · **[A Death Knot](../../common/national_focus/WIN_freljord_focus.txt#L109)**<br>`WIN_a_death_knot` | 41 | A mourning knot tied around a storyteller’s stick. | Kriek’s testimony gives a desperate camp a direction after the hunt. | Record the lead. Failure brings resolve and XP, withdrawal brings stability.  |
| 43 · **[The Cauldron Expedition](../../common/national_focus/WIN_freljord_focus.txt#L129)**<br>`WIN_the_cauldron_expedition` | 42 | A tiny climbing rope disappearing towards a vessel in storm clouds. | A hungry tribe may stake lives on a story about an inexhaustible meal. | Approach the Ursine, bargain or abandon the attempt. The result comes later. `win_freljord.7` |
| 44 · **[Feed the Warband](../../common/national_focus/WIN_freljord_focus.txt#L141)**<br>`WIN_feed_the_warband` | 42 | A steaming pot tipped into a row of mess bowls, its origin unseen. | Judge the Warmother by the people fed, whatever the source. | XP and stability. Received relief or expedition success improves the payout. `win_freljord.200` |

### Warriors, spirits and outsiders

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 45 · **[Seekers of a Glorious Death](../../common/national_focus/WIN_freljord_focus.txt#L170)**<br>`WIN_glory_in_death` | 37 | A berserker’s empty place at a feast, his cup still full. | Olaf fears dying quietly. Can that hunger serve another person’s cause? | Seek a commitment, accept occasional aid or train local berserkers. `win_freljord.3` |
| 46 · **[Heed the Wild Voices](../../common/national_focus/WIN_freljord_focus.txt#L182)**<br>`WIN_voices_of_the_wild` | 37 | A listener’s hand above water rippled by several animal shapes. | Udyr can hear the wild without letting it decide for him. | Choose counsel, warrior guidance or local shamans. `win_freljord.4` |
| 47 · **[The Blooded Warriors](../../common/national_focus/WIN_freljord_focus.txt#L194)**<br>`WIN_the_blooded_warriors` | 45 | Scarred veterans teaching the next rank to hold formation. | What the survivors learned matters more than a single glorious death. | Warrior spirit, bonus XP for Olaf’s oath and the strength pledge check. `win_freljord.200` |
| 48 · **[Beasts of the Northern Host](../../common/national_focus/WIN_freljord_focus.txt#L219)**<br>`WIN_beasts_of_the_northern_host` | 45 | A heavy boar harness beside winter fodder and a laden pack. | The whole host has to learn to move at the animals’ pace. | Two doctrine bonuses and 10 XP. No mounts are delivered.  |
| 49 · **[Warfare in the Dead of Winter](../../common/national_focus/WIN_freljord_focus.txt#L239)**<br>`WIN_dead_of_winter` | 46 + 47 | A column following old hoofprints through a whiteout. | Once the host can move in winter, Sejuani must decide where to take it. | Winter warfare spirit and a raid or defence policy decision. `win_freljord.10` |
| 50 · **[Ambush the Winterspike Road](../../common/national_focus/WIN_freljord_focus.txt#L252)**<br>`WIN_blood_on_the_noxian_border` | 49 + 39 | A Noxian supply crate at a snowbound bend. | Send a warband through the pass with permission or use a forward position. | 20 army XP. A successful ambush adds 500 infantry equipment and costs 25 Noxian opinion. `win_winterspike.1-5` |

### The river bargain

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 51 · **[Silence for the Damned](../../common/national_focus/WIN_freljord_focus.txt#L280)**<br>`WIN_silence_for_the_damned` | 46 | An offering bowl over black river water with a bear shadow across it. | Can Sejuani promise the dead without promising the living? | Open terms with the Ursine, swear, refuse or face their absence. `win_freljord.5` |
| 52 · **[The Price of the Bear](../../common/national_focus/WIN_freljord_focus.txt#L292)**<br>`WIN_the_price_of_the_bear` | 51 | Two sets of tracks leaving the river, one no longer human. | The tribe now knows whether the Bear took its offer. | Requires a resolved exchange. Acceptance gives mobilisation and PP, alternatives give stability and PP.  |
| 53 · **[The Old Gods Remember](../../common/national_focus/WIN_freljord_focus.txt#L312)**<br>`WIN_the_old_gods_remember` | 52 | An old oath cord tightening around a fresh antler carving. | The oath outlasts the battle that made it tempting. | XP with the Bear’s oath, otherwise stability and PP. Checks the spirits pledge. `win_freljord.200` |

### Whose authority binds the host?

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 54 · **[The Warmother's Choice](../../common/national_focus/WIN_freljord_focus.txt#L338)**<br>`WIN_the_warmothers_choice` | 52 + 37 | A Warmother’s seat facing a raid horn, antlers and a folded peace cloth. | What will the Claw refuse to give up in order to survive? | Select rule through raids, spiritual commitment or a peace initiative. `win_freljord.8` |
| 55 · **[The Raidbound Host](../../common/national_focus/WIN_freljord_focus.txt#L351)**<br>`WIN_the_raidbound_host` | 54 · excludes 56, 57 | A horn calling dispersed bands back under one standard. | A raiding host owes its spoils and its obedience to the camp. | Attack and supply efficiency.  |
| 56 · **[The Spiritbound Host](../../common/national_focus/WIN_freljord_focus.txt#L365)**<br>`WIN_the_spiritbound_host` | 54 · excludes 55, 57 | A marching standard laced tightly into a spirit totem. | The host can draw closer together while the camps grow uneasy. | Morale and organisation at a stability cost.  |
| 57 · **[The Hard-Won Peace](../../common/national_focus/WIN_freljord_focus.txt#L382)**<br>`WIN_the_hard_won_peace` | 54 · excludes 55, 56 | Two campfires burning apart with no raiders between them. | Sejuani can face down opposition to peace inside her own camp. | Domestic stability and PP gain. The other side may refuse.  |
| 58 · **[The Law of Strength](../../common/national_focus/WIN_freljord_focus.txt#L399)**<br>`WIN_the_law_of_strength` | 55 | A raid leader dividing a haul in front of witnesses. | The strongest earn authority by making strength useful to the band. | 25 XP and 5% war support.  |
| 59 · **[Balance of the Wild](../../common/national_focus/WIN_freljord_focus.txt#L411)**<br>`WIN_balance_of_the_wild` | 56 | A human footprint emerging from overlapping animal tracks. | Spiritual power still needs a mortal will to direct it. | 5% stability and 15 XP.  |
| 60 · **[Terms, Not Submission](../../common/national_focus/WIN_freljord_focus.txt#L423)**<br>`WIN_terms_not_submission` | 57 | Two upright spears planted an equal distance from a meeting stone. | An approach to Ashe leaves the Claw free to stand alone. | 75 PP if accepted, otherwise 5% stability.  |
| 61 · **[The Winter Council](../../common/national_focus/WIN_freljord_focus.txt#L441)**<br>`WIN_the_winter_council` | 58/59/60 | Three kinds of oath token hanging from one council pole. | Whichever path won, somebody still has to settle tomorrow’s dispute. | 50 PP and 5% stability.  |

### Sylas and the southern road

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 62 · **[A Stranger in Chains](../../common/national_focus/WIN_freljord_focus.txt#L453)**<br>`WIN_a_stranger_in_chains` | 49 | A broken manacle half buried in the snow before a mounted patrol. | A dangerous refugee might know a way through a common enemy’s defences. | Offer a bargain to the Mage Rebellion, decline or record no contact. `win_freljord.9` |
| 63 · **[Pact of the Unshackled](../../common/national_focus/WIN_freljord_focus.txt#L465)**<br>`WIN_pact_of_the_unshackled` | 62 · excludes 64 | An open chain link laid across a shared campaign map. | Two groups can share an objective while keeping separate commands. | Accepted pact grants research and attack bonuses.  |
| 64 · **[Our Own Steel](../../common/national_focus/WIN_freljord_focus.txt#L479)**<br>`WIN_our_own_steel` | 62 · excludes 63 | A camp smith turning scrap into matching iron fittings. | The Claw can equip itself if the stranger never arrives or talks fail. | Industry spirit and an arms factory on an eligible core.  |

### The winter reckoning

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 65 · **[The Borders We Choose](../../common/national_focus/WIN_freljord_focus.txt#L505)**<br>`WIN_the_borders_we_choose` | 61 | A border post with a lookout facing either home or the far trail. | The earlier choice between defence and raiding now shapes the frontier. | Defence builds eligible forts and stability. Raiding gives war support. The pledge review checks the policy, provisions and conduct. `WIN_local.9` |
| 66 · **[Only the Strong Endure](../../common/national_focus/WIN_freljord_focus.txt#L545)**<br>`WIN_survival_of_the_strongest` | 65 + 44 + 49 | A weather-beaten camp still lit as the first thaw runs under it. | The proof of strength is a community alive to see another spring. | Survival spirit plus stability on peace or war support otherwise.  |


<a id="fro"></a>
## Frostguard · The order survives by controlling what people know

Capital 265 · Lissandra and Trundle are already recruited. [National art chat](codex://threads/01a2162f-f062-7741-ab7f-291b227e8315)

Read [the order’s account](https://universe.leagueoflegends.com/en_US/story/legend-of-the-frozen-watchers/) beside [Lissandra’s biography](https://universe.leagueoflegends.com/en_US/story/champion/lissandra/). The woman who keeps the Watchers asleep helped bring them to the threshold. In [The Eye in the Abyss](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/) the descent leaves people injured and evidence that has to travel up through a hierarchy. In [The Dream Thief](https://universe.leagueoflegends.com/en_US/story/dream-thief/) the work continues in dreams. Use the same crack in the ice across the repair and harvest routes so the player can see exactly what is being spent. The numerical seal, the decision to share warnings and the bid for supremacy are 990 mechanics.

**Pledge payoffs** · Study 77 · Secrecy 81 · Order 82 · Readiness 84. Both endings require the reserve and northern policy. Neither requires finding Nunu or encountering Gnar.


### Public faith and private duty

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 67 · **[The Veil of the Three Sisters](../../common/national_focus/FRO_freljord_focus.txt#L18)**<br>`FRO_veil_of_the_three_sisters` | Start | Three memorial stones under a dark veil. | The same story that gives Lissandra authority conceals what she guards. | 50 PP and seal integrity initialised to 60 only if unset.  |
| 68 · **[The Sisters Beneath the Ice](../../common/national_focus/FRO_freljord_focus.txt#L40)**<br>`FRO_the_sisters_beneath_the_ice` | 67 | Two broken votive tokens suspended in deep ice. | The sisters are already lost. Which duty does their sacrifice leave the living? | Choose secrecy, readiness, study or order. `fro_freljord.1` |
| 69 · **[The Frostguard Oath](../../common/national_focus/FRO_freljord_focus.txt#L52)**<br>`FRO_the_frostguard_oath` | 68 | A chain fastened across a frozen gate. | Every generation of the order takes responsibility for keeping the gate closed. | 3% stability and access to the True Ice Vigil category.  |

### Keeping the prison closed

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 70 · **[The Eye in the Abyss](../../common/national_focus/FRO_freljord_focus.txt#L64)**<br>`FRO_the_eye_in_the_abyss` | 69 | A tiny descent lantern reflected in an enormous open eye. | The darkness below has looked back. Who can afford to go down again? | Use dreams or commit more guards. `fro_freljord.2` |
| 71 · **[Walk the Dreaming Ice](../../common/national_focus/FRO_freljord_focus.txt#L76)**<br>`FRO_walk_the_dreaming_ice` | 70 | A sleeping face reflected faintly in a cracked sheet of ice. | Lissandra can buy another quiet night, and must do it again. | 5 seal points. Repeat visits cost PP and require her rule.  |
| 72 · **[The Price of the Seal](../../common/national_focus/FRO_freljord_focus.txt#L95)**<br>`FRO_the_price_of_the_seal` | 71 | The same dwindling ice block marked for repair and for cutting. | Every shard taken from the prison leaves a thinner wall. | Choose repair or harvest. Below 30, pay to stabilise and reconsider. `fro_freljord.3` |
| 73 · **[Reinforce the True Ice](../../common/national_focus/FRO_freljord_focus.txt#L107)**<br>`FRO_reinforce_the_true_ice` | 72 · excludes 74 | A bright wedge driven across a spreading fissure. | Labour spent here keeps a danger invisible to the rest of the north. | 15 seal points and a repeatable manpower-funded repair.  |
| 74 · **[Harvest the True Ice](../../common/national_focus/FRO_freljord_focus.txt#L128)**<br>`FRO_harvest_the_true_ice` | 72 · excludes 73 | A glowing shard missing from the outline of a much larger slab. | The order can make its soldiers stronger by weakening their charge. | True Ice unlock, 180-day bonus, harvesting decision and 10 seal points lost.  |
| 75 · **[Keep the Watchers Asleep](../../common/national_focus/FRO_freljord_focus.txt#L154)**<br>`FRO_keep_the_watchers_asleep` | 73 | A closed eyelid under fresh layers of frost, a lantern still burning. | Silence means the vigil is working today. | 10 seal points and 3% stability.  |
| 76 · **[The Edge of Oblivion](../../common/national_focus/FRO_freljord_focus.txt#L173)**<br>`FRO_the_edge_of_oblivion` | 74 | A dark vein spreading from a shard into a research lens. | The most valuable discovery brings the Watchers closer to the surface. | Ice unlocks and two research bonuses at another 5 seal points lost.  |
| 77 · **[The Last Reserve](../../common/national_focus/FRO_freljord_focus.txt#L199)**<br>`FRO_the_last_reserve` | 75/76 | A sealed emergency chest carried down a stairway. | Both schools of thought need people and supplies when the ice gives way. | 1,000 equipment and 10 seal points. `fro_freljord.200` |

### Who may know?

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 78 · **[The Voice of the Frostpriests](../../common/national_focus/FRO_freljord_focus.txt#L225)**<br>`FRO_the_voice_of_the_frostpriests` | 69 | A frostpriest speaking through a screen to a waiting congregation. | The order can control the story or entrust outsiders with a warning. | Choose silence or limited disclosure. `fro_freljord.4` |
| 79 · **[The Veil of Silence](../../common/national_focus/FRO_freljord_focus.txt#L237)**<br>`FRO_the_veil_of_silence` | 78 · excludes 80 | A shutter drawn over a lit archive. | Keeping the account consistent preserves the priesthood’s authority. | Stability and PP gain.  |
| 80 · **[The Burden of Truth](../../common/national_focus/FRO_freljord_focus.txt#L251)**<br>`FRO_the_burden_of_truth` | 78 · excludes 79 | A sliver of dark ice shown to a small circle of witnesses. | Informed neighbours may help. Frightened believers may doubt their priests. | Research and war support rise, stability falls. Eligible northern rivals receive warnings. `fro_freljord.40` `fro_freljord.40` `fro_freljord.40` |
| 81 · **[Keepers of the Ancient Law](../../common/national_focus/FRO_freljord_focus.txt#L294)**<br>`FRO_keepers_of_the_ancient_law` | 79/80 | A law tablet fixed to the Citadel gate. | Whatever the priests decided, the next watch needs a rule it can follow. | 5% stability, 25 PP and the secrecy pledge check. `fro_freljord.200` |
| 82 · **[The Cold Council](../../common/national_focus/FRO_freljord_focus.txt#L316)**<br>`FRO_the_cold_council` | 81 | A small table cut into the ice behind the public sanctuary. | The people trusted with the truth must be able to issue orders. | 75 PP and the order pledge check. `fro_freljord.200` |

### Citadel, passes and troll service

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 83 · **[Sentinels of the Citadel](../../common/national_focus/FRO_freljord_focus.txt#L337)**<br>`FRO_sentinels_of_the_citadel` | 69 | A stationary beacon beside a portable lantern. | Should the watch hold the gate or move to the next distress call? | Select fixed sentries or mobile relief. `fro_freljord.5` |
| 84 · **[The Iceborn Guard](../../common/national_focus/FRO_freljord_focus.txt#L349)**<br>`FRO_the_iceborn_guard` | 83 | A rack of matching heavy winter coats under a single guard crest. | Even Iceborn need a trained company around them. | Infantry template with engineers, 10 XP and readiness check. `fro_freljord.200` |
| 85 · **[The Watch on the Passes](../../common/national_focus/FRO_freljord_focus.txt#L384)**<br>`FRO_the_watch_on_the_passes` | 83 | A watchtower sighting the next tower through a mountain notch. | An alarm from below is useless if help cannot cross the pass. | Fortify eligible core borders.  |
| 86 · **[The Troll King's Bargain](../../common/national_focus/FRO_freljord_focus.txt#L416)**<br>`FRO_the_troll_kings_bargain` | 69 | A payment chest dwarfed by a troll’s hand outside the gate. | Trundle knows the value of his service and has ambitions of his own. | Invoke a year of aid, renegotiate for two or rely on the order. `fro_freljord.6` |
| 87 · **[The Price of Troll Aid](../../common/national_focus/FRO_freljord_focus.txt#L428)**<br>`FRO_the_price_of_troll_aid` | 86 | A toll paid at a gate beside an alternative muster roll. | The bargain leaves a bill. Refusal leaves vacancies. | Aid costs 25 PP for 20 XP here. Self-reliance gives manpower and 15 XP.  |
| 88 · **[The Northern Garrisons](../../common/national_focus/FRO_freljord_focus.txt#L447)**<br>`FRO_the_northern_garrisons` | 84 + 85 + 87 | A row of small inhabited guardhouses lit through a blizzard. | Whatever Trundle chose, the order must keep the line staffed. | Another layer of border forts and 2% stability.  |

### The Notai and the Heart

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 89 · **[The Notai Foundlings](../../common/national_focus/FRO_freljord_focus.txt#L478)**<br>`FRO_the_notai_foundlings` | 69 | A child’s travel pack by an empty caravan track. | A scattered family may need shelter long before the order gets answers. | Seek testimony, offer shelter or acknowledge losing the trail. `fro_freljord.7` |
| 90 · **[A Song Beneath the Ice](../../common/national_focus/FRO_freljord_focus.txt#L490)**<br>`FRO_a_song_beneath_the_ice` | 89 | A flute’s echo tracing a shape beneath the surface. | What sounds like a child’s song might be the magic the order has sought. | Choose pursuit or immediate sanctuary. `fro_freljord.8` |
| 91 · **[Offer the Child Sanctuary](../../common/national_focus/FRO_freljord_focus.txt#L502)**<br>`FRO_offer_the_child_sanctuary` | 90 · excludes 92 | A lamp left beside an open door, untouched snow beyond. | An invitation gives Nunu the right to walk away. | 3% stability and a global record of the offer.  |
| 92 · **[Pursue the Heart of the Blue](../../common/national_focus/FRO_freljord_focus.txt#L519)**<br>`FRO_seize_the_heart_of_the_blue` | 90 · excludes 91 | A search lantern following paired footprints out of a blue pool of light. | The Frostguard can follow the magic without yet understanding its bearer. | 10 XP and a global pursuit flag. No capture.  |
| 93 · **[The Heart Revealed](../../common/national_focus/FRO_freljord_focus.txt#L533)**<br>`FRO_the_heart_revealed` | 91/92 | A blue glow travelling away inside a small silhouette beside a larger one. | The child carries the mystery. Safeguarding him means letting him go. | Pursuit ends in release, 50 PP and 15 seal points. Sanctuary gains stability. `fro_freljord.81` |

### A witness from the old ice

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 94 · **[The Child of Ancient Ice](../../common/national_focus/FRO_freljord_focus.txt#L559)**<br>`FRO_the_child_of_ancient_ice` | 70 | A tiny unfamiliar print beside the split shell of an ancient ice pocket. | Gnar has survived a world the order only knows in fragments. | Observe safely or risk a 50–50 temporary benefit versus losing 1,000 manpower. `fro_freljord.9` |

### The reason for the vigil

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 95 · **[The North Must Endure](../../common/national_focus/FRO_freljord_focus.txt#L571)**<br>`FRO_the_north_must_endure` | 82 + 88 | A map of inhabited valleys above a cutaway of the prison. | Will the order save its neighbours, ask for help or rule them? | Strengthen the seal, invite eligible neighbours or pursue supremacy. `fro_freljord.10` |
| 96 · **[The Common Enemy](../../common/national_focus/FRO_freljord_focus.txt#L584)**<br>`FRO_the_common_enemy` | 95 + 77 · excludes 97 | Several watchfires trained on one dark cleft, some unlit. | A shared danger gives the north a reason to cooperate even if some stand alone. | Domestic core defence and stability. No signatory required.  |
| 97 · **[The Frostguard Ascendant](../../common/national_focus/FRO_freljord_focus.txt#L601)**<br>`FRO_the_frostguard_ascendant` | 95 + 77 · excludes 96 | A Citadel shadow falling across smaller settlements. | Lissandra has made the survival of the north an argument for her rule. | Attack, recruitment, PP gain and war support. No subjects are created.  |


<a id="urs"></a>
## Ursine · What a worshipper gives up

Capital 238 · Volibear is already recruited. [National art chat](codex://threads/01a2162f-f87c-7fb2-959b-8e5eb1b6aa8d)

[Stormbringer](https://universe.leagueoflegends.com/en_US/story/volibear-color-story/) shows worship strengthening Valhir and a Warmother answering him on her own terms. Compare the unsettling silence around Najak with [Udyr’s effort to remain himself](https://universe.leagueoflegends.com/en_US/story/udyr-color-story/). [Ornn’s tales](https://universe.leagueoflegends.com/en_US/story/tales-of-ornn/) preserve the cost to the Hearthblood through oral memory. Let the ruined forge belong to those lost people. [Aurora](https://universe.leagueoflegends.com/en_US/story/champion/aurora/) seeks help for the spirit once commonly called Hestrelk, whom Ornn identifies as Haestryr. Turning her into a mediator between the brothers is a campaign invention. The balance route needs the followers’ fear of losing themselves to make restraint plausible.

**Pledge payoffs** · Followers 102 · Wilds 106 · Restraint 111 · Worship 114. The storm route requires an organised host for 120. The balance route can reach the frontier without that host. Neither ending requires answering WIN.



### Why answer the storm?

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 98 · **[Oath of the Thousand-Pierced Bear](../../common/national_focus/URS_freljord_focus.txt#L18)**<br>`URS_thousand_pierced_oath` | Start | A paw carved into an oath stone, bound with hide cord. | The Bear’s authority grows each time a mortal chooses to answer. | 50 PP for an existing cult.  |
| 99 · **[Ashes of Hearth-Home](../../common/national_focus/URS_freljord_focus.txt#L29)**<br>`URS_ashes_of_hearth_home` | 98 | A battered anvil cooling in a bed of embers. | The destruction of the Hearthblood still divides the brothers and their followers. | 2% stability and a reminder of fixed history.  |
| 100 · **[The Old Ways](../../common/national_focus/URS_freljord_focus.txt#L41)**<br>`URS_the_old_ways` | 99 | An antler marker splitting into diverging trails. | Even believers disagree about what returning to the old ways requires. | Pledge worship, followers, wilderness or restraint. `urs_freljord.1` |

### Worship and transformation

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 101 · **[The Forgotten Shrines](../../common/national_focus/URS_freljord_focus.txt#L53)**<br>`URS_the_forgotten_shrines` | 100 | A fresh offering in an abandoned stone circle. | A shrine lives again only when somebody makes the journey. | Pay for an immediate gathering or receive recruits in two waves. `urs_freljord.2` |
| 102 · **[Gather the Ursine](../../common/national_focus/URS_freljord_focus.txt#L65)**<br>`URS_gather_the_ursine` | 101 | A procession of differently dressed worshippers converging on one hill. | Scattered devotees become a host when they answer one another. | Recruitment and morale spirit plus the followers pledge check. `urs_freljord.200` |
| 103 · **[The Price of the Storm](../../common/national_focus/URS_freljord_focus.txt#L86)**<br>`URS_the_price_of_the_storm` | 102 | A human palm print stretched into a claw in wet clay. | The promise of power is frightening to the family left behind. | 5% war support at the cost of 2% stability.  |
| 104 · **[Call of the Wild Storm](../../common/national_focus/URS_freljord_focus.txt#L98)**<br>`URS_call_of_the_wild_storm` | 103 | A lightning channel above an offering bowl waiting to be filled. | The rite gives worshippers a way to call the storm at a moment of need. | 10 XP and access to a paid 60-day rite.  |

### Hunting grounds and the host

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 105 · **[The Hunt and the Horde](../../common/national_focus/URS_freljord_focus.txt#L110)**<br>`URS_the_hunt_and_the_horde` | 102 | A migration trail circling a shrine and a herd. | Do the followers gather for war or stay to protect the herds? | Mobile experience or reduced supply use at home. `urs_freljord.3` |
| 106 · **[The Claimed Wilderness](../../common/national_focus/URS_freljord_focus.txt#L122)**<br>`URS_the_claimed_wilderness` | 105 | Boundary stones along a well-used animal trail. | Knowing and tending this ground makes the host harder to dislodge. | Doctrine research and a possible road upgrade on existing land. `urs_freljord.200` |
| 107 · **[The Thunder Host](../../common/national_focus/URS_freljord_focus.txt#L152)**<br>`URS_the_thunder_host` | 104 + 106 | Scattered claw marks merging into an ordered column. | The war cry becomes a force that can march and endure together. | Infantry template and a combat spirit. Troops still need raising.  |

### The river and the relic

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 108 · **[The River-City Bargain](../../common/national_focus/URS_freljord_focus.txt#L179)**<br>`URS_the_river_city_bargain` | 100 | A listening stone above a river with a distant settlement reflected in it. | The request must come from the Claw. Has the Bear already answered? | A kept bargain awards PP and support, otherwise stability.  |
| 109 · **[The Terms of the Bear](../../common/national_focus/URS_freljord_focus.txt#L199)**<br>`URS_the_terms_of_the_bear` | 108 | A bowl on one bank and a folded oath cord on the other. | An exchange of offerings and a demand for allegiance are different things. | XP if the bargain was kept, PP otherwise. No new demand.  |
| 110 · **[The Stolen Cauldron](../../common/national_focus/URS_freljord_focus.txt#L217)**<br>`URS_the_stolen_cauldron` | 100 | A great vessel hidden beneath a storm-lit overhang, tracks approaching. | An old theft becomes a present responsibility when hungry neighbours come looking. | Guarding gives XP. The fallback gives stability.  |
| 111 · **[The Ancient Debt](../../common/national_focus/URS_freljord_focus.txt#L236)**<br>`URS_the_ancient_debt` | 110 | A loan tally tied to the vessel’s handle, its other half carried south. | Lending the Cauldron would bind the camps in a way that guarding it cannot. | 75 PP if lending was recorded, otherwise stability and support. `urs_freljord.200` |

### Mortal voices

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 112 · **[The Spirit-Walker's Warning](../../common/national_focus/URS_freljord_focus.txt#L261)**<br>`URS_the_spirit_walkers_warning` | 100 | A human face still visible inside the outline of a bear. | Udyr’s warning concerns the person who remains after the spirit answers. | The actual choice concerns Aurora’s access, mediation or exclusion. `urs_freljord.6` |
| 113 · **[The Witch Between Worlds](../../common/national_focus/URS_freljord_focus.txt#L273)**<br>`URS_the_witch_between_worlds` | 112 | Two overlapping landscapes seen through a small open doorway. | Aurora crosses boundaries on her own search. The host can learn from her. | Mediation gives PP, other routes give doctrine research.  |
| 114 · **[The Forgotten Name](../../common/national_focus/URS_freljord_focus.txt#L298)**<br>`URS_the_forgotten_name` | 113 | An almost-erased name on a stone beside a small spirit trail. | Remembering Haestryr gives a forgotten being an identity beyond the Bear’s feud. | Stability, PP and the worship pledge check. `urs_freljord.200` |

### The demand

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 115 · **[What the Bear Demands](../../common/national_focus/URS_freljord_focus.txt#L321)**<br>`URS_what_the_bear_demands` | 103 + 112 | A claw suspended over a lit hearth at the edge of the forest. | Must the wild reclaim every hearth to remain free? | Choose the storm or the alternate path of restraint. `urs_freljord.7` |

### The storm

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 116 · **[Stormbringer Ascendant](../../common/national_focus/URS_freljord_focus.txt#L334)**<br>`URS_stormbringer_ascendant` | 115 · excludes 117 | A storm front overtaking a row of fence posts. | The followers accept unrest at home in exchange for overwhelming force. | Attack bonuses and lower stability.  |
| 117 · **[The Spirit-Walker's Balance](../../common/national_focus/URS_freljord_focus.txt#L348)**<br>`URS_the_spirit_walkers_balance` | 115 · excludes 116 | Roots prying apart an abandoned wall. | The host learns how to challenge settlement. The player still chooses where to fight. | 25 XP. No demolition or automatic war.  |
| 118 · **[Cast Down the Walls](../../common/national_focus/URS_freljord_focus.txt#L365)**<br>`URS_cast_down_the_walls` | 116 | A storm banner advancing past a deserted boundary marker. | The hardliners are persuading more followers that mercy is weakness. | War support and XP.  |
| 119 · **[The Wild Over the Weak](../../common/national_focus/URS_freljord_focus.txt#L377)**<br>`URS_the_wild_over_the_weak` | 118 | An assembled host raising its standards under gathering thunder. | The war host now has the authority and discipline to act together. | 50 PP and 25 XP. The timed rite is a separate decision.  |

### Restraint and the forge

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 120 · **[Stormbringer](../../common/national_focus/URS_freljord_focus.txt#L389)**<br>`URS_stormbringer` | 119 + 107 | A line of trees holding against the wind beside a sheltered fire. | Mortals can defend wild places while admitting limits to the Bear’s demands. | Stability, reduced attrition and PP gain.  |
| 121 · **[Sanctuaries of the Wild](../../common/national_focus/URS_freljord_focus.txt#L402)**<br>`URS_the_sanctuaries_of_the_wild` | 117 | A ring of untouched trees surrounding an animal track. | A protected place lets people see what restraint preserves. | 5% stability. No new territory.  |
| 122 · **[The Forge and the Storm](../../common/national_focus/URS_freljord_focus.txt#L414)**<br>`URS_the_forge_and_the_storm` | 121 | Two offerings separated by the burned stones of Hearth-Home. | Approaching Ornn means acknowledging a loss the storm cannot undo. | Request reconciliation with an uncertain reply or mark a boundary. `urs_freljord.8` |
| 123 · **[The Pact of the Old Gods](../../common/national_focus/URS_freljord_focus.txt#L426)**<br>`URS_the_pact_of_the_old_gods` | 122 | Two mountain peaks beneath one sky, a narrow gap between them. | Even a refusal can settle where each brother’s followers belong. | PP after acceptance, greater stability for boundaries or a smaller fallback.  |

### The inhabited frontier

| # · Focus | After | What to show | What the player should understand | What completion does |
|---|---|---|---|---|
| 124 · **[The Mortal Frontier](../../common/national_focus/URS_freljord_focus.txt#L448)**<br>`URS_the_mortal_frontier` | 120/123 | A final trail marker where a forest meets cultivated ground. | What will a mortal family encounter when it reaches the edge of the wild? | Fortify eligible borders or choose a domestic accommodation on balance. `urs_freljord.9` |
| 125 · **[The Wild North](../../common/national_focus/URS_freljord_focus.txt#L460)**<br>`URS_the_wild_north` | 124 | A storm over unbroken pine forest with a single trail still visible. | Both paths defend the wild. They leave different reasons to follow the Bear. | Core defence and winter resilience plus support on storm or stability on balance.  |

<a id="sources"></a>
## Reading map and limits

I used the [League Wiki regional index](https://wiki.leagueoflegends.com/en-us/Freljord) through indexed excerpts where direct access was blocked, then retrieved the [Riot regional catalogue](https://universe.leagueoflegends.com/en_US/region/freljord/) and English Universe text. The inventory below distinguishes retrieval from close reading. The country introductions identify the decisive passages. Adjacent-region works were screened for connections, including Noxian logistics, Sylas and the Rune Wars. They carry less weight than a direct account.

[Ashe’s comic](https://universe.leagueoflegends.com/en_US/comic/ashewarmother/issue-4/4/), [Song of Nunu](https://wiki.leagueoflegends.com/en-us/Song_of_Nunu), [Hearth-Home](https://wiki.leagueoflegends.com/en-us/The_Spirit_of_Hearth-Home) and [The Call](https://www.youtube.com/watch?v=mDYqT0_9VR4) have additional visual and adaptation context. Coverage here is through indexes, summaries and project research. This pass did not review every panel, full game, card, voice line, cinematic frame, print source, translation or historical revision. Treat oral tales as testimony and the icon compositions as proposals. In particular, keep the Hearthblood tragedy in the past and the fate of the Cauldron open.

### Biography inventory · 15 regional and four connected

[Anivia](https://universe.leagueoflegends.com/en_US/story/champion/anivia/) · [Ashe](https://universe.leagueoflegends.com/en_US/story/champion/ashe/) · [Aurora](https://universe.leagueoflegends.com/en_US/story/champion/aurora/) · [Braum](https://universe.leagueoflegends.com/en_US/story/champion/braum/) · [Gnar](https://universe.leagueoflegends.com/en_US/story/champion/gnar/) · [Gragas](https://universe.leagueoflegends.com/en_US/story/champion/gragas/) · [Lissandra](https://universe.leagueoflegends.com/en_US/story/champion/lissandra/) · [Nunu & Willump](https://universe.leagueoflegends.com/en_US/story/champion/nunu/) · [Olaf](https://universe.leagueoflegends.com/en_US/story/champion/olaf/) · [Ornn](https://universe.leagueoflegends.com/en_US/story/champion/ornn/) · [Sejuani](https://universe.leagueoflegends.com/en_US/story/champion/sejuani/) · [Trundle](https://universe.leagueoflegends.com/en_US/story/champion/trundle/) · [Tryndamere](https://universe.leagueoflegends.com/en_US/story/champion/tryndamere/) · [Udyr](https://universe.leagueoflegends.com/en_US/story/champion/udyr/) · [Volibear](https://universe.leagueoflegends.com/en_US/story/champion/volibear/)

[Brand](https://universe.leagueoflegends.com/en_US/story/champion/brand/) · [Darius](https://universe.leagueoflegends.com/en_US/story/champion/darius/) · [Ryze](https://universe.leagueoflegends.com/en_US/story/champion/ryze/) · [Sylas](https://universe.leagueoflegends.com/en_US/story/champion/sylas/)

### Story inventory · 27 retrieved texts

**Kinship, shelter and reputation** · [The Harder Path](https://universe.leagueoflegends.com/en_US/story/ashe-color-story/) · [A Smoldering Coal](https://universe.leagueoflegends.com/en_US/story/tryndamere-color-story/) · [Tomb of the Troll Boy](https://universe.leagueoflegends.com/en_US/story/braum-color-story/) · [A Well-Earned Tip](https://universe.leagueoflegends.com/en_US/story/gragas-color-story/) · [Frozen Hearts](https://universe.leagueoflegends.com/en_US/story/frozen-hearts/) · [Stone Cold](https://universe.leagueoflegends.com/en_US/story/nunu-color-story/)

**Winter, the river and southern contacts** · [Silence for the Damned](https://universe.leagueoflegends.com/en_US/story/silence-for-the-damned/) · [Dead of Winter](https://universe.leagueoflegends.com/en_US/story/dead-of-winter/) · [A Walk with the Voices](https://universe.leagueoflegends.com/en_US/story/udyr-color-story/) · [The Shackles of Belief](https://universe.leagueoflegends.com/en_US/story/shackles-of-belief/) · [The Winterspike Road](https://universe.leagueoflegends.com/en_US/story/darius-color-story/)

**The prison and those it touches** · [The Legend of the Frozen Watchers](https://universe.leagueoflegends.com/en_US/story/legend-of-the-frozen-watchers/) · [The Eye in the Abyss](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/) · [The Dream Thief](https://universe.leagueoflegends.com/en_US/story/dream-thief/) · [A Feast Fit for A King](https://universe.leagueoflegends.com/en_US/story/feast-fit-for-a-king/) · [The Hunter Hunted](https://universe.leagueoflegends.com/en_US/story/gnar-color-story/) · [Snow Day](https://universe.leagueoflegends.com/en_US/story/snow-day/)

**Worship and the cost of the old feud** · [Stormbringer](https://universe.leagueoflegends.com/en_US/story/volibear-color-story/) · [The Lost Tales of Ornn](https://universe.leagueoflegends.com/en_US/story/tales-of-ornn/) · [The Voice from the Hearth](https://universe.leagueoflegends.com/en_US/story/ornn-color-story/)

**Wider context screened** · [From The Ashes](https://universe.leagueoflegends.com/en_US/story/from-the-ashes/) · [An Old Friend](https://universe.leagueoflegends.com/en_US/story/ryze-color-story/) · [Proclamation of the Trifarix](https://universe.leagueoflegends.com/en_US/story/proclamation-of-the-trifarix/) · [The Principles of Strength](https://universe.leagueoflegends.com/en_US/story/trifarian-legion/) · [The Recruit](https://universe.leagueoflegends.com/en_US/story/sylas-color-story/) · [Turmoil](https://universe.leagueoflegends.com/en_US/story/turmoil/) · [Shadow and Fortune](https://universe.leagueoflegends.com/en_US/story/shadow-and-fortune-story/)

### Art review

The four linked national art chats produced the first three drafts each. The regional review revised the Avarosan opening and completed the remaining 31 Avarosan previews. All twelve original opening exports match one 94 × 86 image. Avarosa and Ursine previews use 94 × 86. Winter’s Claw and Frostguard use 100 × 88. Compare at actual pixel dimensions in the [local review viewer](<E:/Local Repo/Runeterra-diagnostics/Freljord 125/Freljord.html>). If selected for installation, check canvas alignment, frame and shine in game. Only the Avarosan set has been installed locally.


## Avarosan icon review · 12 December 2026

Compared all 34 installed icons at game size and enlarged against their focus descriptions and effects. The author approved replacing **The Warmothers’ Council**. The previous composition invented three leaders and put one above the others. Equal seats now convey shared authority. The four seats and textile patterns are an illustration, not a fixed number of voting clans. Existing sprite and shine bindings remain in place.

| Review priority | Focus | Possible misreading and proposed correction |
|---|---|---|
| First | 28 · Guardians of the Blue | A cut gem in paws suggests acquiring treasure. The earlier choice determines a spirit or stability and experience. A small and a large trail leaving an open shelter would give the travellers agency. |
| Second | 11 · A Voice for Every Clan | The largest raised disc bears Ashe’s crest, with smaller blank discs below. These look like coins and imply rank. The focus awards political power and can honour the council pledge. A speaking staff passing between different sleeves would convey representation. |
| Third | 19 · Defenders of the Weak | The crest on the door and the tiny figure can read as a locked Avarosan fortress. The player can seek instruction, support Braum’s travels or train locally. Show the door at an angle sheltering a visible family. |
| Watch | 18 · The Bloodsworn Pact | The paired rings could suggest a new wedding. The pact already exists and the choice concerns command. Keep the rings as a reminder of the bond, with an oath band on a war standard as a possible alternative. |
| Watch | 21 · The Bloodsworn Vanguard | The single horned helm may imply Tryndamere always commands. Local captains and auxiliaries are possible. A formation behind the standard could make the conditional role clearer. |

The other 28 icons have no comparable identity or reward mismatch at this review scale. The travellers in 2 represent the Ebrataal survivors. The motifs on 8, 24, 33 and 34 are illustrative and do not establish named clan participation. Only 9 changed. The five remaining candidates were approved the following day.


## Avarosan replacements · 13 December 2026

The author approved new art and local installation for 11, 18, 19, 21 and 28. Each replacement uses the existing sprite, mask and shine. The prior versions are retained in the comparison gallery. Gameplay and localisation are unchanged.

[Tryndamere’s biography](https://universe.leagueoflegends.com/en_US/story/champion/tryndamere/) connects refuge for his clan to becoming Ashe’s only bloodsworn. The 990 start already includes their marriage. Focus 18 resolves their commitment through the event `ava_freljord.5`. Focus 21 trains the warband according to that outcome. The latter is the mod’s military interpretation of the oath. The new red standard and speaking staff are visual metaphors, not claims about canonical heraldry or customs.
