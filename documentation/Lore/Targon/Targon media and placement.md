# Targon media and placement

27 November 2026. The reference collection is in `E:/Downloads/League Universe/Targon Research - 2026-11-27`. Its media ledger gives the source page, direct file, cue context, local path, hash, duplicate status and placement status. The archive includes reference art, alternate-continuity material and game cues whose only current use is research. Riot's public files and existing local copies establish provenance. Game redistribution permission remains to be established before any Workshop upload. [Riot Games policy](https://www.riotgames.com/en/legal) · [Riot Music guidelines](https://www.leagueoflegends.com/en-us/news/community/riot-music-creator-safe-guidelines/)

## Live placement

| Source | Consumer and gate | Why the cue fits |
| --- | --- | --- |
| Alune · `VO_Aphelios_timer_idle_player_01.ogg` | **In the Shadow of the Sun** (`targon.16`) → `TAR_remembrance_alune` → `sound/tar/tar_remembrance_alune.wav` | Alune reassures her brother privately. The event says she guides him beyond the veil while he gathers the hidden households. [LoR Aphelios](https://wiki.leagueoflegends.com/en-us/LoR:Aphelios) |
| Diana · `VO_Diana_summon_03.ogg` | **Diana’s Call** (`targon.17`), one day after the preceding option → `TAR_remembrance_diana` → `sound/tar/tar_remembrance_diana.wav` | A quiet line about finding light fits the gathering where the lamps led Diana to the families. Both voices use the country's scoped playback hook, and each WAV is mono 44.1 kHz PCM. [LoR Diana](https://wiki.leagueoflegends.com/en-us/LoR:Diana) |
| Celestial Summit opening · `LoR_SFX_090.ogg` | Base radio shuffle → `tar_celestial_summit_opening` → `music/tar_celestial_summit_opening.ogg`. Automatic weight is 1 for original TAR at peace and 0 elsewhere. | Targon’s introductory board music fits the quieter peacetime map. It is a full radio track, with dialogue using separate short cues. [LoR music](https://wiki.leagueoflegends.com/en-us/Music_(Legends_of_Runeterra)) |

The normal route begins at **Remember Us**, after **Rejectors**. Saves that previously finished the focus can start the same sequence through **Hear the Witnesses of Remember Us** if the chain has yet to begin. Both routes call the guarded `TAR_start_remembrance` effect. Its flag admits the first popup once. The existing third popup asks whether to shelter the defectors. That scene uses the existing event audio behavior.

On 3 December 2026 the first two Remembrance events received event pictures. The original illustrations are the [Aphelios card](https://dd.b.pvp.net/latest/set3/en_us/img/cards/03MT217-full.png) and the [Diana card](https://dd.b.pvp.net/latest/set3/en_us/img/cards/03MT056-full.png). The local event bindings and DDS files passed static checks.

## Placement gates for further media

| Candidate | Appropriate use and evidence needed |
| --- | --- |
| Rahvun calling the Ra’Horak · `VO_SolariChief_summon_06.ogg` | Candidate for the Solari choice once `TAR_begin_eclipse` has actually started the civil war. Confirm that the player controls Rahvun’s side and that he is the speaker on that route. |
| Diana declaration · `VO_Diana_attack_declare_02.ogg` | Candidate for Lunari commitment on the successful war path. Adjournment and peaceful negotiations need their own tone. |
| Cygnus, Lyra and Duskbringer | The search for Lyra and a clandestine Lunari operation offer clear speaker-specific scenes. Current Remember Us is about family testimony and the defector hearing. Check the authored search route and its participants before adding these clips. |
| Leona level-up or speech | The mixed level-up sound has a local registration but no located caller. `targon.100` also has no located caller. The shared victory speech can have other speakers. Wait for a reachable Leona scene. |
| Aphelios weapon effects | Distinguish Calibrum, Crescendum, Gravitum, Infernum and Severum. Use them only where the narrative shows which weapon acts. Keep generic unit select and retreat pools free of these one-character effects. |
| Celestial Summit middle and late · `LoR_SFX_092.ogg`, `LoR_SFX_093.ogg` | The archive holds the other two original board phases. Their escalating board arrangement does not establish which HOI4 wartime situation they should accompany. |
| Zoe, Aurelion Sol, Taric and Mihira | Messenger, celestial captivity, protective intervention and Justice each need different reachable scenes and speakers. Keep alternate skins and hypothetical LoR cross-character encounters as reference until continuity and scene fit are established. |

## Verification

**28 November 2026, PT-029.** A fresh TAR campaign reached 1 January 990 using Runeterra, the Quarior patch and local Azir at `aaf5bfd` with the audio edits. The renamed music file hashes match the launch receipt. The startup logs contain no matches for the new music or voice files as errors. This verifies startup. Normal focus progression and audible playback are pending. [Launch log](<E:/Local Repo/Runeterra-diagnostics/PT-029/logs/game.log:8>) · [Music hashes](<E:/Local Repo/Runeterra-diagnostics/PT-029/music-file-hashes.csv>)

Complete **Our Origins → The Summit Decides**, choose Diana, then complete **Return of the Lunari → Remember Us**. Listen for Alune in **In the Shadow of the Sun**. Continue and advance one in-game day, then listen for Diana in **Diana’s Call**. While TAR is at peace, check that **Celestial Summit** appears in the base radio and comes up on shuffle. Manual selection establishes independent playback. A later regression check can cover the older-save decision, repeat prevention and scoped audio in multiplayer.
