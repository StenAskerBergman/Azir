# Man-Made Horrors · 13 December 2026

The author replaced the previous Sentinel and Brambleback direction with two four-stage support equipment lines. Piltover and Zaun start with Basic, Intermediate and Sophisticated access by author decision on 13 December 2026. All projects still require research. Existing saves do not automatically receive country history changes. Leave the Creatures page and the supplied ability icons for later.

[The research definitions](../../common/technologies/owb_tech_robotics.txt) keep their existing costs, bonuses and paired exclusions. [Equipment](../../common/units/equipment/owb_arm_support_robot_eq.txt) keeps the shared battalion. Each stage has its own exclusion. A player can change lines at the next pair.

| Tier | Mechanical | Chemtech |
| --- | --- | --- |
| Basic | Blitzcrank Chassis | Shared starting design |
| Intermediate | Rustiest Blitzcrank | Zac Prototype |
| Intermediate | Rustier Blitzcrank | Zac Mk II |
| Sophisticated | Rusty Blitzcrank | Zac Mk III |
| Sophisticated | Blitzcrank | Zac |

The Zac sequence of pink, orange, gold and green is provisional. The chassis uses E:/Downloads/blitzcrank.glb with alternate idle and attack clips. The finished Blitzcrank is also the fallback entity. The four Zac forms now use separate pink, orange, honey and original green GLBs.

## Files and evidence

- [Research sprites](../../interface/owb_creature_research.gfx), [equipment sprites](../../interface/rt_machinery_support.gfx), [icons](../../gfx/interface/techtree/rt_machinery/) and [page layout](../../interface/countrytechtreeview.gui).
- [Research text](../../localisation/english/owb_creature_research_l_english.yml), [production text](../../localisation/english/owb_robots_l_english.yml) and [tiers](../../localisation/english/owb_tech_levels_l_english.yml).
- [Entity bindings](../../gfx/models/owbentity/owb_robot_units.asset) and [native meshes, materials and animation files](../../gfx/models/rt_machinery/). The original OWB importer regenerates shared files. Recheck these bindings after imports.
- Source files in E:/Downloads/League Universe/3D Models + Animations/Champions include Blitzcrank.glb, the three named variants under Blitzcrank and Zac.glb. Model conversion uses the local io_pdx_mesh writer. Zac uses 49 fitted joints plus a root. The sampled vertex RMS errors relative to standing height were 0.88% idle, 1.73% run and 1.89% attack. Other rigs were below 0.05%. These measurements compare to source poses offline.
- Run python -B diagnostics/man-made-horrors/verify.py from the mod root. The preview in check.png uses the exported meshes and selected animation frames. native.png shows the eight research textures.

## Manual check

Open Research > Man-Made Horrors. Inspect the chassis and both rows, then use a country with the relevant tier grants to check paired exclusions and production names. In a division with support constructs, isolate each model in turn and check the map at close zoom during idle, movement and combat. Check scale, facing, texture lighting and animation transitions. Use a fresh 990 PLT or ZAU start. Check that the normal tiers are accessible subject to prerequisites and all six Unique designs remain locked.

## Unique column · 13 December 2026

The author assigned six skins to the existing six slots. Set the matching flag in country scope to allow research. For example, `set_country_flag = rt_unique_special_weapon_zac` opens that project. No flags are granted by this change. No regular line, schematic, tier or other Unique project is required. Clearing a flag does not revoke a completed technology.

| Research option | Country flag | Equipment role |
| --- | --- | --- |
| iBlitzcrank | rt_unique_iblitzcrank | Watch |
| Victorious Blitzcrank | rt_unique_victorious_blitzcrank | Watch |
| Special Weapon Zac | rt_unique_special_weapon_zac | Support |
| Witch's Brew Blitzcrank | rt_unique_witchs_brew | Support |
| Lancer Paragon Blitzcrank | rt_unique_lancer_paragon | Colossal |
| Lancer Rogue Blitzcrank | rt_unique_lancer_rogue | Colossal |

