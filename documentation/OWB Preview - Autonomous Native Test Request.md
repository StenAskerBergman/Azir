# OWB preview autonomous native verification

Requested by the author on 4 December 2026. The author explicitly authorizes PTT to operate this test without user participation and capture screenshots. This supersedes the earlier user-only instruction for this requested session. Requester chat is `01a2379a-3171-76e0-bfc5-f9d10963653e`. PTT may contact that chat back with results or questions.

Delivery is unconfirmed. Both `read_thread` and `send_message_to_thread` return `Transport closed` for PTT `01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc`. This file records the request, not a queued run or observed result.

## Build and launch

PT REQUEST: 4 December local Azir plus regenerated `E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview`, 1,888 generated files — record installed HOI4 version — coring tooltip repair, imported research dependencies and single-row navigation — disposable fresh PLT, registered Azir OWB Research Preview with its Runeterra/Quarior/Azir dependencies — one session at a time, two resolution checks within that session where supported — requester above.

First run `pwsh -NoProfile -File tools/launch-hoi4.ps1 -Mode Fresh -Country PLT -Preview`. The expected arguments are `-start_tag=PLT`. Verify the active playset includes the preview and the campaign is the 2275 comparison. Respect any existing running session and preserve ordinary saves. Use a disposable save for fixture changes. Record the actual UI scale and effective mod list.

## Research navigation

At 1920 × 1080 and 1280 × 720, capture the whole Research screen. Confirm the tab strip has one row. Open every visible tab, verify selected state and tooltip, scroll each page to its bottom and confirm the last available tab remains clickable. At the smaller resolution exercise the horizontal scrollbar. Record DLC alternatives actually tested and any untested aircraft, armour or naval variants. The conditional Tribal and Horse tabs require the appropriate source access/identity; do not treat hidden conditional tabs as broken solely because they are unavailable to ordinary PLT.

## Coring tooltips and gameplay

Use the existing disposable native coring procedure in [the completion checklist](Runeterra%20Research%20System%20-%20Completion%20TODO.md#disposable-native-coring-check). Events `owb_coring_test.1` through `.4` prepare the target state, log the calculated price, register an explicit source-region identity and register source ARM respectively. They do not run automatically.

Capture the selected-state/map-mode hovers for RES and food methods. Each must show its own original method title and cost breakdown with no raw localization key. The RES delayed key now composes `$ADD_CORE_RES_TT$` and `$ADD_CORE_RES_TT_DELAYED$`; the food branch composes its TON equivalents. Record prerequisites or fixture limitations if either method cannot be made eligible. Do not equate inaccessible with passed.

Observe the Citizen Concern research discount, source-region multiplier, actual political-power deduction and core creation, then save/reload. Capture before/after state and payment evidence. See the checklist for the exact order and expected original formulas. Record the ARM energy-method event-target binding separately from RES/food hover observations.

## Implant and equipment presentation

Inspect original power-armour tooltips for visible hard-attack, movement and cell-usage symbols. Capture the hover. The implant decision category now excludes only registered source-original TVT; an unrelated host TVT tag must not inherit that exclusion. Ordinary source research prerequisites still apply.

## Evidence to return

Return observed pass/fail and untested status per check, absolute screenshot paths, build/playset/version, resolution/UI scale, disposable save path and relevant fresh log findings. Actual in-game captures are required. Static scripts, generated mockups and a successful launch alone do not prove navigation or gameplay acceptance.

The normal caps economy lifecycle remains an identified integration gap. Diagnostic funding events are suitable for isolated decision checks, but they do not prove ordinary campaign income or trade-node initialization. Do not mark the entire OWB integration complete from this test.
