# Unresolved and locally unconsumed regional source models

This checks GLB metadata and the converted-package inventory for regional leads with no country link, a candidate or lore-only link, records in multiple countries, or no scanned non-debug model consumer. Multi-country records include political and historical references as well as possible recruits; their presence is a review lead, not proof that every country needs a unit. A character record in one country does not establish a model consumer or a role in another. Country and candidate links do not prove recruitment or the absence of aliases. The local consumer scan can miss dynamic, external or differently named references. Bandle City was removed from the 990 country and off-map encounter plan; those rows remain source references, and a host-country appearance requires separate evidence. No row establishes recruitment, playable model, complete animation, or native rendering. A missing exact filename is not proof that a differently named source does not exist.

Refresh with `python -B tools/report_unassigned_source_models.py`; use `--check` to compare the report to current inputs.

| Region | Name | 990 scope | Exact champion source | Converted package lead | Companion/form source |
| --- | --- | --- | --- | --- | --- |
| Freljord | Anivia | Country records: NTA:candidate:Anivia , URS:candidate:Anivia | Anivia.glb: 1 mesh(es), 1 skin(s), 19 animation entries | converted: FRT_anivia | Anivia - Eggnivia.glb: 1 mesh(es), 1 skin(s), 2 animation entries |
| Freljord | Aurora | Regional lead; country unassigned | Aurora.glb: 1 mesh(es), 1 skin(s), 65 animation entries | None matched in package inventory | Aurora - Spirit.glb: 1 mesh(es), 1 skin(s), 5 animation entries |
| Freljord | Braum | Country records: AVA:candidate:Braum | Braum.glb: 1 mesh(es), 1 skin(s), 63 animation entries | converted: FRT_braum | None identified in this pass |
| Freljord | Gnar | Regional lead; country unassigned | Gnar.glb: 1 mesh(es), 1 skin(s), 56 animation entries | None matched in package inventory | Gnar - Mega.glb: 1 mesh(es), 1 skin(s), 43 animation entries |
| Freljord | Gragas | Country records: AVA:candidate:Gragas | Gragas.glb: 1 mesh(es), 1 skin(s), 22 animation entries | converted: FRE_gragas | None identified in this pass |
| Freljord | Nunu | Country records: NTA:candidate:Nunu | Nunu & Willump.glb: 1 mesh(es), 1 skin(s), 62 animation entries | None matched in package inventory | Nunu & Willump - Snowball.glb: 1 mesh(es), 1 skin(s), 6 animation entries |
| Freljord | Olaf | Country records: WIN:candidate:Olaf | Olaf.glb: 1 mesh(es), 1 skin(s), 19 animation entries | converted: FRT_olaf | None identified in this pass |
| Freljord | Ornn | Country records: URS:candidate:Ornn | Ornn.glb: 1 mesh(es), 1 skin(s), 48 animation entries | converted: FRT_ornn | None identified in this pass |
| Freljord | Sejuani | Country records: WIN:legacy:Sejuani , AVA:WIN_sejuani | Sejuani.glb: 1 mesh(es), 1 skin(s), 39 animation entries | converted: WIN_sejuani | None identified in this pass |
| Freljord | Trundle | Country records: FRT:FRT_trundle | Trundle.glb: 1 mesh(es), 1 skin(s), 30 animation entries | converted: FRT_trundle | None identified in this pass |
| Freljord | Tryndamere | Country records: NBC:NBC_tryndamere | Tryndamere.glb: 1 mesh(es), 1 skin(s), 21 animation entries | converted: NBC_tryndamere | None identified in this pass |
| Freljord | Udyr | Country records: WIN:candidate:Udyr , URS:candidate:Udyr | Udyr.glb: 1 mesh(es), 1 skin(s), 103 animation entries | converted: FRT_udyr | None identified in this pass |
| Freljord | Volibear | Country records: URS:legacy:The Volibear / URS_volibear (Freljord add-on) | Volibear.glb: 1 mesh(es), 1 skin(s), 90 animation entries | converted: URS_volibear | None identified in this pass |
| Freljord | Willump | Country records: NTA:candidate:Willump | Nunu & Willump.glb: 1 mesh(es), 1 skin(s), 62 animation entries | None matched in package inventory | None identified in this pass |
| Void | Kai'Sa | Country records: VOI:VOI_Kaisa , SHU:VOI_Kaisa , NAZ:VOI_Kaisa , ZAU:VOI_Kaisa | Kai'Sa.glb: 1 mesh(es), 1 skin(s), 78 animation entries | existing identity lead: voi_roster_kaisa | None identified in this pass |
| Void | Kassadin | Country records: VOI:VOI_Kassadin , SHU:VOI_Kassadin | Kassadin.glb: 1 mesh(es), 1 skin(s), 23 animation entries | converted: VOI_kassadin | None identified in this pass |
| Void | Vel'Koz | Country records: VOI:VOI_Velkoz | Vel'Koz.glb: 1 mesh(es), 1 skin(s), 35 animation entries | converted: VOI_velkoz | None identified in this pass |
| Demacia | Fiora | Country records: DEM:fiora , MRE:fiora | Fiora.glb: 1 mesh(es), 1 skin(s), 22 animation entries | converted: DEM_fiora | None identified in this pass |
| Demacia | Galio | Country records: DEM:candidate:Galio | Galio.glb: 1 mesh(es), 1 skin(s), 39 animation entries | converted: DEM_galio | None identified in this pass |
| Demacia | Garen | Country records: DEM:garen , MRE:garen | Garen.glb: 1 mesh(es), 1 skin(s), 34 animation entries | converted: DEM_garen | None identified in this pass |
| Demacia | Jarvan IV | Country records: DEM:jarvin4 , MRE:jarvin4 , DEM:j4 | Jarvan IV.glb: 1 mesh(es), 1 skin(s), 24 animation entries | converted: DEM_jarvan | None identified in this pass |
| Demacia | Kayle | Country records: TAR:TAR_kayle , DEM:candidate:Kayle | Kayle.glb: 1 mesh(es), 1 skin(s), 98 animation entries | converted: TAR_kayle | None identified in this pass |
| Demacia | Locke | Country records: DEM:candidate:Locke | Locke.glb: 1 mesh(es), 1 skin(s), 65 animation entries | None matched in package inventory | None identified in this pass |
| Demacia | Lux | Country records: DEM:luxx , TRB:luxx , MRE:luxx | Lux.glb: 1 mesh(es), 1 skin(s), 22 animation entries | converted: DEM_lux | None identified in this pass |
| Demacia | Morgana | Country records: TAR:TAR_morgana , DEM:candidate:Morgana | Morgana.glb: 1 mesh(es), 1 skin(s), 75 animation entries | converted: TAR_morgana | None identified in this pass |
| Demacia | Poppy | Country records: DEM:poppy , MRE:poppy | Poppy.glb: 1 mesh(es), 1 skin(s), 38 animation entries | converted: DEM_poppy | None identified in this pass |
| Demacia | Quinn | Country records: DEM:quinn , MRE:quinn | Quinn.glb: 1 mesh(es), 1 skin(s), 40 animation entries | converted: DEM_quinn | Quinn - Valor.glb: 1 mesh(es), 1 skin(s), 18 animation entries |
| Demacia | Shyvana | Country records: DEM:candidate:Shyvana | Shyvana.glb: 1 mesh(es), 1 skin(s), 48 animation entries | converted: DEM_shyvana_dragon | Shyvana - Dragon.glb: 1 mesh(es), 1 skin(s), 54 animation entries |
| Demacia | Sona | Country records: DEM:candidate:Sona | Sona.glb: 1 mesh(es), 1 skin(s), 20 animation entries | converted: DEM_sona | None identified in this pass |
| Demacia | Sylas | Country records: DEM:candidate:Sylas , MRE:sylas2 , MRE:sylasAdv | Sylas.glb: 1 mesh(es), 1 skin(s), 87 animation entries | converted: MRE_sylas | None identified in this pass |
| Demacia | Vayne | Country records: DEM:candidate:Vayne , MRE:flag:vayne , SHU:flag:vayne | Vayne.glb: 1 mesh(es), 1 skin(s), 26 animation entries | converted: DEM_vayne | None identified in this pass |
| Demacia | Xin Zhao | Country records: DEM:xinzhao , ION:xinzhao , MRE:xinzhao | Xin Zhao.glb: 1 mesh(es), 1 skin(s), 63 animation entries | converted: DEM_xinzhao | None identified in this pass |
| Ionia | Ahri | Country records: ION:candidate:Ahri | Ahri.glb: 1 mesh(es), 1 skin(s), 55 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Hwei | Country records: ION:candidate:Hwei | Hwei.glb: 1 mesh(es), 1 skin(s), 84 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Ivern | Country records: ION:candidate:Ivern | Ivern.glb: 1 mesh(es), 1 skin(s), 57 animation entries | None matched in package inventory | Ivern - Daisy.glb: 1 mesh(es), 1 skin(s), 14 animation entries |
| Ionia | Jhin | Country records: ION:candidate:Jhin | Jhin.glb: 1 mesh(es), 1 skin(s), 37 animation entries | converted: ION_jhin | Jhin - Lotus Trap.glb: 1 mesh(es), 1 skin(s), 6 animation entries |
| Ionia | Lee Sin | Country records: ION:ION_lee_sin | Lee Sin.glb: 1 mesh(es), 1 skin(s), 51 animation entries | converted: ION_lee_sin | None identified in this pass |
| Ionia | Lillia | Country records: ION:candidate:Lillia | Lillia.glb: 1 mesh(es), 1 skin(s), 62 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Rakan | Country records: ION:ION_rakan | Rakan.glb: 1 mesh(es), 1 skin(s), 56 animation entries | converted: ION_rakan | None identified in this pass |
| Ionia | Rhaast | Country records: SHU:candidate:Rhaast , ION:candidate:Rhaast | Kayn.glb: 1 mesh(es), 1 skin(s), 53 animation entries | explicit Kayn source/form match: converted: ION_rhaast | None identified in this pass |
| Ionia | Sett | Country records: ION:candidate:Sett | Sett.glb: 1 mesh(es), 1 skin(s), 72 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Shen | Country records: ION:ION_shen | Shen.glb: 1 mesh(es), 1 skin(s), 29 animation entries | converted: ION_shen | None identified in this pass |
| Ionia | Syndra | Country records: ION:candidate:Syndra , NIO:candidate:Syndra | Syndra.glb: 1 mesh(es), 1 skin(s), 30 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Varus | Country records: SHU:candidate:Varus , ION:candidate:Varus | Varus.glb: 1 mesh(es), 1 skin(s), 23 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Yone | Country records: ION:candidate:Yone | Yone.glb: 1 mesh(es), 1 skin(s), 84 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Yunara | Country records: ION:candidate:Yunara | Yunara.glb: 1 mesh(es), 1 skin(s), 66 animation entries | None matched in package inventory | None identified in this pass |
| Ionia | Zed | Country records: ION:ION_zed | Zed.glb: 1 mesh(es), 1 skin(s), 40 animation entries | converted: ION_zed | None identified in this pass |
| Noxus | Ambessa | Country records: NOX:candidate:Ambessa | Ambessa.glb: 1 mesh(es), 1 skin(s), 70 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Briar | Country records: NOX:candidate:Briar | Briar.glb: 1 mesh(es), 1 skin(s), 85 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Cassiopeia | Country records: NOX:candidate:Cassiopeia | Cassiopeia.glb: 1 mesh(es), 1 skin(s), 18 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Katarina | Country records: NOX:candidate:Katarina | Katarina.glb: 1 mesh(es), 1 skin(s), 25 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | LeBlanc | Country records: NOX:leblanc | LeBlanc.glb: 1 mesh(es), 1 skin(s), 36 animation entries | converted: NOX_leblanc | None identified in this pass |
| Noxus | Mel | Country records: NOX:candidate:Mel | Mel.glb: 1 mesh(es), 1 skin(s), 79 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Mordekaiser | Country records: NOX:candidate:Mordekaiser | Mordekaiser.glb: 1 mesh(es), 1 skin(s), 68 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Rell | Country records: NOX:candidate:Rell | Rell.glb: 1 mesh(es), 1 skin(s), 126 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Riven | Country records: ION:ION_riven , NOX:candidate:Riven | Riven.glb: 1 mesh(es), 1 skin(s), 35 animation entries | converted: ION_riven | None identified in this pass |
| Noxus | Samira | Country records: NOX:candidate:Samira | Samira.glb: 1 mesh(es), 1 skin(s), 91 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Sion | Country records: NOX:candidate:Sion | Sion.glb: 1 mesh(es), 1 skin(s), 47 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Talon | Country records: NOX:candidate:Talon | Talon.glb: 1 mesh(es), 1 skin(s), 24 animation entries | None matched in package inventory | None identified in this pass |
| Noxus | Vladimir | Country records: NOX:vladimir | Vladimir.glb: 1 mesh(es), 1 skin(s), 26 animation entries | converted: NOX_vladimir | None identified in this pass |
| Ixtal | Malphite | Country records: IXT:candidate:Malphite | Malphite.glb: 1 mesh(es), 1 skin(s), 21 animation entries | converted: IXT_malphite | None identified in this pass |
| Ixtal | Milio | Country records: IXT:candidate:Milio , VOI:VOI_Milio | Milio.glb: 1 mesh(es), 1 skin(s), 50 animation entries | converted: IXT_milio | None identified in this pass |
| Ixtal | Neeko | Country records: IXT:candidate:Neeko , HAR:lore:HAR:Neeko | Neeko.glb: 1 mesh(es), 1 skin(s), 47 animation entries | converted: IXT_neeko | None identified in this pass |
| Ixtal | Nidalee | Country records: IXT:candidate:Nidalee , HAR:lore:HAR:Nidalee | Nidalee.glb: 1 mesh(es), 1 skin(s), 21 animation entries | converted: IXT_nidalee_cougar <br> converted: IXT_nidalee_human | Nidalee - Cougar.glb: 1 mesh(es), 1 skin(s), 27 animation entries |
| Ixtal | Qiyana | Country records: IXT:IXT_qiyana | Qiyana.glb: 1 mesh(es), 1 skin(s), 64 animation entries | converted: IXT_qiyana | None identified in this pass |
| Ixtal | Rengar | Country records: IXT:candidate:Rengar | Rengar.glb: 1 mesh(es), 1 skin(s), 33 animation entries | converted: IXT_rengar | None identified in this pass |
| Ixtal | Skarner | Country records: IXT:IXT_skarner , CRY:legacy:Skarner | Skarner.glb: 1 mesh(es), 1 skin(s), 82 animation entries | converted: IXT_skarner | None identified in this pass |
| Ixtal | Zyra | Country records: IXT:candidate:Zyra , KUM:candidate:Zyra | Zyra.glb: 1 mesh(es), 1 skin(s), 23 animation entries | converted: IXT_zyra | Zyra - Seed.glb: 1 mesh(es), 1 skin(s), 3 animation entries<br>Zyra - Thorn Spitter.glb: 1 mesh(es), 1 skin(s), 5 animation entries<br>Zyra - Vine Lasher.glb: 1 mesh(es), 1 skin(s), 5 animation entries |
| Shurima | Aatrox | Country records: SHU:candidate:Aatrox | Aatrox.glb: 1 mesh(es), 1 skin(s), 103 animation entries | None matched in package inventory | None identified in this pass |
| Shurima | Akshan | Country records: NAS:legacy:Akshan , SHU:candidate:Akshan | Akshan.glb: 1 mesh(es), 1 skin(s), 112 animation entries | converted: NAS_akshan | None identified in this pass |
| Shurima | Amumu | Country records: SHU:candidate:Amumu | Amumu.glb: 1 mesh(es), 1 skin(s), 17 animation entries | None matched in package inventory | None identified in this pass |
| Shurima | Azir | Country records: SHU:SHU_azir , NAZ:SHU_azir | Azir.glb: 1 mesh(es), 1 skin(s), 46 animation entries | existing identity lead: shurima_azir_champion | Azir - Soldier.glb: 1 mesh(es), 1 skin(s), 16 animation entries<br>Azir - Sun Disc.glb: 1 mesh(es), 1 skin(s), 6 animation entries<br>Azir - Ult Soldier.glb: 1 mesh(es), 1 skin(s), 8 animation entries |
| Shurima | Naafiri | Country records: SHU:candidate:Naafiri | Naafiri.glb: 1 mesh(es), 1 skin(s), 66 animation entries | None matched in package inventory | Naafiri - Packmate.glb: 1 mesh(es), 1 skin(s), 71 animation entries |
| Shurima | Nasus | Country records: SHU:SHU_nasus , XER:XER_nasus | Nasus.glb: 1 mesh(es), 1 skin(s), 31 animation entries | converted: SHU_nasus | None identified in this pass |
| Shurima | Rammus | Country records: SHU:candidate:Rammus | Rammus.glb: 1 mesh(es), 1 skin(s), 18 animation entries | None matched in package inventory | None identified in this pass |
| Shurima | Renekton | Country records: XER:XER_renekton , SHU:SHU_renekton | Renekton.glb: 1 mesh(es), 1 skin(s), 19 animation entries | converted: XER_renekton | None identified in this pass |
| Shurima | Rhaast | Country records: SHU:candidate:Rhaast , ION:candidate:Rhaast | Kayn.glb: 1 mesh(es), 1 skin(s), 53 animation entries | explicit Kayn source/form match: converted: ION_rhaast | None identified in this pass |
| Shurima | Sivir | Country records: SHU:SHU_sivir , NAZ:SHU_sivir | Sivir.glb: 1 mesh(es), 1 skin(s), 27 animation entries | converted: SHU_sivir | None identified in this pass |
| Shurima | Xerath | Country records: XER:XER_xerath , SHU:candidate:Xerath , NAZ:XER_xerath | Xerath.glb: 1 mesh(es), 1 skin(s), 25 animation entries | converted: XER_xerath | None identified in this pass |
| Shurima | Varus | Country records: SHU:candidate:Varus , ION:candidate:Varus | Varus.glb: 1 mesh(es), 1 skin(s), 23 animation entries | None matched in package inventory | None identified in this pass |
| Shurima | Zaahen | Country records: SHU:candidate:Zaahen | Zaahen.glb: 1 mesh(es), 1 skin(s), 69 animation entries | None matched in package inventory | None identified in this pass |
| Targon | Alune | Country records: TAR:TAR_Alune | No exact top-level champion GLB in snapshot | None matched in package inventory | None identified in this pass |
| Targon | Aurelion Sol | Country records: TAR:TAR_aurelionSol | Aurelion Sol.glb: 1 mesh(es), 1 skin(s), 82 animation entries | converted: TAR_aurelion_sol | None identified in this pass |
| Targon | Diana | Country records: TAR:TAR_diana , SHU:TAR_diana | Diana.glb: 1 mesh(es), 1 skin(s), 26 animation entries | converted: TAR_diana | None identified in this pass |
| Targon | Soraka | Country records: TAR:TAR_soraka | Soraka.glb: 1 mesh(es), 1 skin(s), 21 animation entries | converted: TAR_soraka | None identified in this pass |
| Targon | Zoe | Country records: TAR:TAR_zoe | Zoe.glb: 1 mesh(es), 1 skin(s), 91 animation entries | converted: TAR_zoe | None identified in this pass |
| Bilgewater | Fizz | Country records: BLG:candidate:Fizz | Fizz.glb: 1 mesh(es), 1 skin(s), 25 animation entries | None matched in package inventory | Fizz - Shark.glb: 1 mesh(es), 1 skin(s), 2 animation entries |
| Bilgewater | Gangplank | Country records: BLG:candidate:Gangplank | Gangplank.glb: 1 mesh(es), 1 skin(s), 32 animation entries | converted: BLG_gangplank | Gangplank - Barrel.glb: 1 mesh(es), 1 skin(s), 4 animation entries |
| Bilgewater | Graves | Country records: BLG:candidate:Graves | Graves.glb: 1 mesh(es), 1 skin(s), 21 animation entries | None matched in package inventory | None identified in this pass |
| Bilgewater | Illaoi | Country records: BLG:candidate:Illaoi | Illaoi.glb: 1 mesh(es), 1 skin(s), 41 animation entries | converted: BLG_illaoi | None identified in this pass |
| Bilgewater | Nautilus | Country records: BLG:candidate:Nautilus | Nautilus.glb: 1 mesh(es), 1 skin(s), 28 animation entries | None matched in package inventory | None identified in this pass |
| Bilgewater | Nilah | Country records: BLG:candidate:Nilah | Nilah.glb: 1 mesh(es), 1 skin(s), 77 animation entries | None matched in package inventory | None identified in this pass |
| Bilgewater | Pyke | Country records: BLG:candidate:Pyke | Pyke.glb: 1 mesh(es), 1 skin(s), 60 animation entries | None matched in package inventory | None identified in this pass |
| Bilgewater | Twisted Fate | Country records: BLG:candidate:Twisted Fate | Twisted Fate.glb: 1 mesh(es), 1 skin(s), 29 animation entries | None matched in package inventory | None identified in this pass |
| Shadow Isles | Elise | Country records: SHI:candidate:Elise | Elise.glb: 1 mesh(es), 1 skin(s), 27 animation entries | converted: SHI_elise_human <br> converted: SHI_elise_spider | Elise - Spider.glb: 1 mesh(es), 1 skin(s), 26 animation entries<br>Elise - Spiderling.glb: 1 mesh(es), 1 skin(s), 20 animation entries |
| Shadow Isles | Gwen | Country records: SHI:candidate:Gwen | Gwen.glb: 1 mesh(es), 1 skin(s), 96 animation entries | converted: SHI_gwen | None identified in this pass |
| Shadow Isles | Hecarim | Country records: SHI:candidate:Hecarim | Hecarim.glb: 1 mesh(es), 1 skin(s), 27 animation entries | converted: SHI_hecarim | None identified in this pass |
| Shadow Isles | Kalista | Country records: SHI:candidate:Kalista | Kalista.glb: 1 mesh(es), 1 skin(s), 60 animation entries | converted: SHI_kalista | None identified in this pass |
| Shadow Isles | Karthus | Country records: SHI:candidate:Karthus | Karthus.glb: 1 mesh(es), 1 skin(s), 34 animation entries | converted: SHI_karthus | None identified in this pass |
| Shadow Isles | Maokai | Country records: SHI:candidate:Maokai , BLI:candidate:Maokai | Maokai.glb: 1 mesh(es), 1 skin(s), 24 animation entries | converted: SHI_maokai | None identified in this pass |
| Shadow Isles | Vex | Country records: SHI:candidate:Vex | Vex.glb: 1 mesh(es), 1 skin(s), 76 animation entries | None matched in package inventory | None identified in this pass |
| Shadow Isles | Viego | Country records: SHI:candidate:Viego | Viego.glb: 1 mesh(es), 1 skin(s), 84 animation entries | None matched in package inventory | None identified in this pass |
| Shadow Isles | Yorick | Country records: SHI:candidate:Yorick , BLI:candidate:Yorick | Yorick.glb: 1 mesh(es), 1 skin(s), 24 animation entries | converted: SHI_yorick | Yorick - Maiden of Spirits.glb: 1 mesh(es), 1 skin(s), 6 animation entries<br>Yorick - Mist Waker.glb: 1 mesh(es), 1 skin(s), 12 animation entries<br>Yorick - Ring of Spirits.glb: 1 mesh(es), 1 skin(s), 7 animation entries |
| Piltover | Camille | Country records: PLT:candidate:camille_ferros | Camille.glb: 1 mesh(es), 1 skin(s), 53 animation entries | None matched in package inventory | None identified in this pass |
| Piltover | Ezreal | Country records: PLT:candidate:ezreal | Ezreal.glb: 1 mesh(es), 1 skin(s), 42 animation entries | converted: PLT_ezreal | None identified in this pass |
| Piltover | Heimerdinger | Country records: PLT:candidate:heimerdinger | Heimerdinger.glb: 1 mesh(es), 1 skin(s), 35 animation entries | None matched in package inventory | Heimerdinger - Apex Turret.glb: 1 mesh(es), 1 skin(s), 5 animation entries<br>Heimerdinger - Turret.glb: 1 mesh(es), 1 skin(s), 9 animation entries |
| Piltover | Jayce | Country records: PLT:candidate:jayce_talis | Jayce.glb: 1 mesh(es), 1 skin(s), 45 animation entries | converted: PLT_jayce | None identified in this pass |
| Piltover | Orianna | Country records: PLT:candidate:orianna | Orianna.glb: 1 mesh(es), 1 skin(s), 22 animation entries | None matched in package inventory | None identified in this pass |
| Piltover | Seraphine | Country records: PLT:candidate:seraphine | Seraphine.glb: 1 mesh(es), 1 skin(s), 96 animation entries | None matched in package inventory | None identified in this pass |
| Piltover | Vi | Country records: PLT:candidate:vi | Vi.glb: 1 mesh(es), 1 skin(s), 36 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Blitzcrank | Country records: ZAU:candidate:blitzcrank | Blitzcrank.glb: 1 mesh(es), 1 skin(s), 18 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Dr. Mundo | Country records: ZAU:candidate:dr_mundo | Dr. Mundo.glb: 1 mesh(es), 1 skin(s), 60 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Ekko | Country records: ZAU:candidate:ekko | Ekko.glb: 1 mesh(es), 1 skin(s), 47 animation entries | converted: ZAU_ekko | None identified in this pass |
| Zaun | Janna | Country records: ZAU:candidate:janna | Janna.glb: 1 mesh(es), 1 skin(s), 22 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Jinx | Country records: ZAU:candidate:jinx_powder | Jinx.glb: 1 mesh(es), 1 skin(s), 64 animation entries | None matched in package inventory | Jinx - Chomper.glb: 1 mesh(es), 1 skin(s), 12 animation entries |
| Zaun | Renata Glasc | Country records: ZAU:ZAU_renata | Renata Glasc.glb: 1 mesh(es), 1 skin(s), 78 animation entries | converted: ZAU_renata | None identified in this pass |
| Zaun | Singed | Country records: ZAU:story:Singed | Singed.glb: 1 mesh(es), 1 skin(s), 21 animation entries | converted: ZAU_singed | None identified in this pass |
| Zaun | Twitch | Country records: ZAU:candidate:twitch | Twitch.glb: 1 mesh(es), 1 skin(s), 27 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Urgot | Country records: ZAU:candidate:urgot | Urgot.glb: 1 mesh(es), 1 skin(s), 99 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Viktor | Country records: ZAU:candidate:viktor | Viktor.glb: 1 mesh(es), 1 skin(s), 75 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Warwick | Country records: ZAU:legacy:Vander | Warwick.glb: 1 mesh(es), 1 skin(s), 66 animation entries | converted: ZAU_warwick | None identified in this pass |
| Zaun | Zac | Country records: ZAU:candidate:zac | Zac.glb: 1 mesh(es), 1 skin(s), 58 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Zeri | Country records: ZAU:candidate:zeri | Zeri.glb: 1 mesh(es), 1 skin(s), 72 animation entries | None matched in package inventory | None identified in this pass |
| Zaun | Ziggs | Country records: ZAU:candidate:ziggs | Ziggs.glb: 1 mesh(es), 1 skin(s), 20 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Aatrox | Country records: SHU:candidate:Aatrox | Aatrox.glb: 1 mesh(es), 1 skin(s), 103 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Alistar | Country records: NOX:candidate:Alistar | Alistar.glb: 1 mesh(es), 1 skin(s), 24 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Annie | Country records: NOX:candidate:Annie | Annie.glb: 1 mesh(es), 1 skin(s), 20 animation entries | None matched in package inventory | Annie - Tibbers.glb: 1 mesh(es), 1 skin(s), 6 animation entries |
| Runeterra | Bard | Country records: TAR:TAR_bard | Bard.glb: 1 mesh(es), 1 skin(s), 40 animation entries | converted: TAR_bard | Bard - Meep.glb: 1 mesh(es), 1 skin(s), 7 animation entries |
| Runeterra | Brand | Regional lead; country unassigned | Brand.glb: 1 mesh(es), 1 skin(s), 18 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Evelynn | Country records: DEM:encounter:Evelynn , MRE:encounter:Evelynn | Evelynn.glb: 1 mesh(es), 1 skin(s), 64 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Fiddlesticks | Country records: DEM:encounter:Fiddlesticks , MRE:encounter:Fiddlesticks | Fiddlesticks.glb: 1 mesh(es), 1 skin(s), 70 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Kindred | Regional lead; country unassigned | Kindred.glb: 1 mesh(es), 1 skin(s), 32 animation entries | None matched in package inventory | Kindred - Wolf.glb: 1 mesh(es), 1 skin(s), 20 animation entries |
| Runeterra | Lucian | Country records: DEM:candidate:Lucian | Lucian.glb: 1 mesh(es), 1 skin(s), 65 animation entries | converted: DEM_lucian | None identified in this pass |
| Runeterra | Nami | Country records: SHU:SHU_nami , MAR:SHU_nami | Nami.glb: 1 mesh(es), 1 skin(s), 32 animation entries | converted: SHU_nami | None identified in this pass |
| Runeterra | Nocturne | Country records: DEM:encounter:Nocturne , MRE:encounter:Nocturne | Nocturne.glb: 1 mesh(es), 1 skin(s), 21 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Ryze | Regional lead; country unassigned | Ryze.glb: 1 mesh(es), 1 skin(s), 26 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Senna | Country records: DEM:candidate:Senna | Senna.glb: 1 mesh(es), 1 skin(s), 80 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Shaco | Regional lead; country unassigned | Shaco.glb: 1 mesh(es), 1 skin(s), 18 animation entries | None matched in package inventory | Shaco - Box.glb: 1 mesh(es), 1 skin(s), 4 animation entries |
| Runeterra | Tahm Kench | Regional lead; country unassigned | Tahm Kench.glb: 1 mesh(es), 1 skin(s), 41 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Zaahen | Country records: SHU:candidate:Zaahen | Zaahen.glb: 1 mesh(es), 1 skin(s), 69 animation entries | None matched in package inventory | None identified in this pass |
| Runeterra | Zilean | Country records: VOI:VOI_Zilean , ICA:VOI_Zilean , SHU:VOI_Zilean | Zilean.glb: 1 mesh(es), 1 skin(s), 17 animation entries | existing identity lead: voi_roster_zilean | None identified in this pass |
| Bandle City | Corki | Bandle country/off-map encounter closed | Corki.glb: 1 mesh(es), 1 skin(s), 28 animation entries | None matched in package inventory | None identified in this pass |
| Bandle City | Lulu | Bandle country/off-map encounter closed | Lulu.glb: 1 mesh(es), 1 skin(s), 25 animation entries | None matched in package inventory | Lulu - Faerie.glb: 1 mesh(es), 1 skin(s), 8 animation entries<br>Lulu - Polymorph.glb: 1 mesh(es), 1 skin(s), 2 animation entries |
| Bandle City | Norra | Bandle country/off-map encounter closed | No exact top-level champion GLB in snapshot | None matched in package inventory | None identified in this pass |
| Bandle City | Rumble | Bandle country/off-map encounter closed | Rumble.glb: 1 mesh(es), 1 skin(s), 19 animation entries | None matched in package inventory | None identified in this pass |
| Bandle City | Teemo | Bandle country/off-map encounter closed | Teemo.glb: 1 mesh(es), 1 skin(s), 51 animation entries | None matched in package inventory | Teemo - Mushroom.glb: 1 mesh(es), 1 skin(s), 2 animation entries |
| Bandle City | Tristana | Bandle country/off-map encounter closed | Tristana.glb: 1 mesh(es), 1 skin(s), 36 animation entries | None matched in package inventory | None identified in this pass |
| Bandle City | Veigar | Bandle country/off-map encounter closed | Veigar.glb: 1 mesh(es), 1 skin(s), 18 animation entries | None matched in package inventory | None identified in this pass |
| Bandle City | Yuumi | Bandle country/off-map encounter closed | Yuumi.glb: 1 mesh(es), 1 skin(s), 75 animation entries | None matched in package inventory | None identified in this pass |
| Camavor | Gwen | Country records: SHI:candidate:Gwen | Gwen.glb: 1 mesh(es), 1 skin(s), 96 animation entries | converted: SHI_gwen | None identified in this pass |
| Camavor | Hecarim | Country records: SHI:candidate:Hecarim | Hecarim.glb: 1 mesh(es), 1 skin(s), 27 animation entries | converted: SHI_hecarim | None identified in this pass |
| Camavor | Kalista | Country records: SHI:candidate:Kalista | Kalista.glb: 1 mesh(es), 1 skin(s), 60 animation entries | converted: SHI_kalista | None identified in this pass |
| Camavor | Smolder | Country records: NOX:candidate:Smolder | Smolder.glb: 1 mesh(es), 1 skin(s), 51 animation entries | None matched in package inventory | None identified in this pass |
| Camavor | Viego | Country records: SHI:candidate:Viego | Viego.glb: 1 mesh(es), 1 skin(s), 84 animation entries | None matched in package inventory | None identified in this pass |
| Camavor | Vladimir | Country records: NOX:vladimir | Vladimir.glb: 1 mesh(es), 1 skin(s), 26 animation entries | converted: NOX_vladimir | None identified in this pass |
| Icathia | Zilean | Country records: VOI:VOI_Zilean , ICA:VOI_Zilean , SHU:VOI_Zilean | Zilean.glb: 1 mesh(es), 1 skin(s), 17 animation entries | existing identity lead: voi_roster_zilean | None identified in this pass |

The source animation counts include all named clips and do not imply that idle, movement, attack and death have been converted or work in HOI4.
