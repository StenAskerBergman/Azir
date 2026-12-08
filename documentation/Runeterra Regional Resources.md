# Runeterra regional resources

Proposal, 8 December 2026; nothing is implemented. Companion to [Runeterra National Equipment and Resources](Runeterra%20National%20Equipment%20and%20Resources.md): this replaces its resource table.

**Rule.** Each realm gets one material from its own home region. It must be named in Runeterra sources, ordinary enough to be mined, grown, hunted or manufactured in bulk, and not a rune, True Ice, an artifact or anything of legendary power. Everyone shares a generic set, and OWB's last resource, Advanced Components, becomes the shared final material.

## The resource set

### Shared by every realm

| Key | Name | Source | Use |
| --- | --- | --- | --- |
| `steel` | Iron | Vanilla, renamed | The common metal |
| `rubber` | Timber | Vanilla, renamed | Hafts, bows, ships, carts |
| `coal` | Coal and Powder | Vanilla, renamed | Forges and black powder |
| `oil` | Chemtech | Vanilla, renamed | Fuel and alchemical feedstock; also Zaun's raw material for Shimmer |
| `aluminium` | Arcane Reagents | Vanilla, renamed | Ordinary magical materials: herbs, inks, charged dusts |
| `advanced_components` | **Advanced Components** | New, from OWB | The final tier for everyone: precision parts, springs, lenses, gearing. Made in industrial hubs, not mined |

### Regional, placed only in home states

| Key | Material | Realm | What the sources say | Why it isn't too powerful | Gear use |
| --- | --- | --- | --- | --- | --- |
| `tungsten`, renamed | **Petricite** | Demacia (DEM, MRE) | A Demacian material: petricite-grove wood mixed with ash and lime. Used "from architecture to weapons, and even in the construction of golems." Garen's sword is steel infused with petricite. | Construction stone and alloy; dampens magic, grants none | Armour and anti-mage gear |
| `chromium`, renamed | **Hexite Crystals** | Piltover (PLT) | Current canon: hextech "requires a magical, volatile type of crystal called hexite"; Jayce and Viktor refined "volatile blue hexite crystals". Canon names no source, so the mod sets one: the Crystal Scar mine (CRY, Clan Ferros, author decision 26 November 2026). This also absorbs the old lore of brackern crystals mined at the Crystal Scar | A refined crystal; the Hexcore stays a separate project | Hextech gear. The Hexcore tier costs extra Hexite |
| new | **Azirite** ("blood glass") | Shurima (SHU, NAZ, NAS, GWS, GES, GSD) **and Xerath's Arcane Order (XER)** | "A lucrative resource produced in Tereshni's foundries … red and glittering … very sharp." Used for jewellery, weapons, mosaics and floor tiles; some scimitars are azirite. Tereshni is the victory point in state 101 (The Desert's Keep), held by BLZ at start. Xerath's capital Nerimazeth (state 139) gets a smaller deposit: there his magic "vitrified the sand" into "an arena of blown glass" (*Twilight of the Gods*), which the mod treats as raw azirite. That link is the mod's, not canon's | A glasswork craft good, not magic | Shurima: blades, elite gear and Ascended arms after the Sun Disc. Xerath: arcane constructs on the support-robot line. Both empires need it and canon names one foundry city, so Tereshni becomes the prize between Azir, Xerath and Noxus |
| new | **Earthdrawn Metal** | Ixtal (IXT) | Mages of the Magma Arcology "draw precious metals from the earth." | Ordinary metal, extracted by Ixtal's elemental craft | The Elemental Engineering Company's kits. Basilisk hide was rejected because Noxus fields basilisks too (`Noxus_Basilisks` art) |
| new | **Whipwillow** (living wood) | Ionian provinces (ION, BHL, SXN, HJO, ZHY; NIO once Ionian-governed) | Living whipwillows form temple arches and columns; "local woodweavers" shape living houses; boats are made of fallen branches | Shaped wood, not a spirit or ward | The shared Ionian line; pooled through the Ionian Compact |
| new | **Tusk and Hide** | Freljord tribes (AVA, WIN, URS, FRO) | Elnük wool and meat, drüvask and mammoth bone, and Winter's Claw's "bones, tusks, and horns of their most prized kills" | Animal products | Every tribe's gear, in different measure (below) |
| new | **Targonite** | Targon (TAR) | A blue stone found only on Mount Targon; "Jayce obtained a Targonite stone for his hextech research" | A rare mineral. Moonstone is rejected: it is a piece of the moon, too legendary | Rakkor gear. Lunari moonsilver arms are an elite tier paid in extra Targonite, not a new resource. Hook: Piltover wants to buy it |
| new | **Serpent Oil** | Bilgewater (BLG) | Bilgewater's economy is "based almost entirely on the hunting and harvesting of sea monsters," for meat, oil and bone *(fan-wiki and loading-screen summary)* | A hunted commodity | Powder, lamps, ship and artillery gear |
| new | **Shimmer** | Zaun / Undercity (ZAU) | A corrosive waste product of chemtech; produces intense effects, at a long-term mental cost | Manufactured and dangerous; it costs its maker | Shimmer tier gear. Made from Chemtech, not mined |

