# OWB research reference copy

This checkpoint preserves OWB 5.1.13 research before thematic adaptation. The frozen source is `E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline`; the separate Legacy reference is `E:/Local Repo/Runeterra-diagnostics/Enclave-Reborn-Legacy-3718086118-baseline`.

The comparison consists of Azir's imported units/resources/models and the optional `Azir - OWB Research Preview` overlay. It preserves 1,095 OWB technologies, 321 equipment definitions, 124 unit definitions and 108 modules, plus the two Legacy reward technologies. The regular Runeterra country histories are not replaced with Fallout country histories.

## Reproduce the copy

From the Azir checkout, with the frozen source, installed game/dependencies and Python/Pillow available:

```powershell
python -B tools/build_owb_reference.py --output 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview'
python -B tools/build_owb_creature_research.py --output 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview' --register-preview
```

The first command reproduces 508 local import files and the research preview. The second explicitly registers its launcher descriptor. To check without changing the generated files:

```powershell
python -B tools/build_owb_reference.py --check --output 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview'
python -B tools/owb_research_ids.py --coverage 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview'
python -B tools/check_owb_coring.py --preview 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview'
python -B tools/check_owb_research_pages.py --preview 'E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview'
```

Runtime graphical/model assets remain local under the repository's existing ignore rules. They are present in the working installation and reproducible from the frozen source using the importer pipeline; they are not force-added to Git. The source scripts, textual registrations and build tools are the scoped commit contents. Workshop publication is not part of this checkpoint.

## Coring compatibility

The reference preserves the original formulas and five methods. Original country, focus and map identities use explicit registered source flags/targets rather than coincident Runeterra country tags or state numbers. Registration is generated as literal native effects by `country_registration()` and `state_registration()` in `tools/owb_coring_identity.py`. Named helper effects take `= yes`, without argument blocks. Progress helpers have their fixed focus/tree/cosmetic identifier in the effect name.

PT-060 identified an invalid parameterized boolean; PT-062 established that argument-block calls themselves were also rejected. Both paths were replaced with literal effects. PT-063 subsequently loaded the four fixture events and smoke event without matching coring parser errors. PT-064 then reached fresh Piltover single-player and ran all four fixtures through `OWB CORING SMOKE COMPLETE`, without matching parser or scope errors. Piltovan Marshes (54) was selected with a valid ID; baseline cost was 300 PP, source-state 429 changed the factor from 1.0 to 0.7, and the source ARM target resolved to Piltover. Logs are archived at `E:/Local Repo/Runeterra-diagnostics/PT-064/logs`. PTT closed the game and restored the original playset byte for byte.

The disposable smoke build extracts the exact four fixture bodies into one hidden country event so `ROOT` has the same country context as console invocation:

```powershell
python -B tools/build_owb_coring_smoke.py --output 'E:/Local Repo/Runeterra-diagnostics/owb-coring-smoke-2026-12-04' --register-preview
```

Only PTT schedules its launch and restores the normal playset. The smoke changes a disposable Piltover state and source identity, so do not enable it for an ordinary campaign.

## Remaining acceptance

Actual coring payment, the research discount, save/reload and multiplayer remain separate acceptance checks. The source-region multiplier and ARM binding passed the PT-064 scripted runtime test. Header navigation at both resolutions, selected states, tooltips and bottom scrolling require actual in-game screenshots. PTT has the author's renewed request to finish the remaining tests; outstanding visual checks are not recorded as passed.

The full money economy is implemented separately in the `codex/owb-economy` worktree. Its map integration and later thematic currency/equipment changes are not changes to this research reference checkpoint.
