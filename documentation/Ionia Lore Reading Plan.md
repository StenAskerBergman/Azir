# Ionia lore reading plan

10 December 2026 · Reading pass 3: Riot's official Universe biographies and stories · Feeds the [lore synthesis](<Ionia Overhaul - Lore Synthesis and Design Direction.md>) · No game files change

The author asked Claude to read the official Universe biographies and stories so that every Ionian champion's lore is accounted for. A first attempt (ten readers split by champion) stopped before any reader reported. This plan reorganises the reading by **field**: each specialist owns one area of the lore, follows it across every source that touches it, and states which parts of the design it affects.

## Sources

Downloaded from Riot's Universe API on 10 December 2026 and checked against Riot's own word counts (complete):

- 51 biographies: all 23 Ionian champions, Xin Zhao, Zaahen, and every foreign champion whose biography mentions Ionia.
- 72 stories linked from those champions' pages.
- The Ionia region overview. The comics (Zed, Varus, Sentinels of Light) are image-only and are not available as text.

Working copies live in the session scratchpad (`universe-dl/text/bios`, `universe-dl/text/stories`). They are Riot's text and are not copied into the repository; the repository receives summaries and story records only.

## What is already known (from the 24 Ionian biographies, read 10 December)

These points come from the biographies themselves. The specialists confirm, extend or correct them from the stories.

| Topic | Biography evidence | Affects |
| --- | --- | --- |
| Chronology | Irelia led the resistance for almost three years after the Great Stand until Dalu Bay. Several biographies say the war is "long over" in their present. Kayn was conscripted after the Placidium as Noxus turned to a war of attrition. | V4 (984–989) |
| Jhin | Captured at the Jyom Pass Spirit Blossom after a four-year hunt and held "many years" in the monastery prison at Tuula. Freed "sometime after the war", possibly by a radical faction near the conflict's end. Now armed from Kashuri, and his patrons fund him. | V4, V8 Golden Demon |
| Kinkou | After Zed's coup the survivors fled "into the eastern mountains". Shen rebuilt the order there; Akali later became Fist of Shadow, then left. The Kinkou and the Order of Shadow reached an uneasy accord after the war. Kennen guided the order while Shen struggled. | V5 (87 as the Kinkou site), V7 |
| Order of Shadow | Zed marked for death any who stood idle, "including native vastaya". Kayn came from the Epool massacre in Bahrl. | V7, V8 |
| Hwei | Heir of the Temple of Koyehn, an arts conservatory on the island of Koyehn in **north-west Ionia**. Jhin, as a visiting artist, killed the masters and burned the temple. Hwei now hunts Ionia's worst people and comforts victims. | New place; Jhin chain; roster |
| Lillia | The **Dreaming Tree** in the **Garden of Forgetting** grew from a seed of the God-Willow of **Omikayalan**, nurtured by Ivern. The war sickened the tree with burls. | State 90 (also proposed for Thanjuul), state 84, scars and blossoms |
| Ivern | Once Ivern the Cruel of the Freljord, he felled the God-Willow at Omikayalan, "the Heart of the World", and became its living remnant. | State 84, Freljord relations |
| Ahri | Grew up with icefoxes in **northern Shon-Xan**. Left Ionia to find her ancestors, the Vesani. | Home tag SXN; roster |
| Syndra | A child of **Navori**. Sealed beneath Fae'lor by the Spirit of Ionia after killing her teacher Konigen. **Woken during the war** by the guardians; she tore apart the fortress built over her prison and flew off in a tower. | NIO Warded Pool and the Fae'lor chain |
| Varus | The bow lay in a well beneath a mountain temple overlooking **Pallas**. Valmar and Kai fought "the first wave" there; Varus was reborn at the start of the invasion. | HJO Pallas content, Spirit Road |
| Yasuo and Yone | Elder Souma's sword school in their home village. Yone died during the war. Yasuo met Taliyah; they parted on rumours of a risen Shuriman god-emperor. Riven's role in Souma's death was revealed at the council hall. The brothers met at the Spirit Blossom in **Weh'le**. | Spirit Road, Azir link, state 89 |
| Wukong | A **Shimon** vastaya. He fled a Noxian headsman in the Zhyun hinterlands and went to Wuju after the invaders left. Post-war Noxian legacies: roads through ancient forests, self-styled tax collectors, festivals in decline. | BHL Wuju, social issues |
| Master Yi | Wuju was a hidden mountain village in **central Bahrl**, destroyed in one night by chemical fire. Yi returned "after the war" to find it in ruins. | BHL, the open Wuju choice, scars |
| Lee Sin | Banished from Shojin, he returned with Udyr to find **Hirana** besieged. He blinded himself saving it and stayed to rebuild it. | 71, Shojin 88, schools |
| Karma | Darha, from the **northern highlands of Shon-Xan**. The **Lasting Altar** is her seat. She destroyed a Noxian frigate; her monks condemned it. | Karma route; home SXN or ION? |
| Irelia | From a village whose Xan home Admiral Duqal seized. Studied at the Placidium. Uneasy with the power people give her. | Assembly route |
| Sett | Half Ionian vastaya, half Noxian. He took over a **Noxian-run pit** that served Noxian soldiers, then built an underworld empire as Ionians acquired a taste for violence. The biography does not name Navori. | Fighting pits spirit; crime as a social issue |
| Yunara | A Kinkou Fist of Shadow from an ancient Darkin war (Bhinan, Kennen, Shadowmaster Lao). She guards the **Temple of Twilight** in the spirit realm. Her fragments were found at the ruins of **Koeshin** and translated **for Vladimir**. War orphans were given to temples during Darkwill's invasion. | Spirit Road, ION-07, social issues |
| Xin Zhao | A cabin boy on the Raikkon fishing boat *Viscero*, taken by Noxian privateers to the Reckoner arenas. | ZHY, Noxian privateers |

