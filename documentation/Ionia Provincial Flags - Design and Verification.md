# Ionia provincial flags · design and source record

5 December 2026 · Four new provincial banners for the 990 start.

## Roster and 990 role

The live `common/country_tags/ION_provincial_tags.txt` registers four Ionian province tags: BHL, SXN, HJO and ZHY. The current country histories and state histories confirm these as the province roster; the province records own their capitals and open with Local Councils or a provincial moot. No fifth Ionian provincial tag appears in this registry.

| Tag | 990 map relationship | Flag emblem and provenance |
| --- | --- | --- |
| **BHL · Bahrl** | States 65 Epool, 66 Bahrl and 67 Wuju; capital state 66. A local council governs the island while Bahrli Outpost remains across the occupation line. The Wuju school survives in a damaged state. | The descending Wuju blade inside a sunrise ring represents the island's martial tradition being taught anew; the low river band refers to Epool. This draws on the canon location of Wuju and Master Yi's promise to rebuild its decimated order, while keeping the provincial council distinct from the Wuju Order. [Bahrl](https://wiki.leagueoflegends.com/en-us/Universe:Bahrl) · [Wuju Order](https://wiki.leagueoflegends.com/en-us/Universe:Wuju_Order) · `BHL_ashes_of_wuju` and `BHL_shadow_of_bahrli_outpost`. |
| **SXN · Shon-Xan** | States 78 Southern Shon-Xan and 79 Shon-Xan; capital state 79. Its 990 moot brings local councils, schools and orders, and vastayan tribes together. | Twin hills, a sun, and the violet Vlonqo blossom mark the region's landscape and petal ink. The collective emblem belongs to the moot rather than the Kinkou alone. [Shon-Xan](https://wiki.leagueoflegends.com/en-us/Universe:Ionia#Shon-Xan) · [Kinkou Order](https://wiki.leagueoflegends.com/en-us/Universe:Kinkou_Order) · `SXN_councils_schools_and_tribes`, `SXN_kinkou_at_xuanain` and `SXN_vlonqo_petal_ink`. |
| **HJO · Houhjo** | States 56 Sudaro, 58 Ghetu Seabed and 59 Galrin; capital state 59. Two island councils carry the custodial duty of the Temple of Pallas. | A temple gate, ward keyhole and two water lines represent Pallas, its seal, and the two-island polity. The shape deliberately avoids the Darkin bow. [Houhjo](https://wiki.leagueoflegends.com/en-us/Universe:Houhjo) · `HJO_two_island_councils`, `HJO_serpentleaf_poultices` and `HJO_pallas_veterans`. |
| **ZHY · Zhyun** | States 60–64; capital state 60. A local council and vastayan tribes face the aftermath of the Golden Demon; the 990 start also places Kennen with Zhyun. | A lightning ward over the mountain pass refers to the highlands and the Raishai temple's spirit threat. It is a regional guardian mark, not a Kennen portrait or a Jhin theatrical symbol. [Zhyun](https://wiki.leagueoflegends.com/en-us/Universe:Zhyun) · [Kennen](https://wiki.leagueoflegends.com/en-us/Universe:Kennen) · `ZHY_shadow_of_the_golden_demon` and `ZHY_tuula_wardens`. |

All four designs share a narrow rose-colored hoist seam and a pale edge binding as a visual Ionian family resemblance; their fields and central marks stay province-specific. The art source is original vector geometry in [the builder](../tools/build_ionia_provincial_flags.py), with standalone editable SVGs in `tools/art_sources/ionia_provincial_flags/`.

## Scope and launcher evidence

The provincial tag registry contains exactly the four tags above. Ionia (ION) and Noxian Ionia (NIO) are separate, older sovereign tags, not new provincial entries, and their flags were preserved. No other recently added tag is identified as an Ionian province by the local registry, start histories, or design records checked.

The local Launcher database lists a `League` set with local Azir enabled after Runeterra and Quarior, and a `Test - Runeterra (League of Legends)` set with Runeterra, Quarior and Azir enabled. Its stored `isActive` field is false for every listed playset, so this check cannot establish which set the launcher most recently applied. Azir's descriptor directly depends on Runeterra and Runeterra - Quarior patch; the tag, history and design review used the local Azir source and the installed dependency locations recorded in the 28 November Ionia regional planning snapshot.

The flags folder initially contained BHL, SXN, HJO and ZHY at 82×52, 41×26 and 10×7. BHL had a ship mark, SXN had a hill-and-sun mark, while HJO and ZHY were plain three-band placeholders. No ideology-specific files for these tags were present at any of the three sizes. The new standard flags therefore replace only these twelve provincial files. ION and NIO, unrelated tags, and every ideology variant outside this four-tag standard set are untouched.

## Export and static verification

The source builder exports RGB, 24-bit TGA files to:

- `gfx/flags/{BHL,SXN,HJO,ZHY}.tga` — 82×52
- `gfx/flags/medium/{BHL,SXN,HJO,ZHY}.tga` — 41×26
- `gfx/flags/small/{BHL,SXN,HJO,ZHY}.tga` — 10×7, pixel-optimized

The labeled review sheet is [Ionia provincial flags](art-previews/ionia_provincial_flags.png). Static checks confirmed all four source SVGs, all twelve expected TGA paths, the required dimensions and 24-bit uncompressed true-color headers. No game launch or in-game visual check was performed.
