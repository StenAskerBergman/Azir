# Runeterra troop and formation voices

The local playset uses Runeterra, Quarior, Azir, Runeterra Generic and Runeterra Radio. The starting-country count uses state owners in the effective Runeterra history. Forty-six of the 49 starting owners have custom infantry selection and combat cues. Marai also has infantry cues registered for use if it gets troops. Countries without a custom cue use the engine's existing fallback.

## Country infantry

These pools use standalone English Legends of Runeterra voice recordings. The sound asset comments and filenames trace individual WAVs to the local OGG archive. Selection uses the country's infantry idle cue. Combat uses the neutral and positive combat pools. Some sets also have a move-out or retreat cue. All 47 custom selection pools contain three to eight distinct recordings.

| Country tags | Source and assignment |
| --- | --- |
| SHU | Dunekeeper, with Inspiring Marshal selection lines |
| TAR | Solari Soldier and Shieldbearer, with Solari Sunforger selection and retreat takes |
| AVA | Avarosan Sentry, Hearthguard and Trapper |
| WIN | Wolfrider, Scarmaiden Reaver and Ruthless Raider |
| FRO | Draklorn Inquisitor |
| URS | Ursine Spiritwalker |
| DEM | Vanguard Lookout, Sergeant and Defender |
| NOX, NIO | Legion Rearguard, shared because Noxian Ionia opens as a Noxian military colony. NOX also uses Trifarian Hopeful selection lines. |
| BLZ | Trifarian Shieldbreaker |
| WAR | Imperial Demolitionist |
| PLT | Patrol Wardens and Veteran Investigator selection lines |
| ZAU | Armed Gearhead |
| BLG | Crackshot Corsair, Petty Officer and Hired Gun |
| ION | Blossoming Blade and Navori Bladescout |
| BHL, HJO, SXN, ZHY | Kinkou Wayfinder, shared because the four starting armies field Kinkou |
| XER | Herald of the Magus |
| SHK | Ruin Runner and Raz Bloodmane on selection, with Ruin Runner in combat and Treasure Seeker for movement |
| IXT | Ixtali Sentinel |
| SHI | Soul Shepherd and The Rekindler |
| CQI | Piltovan Castaway, using maritime cues |
| MAR | Marai Warden |
| NAZ | Neutral Sai Scout and Desert Naturalist tracking lines for Nazuman hunters, with no named allegiances |
| ARB, BLH, KLS, PLY, SKA | Neutral Vanguard Lookout cues for local guards |
| AUR, CRY, HAR, HLD, KUM, MUD, STO | Neutral Patrol Wardens cues for city and port guards. The pool excludes Piltover identification. |
| DEL | Neutral Legion Rearguard cues for the local Delverguard. The pool excludes Legion or imperial allegiance lines. |
| GES, GWS, NAS | Sai Scout, shared for desert patrols. GSD is a cosmetic tag. |
| TGC, NOC, RIJ, TOK, VAR | Neutral Avarosan Marksman cues for frontier hunters. The pool excludes Avarosan allegiance lines. |

The sharing above is assigned to the tags in the table for the 990 setup. The game has no tested voice-pool switch for a later change of territory or regime.

| Starting tag with a gap | Reason |
| --- | --- |
| JKL | No starting army or verified standalone voice set for local troops |
| KAL | Local naming and tag history leave the intended casting unclear |
| VOI | Opening creature broods and later mortal formations can use the same country tag. A shared national pool would cast one of those groups incorrectly. |

## Deployed formations

The [formation sound catalog](../sound/runeterra_formation_lor_vo.asset) records the source speaker and file for all 38 model-specific attack cues. The event fires from the deployed map model's attack state. A regular Shuriman infantry division continues to use the Dunekeeper pool. Azir's own model uses a standalone Azir attack line. The attack cue replaces the earlier movement hookup whose source was less well documented.

The check covered local entity files, sound categories, effect keys, sample paths and WAV decoding. The model assets live under a Git ignore rule and are present in this local checkout. Other installations need those model edits to hear the formation cues.

## Manual playtest

Use the active local playset and a fresh 990 start. To launch a particular country from this checkout, run the launcher script with the game closed, for example:

    pwsh -File tools/launch-hoi4.ps1 -Mode Fresh -Country SHU

1. **Shurima and Targon.** With music at zero and voices enabled, select several ordinary infantry divisions one at a time. Expect Dunekeepers in SHU and Solari in TAR. Try normal movement and combat and listen for accidental music, another country's line or a missing cue. The TAR retreat cue is a wordless reaction.
2. **Azir's formation.** In Shurima, organize and deploy Azir's Imperial Guard, bring its visible 3D model into an attack, and listen for Azir. Repeat with ordinary Shuriman infantry under the same commander to check that the model is what makes the difference.
3. **Independent and shared sets.** Select an Avarosan division in AVA, then a port guard in AUR. Expect Sentry or Hearthguard in AVA and neutral guard lines in AUR, including no Piltover declaration. A pair such as AUR and HAR should use the same neutral pool.
4. **Shakkal selection.** In a fresh SHK campaign, alternate clicks on Dune Raiders and Mountain Raiders after the previous clip finishes. Listen for both Ruin Runner and Raz Bloodmane, then order movement and listen for a short Treasure Seeker line.
5. **Group selection priority.** Compare an ordinary infantry division and a different division type alone. Then select both by box selection and additive clicks. Vary the selection order and the ratio of types. Note which cue plays, whether any cues overlap, and whether the same action is reproducible. The native selection rule is still unverified.
