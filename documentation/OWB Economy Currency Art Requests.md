# OWB economy: currency art still needed

Each currency needs one source image. The build crops it to its visible pixels and fits it into three slots: the inline text icon (40x18), the treasury display (64x38) and the idea picture (64x64).

Delivery: a transparent PNG or WebP, at least 256x256, with one centred subject. No background, text or border. It must still read at 16 px tall. Put the files in `_info/Icon Collection/Currency References/` and add an entry to `REFERENCE_ART` in `tools/owb_economy_currency_art.py`.

Done, from local Riot references: Mountain Gemstones (Targon, `PoC_Gemstone.webp`) and Ixtali Jade (Ixtal, `Shard_icon.webp`).

| # | Currency | Realms | What to depict | Leads |
| --- | --- | --- | --- | --- |
| 1 | Securi | SHU, NAZ, SHK, XER, NAS, GWS, GES, GSD, JGL, RAI, WRL | Gold coin with the Shuriman sun disc | Sun Disc art in `League Universe/Runeterra World Art/Shurima`; LoR Shurima card art |
| 2 | Noxian Marks | NOX, NIO, BLZ, DEL, TRS, UZR, WAR | Dark iron or bronze coin with the Noxian sigil | `Noxus_LoR_profileicon.webp` (sigil only) |
| 3 | Demacian Crowns | DEM, MRE | Silver and gold coin with the winged Demacian crest | `Others/Crowns.webp` (25 px, too small); `Exemplar_of_Demacia_LoR_profileicon.webp` |
| 4 | Ionian Provincial Coin | ION, BHL, SXN, HJO, ZHY | Coin with a square hole and an Ionian leaf or spirit motif | LoR Ionia card art |
| 5 | Golden Hexes | PLT | Gold coin with a hexagon or cog-and-key mark | `Piltover_Entrance_To_Piltover_Treasury.webp`, `Piltover_Trade_And_Progress.webp` |
| 6 | Cogs and Washers | ZAU | Chem-stained cog or washer used as money | `Piltover_%26_Zaun_LoR_profileicon.webp` |
| 7 | Krakens and Serpents | BLG | Gold Kraken coin, optionally with a silver Serpent coin | `Others/Krakenhead.webp` (face reference); LoR Bilgewater plunder card art |
| 8 | Freljordian Barter | AVA, WIN, URS, FRO | A barter token: tusk, fur bundle or True Ice shard | `Freljord_LoR_profileicon.webp` |
| 9 | Bound Souls | SHI | Spectral soul wisp in a chain or lantern, Black Mist green | LoR Shadow Isles card art (Thresh's lantern) |
| 10 | Bandle Buttons | event-granted | An oversized, brightly coloured yordle button | LoR Bandle City card art |
| 11 | Mixed Coinage | default for any realm without its own | A small pile of mixed coins | `Others/Crowns.webp` upscaled, or any coin-pile icon |

The League wiki has no coin images for these lore currencies. Its "Coin" page is the card game's premium currency, so card art and region icons are the realistic sources.
