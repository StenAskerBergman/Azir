# OWB research and units for Runeterra 990

This is a staging candidate. The builder reads the frozen OWB 5.1.13 reference, the existing 2275 comparison, the Azir import files, and the Project Manager’s pre-conversion archive. The output lives under diagnostics and has no launcher descriptor.

## Piltover unit, equipment and research pilot

An opt-in [Piltover pilot](piltover-pilot-ready/descriptor.mod) is available separately from the full staging candidate. It adds a Piltover-only pair of nodes to the current Infantry page and applies the opening template below. Academy Enforcers use eight OWB line infantry battalions and one Recon Support company. Workshop Arms and Field Support Kits are available through the five starting grants. Standardized Firearms is the 992 successor and supplies the same infantry equipment family. The pilot keeps the reference equipment costs and research timings. The alternate melee branch and OWB AI policy are outside this first test.

Run `python -B diagnostics/owb-990-baseline/build_piltover_pilot.py --check` from Azir to verify all 17 overlay files, the research-to-equipment chain and the seven unchanged deployment records. The pilot excludes the Caps-bearing technologies, broad defines, and comparison fixtures. Only Piltover country history and its OOB are overridden. Four superseded starting infantry/support grants are replaced within that copy. The normal live playset and 2275 comparison are unchanged.

The local launcher entry is **Azir - Piltover 990 Unit and Research Pilot**. Enable it after Azir in a separate playset, using the normal 990 dependencies. The launch preview resolved `-debug -start_tag=PLT`. No game was launched during preparation.

1. Start a fresh 990 game as Piltover. Confirm seven Academy Enforcer divisions and inspect one Enforcer template for eight line infantry battalions, one Recon Support company, and the expected 208 infantry kits and 15 support kits per division before equipment fill.
2. Open **Research → Infantry**. Workshop Arms should be complete. Check that Standardized Firearms is available as its 992 successor, then complete it.
3. Use **Production** to select Workshop Arms and Field Support Kits before the upgrade and Standardized Firearms after it. Check the recruit-and-deploy or division equipment view for replacement into the same unit family. Record any shortages and whether the Factory view lists the correct requirements. The inspected 990 states have no OWB metal or water deposits. This pass can verify model availability and reinforcement eligibility. Unshorted production throughput and the campaign-wide material mapping remain open.

## Reproduce the candidate

Run from the Azir checkout with Python and the installed comparison dependencies.

```powershell
python -B diagnostics/owb-990-baseline/build_candidate.py `
  --reference 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview' `
  --archive 'C:/Users/stena/.codex/visualizations/2026/12/05/01a244ea-475a-7a61-9b1f-688f70513ba0/Azir 990 research and units before OWB adaptation.zip'
```

`build/stage` contains the staged definitions, layout, rules and support scripts. The delivered run used `--with-assets` and independently verified all 2,331 staged files against [file-manifest.csv](build/file-manifest.csv). The 323 original archive entries also passed SHA-256 verification. Use a new output directory if input bytes have changed. The builder will reject a differing existing staged file.

- [Catalog](build/catalog.csv) lists every OWB technology, battalion or support unit, equipment definition and module. Each row gives the source ID, retained or collision-safe ID, provider, and translated year where present.
- [Excluded reference files](build/excluded-reference-files.csv) lists the comparison bookmark, launcher descriptor, fixtures and separate packages left outside the candidate.
- [Legacy definitions](build/legacy-definitions.csv), [caller candidates](build/legacy-callers.csv) and [archive paths](build/archived-paths.csv) locate the earlier research and army material by exact layer and path. Caller rows give a line number and the source text. Token hits require scope review before changing anything.
- [Validation summary](build/summary.json) gives catalog and staging counts and the example’s equipment bill.

The legacy scan models the installed Workshop order **Runeterra (3032467701) → Runeterra - Quarior patch (3297129305) → Azir** using case-insensitive same-path precedence. Each descriptor name is checked. A local Runeterra release build, alternate DLC combinations, descriptor `replace_path` behavior and native resolution have separate acceptance checks.

The calendar splice uses the 1,285-year offset from 2275 to 990 for OWB years in declared date fields. That sets the source start to **990.1.1.12** and places the source 125-year scenario window’s end in **1115** in this candidate. The live 990 bookmark remains the entry point when the package is eventually integrated. The source’s commented special-project years and its two 4000 equipment sentinels are preserved.

## Opening army example · Piltover

[Staged PLT OOB](build/opening-example/history/units/PLT.txt) preserves the seven Academy Enforcer deployments, locations, names, experience and equipment factors. The template uses the eight line battalion slots and one recon support slot from OWB’s NCR Troopers. The registered candidate IDs are `owb_infantry` and `recon_company`; no NCR name group, flag, position or starting roster is imported.

The [starting tech fragment](build/opening-example/PLT_starting_tech.fragment.txt) shows the OWB grants that furnish the example. All five are grants from the source NCR history and include two tiers seeded directly by history in OWB. The fragment must be merged selectively during the PLT migration because Piltover’s current history also contains other starting-tech grants. At full strength the seven divisions need **1,456 infantry kits and 105 support kits**. The preserved 95% opening factor applies in game. The starting models, unit needs, and unlocking nodes are cross-checked from the staged catalog.

## Before activation

1. Review the [held Caps links](build/held-caps-links.csv). The exact OWB catalog still has nine Caps decision tooltips and three tribal-tech Caps modifiers. The candidate excludes the Caps providers. Assign a disposition for these references before treating this as a load-ready build.
2. Resolve legacy definition and caller rows. Start with the 70 definitions in `common/technologies/rt_land_doctrine.txt` and the bootstrap in `common/on_actions/rt_land_doctrine_on_actions.txt`. Trace the three Ranged Arms definitions, five Air Combat definitions, six drake technologies and one Mythic Relics technology to their grants and consumers. The caller inventory covers starting-tech history, focus and decision stockpile or research rewards, and `load_oob` calls. Keep the approved `rt_` story grants working by mapping each surviving one or giving it an explicit compatibility route. Hiding a tab cannot retire a starting grant or a scripted caller.
3. Keep the source gates readable in the Runeterra reskin. Country selectors such as OWB's tribal, naval, robotic and horse access still need a 990 policy. Resolve remaining Fallout labels, artwork, research tiers and country predicates in the chosen release stack.
4. Choose one country slot before copying national history or OOB work into live Azir. Have Sten verify the exact build’s 990 calendar, research pages, one opening army and one research-to-production-to-reinforcement path before claiming native acceptance.
