# Structural script candidate repairs — 18 December 2026

## Disposition

All four candidates are real terminal-root omissions inherited from the installed vanilla sources. No observed runtime failure is attributed to them. Appended one newline, closing brace and final newline to each local override. Every original byte remains intact, including sanitized focus gates, modifiers, objects and comments. No design decision, new content or validator change was required.

| Local source | Unclosed root | Added closure |
| --- | --- | --- |
| [common/focus_inlay_windows/ast_right_vs_left_campaign_empty_inlay_window.txt](<../common/focus_inlay_windows/ast_right_vs_left_campaign_empty_inlay_window.txt:1>) | line 1 | line 20 |
| [common/ideas/SOV.txt](<../common/ideas/SOV.txt:1>) | line 1 | line 10299 |
| [common/ideas/persia.txt](<../common/ideas/persia.txt:1>) | line 1 | line 1816 |
| [common/ideas/switzerland.txt](<../common/ideas/switzerland.txt:1>) | line 1 | line 1073 |

## Origin and effective loading

All four paths are absent from installed Workshop Runeterra (3032467701) and the separate Quarior source (3297129305). Azir supplies same-path overrides of vanilla. Neither ideas nor focus_inlay_windows is replaced wholesale by the active descriptor. The installed vanilla counterparts have the same unmatched line-1 roots and original line counts. Git commit ad585e62bdcbdfdb693767b3bf5619a29435c5f7 introduced the sanitized copies on 26 November. The local differences disable obsolete vanilla focus conditions; those conditions remain unchanged.

The Australian inlay has no consumer in the effective local/Workshop national-focus set. Its base GUI is interface/ast_right_vs_left_campaign_empty_scripted_gui.gui:10, while vanilla national focuses are replaced. Swiss neutrality retains inherited references in common/decisions/categories/SWI_decision_categories.txt:93, common/on_actions/08_bba_on_actions.txt:436 and common/scripted_effects/SWI_scripted_effects.txt:898. Those references do not establish active Runeterra campaign entry. This repair neither enables dormant countries nor changes their eligibility.

## Verification

[Byte receipt](completion-audit/structural-repair-receipt.json) records before/after hashes, original line counts and the exact appended bytes. Every nested block already closed before EOF; only the outer root remained open. Balanced parsing after repair and unchanged token prefixes prove that the patch introduces no inner scope change. A separate read-only origin review corroborated the inheritance and absence of an observed failure in the current error log.

[Check results](completion-audit/structural-repair-results.json) retain the targeted structural proof and regression output. The general validator remains at 92 previously explained findings. Research tabs, live research labels and focus/event dependency repairs pass. Existing validators are unchanged.

No game was launched. Native startup/log and runtime acceptance are separate evidence and remain part of the existing integrated-playtest work; these source-only root closures do not establish a gameplay fix or require an author design choice.
