# Ionia overhaul: lore synthesis and design direction

9 December 2026 · Reading passes 1 and 2 · Verdict in §7 · For author review · No game files changed

This record sets the author's Ionia lore material (pasted 9 December) against what the checkout implements today. It inventories every lore item by category, notes whether the mod already uses it, and proposes a structure for redesigned focus trees. It builds on the [Ionia development ledger](<Ionia Development Ledger.md>), the [lore and storyline register](<Lore/Ionia/README.md>) and the [regional planning record](<Ionia Regional Planning.md>), and does not repeat them.

Status words: **Covered** means a working focus, decision, spirit, event or character uses the item. **Partial** means the name appears but carries no lore weight or sits in the wrong place. **Missing** means it is absent from every Ionian file. Lore marked *(material)* comes from the author's paste. Lore marked *(verify)* is general League knowledge to check against Riot sources before it goes into script.

---

## 1. Where Ionia stands in the checkout

### 1.1 The map at 990

Thirty-five states, 56 to 90, all cored by ION. Geography as it appears on the map:

| Area | States | Owner at 990 |
| --- | --- | --- |
| Main island, west and centre | 83 Navori, 84 Omikayalan, 85 Heart of the Navori (capital, Placidium), 86 Ionian Wilderness, 87 Kinkou Hearthland, 88 Azure Farms, 89 Weh'le, 90 Garden of Forgetting, 80 Northern Approach, 81 Ancient Hills, 82 Lesser Bluffs | ION (Navori) |
| Main island, south-east lobe | 77 Vastayan Hills | ION |
| Shon-Xan | 79 Shon-Xan (north-east coast strip), 78 Southern Shon-Xan (south-east tip beyond 77) | SXN, **not contiguous** |
| North-east islands | 71 Hirana, 72 Ralin, 73 Nature's Retreat, 74 Oulin, 75 Qaelin, 76 Mid Isles Pass | ION |
| South peninsula | 65 Epool, 66 Bahrl, 67 Wuju | BHL |
| Occupied south coast | 68 Bahrli Outpost, 69 Fae'lor (island), 70 Southern Boundary | NIO (Noxian subject) |
| Zhyun island (south-east) | 60 Zhyun, 61 Swirl Rock, 62 Zhyun's Pass, 63 Raikkon, 64 The First Hills | ZHY |
| Houhjo islands (far south-east) | 56 Sudaro, 58 Ghetu Seabed, 59 Galrin; 57 Nistaram | HJO; 57 stays ION |

Every state is `town` category with almost the same spread of base resources. Whipwillow, the Ionian regional resource, is placed in five ION states (72, 73, 74, 83, 86), and nothing consumes it yet.

### 1.2 What a fresh 990 game actually loads

**This is the largest gap.** `history/countries/ION - Ionia.txt` sets `ION_navori_province`, and that flag selects `ION_navori_focus`, which has **7 focuses plus 4 joint focuses**. The 58 council, constitution, Orders and Groves, Spirit Road and coast focuses written since 28 November (16 tree-local council focuses plus 42 that are already `shared_focus`) load only when that flag is absent, which means only in saves started before the provincial split:

| Branch (file) | Focuses | Fresh 990 start? |
| --- | --- | --- |
| Council, levy platforms and Bahrl opening (`ION_coastal_watch.txt`) | 16 | No |
| Constitution: Provincial Compact, Joint Assembly, National Mandate, Covenant of the Groves (`ION_constitution.txt`) | 19 | No |
| Orders and Groves: Kinkou, Shadow, Golden Demon, Quinlons, Wuju, Fae'lor (`ION_orders_groves.txt`) | 11 | No |
| Spirit Roads: Yasuo and Yone, Ahri, Varus, Yunara (`ION_spirit_road.txt`) | 6 | No |
| The coast and the frontier (`ION_coast.txt`) | 6 | No |
| Navori provincial tree (`ION_provincial_990.txt`) | 7 | **Yes** |
| Joint provincial tree (`ION_provincial_joint_focus.txt`) | 4 | **Yes** |
| Bahrl, Shon-Xan, Houhjo, Zhyun | 6, 7, 10, 10 | **Yes** |
| Noxian Ionia (`NIO_politics.txt`) | 30 | **Yes** |

