# Industry verification · 15 December 2026

[Approved decisions](<Industry Research - Runeterra 990.md>) · [Icon brief](<Industry Planning - Final Icon Brief.md>)

![Native DDS sizes on simulated tiles](../diagnostics/industry-990/industry-planning/paths-native.png)

## Installed locally

The 10 Tools and 15 Organisation entries use new English names, descriptions and individual transparent DDS textures. The two Organisation headings have separate subtitles. The review repeats each root for comparison. Each occurs once in the tree. The vertical layout study and Habitation drafts are outside the mod.

Checked [the Industry script](../common/technologies/owb_tech_industry.txt) against the approved table. Each root costs 1.25 in 990 at Basic. Each subsequent technology costs 2.5. Both first-rank pairs exclude each other reciprocally within their own fork. The two decisions are independent.

| Path | Years | Access |
|---|---|---|
| Procured Tools | 990, 991, 992 | Basic I–III |
| Domestic Toolmaking | 990, 992, 993, 994, 995, 998 | Basic I–II, Intermediate III–IV, Advanced V, Sophisticated VI |
| Local Workshops and Dedicated Works | 990, 992, 993, 994, 995, 997, 999 | Basic I–II, Intermediate III–V, Sophisticated VI–VII |

Verified 25 name and description pairs, sprite paths, alpha, dimensions and rendered numerals. Both Organisation paths restart at I. Interchangeable Tool Sets ends Domestic Toolmaking. Unique research stays reserved.

## Retention review

Dedicated Works applies −3 percentage points per rank. I through VII total −3, −6, −9, −12, −15, −18, −21. With Organisation of Labour at +5, the two contributions together are +2, −1, −4, −7, −10, −13, −16. These are additive modifiers to efficiency retention when switching lines. Keep them pending balance review.

## Reachability evidence for #43

Demacia starts with Basic and Intermediate Tools. DEM_economic_revitalization in [the shared focus tree](../common/national_focus/DEM_MRE_shared_focus_tree.txt#L419) includes a grant through Advanced. [Sophisticated Tools](../common/technologies/owb_tech_tech_levels.txt#L816) requires [blocked_tech_level](../common/technologies/owb_tech_access.txt#L39), which disallows ordinary research. No direct grant of tools_tech_level_scientific was found in common, history or events. The arrow from Advanced alone cannot satisfy that dependency. Check dynamic or external grants in #43 before assuming access to Domestic VI or either Organisation VI–VII. No access rules were changed.

Native checks remain open under Research → Industry. Check heading clearance, hover text, tile contrast and both independent exclusions. The preview uses simulated backgrounds.
