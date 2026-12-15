# Demacian industry in 990

## Author decision · 15 December 2026

Demacia starts with **Intermediate Industry** and **Advanced Construction**. **Economic Revitalization** promotes Industry to Advanced. The [Industry plan](<Industry Research - Runeterra 990.md>) defines the tier order. This decision covers DEM only.

## Implementation

The [opening history](<../history/countries/DEM - Demacia.txt>) grants cumulative access. The [shared focus](../common/national_focus/DEM_MRE_shared_focus_tree.txt) checks the current tag so MRE keeps its previous rewards. Both Motivated Workers and Construction Boom lead to the promotion alongside Demacian Arms Growth. The existing political power and quota effects remain intact.

The [access levels](../common/technologies/owb_tech_tech_levels.txt) add an Advanced step between Intermediate and Sophisticated for tools and construction. Primitive remains the baseline. Future Sophisticated grants must include all lower markers. No completed projects, slots or Exploitation access are included.

The [current Industry page](../common/technologies/owb_tech_industry.txt) uses the following research boundaries.

- Domestic toolmaking reaches Refined Tools at Intermediate. Advanced opens Advanced Tools, leaving the final project at Sophisticated. The alternative procurement route ends earlier. Players choosing it still receive the tier but cannot cross the exclusive fork. The approved labour branches keep their existing requirements.
- Construction V and Extraction VII–VIII use Advanced Construction. The earlier Construction prerequisites and Extraction sequence still apply. Construction VI and Extraction IX–X require Sophisticated. Settlement planning is unchanged.

## Verification

Static checks passed for the opening grants, both focus paths, the DEM restriction, the existing shared rewards and the reachable research projects. The general validator added no findings. The separate Demacia overlay checker reports five unrelated differences in DEM.txt. Native checks remain open.

Start a fresh 990 DEM game. In Tech Levels check both rows, including the rightmost Sophisticated entries. Check the domestic toolmaking path before and after Economic Revitalization. Reopen research after saving and loading. Advanced Industry should persist without any free project or further Construction upgrade.