So the provincial split was made, but the content did not move with it. Most of the lore work is unreachable in a new game. The decision categories (Champion Accords, Temple Appointments, frontier, Fae'lor crises) are partly reachable because they gate on tags or state ownership instead of the tree.

All four provincial trees use the same pattern: a council, then a choice between a defensive charter and a command charter, then 4 to 7 local focuses.

### 1.3 Army, people, starting spirits

- **Army.** 34 divisions, every one on the same ten-infantry `Kinkou` template. The names (Monastery Guard, Ionian Peasant, Wuju Student) suggest different schools, but the units are identical.
- **Characters.** ION has 15 champions (Irelia, Karma, Shen, Zed, Xayah, Rakan, Akali, Master Yi, Kayn, Yasuo, Kennen, Wukong, Lee Sin, Riven, Shaito), plus Kalan for NIO and 20 generic high-command officers. Champions from the author's list with **no Ionian character**: Sett, Ahri, Syndra, Jhin, Hwei, Ivern, Yone, Varus, Yunara and Lillia. Xin Zhao appears only as a Demacian visitor, and Udyr exists only as Freljord's `WIN_udyr`.
- **Starting spirits.** ION: The Unhealed Wound, The Placidium of Navori, The Navori Fighting Pits. BHL: Ashes of Wuju, The Shadow of Bahrli Outpost. SXN: Councils, Schools and Tribes; The Kinkou at Xuanain; Vlonqo Petal Ink. HJO: Two Island Councils. ZHY: Shadow of the Golden Demon. NIO: Trifarian Garrison, The Warded Pool, Kalan's Bargain.

### 1.4 Places that sit in the wrong spot

| Item | Lore placement | Checkout |
| --- | --- | --- |
| Lhotlan village, the Lhradi Forest (Xayah, Rakan) | Qaelin *(material)* | Vastayan content hangs on 77 Vastayan Hills; Qaelin (75) has no identity |
| Vlonqo | Harvest festival town *(material)* | Victory point of state 77 (ION), but the Vlonqo Petal Ink spirit belongs to SXN |
| Temple of the Jagged Knife (Order of Shadow) | Zhyun *(material)* | Absent; Shadow content is anchored in Navori and the Kinkou Hearthland |
| Shojin Monastery | Not placed in the material | **Absent from the mod entirely** |
| Hirana, Ralin, Qaelin, Oulin | A distinct north-east cluster with its own monasteries, vastaya and House Quenjo *(material)* | Held by Navori and treated as ordinary Navori land |
| Shon-Xan | One province | Two unconnected states at opposite ends of the main island |
| Generic map names | — | Northern Approach, Ancient Hills, Lesser Bluffs, Mid Isles Pass, Nature's Retreat, Ionian Wilderness, The First Hills, Southern Boundary |

### 1.5 A chronology anchor in the material

The Hirana infobox dates the **First Noxian-Ionian War to 984–989 AN** *(material)*. The ledger lists exact war years as an open question. If this is adopted, the 990.1.1 start falls in the **first year after the war**. Ionia at the start is not an old peace but a raw aftermath: blossoms not yet returned, scars unhealed, provinces only starting to decide what binds them. Riot's "twelve years ago" describes a later narrative present, so it can serve as the distance to the endgame rather than to the start.

---

## 2. The lore register

Every item from the material, grouped by the categories the author named, with its status and a tangible hook. Hooks are proposals.

### 2.1 Values

| Lore | Status | Hook |
| --- | --- | --- |
| Balance: harmony between the spirit and material worlds, the cornerstone of Ionia *(material)* | Partial (prose only) | The central national mechanic (§3.1) |
| Self-sufficiency and isolationism, historically neutral *(material)* | Missing | Isolation pole of the Balance; a neutrality route with defensive and spiritual strength |
| No standing army; war is a philosophy taught in schools *(material)* | Partial (all units share one template) | Schools of War (§3.4) |
| Pursuit of enlightenment, though Ionians are "as driven by hate, lust, anger and love as any Runeterran" *(material)* | Missing | Events in which ideals fail, such as corruption, vendetta and vigilantes |
| Respect for ancient ruins, even when no longer understood *(material)* | Missing | A decision: survey or leave the old battlefields in the mountain passes (secrets, §2.9) |
| Humane prisons, except those run by extreme factions *(material)* | Missing | Zhyun's justice branch: Tuula and prison reform |

### 2.2 Places

| Place | Lore *(material)* | Status | Hook |
| --- | --- | --- | --- |
| The Placidium of Navori | Great Stand; sanctuary for self-understanding | Covered (spirit, landmark, focuses) | Keep as the national centre |
| Hirana Monastery (Ralin) | School of Learning; self-control; redirection of strikes; sheltered Udyr; Lee Sin blinded himself defending it; Ryze and Sona were ambushed there by the Brotherhood | Partial (Lee Sin appointment needs it) | The Hirana branch: spirit-realm study, Udyr's friendship with the Freljord, the Brotherhood ambush as a crisis |
| Shojin Monastery | Healing arts; Dragon spirit; Lee Sin raised there; Udyr helped defend and rebuild it | **Missing** | Needs a mod placement (§5, decision 4); Teachings of the Dragon branch |
| Lhotlan / Lhradi Forest (Qaelin) | Endangered Lhotlan vastaya, Xayah and Rakan | Partial (wrong state) | Move Vastayan content to Qaelin 75, or let 77 and 75 hold different tribes |
| Qaelin Highlands, Jiekkasja | North-to-south mountains; a southern highland settlement | Missing | VP and state names; highland levy or monastery content |
| Quenjo Estate | House Quenjo and Lady Yevnai; Zed visited while hunting Jhin | Missing | Noble-house politics: the one named landed house in the material |
| Zhyun | Mountainous southern island; had its own council before the invasion; most-spoken dialect | Covered (ZHY tree, council) | The cultural and linguistic heartland (§3.3) |
| Kashuri Armories | Swords and bows, then poor copies of hextech, now magic-infused weapons such as Jhin's pistol-rifle | Partial (one ZHY focus) | Ionian arms research (§3.5) |
| Tuula and Tuula Prison | Fortified prison for Ionia's worst criminal; Jhin released by corrupt politicians | Partial | Justice and corruption chain |
| Temple of the Jagged Knife | Order of Shadow seat; ransacked by Gangplank | **Missing** | Shadow's real seat on Zhyun; Bilgewater grievance |
| Nanthee | Small port where Piltover ships dock; bombed by Jhin | Partial | Piltover trade gateway |
| Raikkon | Berries for tattoo ink; Xin Zhao's birthplace; Lucian hunted the Black Mist there | Covered (berry trade) / Missing (Mist, Xin Zhao) | Harrowing exposure; Xin Zhao's homecoming |
| Kotha | Village destroyed by Jhin, still in ruins | Covered (rebuild focus) | Keep |
| Jyom Pass, Ghajan River | Blossom Festival site where Jhin was captured | Missing | The Spirit Blossom festival's home on Zhyun |
| Holn | Statue of Kusho, who banished the demon Zogao; where Zed killed Master Althon | Missing | Kinkou memory site; a demon seal |
| Olgathee Forest | Shen banished a demon | Missing | Demon-seal decisions (§2.9) |
| Temple of Raishai | Pacifist Kinkou acolytes; war unrest drew evil spirits; Kennen dispelled them | Partial (Kennen's home) | Spirit unrest as a consequence of war |
| Thonx and the Kwol Tavern | River-cavern taverns; where Zed's hunt for Jhin began | Missing | Event location |
| Shual, Sotka River, Swirl Rocks, Zhyunia | Settlements on Jhin's trail; a festival bombed | Partial (names only) | Event and VP names |
| Azure Farms | Yellow crabs answer offerings to sea spirits | Partial (state name only) | Offering decision tied to the food economy (§2.11) |
| Garden of Forgetting, Weh'le, Omikayalan | State names | Partial / missing | To be filled from later material |
| Fae'lor | Syndra's sealed pool; Kalan's governorship | Covered (NIO) | Keep |
| Galrin, Sudaro, Ghetu, Nistaram, Pallas | Houhjo; Lucian at Sudaro | Covered (HJO tree) / Missing (Mist) | Harrowing exposure |
| Bahrl region | Bahrl jays | Covered (Bahrl opening) / Missing (jays) | Flavour |
| Vlonqo | Harvest festival; Rakan sang old vastayan songs there | Partial | Harvest festival (§2.11) |

### 2.3 Groups and organizations

| Group | Lore *(material)* | Status | Hook |
| --- | --- | --- | --- |
| Hirana Order | Personal harmony; deplores violence but redirects attacks | Missing | Defensive school (§3.4) |
| Shojin Order | Healing martial arts; rapid recovery; Dragon spirit; Lee Sin's order. Named acolytes: Hui Ning (Eye of the Dragon), Kaiyan (Horns), Ying Yue (Claws), plus unnamed Scales and Tail | **Missing** | The Five Aspects of the Dragon as five focuses and five officers (§3.4) |
| Kinkou Order | Preserve balance; a triumvirate of Shen, Kennen and Akali holding three duties (Watching the Stars, Coursing the Sun, Pruning the Tree); Akali has left | Covered (Orders and Groves, appointments) | The vacant third seat as a live question; the three duties as three focuses |
| Navori Brotherhood | Ultranationalists formed in the invasion; want one rule over Ionia; attack Ionians who disagree, Irelia included | Covered (National Mandate, Shaito) | Pole of the Balance; unification by force |
| Order of Shadow | Forbidden shadow arts; kill those who refuse to learn; Zed took over the Kinkou monastery | Partial (a compact and volunteers only) | Its own route at the dark-arts pole |
| Wuju Order | Total spiritual awareness; Master Yi the last master; teaches Wukong | Covered (BHL spirit, Wuju focuses) | Keep; Wuju as the attack school |
| Village councils and regional administrations | Each village has a small council; regions disagree in philosophy *(material)* | Covered (moots, councils) | Keep as the base political grain |
| House Quenjo | Landed house | Missing | Noble-house hook |
| Navori fighting pits | — | Covered (spirit) | Sett's home *(verify)* |
| Lhotlan tribe and other vastaya | — | Covered (Covenant, quinlons) | Keep and re-home |
| Bone washers | Clean and collect remains after sky burial *(material)* | Missing | Funerary custom (§2.11) |

### 2.4 Languages

| Lore *(material)* | Status | Hook |
| --- | --- | --- |
| Many dialects; Zhyun is the most spoken, possibly descended from ancient Ionian | Missing | **A real social issue:** a unified state standardises on the Zhyun dialect, while a federation keeps the dialects. The focus "One Tongue for the Placidium" trades administration bonuses for provincial resentment |
| Ancient Ionian, still used in Karma's mantras: *Phaela* (tranquility), *Saeri* (magic), *Jya* (pain) | Missing | Focus and spirit names on the Karma path |
| Vastayan Baraashi: *Om* (magic), *Vi-om* (wild magic), *Mu'takl* (blood traitor), *Ouulavaash* (farewell), *Taitah be tervaash* (rest well) | Missing | Covenant of the Groves names; *Mu'takl* as the name of a betrayal event |
| Kinship terms: O-ma, O-fa, Emai, Fa'ir, Anar, Svasa | Missing | Event text |
| *Khumaia* (Gatekeeper), *Rakhsasum* (Collector), *Nargui* (No One), *Khada* (Golden Excellence) | Missing | Spirit and myth names |
| Kennen's portal words; Yunara's *Aion Er'na* | Partial | Kinkou and Yunara chains |
| Ancient Ionians called foreign lands the "Third Lands" | Missing | Name for the isolation route's attitude to the outside world |

### 2.5 Design and architecture

From *All That Glitters…* *(material)*: no sharp corners, with every edge flowing into the next; two Ionian whipwillows bent into an entrance arch with bark so white it seems painted; temples carved into living rock with arched, bas-relief roofs; mosaics of coloured glass; ivory tablets of Shojin parables on bronze pillars; idols of jet; gold-trimmed warrior statues on porphyry and jade; garlands of golden orchids; red and blue blossoms. Also: paper lanterns released at temples, and a serpent crest in white, teal green and honeysuckle that resembles Karma's Mantle of Decorum.

Hooks: the icon brief for new focuses (the [faction style guide](<Focus Icon Faction Style Guide.md>) should gain these motifs); whipwillow woodweaving as a construction and fort mechanic; the crest colours for the unified-Ionia flag.

### 2.6 Research and technology

| Lore *(material)* | Status | Hook |
| --- | --- | --- |
| Traditionally low-tech weapons; swords and bows from Kashuri | Partial | Starting position |
| Kashuri's poor copies of Piltover hextech weapons | Missing | A middle research tier that is cheap and unreliable |
| Kashuri's magic-infused weapons such as Jhin's Whisper, stored at the armouries and issued only to bearers authorised by the regional authorities | Missing | A signature Ionian arms line. The authorisation rule becomes a law: arm the provinces, or keep the weapons in the armouries |
| Piltover weapons bought at Nanthee and modified for magic-rich land | Missing | Trade-and-adapt research path through Piltover relations |
| Woodweaving and whipwillow | Partial (resource only) | Construction, forts and ships ("boats of fallen branches" is in the resource record) |
| Healing arts: Shojin meditation, serpentleaf healers | Partial (HJO) | Medical and recovery techs |
| Spirit Pacts selector on the Arcane Magic research page | Existing | Connect it to the trees |

### 2.7 Magic

| Lore *(material)* | Status | Hook |
| --- | --- | --- |
| A thin veil between the spirit and material realms, thinnest in wild forests and mountains | Missing as a mechanic | State-level veil and scar modifiers (§3.6) |
| Natural magic suffuses the land, and the land fought Noxus | Partial (prose) | A defence bonus on cored land, scaled by the Balance |
| Spirit of the Dragon (Shojin), the Dragon's Rage | Missing | Shojin branch |
| Kinkou balance and spirit portals | Partial | Kinkou branch |
| Forbidden shadow arts; thirst for dark arts rising | Partial | Dark-arts pole of the Balance |
| Wild magic restricted by quinlons | Covered | Keep |
| Karma's spirit and her past lives | Covered (Karma routes) | Keep |

### 2.8 Magical artifacts

| Artifact | Lore | Status | Hook |
| --- | --- | --- | --- |
| Rhaast, the Darkin scythe (Kayn) | *(material, champion list)* | Covered (Fae'lor crises) | Keep |
| Varus, Darkin bow | — | Partial (Spirit Road) | Needs a character |
| Aion Er'na (Yunara) | *(material)* | Partial | Yunara character and seal chain |
| Jhin's Whisper | Kashuri-made *(material)* | Missing | Kashuri research milestone |
| Karma's Mantle of Decorum | Resembles the crest *(material)* | Missing | Unification ceremony |
| A World Rune at Hirana? | Ryze visited Hirana looking for the World Runes *(material)* | Missing | Secret (§2.9) |
| Ivory Shojin parables | *(material)* | Missing | Flavour for Teachings of the Dragon |

### 2.9 Secrets

| Secret | Basis | Hook |
| --- | --- | --- |
| Why Ryze came to Hirana | His search for the World Runes *(material)* | A hidden chain. The monks may or may not hold something; the Brotherhood ambushed him there |
| Syndra's pool at Fae'lor | Covered | Keep |
| Who freed Jhin | Corrupt Ionian politicians *(material)* | An investigation event: the council has traitors |
| Demons sealed at Holn (Zogao) and Olgathee | Kusho and Shen *(material)* | Seals that weaken as the Balance tips or Kinkou trust falls |
| Ruins of ancient wars in the mountain passes | *(material)* | Survey or leave alone; Darkin traces (links to Varus and Zaahen) |
| Lunari hidden in Ionia | Diana is searching *(material)* | A link to the Targon content |
| The Aspect of the Moon in Ionia | Nami is searching *(material)* | A link to Targon, from the Marai side |

### 2.10 Conflicts, strife and social issues

| Issue | Basis *(material)* | Status | Hook |
| --- | --- | --- | --- |
| Isolationist pacifism (Shojin, Kinkou) against militarised unification (Brotherhood, Shadow) | Riot's regional text | Partial | **The Balance** (§3.1) |
| Vigilantism and militarisation | Riot | Partial | Vigilante events; the Navori Highwayman *(LoR card)* |
| Vendetta against Noxus | Riot | Partial | Revanche route |
| Noxian settlers who stayed and join the Spirit Blossom, met with unease | Spirit Blossom text | Missing | A coexistence or expulsion decision for NIO and its neighbours |
| Enmity toward Bilgewater after years of coastal raids | Relations text | Missing | Coastal defence, reparations, a privateer question |
| Zaun chemical war crimes (Singed) left physical and spiritual scars | Relations text | Missing | State scar modifiers and a war-crimes reckoning (§3.6) |
| Shadow Isles Harrowings | Relations text; Lucian at Raikkon and Sudaro | Missing | Harrowing events on the southern coasts |
| Corruption: Jhin freed by politicians | Zhyun text | Missing | Justice chain |
| Riven tried for Elder Souma's murder, then extradited to Noxus | Related champions | Covered (Riven testimony) | Extradition as a diplomatic choice |
| War orphans (Sona's orphanage) | Related champions | Missing | Relief branch |
| Kinkou schism and the vacant seat | Organizations text | Partial | Live question |
| Viego's Ruination corrupted Karma | Related champions | Missing | A crisis event: the national voice of balance falls |
| Spirit unrest drawn by war's turmoil (Raishai) | Zhyun text | Partial | Spirit incidents scale with war scars |

### 2.11 Wildlife, festivals and myth

| Lore *(material)* | Status | Hook |
| --- | --- | --- |
| Interdependence with fantastical fauna as the source of thriving | Missing | Recovery of the land as a national goal |
| Yellow crabs at the Azure Farms answer offerings to sea spirits | Missing | A seasonal decision: offer, and if the spirits accept, a food or manpower boon |
| Rivers of grass farmed by landfishers attuned to magic | Missing | An agriculture decision that needs a balanced veil |
| Cloud drinkers, whose song is heard from the villages | Missing | Flavour; an omen event |
| Lighted lilies (Lake of Lighted Lilies) | Missing | Flavour or VP |
| Bahrl jays | Missing | Flavour |
| More than 200 species of talking dragons | Missing | A dragon envoy event chain; the Shojin Dragon |
| Spirit Blossom: the veil opens; the war stopped the blossoms, which later returned | Partial (ZHY focus) | **The blossoms' return as a recovery milestone** (§3.6) |
| Harvest festivals, such as Vlonqo's | Missing | A seasonal stability and food event |
| Spirit gods guarding forests and spirit trees | Missing | Grove sites |
| The Gatekeeper, the Collector, the Taker (Kindred) | Partial | Afterlife myth: warriors who cannot move on are the Collector's prey, a frame for veterans' trauma |
| Saga of the First Lands: the sage of the skies, the spring wings, the guardian of Autumn Valley | Missing | Seasonal-guardian events; the Autumn Valley guardian grants battle blessings |
| Shon Xan poem of the Footsteps that bring new vine and leaf | Missing | Shon-Xan flavour; possibly Ivern *(verify)* |
| Teachings of the Dragon: five tenets | Missing | Shojin branch (§3.4) |
| Sky burial | Missing | A funerary custom with a manpower or casualty event |

### 2.12 Foreign relations

| Country | Lore *(material)* | Status | Hook |
| --- | --- | --- | --- |
| Noxus | Invasion under Darkwill for magic and immortality; Swain withdrew; vendetta | Covered (NIO, coast) | Keep; revanche against coexistence |
| Bilgewater | Pirate raids during the war; deep enmity; Gangplank sacked the Jagged Knife | Missing | Coastal raid events and a reckoning |
| Piltover | Regular trade; Nanthee docks; adapted weapons | Missing | Trade and arms |
| Zaun | Chemical war crimes | Missing | Scars, reparations, trials |
| Demacia | Opposed Noxus but could not prevent the disaster; Xin Zhao and Sona are Ionian-born | Partial (Xin Zhao visit) | Ambivalent relations; a Xin Zhao homecoming |
| Freljord | God-Willow destroyed by stranded Freljordians; Udyr and Lee Sin's friendship | Missing | Hirana and Shojin link to the Freljord content |
| Shadow Isles | Harrowings | Missing | Southern coast events |
| Targon | Diana searching for Lunari | Missing | Link to the Targon tree |
| Shurima | Taliyah trained by Yasuo; existing SHU Ionian branch | Partial | Taliyah's Ionian years as a SHU–ION link |
| Marai | Nami searching for the Aspect of the Moon | Missing | Link to Targon |

### 2.13 Reading pass 2: the orders (Order of Shadow, Kinkou, Shojin, Navori Brotherhood, Temple of Thanjuul)

Material pasted later on 9 December. Items already in §2.1–2.12 are not repeated.

| Category | Lore *(material)* | Status | Hook |
| --- | --- | --- | --- |
| Place | **Temple of Thanjuul** ("Shadow Temple"): south-eastern Navori, steppe; the Great Kinkou Temple of Navori and main base under Kusho; Shen, Akali and Kennen lived there; seized by Zed during the siege of **Thanze** | Missing. The Shadow site trigger checks state 83 (forest, west-south-west), and 87 is the Kinkou site | The Order's seat (§7, V5) |
| Place | **Puboe**: the Order's prison town; Xayah and Rakan freed Akunir, consul of the Sodjoko tribe | VP 5991 exists in state 80; no content | Shadow prison; vastaya rescue chain. It is also the lore's exception to Ionia's humane prisons |
| Place | Kusho's fortress, the Brotherhood's Zhyun base; the statue of Kusho where Althon died; the White Cliffs Inn; the Temple of Xuanain (neophytes attacked by raiders); the Temple of Raishai (acolyte Hayda) | Xuanain is named in the SXN spirit; Raishai is Kennen's home; the others are missing | Event locations for §7 V8 |
| Group | **Yánléi** ("The Tears"): protect Ionia and crush any enemy of its rule; total militarisation; temples mainly in Navori and Shon-Xan. Members: Shi (seer), Ysdra (Keeper of the Box of Shadows), Kayn, Ren Shadowblade, Royce (ex-Noxian child soldier), Yusari (vastaya), Jovn †, Nakuri † | Partial: patrol remit, witnessed or sealed patrols, Zed's appointment under the Mandate and the Unlit Council, all reachable only in legacy saves | Orders layer (§7 V7) |
| Group | **Kinkou triumvirate**: Eye of Twilight (Watching the Stars: Shen; before him Kusho and Bhinan), Fist of Shadow (Pruning the Tree, which also trains the order's assassins: Tagaciiry, Lao, Yunara, Mayym, Akali; vacant now that Akali is a rogue), Heart of the Tempest (Coursing the Sun, conveying judgments: Kennen, the only holder ever). The order began with the Eye and the Fist; Kennen added the Heart. Mayym's choice for Fist was Faey; Kusho's choice for Eye was Zed. The Keeper of Masks is a spirit that guards secrets and initiates acolytes. Other members: Masa ("Crashing Thunder"), Rissu ("Silent Storm"), and the Xuanain neophytes Hisso, Isa, Omi, Taij, Xenn and Yajiro | Partial: Kinkou wards, temple appointments | The vacant Fist seat as a live choice |
| Group | **Shojin**: led by Lee Sin, Shojin Dragon Master; allied with the Hirana Order; opposed to the Trifarian Legion. Five Teachings: listen with focus, act with compassion, think with clarity, strive with all might, move with grace. "To the weary, vigor; to the sick, comfort; to the lost, light; to the shaken, balance; but for the tyrant, the Dragon breathes fire." | Missing | Five-focus branch; an anti-occupation bonus |
| Group | **Navori Brotherhood**: born from Irelia's resistance, it turned aggressive when she was not the hardcore leader it wanted. Its leader is publicly unknown and secretly Kusho. It took the young and able village by village during the war; tried to kill Irelia; sent Jhin on missions; attacked Hirana after the war (Ryze and Sona defended it); has a Kashuri faction and Highwaymen. Secret greeting: "As the tree burns, so do we. End the enemy. Calm is the ocean before the storm." | Covered as the National Mandate; Shaito chairs the mandate | Hidden-patron chain; coercive levies |
| Magic | **Shadow ichor**: a by-product of Quinlons filtering out negative magic; limited and very slow to regenerate; caps the Order's size. Drunk: intense and brief. Tattooed: lasting, controlled, weaker. Users risk being consumed by shadow or demons; chains and null-scrolls burn it out, faster with mages or Quinlons. Nocturne was made by the same magic | Missing; the Quinlons exist as vastayan custody sites (73, 77) | Ties the Shadow, the vastaya and the existing Quinlon talks to one resource (§7 V7) |
| Artifact | **The Tears of the Shadow** (the black box, "not of this world"), kept by Ysdra; Kusho consumed the Tears at his death. Xolaani's Darkin weapons are guarded by the Wuju. The Darkin Glaive was safeguarded by Yunara in the spirit realm | Missing | Hidden-patron finale; a Wuju raid in Bahrl |
| Secret | Kusho faked his death with Zed's help, led the Brotherhood from the final days of the invasion, and freed Jhin so that fear would unite Ionia. Zed became the Kinkou's enemy on purpose to keep their mission pure | **Already hinted**: the Golden Demon Docket carries "an authorization attributed to Kusho" and "a second hand… a patron" | The hidden-patron chain (§7 V8). This resolves "Who freed Jhin" in §2.9 |
| Conflict | Kinkou against Shadow: war, then the **Code of Tuonn and Vettan** armistice with a zone for each order "for the next few years", broken during the Return of Jhin. Brotherhood against anti-militarisation holdouts (Althon, the Elder of Nanthee). Brotherhood against Shadow after Kusho's death. Shadow against the vastaya (magic, captives). Shadow against the Wuju. Akali's vendetta against Zed for her father Tahno. Child soldiers (Kayn, Royce) | Partial (the patrol remit is a written remit) | §7 V7 and V8 |
| Chronology | Kusho took over the Brotherhood in the final days of the invasion. The armistice lasted "the next few years". The Return of Jhin, including the bombing of Nanthee, came after that | **Conflicts with ZHY texts**, which already say Jhin walked free and Nanthee was bombed at 990 | §7 V4 |

---

## 3. Design direction (proposal)

### 3.1 The national mechanic: Balance

The material makes one question run through everything: will Ionia keep its balance or pay for peace with it? HOI4's balance of power system fits this directly, and the checkout already uses it for Targon, Shurima, Xerath, Nazumah, Piltover and Zaun (`common/bop/`).

- **Left pole, The Old Ways:** isolation and pastoral restoration. Sponsors are the Shojin, the Kinkou, Hirana and the village councils. It brings stability, spirit and healing bonuses, strong defence on cored land, and closed borders, but caps mobilisation and offensive war.
- **Right pole, The Lesson of Navori:** militarisation and vengeance. Sponsors are the Navori Brotherhood, the Order of Shadow and the Kashuri armouries. It brings mobilisation, weapons, war support and the unification-by-force tools, but scars the land and draws spirit unrest.
- **Centre, Balance:** Irelia and Karma's ground. Holding the centre is the hardest to sustain and gives its own reward: the land fights for you.
- **Extremes unlock routes:** the Shadow state and the dark arts at the right extreme; the sealed, isolated First Lands at the left.

Each Ionian polity runs its own balance. Focuses, decisions, events and war push it. Joint and unification focuses read it.

### 3.2 Shape of every Ionian tree

Every Ionian polity (ION/Navori, BHL, SXN, HJO, ZHY, and any later north-east polity) gets three layers:

1. **A shared trunk, "The First Lands",** built with `shared_focus` and identical everywhere: the Spirit Blossom, the harvest, woodweaving, the land's creatures, healing the scars, the Schools of War. This replaces the duplicated council-and-charter pattern.
2. **A local identity branch** written around the place's own lore (§3.3).
3. **A national question, "Who Speaks for Ionia",** which re-homes the existing constitution work into the fresh start. Six routes:

| Route | Champion | Existing content to re-home | New work |
| --- | --- | --- | --- |
| Concord of the Provinces (federation) | Karma | Provincial Compact, travelling moots, joint focuses | Faction-based union |
| The Placidium Assembly (consensual union) | Irelia | Joint Assembly, ministers' acts, confidence vote, return of the rolls | Peaceful union path |
| The National Mandate (unification by force) | Shaito and the Brotherhood | National Mandate, supply command | Wars on the provinces; Hirana ambush; revanche on Noxus |
| The Shadow State | Zed | Shadow terms, volunteer agreement, Unlit Council | **New full route** at the right extreme |
| The Old Ways (isolation) | Shojin and Kinkou elders | Independent wards | **New full route** at the left extreme |
| Covenant of the Groves (vastayan sovereignty) | Xayah and Rakan | Covenant, quinlons, Hear the Tribes | Re-home to Qaelin and the Lhradi Forest |

The existing Coastal Watch levy rules (ION-01, author-set) stay as they are and remain separate from the constitution, as already decided.

### 3.3 Province identities

| Polity | Theme | Lore anchors |
| --- | --- | --- |
| **Navori** (ION) | The voice of the Great Stand: who inherits it | Placidium, Irelia, Karma, the Brotherhood's birthplace, the fighting pits (Sett *(verify)*), Garden of Forgetting (Ahri; the Gatekeeper), Azure Farms crabs, Weh'le, Kinkou Hearthland |
| **Bahrl** (BHL) | The front line and the last Wuju | Epool crossing, refugees, Wuju (Yi, Wukong), Kayn at the Epool *(ledger)*, Bahrl jays, the NIO border |
| **Shon-Xan** (SXN) | The moot of councils, schools and tribes | Kinkou at Xuanain, Vlonqo ink and harvest songs, the Footsteps poem, spirit trees. Needs a decision on the split territory |
| **Zhyun** (ZHY) | Law, language and the armouries | Council of Zhyun, the Zhyun dialect, Tuula and humane prisons, Jhin and the corrupt release, Kashuri arms, Temple of the Jagged Knife, Raishai (Kennen), Raikkon (Xin Zhao, ink, the Black Mist), Nanthee (Piltover port), Jyom Pass Blossom, Holn and the Zogao seal, Olgathee |
| **Houhjo** (HJO) | The far islands and the Harrowing coast | Galrin, Sudaro, the Ghetu desert, Nistaram, Pallas, serpentleaf healers, Lucian and the Black Mist at Sudaro |
| **Ralin and Qaelin** (71–76, now Navori) | The monasteries and the hidden forest | Hirana (Lee Sin, Udyr, Ryze's visit, the Brotherhood ambush), Lhotlan in the Lhradi Forest (Xayah, Rakan), the Qaelin Highlands, Jiekkasja, House Quenjo and Lady Yevnai |
| **Noxian Ionia** (NIO) | Occupation and coexistence | Fae'lor pool (Syndra), Kalan, Noxian settlers at the Blossom, Bahrli Outpost |

### 3.4 Schools of War: an army without a standing army

Replace the meaning of the single `Kinkou` template. Each school a polity patronises becomes a doctrine-like spirit, plus a template or support company where one is justified:

| School | Lore basis *(material)* | Military expression |
| --- | --- | --- |
| Wuju | Total awareness of self and enemy | Attack and breakthrough; elite small units |
| Shojin | Healing through meditation; recovery; endurance of pain | Recovery rate, reduced attrition, casualty reduction |
| Hirana | Redirecting an opponent's strikes | Defence and counter-attack |
| Kinkou | Balance; watching the spirit realm | Recon, intelligence, spirit incidents |
| Order of Shadow | Shadow arts | Infiltration, special forces, operatives |
| Brotherhood militias | Resistance levies | Manpower and cheap mobilisation |
| Fighting pits | Hardened fighters | Training speed and experience |

**Teachings of the Dragon** gives the Shojin branch five focuses that match the five tenets and the five aspects held by named acolytes: Eye (listen with focus; Hui Ning), Horns (strive with all their might; Kaiyan), Claws (Ying Yue), Scales and Tail (unnamed acolytes, who can become generic officers). The material names the five tenets and the five aspects but does not pair them, so the pairing is a mod choice.

### 3.5 Research: from bows to spirit-forged arms

A three-step Kashuri line matching the material: traditional blades and bows, then hextech copies (cheap, unreliable, and dependent on Piltover trade through Nanthee), then magic-infused arms with Jhin's Whisper as the milestone. A **bearer-authorisation law** follows: arms stay locked in the armouries and issued under licence (the lore's default), or go out to the provinces (more units, less control, and a balance shift). Woodweaving consumes whipwillow for forts, construction and ships. The healing arts give medical techs. All of this ties into the existing Ionian Spirit Pacts selector.

### 3.6 The land remembers: scars, the veil and the blossoms

- **War scars:** state-level dynamic modifiers on land the invasion and Zaun's chemicals hit. Which states is a placement decision, but Navori, Wuju, Bahrl and the occupied coast are the obvious candidates. Scars reduce output and raise spirit unrest.
- **Healing:** Shojin healers, Karma, the spirit trees, the quinlon agreements, and possibly Ivern and Lillia *(verify)* heal scars through decisions.
- **The blossoms return:** when enough scars heal, the Spirit Blossom festival becomes available again, a visible, lore-exact measure of recovery. The material says the war stopped the blossoms and that they later came back.
- **The veil:** a thin veil gives harvest and spirit bonuses (rivers of grass, crab offerings) but lets demons and the Harrowing through. A militarised balance thickens scars; a balanced one thins the veil safely.

### 3.7 Crisis layer

A small set of conditional crises, each with an entry, a choice and a lasting result, following the ledger's chain format: Viego's Ruination and Karma's corruption; Harrowings on the south coast; demon seals at Holn and Olgathee failing; the World Rune at Hirana; the Darkin (Kayn and Rhaast, Varus, Yunara and Zaahen, already partly built); the Brotherhood's ambush at Hirana; Jhin at large.

### 3.8 Champion roster gaps

Characters to add: Sett, Ahri, Syndra, Jhin, Hwei, Ivern, Yone, Varus, Yunara, Lillia. Ionian-born champions held abroad: Xin Zhao (Demacia) and Udyr (Freljord, as a visitor). Their home provinces follow the author's 2 December rule that champions start in their home provinces. Irelia is missing from the pasted champion list, but she is already the ION leader.

---

## 4. What carries over unchanged

Keep: the Coastal Watch levy system (ION-01), the Epool Undertaking, the Champion Accords and union mechanics, the NIO tree and the frontier decisions, the Fae'lor crises, the Spirit Road chains, the Orders and Groves chapters, and the starting spirits. Most of the overhaul is **re-homing existing work into trees that a fresh 990 game actually loads**, then filling the gaps listed in §2.

---

## 5. Decisions for the author

1. **Polities at start.** Keep the six-way split? Should the north-east cluster (Hirana, Ralin, Qaelin, Oulin) become its own polity, such as a monastic Ralin and Qaelin, or stay in Navori with an autonomy mechanic? Should Shon-Xan's two unconnected states be rearranged?
2. **The endgame.** Does unification produce a reformed ION (a unified-Ionia cosmetic tag and flag in the crest colours) or a permanent faction of provinces? Which polities can lead it: only Navori, or any of them?
3. **Balance mechanic.** Should balance of power carry Old Ways against Lesson of Navori?
4. **Shojin placement.** Where is the Shojin Monastery? Candidates: 81 Ancient Hills (VP "Ionia's Peak"), 88 (VP "Radiant Temple") or 75 (VP "Qaelin Temple").
5. **Chronology.** Adopt 984–989 AN for the war, so 990 is the first year of peace? This also settles part of ION-06/07 (Syndra, Jhin, Akali's departure, Viego).
6. **Map names.** Should generic state and VP names be renamed to lore names (localisation only; no map edits)?

## 6. Material still to read

Useful next: the Navori, Shon-Xan, Bahrl, Galrin and Sudaro region pages; the biographies of Irelia, Karma, Ahri, Sett, Lillia, Hwei, Ivern, Yunara, Varus and Jhin; Xolaani and the Wuju raid; Omikayalan, Weh'le and the Garden of Forgetting; and any lore on Ionian government, currency and trade (the OWB currency name for Ionia is still a placeholder).

---

## 7. Verdict (9 December, after grounding checks)

A draft verdict was checked by four read-only reviews:
- reachability of the legacy focuses;
- engine support for the proposed mechanics;
- map placement, using province terrain and centroids;
- an adversarial check against Planner.md and the ledger.

The items below are the corrected result. Each one still needs the author's approval before implementation (ION-03). Answers should be recorded as ION-08 onward.

**Theme.** In 990 Ionia has no centre. Three armed orders and a hidden patron decide what it becomes, and the player decides how much balance to spend on peace.

| Key | Verdict | Grounding |
| --- | --- | --- |
| V1 Countries | Keep the six start tags. **No north-east tag in this overhaul.** Releasing 71–76 would break Lee Sin's Hirana gate (`decisions/ION_temple_appointments.txt:109`) and the second Quinlon (73). It would also take Xayah, the Covenant's own leader, out of Navori. Revisit after the orders layer is built. The Order of Shadow and the Brotherhood are powers inside countries, not tags. The Brotherhood can break away through `start_civil_war` (D## tag), following the mod's existing mages-versus-chiefdom civil war (`decisions/ION_constitution.txt:55-66`). The provinces are 100% chiefdom, so a provincial breakaway first needs `add_popularity`. | Engine yes; the free tag strings HIR, QAE, RAL and NEI are kept in reserve |
| V2 Reachability | **First and smallest step, with no lore change.** Add 5 `shared_focus` lines to `ION_navori_focus` (`ION_provincial_990.txt:10`). Replace the `ION_hear_the_provinces` gate in the five shared roots with one new trigger, `ION_national_opening_done` (council focus OR a Navori opening focus). Bridge three council-only flags: Zed's Mandate appointment accepts `ION_province_command_charter` (`decisions/ION_campaign_characters.txt:219`), and the constitution AI weights read the charter flags. Keep `ION_council_focus` and its initializer untouched for legacy saves; do not call the initializer at 990. | 42 shared focuses arrive. 37 work in peace, 1 loses its Wuju option, 2 need the NIO war, and 2 coast focuses (`peace_on_the_wharves`, `local_coasting_licenses`) need a 990 route, which is an author design question. About 12–16 edits in 7 files; no id or position collisions |
| V2a Levy (ION-01) | The Coastal Watch levy stays as authored. It lives in the council tree and needs states 66 and 79, which BHL and SXN own at 990. How ION-01 works across six tags is an author question before any council focus is ported. Brotherhood coercion becomes a variant of the existing coercion path (50 PP, loyalty and autonomy cost) plus unrest, not a second levy. | Planner.md:17, no duplicate authorities |
| V3 Balance | One balance-of-power definition, `ION_bop`: The Old Ways against The Lesson of Navori, with a Balance centre. Each free polity holds its own bar. The decision category's `visible` must admit all Ionian tags. The Kinkou as a whole sponsor the Old Ways. The triumvirate pulls toward the centre: the Eye corrects drift to the isolation extreme, the Fist corrects drift to the militarist extreme, and the Heart stabilises. | `set_power_balance` is country-scoped and not tag-bound; vanilla reuses one id across tags |
| V4 Chronology | The war is 984–989 AN, and 990 is the first year of peace. This **closes ION-06**. At start: the Order of Shadow holds Thanjuul and Puboe; the Kinkou hold their remaining temples (87, Xuanain, Raishai); Kusho is secretly alive and leads the Brotherhood, whose leader is publicly unknown; the Code of Tuonn and Vettan is being negotiated; Jhin is in Tuula; Kayn does not yet hold Rhaast (the Fae'lor convoy chain is unchanged). Shaito stays the **Brotherhood-backed chair of the National Mandate**, not the Brotherhood's leader. ZHY: reword `ZHY_990_desc` and the Tuula Wardens text. Retitle "Rebuild Kotha and Nanthee" as a pre-emptive "Guard Kotha and Nanthee" with the same reward and position, so its successors keep their prerequisite. The real rebuild becomes a reward of the Golden Demon chain. | Endorsed by the lore check; the ZHY edits are localisation plus one title |
| V5 Placement | **Thanjuul: state 90**, renaming VP 6680 "Whispering Gardens" to "Temple of Thanjuul". It is the state closest to true south-east, its eastern plains are the best stand-in for steppe, and the VP has no scripted use. It shares the state with Ahri's Garden of Forgetting story. Repoint `ION_orders_groves_shadow_site` from 83 to 90. **Keep 87 as the Kinkou site**, because Shen's and Kennen's terms read it. **Shojin: state 88**, renaming VP 1919 "Radiant Temple" to "Shojin Monastery". It borders NIO's state 70, the front against the occupation. Puboe (80) is the Shadow prison. Kashuri (60, ZHY) holds the Brotherhood's Zhyun fortress and the Temple of the Jagged Knife. | 87 is north-central (rejected for Thanjuul); 82 has no VP; 77 is all hills and outside the core |
| V6 National question | Keep the **four authored ratifications**: Provincial Compact (Karma), Joint Assembly (Irelia), National Mandate (Brotherhood), Covenant of the Groves (Xayah). The **Shadow State** is an escalation inside the National Mandate, making Zed's existing appointment permanent. The **Old Ways** is the left extreme of the Balance, not a ratification. Unification is a formable decision on the `unite_freljord` pattern (`runeterra-formable_nation_decisions.txt:127-245`): a cosmetic "Ionia, the First Lands" tag on the former, in white, teal and honeysuckle. Concord's end state uses `faction_template_ION_defensive`, the `ION_pj` join flow and the Accords union, with `set_major` available. | Planner.md:15 says to preserve routes; ledger:143 and :151 say the orders are government-agnostic institutions |
| V7 Orders layer | (a) The **vacant Fist of Shadow seat**: Akali, Faey or Mayym. Yunara only after ION-07, via the Spirit Road resolution flag. (b) The **Code of Tuonn and Vettan**: state flags for the Kinkou zone, the Shadow zone or open ground. A breach is checked when a decision, mission or operation targets a state. There is no daily polling. (c) **The Tears**: a slowly regenerating ichor variable fed by held Quinlon sites. It works inside the existing Order agreement, gating readiness, refits and a later second formation, and never creates or removes units on its own. Tattooing gives lasting officer traits; drinking gives brief intense bonuses with a consumption risk; chains and null-scrolls purge it. (d) **Shojin**: five Teachings focuses, the five aspect acolytes, and the Dragon's fire against tyrants. (e) **Brotherhood**: coercive levies, Highwaymen raids, the Kashuri faction on Zhyun. | Monthly variable and clamp as in `NOX_trifarix_effects.txt:32-37`; cost via `custom_cost_trigger` as in `owb_research_caps.txt:14-23` |
| V8 Story chains | **The Hidden Patron**, built on the Golden Demon Docket. **The Return of the Golden Demon**: Kotha, the Blossom festival, the Quenjo Estate, the White Cliffs Inn, the armistice breaking, Nanthee, the Piltover leg resolved inside ION's own events (it never waits on a human PIL), then Kusho's fortress. Outcomes: Kusho dies, Kayn becomes heir, the Brotherhood and the Shadow become enemies; if the player fails, a Brotherhood civil war. **The Puboe rescue.** **The Wuju raid** for Xolaani's weapons as BHL content, which also answers the open Wuju choice (Bahrl restores its own school). **The Brotherhood's attack on Hirana**, with Ryze and Sona in event text only. **Kayn's endings**, built on the Fae'lor custody outcomes after ION-07. | Multiplayer-safe design |
| V9 Land and army | War scars as state `add_dynamic_modifier`, applied by events; the blossoms' return as the recovery milestone; the Kashuri line; four Schools of War templates replacing the single `Kinkou` template, which only the six OOB files reference; Ionian continuous focuses added inside Azir's existing `continuous_focus/generic.txt` palette. One scripted trigger, `ION_is_ionian_polity` (by `original_tag`), gates Spirit Pacts, the Kashuri line, the continuous focuses and the Accords. | All engine-confirmed |
| V10 Names | Rename freely: 64, 76, 80, 81, 82 and 86 have no prose use. Nature's Retreat (73) and Southern Boundary (70) each appear in authored text, so keep them or update every use together. The two VP renames in V5 are safe. | Placement check |
| V11 Characters | Each gets a home tag under the 2 December rule and is registered in country history without roles; roles are added when revealed. Order officers (Shi, Ysdra, Ren, Royce, Yusari) go to ION. The Shojin acolytes (Hui Ning, Kaiyan, Ying Yue) go to ION at 88. Faey, Mayym and the Xuanain neophytes go to SXN. Hayda goes to ZHY. Kusho goes to ION, hidden. Shen stays in ION. | The ledger says runtime `recruit_character` warns |
| V12 Order of work | **Step 0:** the author answers §5 and the items above, recorded as ION-08 onward. **P0:** V2 reachability only. **P1:** chronology texts and placement (V4, V5, V10). **P2:** Balance and unification (V3, V6). **P3:** the orders layer (V7). **P4:** story chains (V8). **P5:** land, army and characters (V9, V11). Each phase ends with the validator, a fresh-start native check, save/reload, a two-player multiplayer sync test, and ledger and register updates. | Planner.md:18, ledger:203 |

**Release reminder.** Any new cosmetic tag needs flags in three sizes in the git-ignored `gfx/flags` tree, confirmed locally before upload.
