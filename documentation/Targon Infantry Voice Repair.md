# Targon infantry voices

**27 November 2026.** The prior `sound/tar_vo.asset` referenced 65 missing combat and retreat WAVs. Searches of the local mod folders, installed HOI4 and Workshop files, and Downloads did not find those filenames. On 3 December 2026 the six idle samples were replaced with standalone Solari Soldier and Shieldbearer summon recordings. The exact idle source filenames are annotated in sound/tar_vo.asset.

The repair converts existing local Legends of Runeterra OGG recordings to mono, 44.1 kHz, 16-bit PCM WAV. The existing TAR sound effects retain their names and tuning. `sound/files/` contains the source files; the following are the exact source-to-runtime mappings:

| Runtime WAV | Source under `sound/files/` |
| --- | --- |
| `tar/tar_neutral_001.wav` | `SolariSoldier/VO_SolariSoldier_block_declare_01.ogg` |
| `tar/tar_neutral_002.wav` | `SolariSoldier/VO_SolariSoldier_block_declare_02.ogg` |
| `tar/tar_neutral_003.wav` | `Shieldbearer/VO_SolariShieldbearer_block_declare_01.ogg` |
| `tar/tar_neutral_004.wav` | `Shieldbearer/VO_SolariShieldbearer_block_declare_02.ogg` |
| `tar/tar_positive_001.wav`–`003.wav` | `SolariSoldier/VO_SolariSoldier_attack_declare_01.ogg`–`03.ogg` |
| `tar/tar_positive_004.wav`–`006.wav` | `Shieldbearer/VO_SolariShieldbearer_attack_declare_01.ogg`–`03.ogg` |
| `tar/tar_retreat_001.wav` | `SolariSoldier/VO_SolariSoldier_death_03.ogg` |
| `tar/tar_retreat_002.wav` | `Shieldbearer/VO_SolariShieldbearer_death_02.ogg` |
| `tar/tar_retreat_003.wav` | `Sunforger/VO_Sunforger_death_02.ogg` |

The retreat clips are wordless distress sounds from death cues, used as a temporary fallback; they are not spoken retreat orders. The speaker and cue descriptions are indexed by the League wiki for [Solari Soldier](https://wiki.leagueoflegends.com/en-us/LoR:03MT088), [Solari Shieldbearer](https://wiki.leagueoflegends.com/en-us/LoR:03MT028) and [Solari Sunforger](https://wiki.leagueoflegends.com/en-us/LoR:03MT057). File provenance does not establish redistribution rights.

Static checks found all 19 registered samples, including the six idle samples, and verified their PCM format. Neutral combat has four choices, positive combat six and retreat three. This is not native playback or multiplayer evidence. Test in a fresh TAR campaign: select infantry, trigger neutral and positive combat and a retreat, listen for the expected cues and inspect the fresh logs for missing sounds. The source OGGs and unrelated assets were not changed.
