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
