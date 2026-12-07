# Research tab strip repair

Implemented 3 December 2026. Static checks pass; native appearance and interaction remain pending.

PT-052 started fresh as Piltover on 1 January 990 with the regular five-mod playset. The archived playset excludes the OWB comparison overlay. The active DLC list includes By Blood Alone and No Step Back and omits Man the Guns. The archived error log contains no `Undefined GUI_TYPE` or `countrytechtreeview` entries. The author has the session for interaction checks at 1280 × 720 and 1920 × 1080. Evidence is in `E:/Local Repo/Runeterra-diagnostics/PT-052`.

## Changes

Both rows use 91 × 61 buttons at 91-pixel horizontal intervals, starting at x=22. The rows begin at y=0 and y=66 inside the tab container at y=7. The container height is 127; the last second-row button ends at x=932. Research panels begin at y=144, leaving ten pixels below the tab strip. Their bottom margin is 121 (the original 24 plus the 97-pixel increase from the original page offset 47), retaining the existing percentage-size viewport convention.

The nine custom tab textures now contain two 91 × 61 frames in 182 × 61 DXT5 DDS sheets. They reuse the game's blank metal tab frames and each page's existing glyph; Army Methods retains its existing vanilla doctrine tab. The selected frame uses the original glyph brightness and the inactive frame dims it. Transparent edges replace the old solid-colored rectangles.

`tools/rt_research_tabs.py` owns navigation geometry, tab framing and targeted rebuilding. The capability, air, arcane and final-page builders use it so regeneration cannot restore the old overlapping positions or single-frame assets. Run `python -B tools/rt_research_tabs.py` to rebuild only navigation and tab textures without regenerating page content.

## Static evidence

- `python -B tools/validate_rt_research_tabs.py` checks frame counts, dimensions, transparency, glyph signal, selected/inactive state differences, page clearance and button bounds. The original implementation run counted 22 buttons and 22 panels. A current-checkout rerun on 3 December passes with 23 of each. Shared positions are limited to the three mutually exclusive armour/naval/aircraft DLC pairs.
- Effective sprite ownership was checked across the base game, Runeterra, Quarior and Azir, including same-path file overrides and texture resolution. No conflicting tab sprite definitions were found.
- Two real targeted rebuilds produced identical GUI, GFX and DDS hashes. The four page-builder GUI entrypoints also retained the repaired navigation when run against disposable copies.
- The live GUI equals the original task snapshot with only the navigation normalization applied. All snapshotted technology, unit, access, startup, trigger and localization files remained byte-identical.
- The broader `validate_rt_doctrine_expansion.py` passes its tab checks but stops at a pre-existing assertion expecting a different powder-equipment production gate. The original validator has that same assertion; the equipment file is unchanged. This repair does not close that separate discrepancy.

Backups, verification data and a native-size asset composition are in `E:/Local Repo/Runeterra-diagnostics/research-tab-repair-2026-12-03`. The composition is not an engine screenshot. Tab DDS files are under the existing git-ignored `gfx/` tree and must be included when packaging the mod.

## Native check — pending

The preview command `pwsh -File tools/launch-hoi4.ps1 -Preview -Mode Fresh -Country PLT` resolves to a fresh Piltover game (`-start_tag=PLT`); it does not resume a Void save. No game was launched. Current settings report 1920 × 1200 and UI scale 1.0; this repair changes neither setting.

When performing the manual check, start a fresh PLT campaign with Runeterra, Quarior and local Azir. Open Research and check at 1280 × 720, 1920 × 1080, and the current 1920 × 1200, keeping UI scale 1.0:

1. Both rows are fully visible. No tab covers another tab or the first research row. The Earned Powers tab on the far right is clickable.
2. Click every visible tab, including all ten Runeterra pages. Each opens the matching page, displays a visible icon, and changes selected state. Check hover tooltips and clicks near button edges.
3. Scroll long pages to their bottom and right edges. Both scrollbars remain accessible; the last node or record is reachable without passing underneath the tab strip.
4. Repeat with the applicable No Step Back, Man the Guns and By Blood Alone alternatives enabled/disabled. Only the matching armour, hull and aircraft tab should appear in each shared position; naval support remains separate.
5. Reopen Research and save/reload. Check the strip again and inspect fresh logs for missing tab textures or GUI parsing errors.

Record resolution, UI scale, DLC configuration and results separately. Static geometry and a composed preview do not establish native click routing or viewport behavior.
