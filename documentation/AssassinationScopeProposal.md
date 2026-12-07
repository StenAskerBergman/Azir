# Assassination aftermath scope review

## Current source reconciliation · 3 December 2026

The original scope diagnosis below is superseded by the current source. `XER` reaches `xerath.4` from `xerath_focus.txt`; its assassination option writes `xer_assassination_attempt` directly to `SHU`. The Shurima country event checks that same country flag with `tag = SHU`, clears it when the event fires, and then applies its existing player-selected outcomes. The news event `shuriman_rnews.9` is triggered directly by the Xerath option after one day and has no global-flag trigger. The flag chain is connected in source; no scope repair is indicated. Static trace only: event timing, character retirement, outcomes and multiplayer remain unverified.

The remaining design questions are separate from scope: whether outcomes should remain player-selected, the intended unity loss/recovery, and guild cadence. Preserve the current outcomes pending author direction. Do not apply the obsolete alternatives below as a source repair.

Original 9 October source diagnosis (superseded): events/Xerath_events.txt assassination option sets country flag xer_assassination_attempt on its current recipient and calls news .9. events/Shurima_events.txt shu_assassination_aftermath.1 requires that country flag on SHU; news .9 requires a global flag. No transfer/global setter is present in this option. Thus the authored attempt, news and SHU aftermath are not established as a connected chain by these statements.

Retained effects: aftermath clears its SHU flag immediately; mean_time_to_happen days=50 is not an exact elapsed date. Options retire SHU_azir, grant SHU_legitimate_ruler, choose 5% Azir retirement/95% minus10% stability, or retire SHU_sivir. Retirement does not establish death. No new outcomes implemented.

Original scope alternatives (superseded): (1) explicitly schedule the aftermath on SHU and add a dedicated flag; (2) provide an independent producer; or (3) leave the chain dormant. Current source already connects the attempt, SHU aftermath and news report, so these are not remaining repairs. The separate outcome question remains open: keep the current player-selected consequences, or use a hidden result to select visible options. That would change character outcomes and requires author direction. Native dispatch, character availability and multiplayer acceptance remain open.