That is 6 shared and 9 regional, against vanilla's 7. Every resource past 7 needs its own icon frame in `GFX_resources_strip`, plus its own icon and filter checkbox in the hand-placed `countryproductionlineview.gui`, as OWB did for its six. Hence the phases below.

### The Freljord, tribe by tribe

There is no Freljord material that is neither True Ice nor legendary, other than its beasts. So every tribe shares **Tusk and Hide** and differs in how it uses it:

- **Avarosa:** agrarian settlements. Balanced Iron and Tusk and Hide; the steadiest production.
- **Winter's Claw:** "steel looted from fallen enemies, or nothing more than sharpened wood and knapped flint," plus the bones of prized kills. Heavy on Tusk and Hide, light on Iron, cheap and less reliable.
- **Ursine:** the wiki names no material, so the most Tusk and Hide and the least Iron. They lean on the existing beast lines.
- **Frostguard:** fortress-builders who drop "titanic Mortis Stones" on enemies. That is generic stone, so their identity goes on a fortification and artillery company, not a new resource. True Ice and Dark Ice stay out entirely.

## How each one works in game

- **Placement.** Regional deposits exist only in their home states, set by the same state generator as the shared resources. They follow the state, so conquest captures them. Tereshni's azirite foundries (state 101, Noxian-aligned BLZ at start) are wanted by Shurima, Xerath and Noxus alike.
- **Who needs them.** Only a realm's own national gear and decisions use its regional resource. Generic gear never does, so no country is crippled by lacking another realm's material. Anyone can still trade for it: Piltover for Targonite and brackern crystals, Noxus for azirite.
- **Made, not mined:**
  - **Shimmer:** Zaun decisions convert Chemtech capacity into Shimmer through `add_resource` on a Zaun state, at a stability cost.
  - **Hexite Crystals:** mined mainly at the Crystal Scar (CRY); Piltover prospects for more in Ixtal. *Fit to Rule* has Piltovan miners clearing Ixtal jungle "for their mine" without naming the prize, which gives the Hextech Excavator and Tikras chain its target. A later Piltover refinery decision adds output.
  - **Advanced Components:** placed in industrial hubs (Piltover, Zaun, Noxus, Demacia's capital, Bilgewater's docks, the Sun Disc), with techs and decisions adding more.
- **Generic gear.** Its tier 4–5 recipes, which today use vanilla tungsten and chromium, move to Advanced Components, so repurposing those two keys doesn't tie everyone to Demacia and Piltover. The generator rewrites the 284 equipment definitions.
- **Balance.** National versions keep the generic total resource units; only the mix changes. The regional material replaces part of the Iron and, at higher tiers, part of the Advanced Components.

## Table and climate model

The full table is `documentation/Runeterra Resources Table.xlsx`, rebuilt by `tools/runeterra_resource_states.py` and `tools/runeterra_resource_table.py`. Its sheets are Resources, Realms, Climates, Terrain, States and Method. Each of the 313 live states gets a climate from its strategic region's weather (temperature, rain, snow, sandstorm), because the map has no snow or tundra terrain. That climate maps to real-world analogues and their resources: Siberian ivory and furs for the polar Freljord; oil, nitrates and desert glass for Shurima; hardwoods, medicinal plants and laterite metals for Ixtal and Bilgewater; iron, coal and lime for temperate Demacia and Ionia. Climate weights plus terrain adjustments suggest each state's shared resources. Regional materials stay in their realm's home states.

## Phases

