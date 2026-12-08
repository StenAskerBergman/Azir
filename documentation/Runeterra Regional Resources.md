# Runeterra regional resources

Proposal, 8 December 2026. Phase 1 resources are implemented (below); nothing consumes them yet. Companion to [Runeterra National Equipment and Resources](Runeterra%20National%20Equipment%20and%20Resources.md): this replaces its resource table.

**Rule.** Each realm gets one material from its own home region. It must be named in Runeterra sources, ordinary enough to be mined, grown, hunted or manufactured in bulk, and not a rune, True Ice, an artifact or anything of legendary power. Everyone shares a generic set, and OWB's last resource, Advanced Components, becomes the shared final material.

## The resource set

### Shared by every realm

The base Runeterra mod already renames the seven vanilla resources, places them across its map and ships matching icons (frames 1–7 of Azir's `GFX_resources_strip`). This plan keeps those keys and names, so no equipment, technology or state file has to change. Checked 8 December 2026 against Runeterra (3032467701) and Quarior (3297129305).

| Key | Base-mod name | Map total (313 live states) | Use |
| --- | --- | --- | --- |
| `steel` | Iron | 776 | The common metal |
| `tungsten` | Wood | 708 | Hafts, bows, ships, carts |
| `rubber` | Stone | 995 | Fortifications, construction, heavy equipment |
| `coal` | Coal | 301 | Forges and black powder |
| `oil` | Oil | 108 | Fuel and chemtech feedstock; Zaun's raw material for Shimmer |
| `aluminium` | Runes | 374 | Ordinary magical materials. A shared base resource, not a regional one |
| `advanced_components` | **Advanced Components** (new) | placed in industrial hubs | Precision parts, springs, lenses, gearing. Made, not mined |

Optional later: localisation renames such as Oil → Chemtech or Runes → Arcane Reagents. They change no keys, but they would differ from the base mod's own text.

### Regional, placed only in home states

| Key | Material | Realm | What the sources say | Why it isn't too powerful | Gear use |
| --- | --- | --- | --- | --- | --- |
| new | **Petricite** | Demacia (DEM, MRE) | A Demacian material: petricite-grove wood mixed with ash and lime. Used "from architecture to weapons, and even in the construction of golems." Garen's sword is steel infused with petricite. | Construction stone and alloy; dampens magic, grants none | Armour and anti-mage gear |
| `chromium`, base-mod **Hexite** | **Hexite Crystals** | Piltover (PLT); deposits already placed by the base mod: Crystal Scar 135 (CRY, state 118), Piltover 20, Ixtal and Kumungu 20, a few elsewhere | Current canon: hextech "requires a magical, volatile type of crystal called hexite"; Jayce and Viktor refined "volatile blue hexite crystals". Canon names no source, so the mod sets one: the Crystal Scar mine (CRY, Clan Ferros, author decision 26 November 2026). This also absorbs the old lore of brackern crystals mined at the Crystal Scar | A refined crystal; the Hexcore stays a separate project | Hextech gear. The Hexcore tier costs extra Hexite |
| new | **Azirite** ("blood glass") | Shurima (SHU, NAZ, NAS, GWS, GES, GSD) **and Xerath's Arcane Order (XER)** | "A lucrative resource produced in Tereshni's foundries … red and glittering … very sharp." Used for jewellery, weapons, mosaics and floor tiles; some scimitars are azirite. Tereshni is the victory point in state 101 (The Desert's Keep), held by BLZ at start. Xerath's capital Nerimazeth (state 139) gets a smaller deposit: there his magic "vitrified the sand" into "an arena of blown glass" (*Twilight of the Gods*), which the mod treats as raw azirite. That link is the mod's, not canon's | A glasswork craft good, not magic | Shurima: blades, elite gear and Ascended arms after the Sun Disc. Xerath: arcane constructs on the support-robot line. Both empires need it and canon names one foundry city, so Tereshni becomes the prize between Azir, Xerath and Noxus |
| new | **Earthdrawn Metal** | Ixtal (IXT) | Mages of the Magma Arcology "draw precious metals from the earth." | Ordinary metal, extracted by Ixtal's elemental craft | The Elemental Engineering Company's kits. Basilisk hide was rejected because Noxus fields basilisks too (`Noxus_Basilisks` art) |
| new | **Whipwillow** (living wood) | Ionian provinces (ION, BHL, SXN, HJO, ZHY; NIO once Ionian-governed) | Living whipwillows form temple arches and columns; "local woodweavers" shape living houses; boats are made of fallen branches | Shaped wood, not a spirit or ward | The shared Ionian line; pooled through the Ionian Compact |
| new | **Tusk and Hide** | Freljord tribes (AVA, WIN, URS, FRO) | Elnük wool and meat, drüvask and mammoth bone, and Winter's Claw's "bones, tusks, and horns of their most prized kills" | Animal products | Every tribe's gear, in different measure (below) |
| new | **Targonite** | Targon (TAR) | A blue stone found only on Mount Targon; "Jayce obtained a Targonite stone for his hextech research" | A rare mineral. Moonstone is rejected: it is a piece of the moon, too legendary | Rakkor gear. Lunari moonsilver arms are an elite tier paid in extra Targonite, not a new resource. Hook: Piltover wants to buy it |
| new | **Serpent Oil** | Bilgewater (BLG) | Bilgewater's economy is "based almost entirely on the hunting and harvesting of sea monsters," for meat, oil and bone *(fan-wiki and loading-screen summary)* | A hunted commodity | Powder, lamps, ship and artillery gear |
| new | **Shimmer** | Zaun / Undercity (ZAU) | A corrosive waste product of chemtech; produces intense effects, at a long-term mental cost | Manufactured and dangerous; it costs its maker | Shimmer tier gear. Made from Chemtech, not mined |

That is 7 shared (one new) and 9 regional (Hexite already exists), against vanilla's 7. Each new key needs a frame in `GFX_resources_strip` (Azir's strip already has 13 frames, but 8–13 are OWB art and must be redrawn), a `<key>_icon` and `<key>_checkbox` in the production filter (Azir's box is already two rows tall), and localisation. OWB proves custom keys work in that filter.

### The Freljord, tribe by tribe

There is no Freljord material that is neither True Ice nor legendary, other than its beasts. So every tribe shares **Tusk and Hide** and differs in how it uses it:

- **Avarosa:** agrarian settlements. Balanced Iron and Tusk and Hide; the steadiest production.
- **Winter's Claw:** "steel looted from fallen enemies, or nothing more than sharpened wood and knapped flint," plus the bones of prized kills. Heavy on Tusk and Hide, light on Iron, cheap and less reliable.
- **Ursine:** the wiki names no material, so the most Tusk and Hide and the least Iron. They lean on the existing beast lines.
- **Frostguard:** fortress-builders who drop "titanic Mortis Stones" on enemies. That is generic stone, so their identity goes on a fortification and artillery company, not a new resource. True Ice and Dark Ice stay out entirely.

## How each one works in game

- **Placement.** New deposits are added once at game start by a scripted effect (`add_resource` with a `state`), not by copying Quarior's state files into Azir. They follow the state, so conquest captures them. Tereshni's azirite foundries (state 101, Noxian-aligned BLZ at start) are wanted by Shurima, Xerath and Noxus alike.
- **Who needs them.** Only a realm's own national gear and decisions use its regional resource. Generic gear never does, so no country is crippled by lacking another realm's material. Anyone can still trade for it: Piltover for Targonite, Noxus for azirite.
- **Made, not mined:**
  - **Shimmer:** Zaun decisions convert Oil capacity into Shimmer through `add_resource` on a Zaun state, at a stability cost.
  - **Hexite Crystals:** the base mod already mines it mainly at the Crystal Scar (CRY), with smaller deposits in Piltover, Ixtal and Kumungu. *Fit to Rule* has Piltovan miners clearing Ixtal jungle "for their mine" without naming the prize, which gives the Hextech Excavator and Tikras chain its target. A later Piltover refinery decision adds output.
  - **Advanced Components:** placed in industrial hubs (Piltover, Zaun, Noxus, Demacia's capital, Bilgewater's docks, the Sun Disc), with techs and decisions adding more.
- **Generic gear.** Under the base mod, vanilla high-tier gear already costs Hexite (`chromium`, 183 equipment references), so every realm's advanced gear depends on the Crystal Scar and Piltover. That is a deliberate lore hook and stays for now. Moving generic tier 4–5 recipes from Hexite to Advanced Components is an optional later pass.
- **Balance.** National versions keep the generic total resource units; only the mix changes. The regional material replaces part of the Iron and, at higher tiers, part of the Advanced Components.

## Table and climate model

The full table is `documentation/Runeterra Resources Table.xlsx`, rebuilt by `tools/runeterra_resource_states.py` and `tools/runeterra_resource_table.py`. Its sheets are Resources, Realms, Climates, Terrain, States and Method. Each of the 313 live states gets a climate from its strategic region's weather (temperature, rain, snow, sandstorm), because the map has no snow or tundra terrain. That climate maps to real-world analogues and their resources: Siberian ivory and furs for the polar Freljord; oil, nitrates and desert glass for Shurima; hardwoods, medicinal plants and laterite metals for Ixtal and Bilgewater; iron, coal and lime for temperate Demacia and Ionia. Climate weights plus terrain adjustments suggest each state's shared resources. Regional materials stay in their realm's home states.

## Phase 1 as built (8 December 2026)

Not yet tested in game. Files:

- `common/resources/00_resources.txt`: vanilla's seven plus `advanced_components` (frame 8), `petricite` (9), `azirite` (10), `whipwillow` (11) and `shimmer` (12). No other layer defines resources.
- `gfx/interface/azir_resources_strip.dds` and `azir_missing_resources_strip.dds` (git-ignored): frames 1–7 copied from the base-mod set, 8–12 drawn by `tools/azir_resource_icons.py`. `interface/general_stuff.gfx` now points both sprites at them, so the OWB frames in `owb_baseline/` no longer display.
- `interface/countryproductionlineview.gui`: a second filter row with `<key>_icon` and `<key>_checkbox` for the five keys.
- `localisation/english/azir_resources_l_english.yml`: names, descriptions and the vanilla modifier keys for each.
- `common/scripted_effects/azir_regional_resources.txt`, run once from `on_startup` (`common/on_actions/azir_regional_resources.txt`), guarded by the global flag `azir_regional_resources_placed`:

| Resource | States (owner at start) | Total |
| --- | --- | --- |
| Advanced Components | The Academy 8 and The Uppercity 4 (PLT); The Sump 6 and The Promenade 3 (ZAU); Mortoraa 6 (NOX capital); Upper Demacia City 4; Bilgewater Bay 4; The Sun Disc 4 | 39 |
| Petricite | Petricite Grove 12, Cloudwoods 4, Westerley 4, Terbisian Forests 4 (DEM) | 24 |
| Azirite | The Desert's Keep 16 (Tereshni, BLZ); The Sun's Extent 6 (Nerimazeth, XER) | 22 |
| Whipwillow | Ralin 3, Nature's Retreat 4, Oulin 3, Navori Plains 3, Ionian Wilderness 4 (ION); Shon-Xan 4 (SXN); Bahrl 3 (BHL); Zhyun's Pass 2 (ZHY); Galrin 2 (HJO); Fae'lor 2 (NIO) | 30 |
| Shimmer | The Sump 4 (ZAU chem-labs) | 4 |

**In-game check:** start a 990 game and open the production screen. The filter shows a second row of five icons. Each state above lists its new resource in the state view, and the trade screen offers them. Check the red missing-resource icons on a line whose resources are short, and check that the tooltips read correctly. Leftover OWB TTM coring strings in `owb_coring_presentation_l_english.yml` cite frames 8–13, so they would now show these icons; TTM does not exist in this mod.

**Not built yet:** anything that uses them (national gear, Zaun's Shimmer decision, Piltover's refinery, Advanced Components techs), and phase 2's keys.

## Phases

1. **Phase 1:** five new keys: Advanced Components, Petricite, Azirite, Whipwillow and Shimmer. With the seven base-mod resources, that is 12, matching the suggested first-pass realms (Shurima and Xerath, Ionia, Piltover, Zaun) plus Demacia.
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