Victorious retains the Watch Relay bonus and adds an equipment model with the same stats as iBlitzcrank. The inherited research costs, AI weights and years remain. Existing saves reuse the old tech IDs. The six [research slots](../../common/technologies/owb_tech_robotics.txt) use [support](../../common/units/equipment/owb_arm_support_robot_eq.txt), [security](../../common/units/equipment/owb_arm_security_robot_eq.txt) and [colossal](../../common/units/equipment/owb_arm_super_heavy_robot_eq.txt) equipment. Additional bindings are in [Unique sprites](../../interface/rt_machinery_unique.gfx) and [equipment enums](../../common/script_enums.txt).

[Conversion](unique_models.py) uses six GLBs directly under E:/Downloads. [Preview](unique.png) follows the in-game grid. Check in a fresh scenario under Research > Man-Made Horrors > Unique. With no flags the six options should be locked. With one flag only its project should open. On completion check production, division template and map appearance. Native checks are pending.


## Unit audio and model audit · 13 December 2026

[Blitzcrank audio](https://wiki.leagueoflegends.com/en-us/Blitzcrank/Audio) had 276 distinct Blitzcrank OGG sources and a separate Veigar reference. All 276 Blitzcrank files were checked for readable audio and catalogued by hash. Twenty-three were already present. The [local browser](<E:/Downloads/League Universe/Audio Quotes/Blitzcrank/Wiki Audio/Browse.html>) lists each original file and marks the ones installed. The [source index](<E:/Downloads/League Universe/Audio Quotes/Blitzcrank/Wiki Audio/index.csv>) retains the exact URLs. Local possession does not establish redistribution permission.

[Voice assignments](voice_pools.csv) use the original movement and attack clips, including both Lancer recordings. Other Blitzcrank forms use selections from the original voice where the page has no specific skin set. Zac uses his own archived movement and attack lines. The [sound definitions](../../sound/rt_machinery.asset) point to mono 44.1 kHz PCM WAVs. The [unit states](../../gfx/models/owbentity/owb_robot_units.asset) play one cue when entering movement or attack, then transition to an animation loop without another event. No global country voice replacement. No champion select, ban, death or joke recordings assigned to ordinary movement.

After a model export run bind.py, then voices.py, audio_browser.py, verify.py, check_audio.py and ledger.py from the mod root using the diagnostics/man-made-horrors path. The voice converter needs soundfile, scipy and numpy. [Equipment audit](equipment.csv) follows tech, sprite, equipment archetype, unit, visual level, model and voice events. [Sprite inventory](bindings.md) includes the three inherited subtechnologies without separate medium icons. Runtime visibility, sound playback, action transitions, networking and volume remain unverified.

### Heavy and command rows

The [live equipment sheet](live.png) shows all 20 original equipment rewards and the extra Victorious design in the old Watch Relay slot. The heavy row uses Steel, Riot and Timeless Blitzcrank. Command uses Red Relay, Blue Relay and Command Blitzcrank with the jade-trimmed Victorious variant from victorious_blitzcrank (1).glb. These are implementation choices from the supplied models. The command attachments have their own sprite and visual levels 1 through 3. A supporting company may not determine the division model.

Run python -B diagnostics/man-made-horrors/verify_live.py for the live bindings. Run check_audio.py for the sound categories and WAV format. The 13 regular upgrade sprites are unchanged. Some skins share animation clips or recordings.

### Startup evidence

On 13 December 2026 the play tester loaded fresh 990 Piltover on 1.20.2.0.25c1. The targeted scan found no equipment, entity or animation registration errors. It found 42 missing sound categories. All 42 effects have since been assigned to Voices. That session predates the sound fix and both countries' tier grants.

In a new session check each equipment type in isolation at close zoom. Listen for a single cue when movement or combat starts, then a silent animation loop. Check the Lancers, the four Zac colours and the default Blitzcrank separately. Verify that unrelated infantry voices remain unchanged.

### Research and equipment regression check

Run `python -B diagnostics/man-made-horrors/check_roles.py` from the mod root. It compares all 20 original equipment rewards with the staged OWB import, including their combat stats and production cost. It excludes renamed resources, equipment ancestry, priority, year and graphics metadata. All 20 have distinct stat profiles even when production cost and archetype are excluded. Victorious retains the Watch unit modifier and iBlitzcrank has the three inherited subprojects.

Walking the research links for the 16 combinations of Blitzcrank and Zac reaches 24 compatible ordinary projects per route. The four alternatives are excluded. The script also checks equipment requirements, independent Unique unit unlocks and template references. This is a graph check. The engine still needs to confirm which designs appear in production and on the map.
