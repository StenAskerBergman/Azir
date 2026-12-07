# Current Worktree and Runtime Art Inventory

Snapshot: 3 December 2026 · branch `main` · local Azir checkout

This is a read-only inventory for release review. It does not assign authorship, approve content, select a release set, or stage/package files.

## Working-tree counts

`git status --porcelain=v1 -z --untracked-files=all` returned 1,008 paths: 140 tracked modifications, 21 tracked deletions, and 847 untracked files. `git diff --cached --name-only` returned zero staged paths.

| Top-level path | Modified | Deleted | Untracked |
| --- | ---: | ---: | ---: |
| `common/` | 52 | 2 | 152 |
| `documentation/` | 14 | 0 | 31 |
| `events/` | 4 | 0 | 12 |
| `gfx/` | 0 | 0 | 211 |
| `history/` | 34 | 19 | 37 |
| `interface/` | 13 | 0 | 36 |
| `localisation/` | 12 | 0 | 43 |
| `map/` | 1 | 0 | 3 |
| `portraits/` | 0 | 0 | 1 |
| `raw_portraits/` | 0 | 0 | 8 |
| `tools/` | 4 | 0 | 56 |
| `sound/` | 2 | 0 | 257 |
| root descriptors/planner/review/ignore rules | 4 | 0 | 0 |
| **Total** | **140** | **21** | **847** |

## Git-ignored graphics tree

`git ls-files --others --ignored --exclude-standard -- gfx` returned 9,925 ignored files:

| Subtree | Files |
| --- | ---: |
| `gfx/interface/` | 5,169 |
| `gfx/models/` | 2,670 |
| `gfx/entities/` | 604 |
| `gfx/flags/` | 550 |
| `gfx/leaders/` | 301 |
| `gfx/loadingscreens/` | 179 |
| `gfx/characters/` | 186 |
| `gfx/cursors files/` | 126 |
| `gfx/event_pictures/` | 128 |
| `gfx/particles/` | 6 |
| Other ignored files directly under `gfx/` or in smaller subtrees | 6 |
| **Total** | **9,925** |

The ignored set is not a release manifest: the scan includes design/source files and diagnostic material as well as runtime candidates. File presence or registration alone does not establish distribution rights, current use, or inclusion in the selected release set.

## Review blockers

- The active launcher playset enables local Runeterra Radio while the Generic dependency names the Workshop radio package; the two packages were not verified as substitutes.
- The 847 untracked files and 211 untracked `gfx/` files have not been attributed to a release scope or a review owner by this inventory.
- The 9,925 ignored graphics files require consumer, provenance, and packaging checks before inclusion. Bulk inclusion would mix runtime assets with development material.
- The current author decisions and native/gameplay/multiplayer checks remain in [the country and faction checklist](Country%20and%20Faction%20Completion%20Checklist.md).

No files were moved, copied into a package, staged, committed, or published to produce this snapshot.