## The specialists

Each specialist reads its sources in full, follows its field into any other source that touches it, and writes a findings file as it goes. The files are in the scratchpad's `reading-findings` folder, one per topic.

### 1. The Kinkou and the Order of Shadow

- **Sources:** biographies of Shen, Akali, Kennen, Zed and Kayn. Stories: *The Bow, and the Kunai*; *True Neutral*; *Leaving Weh'le*; *The Blade of Millennia*; *The Lure*. Context: *The Man with the Steel Cane*.
- **Hone in on:**
  - where the Kinkou went after the coup (the "eastern mountains") and where they are in 990;
  - which temple Zed took (Thanjuul), and whether state 90 or 87 fits;
  - the Fist of Shadow succession and when Akali left;
  - the uneasy accord and the armistice zones;
  - when Kayn took Rhaast, measured against the Fae'lor convoy chain;
  - The Lure's events;
  - how the orders recruit, train, mask and judge.
- **Affects:** V4, V5, V7, V8, the Kinkou appointments, the Fae'lor crises.

### 2. The Golden Demon, Zhyun and the arts

- **Sources:** biographies of Jhin and Hwei. Stories: *The Man with the Steel Cane*; *Paintings Framed in Half-Light*. Cross-check the Zhyun places in the author's paste.
- **Hone in on:**
  - Jhin's capture, imprisonment and release, with every timing cue;
  - who freed him;
  - the Kashuri armouries;
  - where Koyehn is and when Jhin burned it;
  - Hwei's present;
  - theatre, opera and the arts as Ionian institutions.
- **Affects:** V4, V8 (Return of the Golden Demon, the Hidden Patron), the ZHY tree, the Kashuri research line, new place names.

### 3. Vastaya, wild magic and the quinlons

- **Sources:** biographies of Xayah, Rakan, Ahri, Wukong and Sett (his vastaya side). Stories: *Puboe Prison Break*; *Nothing Rhymes with Tubebow*; *A Piece of Shadow Cake*; *Eduard Santangelo's Vastaya Field Journal*; *A Fair Trade*; *The Garden of Forgetting*; *Fast and Dumb*.
- **Hone in on:**
  - every tribe named (Lhotlan, Shimon, Vesani, Sodjoko and others);
  - juloah ambassadors and broken treaties;
  - quinlons: who builds them, where they stand, and what they suppress;
  - the vastayan rebellion and its size;
  - Puboe;
  - Ahri's path and where she is in 990;
  - the Garden of Forgetting as Ahri's story sets it.
- **Affects:** the Covenant of the Groves route, the Quinlon and shadow-ichor mechanic (V7), state 77 versus 75, Puboe (80), V5 at state 90.

### 4. Spirits, groves, the veil and the festivals

- **Sources:** biographies of Lillia, Ivern and Yone. Stories: *The Garden of Dreaming*; *Gift of Venom*; *Severed*; *A Sword Without a Sheath*. Context: Kindred's *Forest for the Trees* and *A Good Death*; any Spirit Blossom scene in the other stories.
- **Hone in on:**
  - the Spirit of Ionia;
  - the God-Willow, Omikayalan and the Dreaming Tree;
  - the burls as war scars;
  - azakana and demons;
  - the Spirit Blossom at Weh'le and its healing rituals;
  - harvest festivals;
  - ghost-willows and sacred trees;
  - how war damages the spirit world.
