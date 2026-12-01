# Champion login portrait wiring

Inventory of champion login previews matched to character definitions in this Azir checkout. The 15 listed as missing animation had static large portraits before this change. Azir and Taliyah already had animated large portraits; their animations now use the supplied preview versions. Qiyana had a direct static file path and now uses registered animated sprites. Large and small portrait slots now both animate, so compact advisor and character views use the same login art.

| Champion | Character | Before | Large / small animated sprites |
|---|---|---|---|
| Azir | `SHU_azir` | Already animated; refreshed from supplied GIF | `GFX_portrait_shu_azir_large` / `GFX_portrait_shu_azir_small` |
| Taliyah | `SHU_taliyah` | Already animated; refreshed from supplied GIF | `GFX_portrait_shu_taliyah_large` / `GFX_portrait_shu_taliyah_small` |
| Nami | `SHU_nami` | Missing animation before this change | `GFX_portrait_nami_large` / `GFX_portrait_nami_small` |
| Aurelion Sol | `TAR_aurelionSol` | Missing animation before this change | `GFX_portrait_tar_aurelion_sol_large` / `GFX_portrait_tar_aurelion_sol_small` |
| Aphelios | `TAR_aphelios` | Missing animation before this change | `GFX_portrait_tar_aphelios_large` / `GFX_portrait_tar_aphelios_small` |
| Bard | `TAR_bard` | Missing animation before this change | `GFX_portrait_tar_Bard_large` / `GFX_portrait_tar_Bard_small` |
| Diana | `TAR_diana` | Missing animation before this change | `GFX_portrait_tar_diana_large` / `GFX_portrait_tar_diana_small` |
| Kayle | `TAR_kayle` | Missing animation before this change | `GFX_portrait_tar_kayle_large` / `GFX_portrait_tar_kayle_small` |
| Morgana | `TAR_morgana` | Missing animation before this change | `GFX_portrait_tar_morgana_large` / `GFX_portrait_tar_morgana_small` |
| Pantheon | `TAR_pantheon` | Missing animation before this change | `GFX_portrait_tar_pantheon_large` / `GFX_portrait_tar_pantheon_small` |
| Taric | `TAR_taric` | Missing animation before this change | `GFX_portrait_tar_taric_large` / `GFX_portrait_tar_taric_small` |
| Zoe | `TAR_zoe` | Missing animation before this change | `GFX_portrait_tar_zoe_large` / `GFX_portrait_tar_zoe_small` |
| Kai'Sa | `VOI_Kaisa` | Missing animation before this change | `GFX_portrait_voi_kaisa_large` / `GFX_portrait_voi_kaisa_small` |
| Kha'Zix | `VOI_Khazix` | Missing animation before this change | `GFX_portrait_voi_khazix_large` / `GFX_portrait_voi_khazix_small` |
| Rek'Sai | `VOI_Reksai` | Missing animation before this change | `GFX_portrait_voi_reksai_large` / `GFX_portrait_voi_reksai_small` |
| Vel'Koz | `VOI_Velkoz` | Missing animation before this change | `GFX_portrait_voi_velkoz_large` / `GFX_portrait_voi_velkoz_small` |
| Qiyana | `IXT_qiyana` | Missing a registered portrait before this change | `GFX_portrait_ixt_qiyana_large` / `GFX_portrait_ixt_qiyana_small` |

All 17 GIFs were converted to 60-frame DDS strips at 156×210 pixels per frame. The sprite definitions use 15 fps, looping playback, and play-on-show. The source collection also contains many champions without a corresponding character definition in this checkout; those were not added as new characters as part of this portrait wiring.
