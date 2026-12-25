# Targon smiths in 990

## Author decision · 20 December 2026

Replace the generic political companies with three competing smith groups in the industrial concern slot, with or without Arms Against Tyranny. One appointment costs 150 political power. Removal costs 10. The prices, bonuses and timing below are implementation choices.

## Lore

[Riot’s Mount Targon gallery](https://universe.leagueoflegends.com/en_US/region/mount-targon/?mv=image-gallery-2) describes Solari weaponsmiths and gilded Ra’Horak blades, concealed Lunari weapons sometimes made from moonstone, and Rakkor climbing gear. [Solari Sunforger, card 03MT057](https://dd.b.pvp.net/latest/set3/en_us/data/set3-en_us.json) channels sunlight through a focus to enchant a weapon. The [Mount Targon index](https://wiki.leagueoflegends.com/en-us/Mount_Targon) provides context on mountain life. The three groups represent trades. The names of the Rakkor and Lunari workshops and all contracts are adaptations for the campaign. The smiths do not manufacture unique celestial relics.

| Commission | First access | Effects |
| --- | --- | --- |
| Rakkor Mountain Smiths | Fresh 990 | +10% construction research and +10% infrastructure construction speed |
| Solari Sunforgers | Accept the defenders in tar_unified.10 or finish TAR_Sunforger | +10% melee research and +5% military factory output |
| Lunari Weaponsmiths | TAR_into_the_shadows | +10% bow research and +10% production efficiency growth |

The first opportunity to commission the Sunforgers represents a contract for the state. The Ra’Horak already have their own smiths. Keeping the clans neutral leaves the independent factory focus and its prerequisites intact. Ratification of the Accord, Mending, Rakkor sovereignty or recognition of the Moon opens all three choices. Limited permission to worship alone does not establish a state contract.

## Eclipse

TAR_settle_smith_contracts runs in the new rebel after both flags are set. Copied focuses cannot open the opposing order. Warriors pledged in tar_unified.31 or a later completed council rally give the Lunari the clan smiths. An earlier Solari pledge applies only without that rally. Recognition alone makes no military pledge. Neutral workshops suspend their commission during the war and must be hired again. Rakkor Tenacity cannot be activated or retained by a side without the smiths.

The victor can hire its own smiths and the Rakkor. Reconcile Sun and Moon restores Lunari access after Solari victory. Purge the Lunari closes it. Change of Hearts grants Lunari Dominance in the live tree and has no separate reconciliation outcome.

## Verification

Run `python -B tools/check_targon_smiths.py` for the static simulation. It models flags and explicit effects. It cannot verify engine inheritance, AI hiring, UI layout or multiplayer. The generic political ideas are scoped in `common/ideas/zzz_generic.txt`. Separate DLC production-line organizations are unchanged.

For native verification start fresh as TAR with each DLC configuration. In Politics → Research and Production check Industrial Concern. Only the Rakkor should appear at the start. Check the pledge and neutral alternatives, Into the Shadows, and peaceful settlements. Pay for a commission before the split. Compare both player sides with and without a rally, check the contract belongs to just one eligible side, then compare victory, reconciliation and purge. Confirm another country retains its generic choices. No native run performed.