- **Affects:** §3.6 (scars, the veil, the blossoms' return), state 84, state 90, state 89, the crisis layer.

### 5. Swords, schools and veterans

- **Sources:** biographies of Yasuo, Riven, Master Yi and Lee Sin, plus Udyr's and Taliyah's for their Ionian parts. Stories: *Brotherhood*; *Confessions of a Broken Blade* Parts I–III; *The Road to Ruin*; *The Bird and the Branch*; *Seams and Scars*; *Homecoming*; *All That Glitters*; *A Walk with the Voices*.
- **Hone in on:**
  - every school and monastery named: Souma's school, Wuju, Shojin, Hirana and any other;
  - where each one is;
  - what happened to each in the war;
  - veterans and deserters;
  - the council hearing and Ionian justice;
  - Noxian deserters living in Ionia;
  - the timing of Riven's hearing and of Yasuo and Taliyah's parting, measured against Azir's rise.
- **Affects:** the Schools of War (V9), the open Wuju question for BHL, Ionian justice and prisons, the Riven testimony content, the Shurima link.

### 6. Navori, the state and the factions

- **Sources:** biographies of Irelia, Karma, Syndra and Sett. Stories: *Stains on a Name*; *Remember Me*; *The Dreaming Pool*; *Big Head, Bad News*.
- **Hone in on:**
  - who governs what after the war;
  - the Brotherhood and other militant factions;
  - claims on Irelia's name;
  - the Lasting Altar and Karma's monks;
  - Syndra's waking and the Fae'lor fortress (Kalan);
  - the pits and the underworld;
  - provinces, councils and taxes;
  - Dalu Bay and the Great Stand.
- **Affects:** the four routes (V6), the Balance bar (V3), the NIO tree and the Warded Pool, the Fae'lor crises, the Navori fighting pits spirit.

### 7. The Darkin and the ancient wars

- **Sources:** biographies of Varus, Yunara, Zaahen and Kayn (the Rhaast parts). Stories: *Dark Kin*; *The Blade of Millennia*. Context: Lee Sin's and Kennen's ancient-war references, and the comic blurbs.
- **Hone in on:**
  - Pallas and its temple;
  - the shrine maidens;
  - Varus's rebirth in the first wave;
  - Yunara's war against the Fallen Ones and Lao's death;
  - the Aion Er'na;
  - the Temple of Twilight;
  - Koeshin;
  - Vladimir's interest;
  - Xolaani's weapons and the Wuju;
  - the Darkin Glaive and Zaahen.
- **Affects:** the Spirit Road chains, HJO Pallas content, the crisis layer, ION-07.

### 8. The invasion, the occupation and Noxus

- **Sources:** biographies of Swain, Darius, Draven, LeBlanc, Cassiopeia, Singed, Jarvan IV and Xin Zhao. Stories: *The Black Powder Plot*; *The Principles of Strength*; *Proclamation of the Trifarix*; *Engineering the Nightmare*; *The Host*; *Everywhere, and Everyone*; *What Once Sailed Free*. Cross-check Kayn, Irelia, Yi and Wukong on the invasion.
- **Hone in on:**
  - every invasion event with its place and order;
  - commanders (Duqal, Swain, Darkwill);
  - chemical weapons and war crimes;
  - child soldiers;
  - privateers;
  - the withdrawal and what Noxus left behind (roads, tax collectors, settlers);
  - how Noxus now regards Ionia.
- **Affects:** the NIO tree, war scars, the Noxus foreign policy content, the chronology.

### 9. Foreign ties and visitors

- **Sources:** the biographies and stories of Sona, Soraka, Lulu, Bard, Fiddlesticks, Kassadin, Nami, Diana, Viego, Kindred, Nocturne, Lucian, Senna, Ryze, Gangplank and Caitlyn. Search each story for Ionian content and read in full any that has it.
- **Hone in on:**
  - every Ionian scene and mention;
  - the Ruination;
  - Harrowing exposure;
  - Bilgewater raids;
  - Piltover trade;
  - Targon links;
  - Ionian-born people abroad.
- **Affects:** foreign relations (§2.12), the crisis layer, the Targon and Shurima links.

### 10. Synthesis

- **Reads** all nine findings files.
- **Produces:**
  - the champion roster: home tag and state, position at 990, role in the design, change needed;
  - conflicts with the verdict, ranked;
  - one timeline;
  - a place list with state candidates;
  - ranked hooks;
  - questions only the author can answer.
- **Writes** to the scratchpad's `reading-findings/00-synthesis.md`.

## Rules for every specialist

- Read assigned sources in full. Follow the field into other sources by searching them.
- Separate what a source states from inference, and label inference.
- Summaries in your own words; quote at most 15 words at a time.
- Place events relative to the invasion (before it, during 984–989, at the 990 start, or later) using the text's own cues, and flag ambiguity.
- Write the findings file progressively, after each source, so the work survives an interruption.
- Read-only for the mod. The only file a specialist writes is its own findings file.
