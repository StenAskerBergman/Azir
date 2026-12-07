# Crystal Scar (CRY) focus tree

## 990 starting premise

Author direction, 26 November 2026. Crystal Scar is a Piltover mining colony. Build its focus tree around the colony and its mining operation. The old Skarner-led Crystal Scar setup is superseded as the basis for the tree.

Author decision, 26 November 2026. Clan Ferros operates the Crystal Scar mine in 990. The appointment applies to the family. The individual managing the mine in 990 remains open.

Riot’s earlier Skarner biography names the Crystal Scar among the brackern valleys and describes people excavating living crystals. Camille’s 2016 biography identifies her great-great-aunt Elicia Ferros as the explorer who found the brackern. Crystal harvesting built the family fortune. These accounts supply the historical basis for choosing Ferros. The colony and the clan’s continued operation of its mine in 990 are the author’s campaign premise. Riot’s current Skarner belongs to Ixtal. [Earlier Skarner biography, under Change log](https://wiki.leagueoflegends.com/en-us/Universe:The_Primordial_Sovereign#Change_log) · [2016 Camille biography](https://www.surrenderat20.net/2016/11/piltover-story-page.html#:~:text=The%20creatures%20Elicia%20Ferros%20found) · [Riot’s Camille biography](https://universe.leagueoflegends.com/en_US/story/champion/camille/) · [Current Skarner profile](https://www.leagueoflegends.com/en-us/champions/skarner/)

## Trade tree implementation - 2 December 2026

`common/national_focus/CRY_focus.txt` (18 focuses, weight 100 for `original_tag = CRY`) with spirits in `common/ideas/CRY_crystal_scar_ideas.txt`, sprites in `interface/ideas-CRY_shurima_customicons.gfx` and text in `localisation/english/focus_CRY_crystal_scar_l_english.yml`.

- **The Mine:** excavation/industry research, infrastructure and civilian factories in state 118.
- **Trade (centre):** the Piltover Trade Compact grants the three-stage trade-house spirit (Ferros Trade House -> The Crystal Exchange -> Jewel of the Sands). The harbour, Hexgate consignments and caravans to Kalamanda/Nashramae raise opinion with PLT, KAL and NAS.
- **The Colony:** Loyal to the City (Piltover investment) is mutually exclusive with Merchant Autonomy (autonomy gain, Free Port spirit).
- `SHU_colonial_administration` is left in place. Balance values are first-pass estimates.

Static checks only: `tools/validate_hoi4_mod.py` reports no CRY issues, and icons, localisation and prerequisites were cross-checked. The tree has not been tested in game yet.
