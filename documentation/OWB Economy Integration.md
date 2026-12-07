# OWB money economy reference

This separate worktree implements the source OWB money economy before thematic adaptation. It uses the frozen OWB 5.1.13 source at `E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline` and the verified research overlay at `E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview`.

## Included implementation

The overlay closes world and country initialization, source monthly/quarterly dispatch, treasury income and expenses, military upkeep, imports/exports, subject payments, bankruptcy, currencies, wages, trade centres and the five source market organizations. Source formulas and source resource names are retained. The source's sixth organization is commented out and is not activated here.

The author authorized choosing Runeterra trade-centre locations autonomously. The 24 initial centres and their observed map evidence are recorded in `OWB Economy Trade Centres.json`. The adapter changes map and country identity bindings, not the original economic calculations. It assigns no state ownership and invents no initial routes. Source country-specific behavior remains behind explicit identity registrations; matching a host tag or state number does not grant source-world roles. The original hidden market producer is represented by the unused off-map OEV tag, with no territory, capital or buyer research grants. Its original market variants are initialized before the markets. Vendor equipment uses the imported research IDs in `OWB Economy Research Aliases.json`.

The source ledger, market screens, localization functions, fonts, textures and sound assets are copied with private sprite/font bindings. Ten existing host policy records receive their original OWB money modifier fields while preserving their other behavior. Two missing idea selectors are confirmed original source omissions: `GFX_idea_disjointed_government` and `GFX_idea_gov_idea_caps`. The checker allows only their evidenced source callers and does not invent replacement artwork.

## Build and verification

Run from this checkout:

```powershell
python -B tools/build_owb_economy.py --output 'E:/Local Repo/Runeterra-diagnostics/owb-economy-preview' --register-preview
python -B tools/owb_economy_graphics_inventory.py --preview 'E:/Local Repo/Runeterra-diagnostics/owb-economy-preview' --write 'documentation/OWB Economy Graphics.md'
python -B tools/check_owb_economy.py --preview 'E:/Local Repo/Runeterra-diagnostics/owb-economy-preview'
python -B tools/build_owb_economy.py --check --output 'E:/Local Repo/Runeterra-diagnostics/owb-economy-preview'
```

The generated manifest records SHA-256 hashes. The generator updates only its owned files in the separate overlay; it does not change the active playset. Function and sound dependency ordering is deterministic across Python processes.

Static checks passed for 294 regenerated files, 74 runtime scripts, 348 registrations, 156 private art/font bindings, ten host policies, 139 referenced source localization functions and 33 market equipment targets. These include source formula comparisons, identity guards, effective dependency resolution, source omissions, localization markers and balanced script blocks.

## Native acceptance

PTT owns launches. The disposable smoke overlay uses the actual compiled source market eligibility and purchase callbacks, then checks world/country initialization, 24 centres, five markets, exact discounted payment and 250-unit transfer, an isolated income payment and bankruptcy transition. It must not be enabled in an ordinary campaign.

```powershell
python -B tools/build_owb_economy_smoke.py --output 'E:/Local Repo/Runeterra-diagnostics/owb-economy-smoke-2026-12-04' --register-preview
```

| Native check | Observed result | Evidence |
| --- | --- | --- |
| Normal economy initialization | 24 trade centres and five market organizations | PT-072 game log |
| Production market purchase, without buyer fixture variant | Price 15; vendor stock 2,100 to 1,850; buyer Pipe Guns stockpile 0 to 250 | PT-072 game log |
| Isolated income payment | Balance increases by the calculated 43.96031 | PT-072 game log |
| Bankruptcy | Modifier applied after a deliberate deficit | PT-072 game log |
| Citizen Concern completion | Coring cost falls from 210 to 168 PP | PT-069 game log |
| Production coring effect | Exactly 168 PP spent, state 54 cored, manpower refresh fired | PT-069 game log |
| Final vendor labels and flag-only history | All scripted checks passed; no matching vendor/history/economy errors | PT-073 game and error logs |

Evidence is archived at `E:/Local Repo/Runeterra-diagnostics/PT-069/logs` and `E:/Local Repo/Runeterra-diagnostics/PT-072/logs`, with final confirmation at `E:/Local Repo/Runeterra-diagnostics/PT-073/logs`. PTT closed each disposable session and restored the normal playset byte for byte.

Native failures were repaired before acceptance: script encoding markers, startup scope, private font paths, decision dependencies and selectors, inherited sound masking, and the missing producer variants. PT-071 isolated the last issue by supplying a diagnostic buyer variant; that diagnostic was removed before PT-072. Production uses OEV's variants and retains the original frozen USA flag and country labels under the isolated vendor identity. No buyer research, buyer designs or state ownership are granted. Regression checks cover these repairs.

The isolated payment fixture is not proof of calendar dispatch. Visible ledger interaction, actual research/coring buttons, research header screenshots at both resolutions, save/reload and multiplayer remain unverified. PTT declines desktop capture and input under its own direct instructions, so these checks are not recorded as passed. Scripted effect execution is distinguished from a GUI click.