1. **Phase 1:** the six shared resources, plus Petricite and Hexite Crystals (both repurposed keys, so no new interface slots) and Azirite, Whipwillow and Shimmer. That is 11 resources, matching the suggested first-pass realms (Shurima, Ionia, Piltover, Zaun) plus Demacia.
2. **Phase 2:** Tusk and Hide, Targonite, Serpent Oil, Earthdrawn Metal. Each needs one more strip frame and production-view slot.
3. **Later, if wanted:** Noxus, the Shadow Isles, Bandle City and Icathia. Aurma (closed) would share Serpent Oil or its own leather, which the fan wiki lists as an export with roe.

## Rejected candidates

Runes; True Ice; sing-stones (old lore's name for the brackern hextech crystals, now retconned); Xerath's sarcophagus shards; Ruin Salvage and Fused Glass (interim picks for Xerath, replaced by sharing Azirite); acolyte husks; cobra-lion armour; Dark Ice; moonstone ("super-rare stones from a piece of the moon"); the Hexcore; the Vidalion artifact; quinlons (shadow-magic ichor); Mortis Stones as a resource; basilisk hide (shared with Noxus); Ixtali jade (the wiki names no jade, so the Ixtal currency name may need revisiting); trade goods with no gear use (Xaolan tea, Urzeris salt, Freljordian grain).

## Sources

- Azirite: [Universe:Tereshni](https://wiki.leagueoflegends.com/en-us/Universe:Tereshni)
- Petricite: [Universe:Petricite](https://wiki.leagueoflegends.com/en-us/Universe:Petricite)
- Freljord: [Universe:Freljord](https://wiki.leagueoflegends.com/en-us/Universe:Freljord), [Winter's Claw](https://wiki.leagueoflegends.com/en-us/Universe:Winter%27s_Claw), [Avarosan](https://wiki.leagueoflegends.com/en-us/Universe:Avarosan), [Ursine](https://wiki.leagueoflegends.com/en-us/Universe:Ursine), [Frostguard](https://wiki.leagueoflegends.com/en-us/Universe:Frostguard)
- Ionia: [Universe:Ionia](https://wiki.leagueoflegends.com/en-us/Universe:Ionia)
- Ixtal: [Universe:Ixtal](https://wiki.leagueoflegends.com/en-us/Universe:Ixtal)
- Targon: [Universe:Targon](https://wiki.leagueoflegends.com/en-us/Universe:Targon), [Universe:Lunari](https://wiki.leagueoflegends.com/en-us/Universe:Lunari)
- Shurima and Xerath: [Universe:Twilight of the Gods](https://wiki.leagueoflegends.com/en-us/Universe:Twilight_of_the_Gods), [Universe:For Those Who Have Fallen](https://wiki.leagueoflegends.com/en-us/Universe:For_Those_Who_Have_Fallen), [Universe:Rebirth of the Sun Disc](https://wiki.leagueoflegends.com/en-us/Universe:Rebirth_of_the_Sun_Disc), [Universe:Ouroboros](https://wiki.leagueoflegends.com/en-us/Universe:Ouroboros), [LoR:Xerath](https://wiki.leagueoflegends.com/en-us/LoR:Xerath), [LoR:Ruinous Acolyte](https://wiki.leagueoflegends.com/en-us/LoR:Ruinous_Acolyte), [Universe:Shurima](https://wiki.leagueoflegends.com/en-us/Universe:Shurima), [Kalamanda (Fandom)](https://leagueoflegends.fandom.com/wiki/Kalamanda)
- Hexite, the Crystal Scar and Ixtal mining: [Crystal Scar](https://wiki.leagueoflegends.com/en-us/Crystal_Scar), [Universe:Fit to Rule](https://wiki.leagueoflegends.com/en-us/Universe:Fit_to_Rule), [Universe:Tikras](https://wiki.leagueoflegends.com/en-us/Universe:Tikras), [Hextech (Fandom)](https://leagueoflegends.fandom.com/wiki/Hextech), [Universe:Hextech](https://wiki.leagueoflegends.com/en-us/Universe:Hextech)
- Bilgewater: [Bilgewater](https://wiki.leagueoflegends.com/en-us/Bilgewater), [Loading Screen tips](https://wiki.leagueoflegends.com/en-us/Loading_Screen)
- Zaun and Shimmer: [Universe:Piltover](https://wiki.leagueoflegends.com/en-us/Universe:Piltover), [Chemical Alteration (Fandom)](https://leagueoflegends.fandom.com/wiki/Chemical_Alteration)
- Aurma: [Aurma (Fandom)](https://leagueoflegends.fandom.com/wiki/Aurma)