The research reference commit is `235119b`. The economy baseline is kept on its separate branch, with a later adaptation branch created only after the reference commit. No Runeterra equipment, currency or balance adaptation is included in this checkpoint.

## Runeterra currencies

Merged into `main` on 7 December 2026 (merge commit `849ff9d`). `tools/owb_economy_currencies.py` runs inside the build and replaces the OWB currencies with Runeterra ones. Each OWB currency slot keeps its modifiers, coin display and text icon. The slot is renamed, assigned by `original_tag` in `caps_country_initialize`, and given a new name and tooltip. Tooltip modifier lines are generated from the idea, so they always match the effect. The OWB source-identity flags that previously chose NCR, Legion or Texan money are no longer used for currency.

| Currency | OWB slot | Realms | Lore basis |
| --- | --- | --- | --- |
| Golden Hexes | NCR dollar | PLT | Universe:Piltover lists Golden Hexes, Silver Cogs, Bronze Washers |
| Cogs and Washers | Texan dollar | ZAU | Universe:Zaun lists the same Piltovan coins |
| Krakens and Serpents | energy credits | BLG | Universe:Bilgewater and a loading-screen tip: Golden Krakens, Silver Serpents |
| Securi | peso | SHU, NAZ, SHK, XER, NAS, GWS, GES, GSD, JGL, RAI, WRL | Universe:Shurima lists Securi |
| Bound Souls | computer chips | SHI | Universe:Shadow Isles lists Souls (modern) |
| Freljordian Barter | dried cacao beans | AVA, WIN, URS, FRO | Universe:Freljord: possibly a barter system |
| Noxian Marks | Legion denarius | NOX, NIO, BLZ, DEL, TRS, UZR, WAR | Not attested; Noxus is Unknown. Placeholder name |
| Demacian Crowns | Canadian dollar | DEM, MRE | Not attested; Demacia is Unknown. Placeholder name |
| Ionian Provincial Coin | U.S. dollar | ION, BHL, SXN, HJO, ZHY | Not attested; Ionia is Unknown. Placeholder name |
| Mountain Gemstones | new slot (cloned from peso wiring) | TAR | Universe:Targon: possibly barter or gems |
| Ixtali Jade | new slot (cloned from peso wiring) | IXT | Not attested; Ixtal is Unknown. Placeholder name |
| Bandle Buttons | BAWLS Guarana | none: `caps_flavor_events.20` only | Joke currency for the Bandle City Whimsy rule |
| Mixed Coinage | bottle caps (default) | every other country, including VOI | Generic default |

Slots were matched by fit: Piltover's slot carries trade tariffs, the Noxian slot low expenses, the Demacian slot high stability with poor trade opinion, Freljord's resource-gain barter, and the Shadow Isles' poor trade opinion. Targon and Ixtal had no free slot, so the adapter clones the Securi slot's idea, its five selector branches, four localisation keys and three sprites under new names, then gives them their own modifiers: Mountain Gemstones +8 income, +5% stability, -5% trade opinion; Ixtali Jade +8 income, +4% resource gain, -8% trade opinion (Ixtal's isolation).

Securi balance was checked against the other slots and kept for all eleven Shuriman tags: +12 passive income, +5% stability and +5% war support, against +10 for the default Mixed Coinage and +12 for Bilgewater's Krakens. The margin over the default is small, and Securi is the attested coin of all Shurima.

Bandle Buttons keeps the BAWLS Guarana modifiers and is still granted only by `caps_flavor_events.20`. That event is sent on startup to OWB coring event targets (PEC, MES, TAA and others) that no Runeterra realm sets, and no Bandle City or yordle tag exists in any layer, so the currency is dormant until the author chooses who receives it.

Evidence: `check_owb_economy.py --preview` passed with 225 files, 74 runtime scripts, 350 registrations, 139 localization functions and 13 Runeterra currencies, and `build_owb_economy.py --check` reproduced the regenerated preview byte for byte.

First in-game load (7 December 2026, rule ON, fresh SHU start with -debug, Azir plus the overlay): the economy loaded. error.log showed three overlay faults, now fixed in the generator: the cloned Targon and Ixtal sprites sat outside their spriteTypes container, so the engine dropped them (check_theme now fails on any entry outside a container); the sanitation subsidy granted OWB's water resource, which Runeterra lacks (the grant is dropped and check_theme fails on any resource no layer defines); and node level-ups used an uncategorised soundeffect (they now call vanilla research_complete). Two lines remain and match OWB 5.1.13 and the earlier PT-072/073 runs: the market scripted GUIs log Parent window not found at start, and Azir's own owb_creature_research.gfx masks GFX_decision_category_caps_category with a texture that does not exist. Per-realm currency display and trade-node play on a running campaign remain to be checked by the playtest.

## Runeterra presentation

`tools/owb_economy_runeterra_theme.py` runs after the currency adapter and changes presentation only, never formulas or triggers:

- Localisation: 169 strings rewritten (ledger, tutorial, bankruptcy, the twenty flavor events, organization events and runner contracts, market item labels and the OEV vendor, now the Runeterran Merchant Consortium). New game-rule text names the economy "Treasury and Trade Economy" and the Wild Wasteland rule "Bandle City Whimsy". The twenty market organizations have Runeterra names (Ferros Armaments, Clan Medarda Hextech, Slaughter Docks Outfitters, The Relic Brokers and others).
- Pictures: 72 Fallout event-picture, wage-law, idea and focus bindings point at vanilla HOI4 textures; the Fallout files are no longer shipped.
- Art drawn by `tools/owb_economy_currency_art.py` from simple shapes, at each replaced file's original size: a coin display, text icon and idea picture for every currency, the decision, idea and continuous-focus coin icons, the trade-node marker (formerly a Nuka-Cola cap), the crown-jewel gem and the OEV flag. The dormant global node-map window (no scripted GUI in OWB 5.1.13 or the overlay opens it) gets a placeholder instead of OWB's North America map.
- Audio: the twenty raider barks, the BAWLS/Wild Wasteland jingles and the calls that played them are removed. Soundeffects nothing plays are pruned, and node level-ups play vanilla `research_complete` instead of OWB's sample, so the overlay ships no audio files.
- Interface art: `tools/owb_economy_ui_art.py` redraws all 29 OWB interface textures (market panel, node rings and glows, ten Runeterra node scenes, ledger icons, buttons, bars, tabs, the disabled overlay and the animated idea frame) at each file's size and frame layout. The 32 market equipment pictures are centred composites of Azir's Runeterra tech icons (standard, ballistic, energy, melee and three energy support icons) or the closest vanilla icon; the bicycle is drawn. Decision, medal and shovel icons use vanilla textures, the building icons use the vanilla strip (naval base moved from frame 4 to 6), and the OWB `pipboy_16` font is replaced by vanilla `hoi_16mbs`.

`check_theme` fails the build on any listed Fallout term in localisation text, double-encoded characters, a texture binding (`textureFile`, `textureFile1`, `textureFile2`) that resolves in no layer, a removed sound that is still played, any shipped audio file, the OWB font, or any texture byte-identical to an OWB 5.1.13 file.

No OWB art, font or audio ships. Every graphic the economy needs, with size, frames and source, is listed in [OWB Economy Graphics](OWB%20Economy%20Graphics.md), generated by `tools/owb_economy_graphics_inventory.py`: 160 overlay sprites (76 drawn by the build, 31 market composites, 51 vanilla textures and 2 goal icons whose vanilla textures Runeterra overrides) and 46 sprites borrowed from vanilla, Runeterra and Azir. Four names stay undefined exactly as in OWB 5.1.13: three in the never-called `GetMarketButton` and one in the never-opened node map. Outside the overlay, Azir itself still binds OWB baseline art: `GFX_buildings_strip` (`gfx/interface/owb_baseline/building_icons.dds`) and 19 research equipment icons under `gfx/interface/owb_baseline/equipment/generic/`, plus the inherited `ui_items_bottlecaps_*` sounds.

## Folding into Azir

Assessed 7 December 2026. The economy can be folded in mechanically, but not as a release without decisions only the author can make:

1. **Every campaign changes.** `caps_system_toggle` defaults to ENABLED. Folding in turns on treasuries, upkeep, bankruptcy and markets for all players; Planner's multiplayer and performance requirements are unmeasured (no save/reload, multiplayer or calendar-dispatch evidence). A safe first fold would ship the rule default DISABLED.
2. **Twelve host files are replaced.** The overlay overrides `common/ideas/_economic.txt` and eleven `owb_research_*` placeholders (decisions, ideas, effects, triggers, modifiers, scripted localisation, bankruptcy events). Folding means committing those as the host versions; they become the only copy.
3. **Generator host mode.** `build_owb_economy.py` refuses to write into the host and reads the research preview as its base. Folding needs a host-output mode that writes only manifest-listed paths into Azir and keeps `--check` reproduction, or a one-time import after which the generator is retired.
4. **Art.** The overlay no longer ships OWB art. Azir's own OWB baseline building strip, 19 equipment icons and bottlecap sounds are a separate mod-wide item.
5. **Load order.** The old research preview is stale (40 files differ from Azir, including the 990 bookmark) and must not be loaded. Built with Azir as its base, the economy content is byte-identical, so the generator now uses Azir as the base and the overlay depends on "Runeterra - Azir" directly. Folding adds no dependency to `descriptor.mod`.

Recommendation: the author chose to test with the rule ON (7 December 2026). Playtest the overlay on Azir; if it holds, fold it in with the generator host mode and a PTT multiplayer and performance pass.
