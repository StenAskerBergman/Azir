# Azir (Runeterra - Azir)

Before generating, editing, or delegating image generation for this mod, read and apply the [Image generation protocol](documentation/IMAGE_GENERATION_PROTOCOL.md).

Before planning or editing, read [Planner.md](Planner.md) for the author's Trello board, design constraints, execution rules and current repair checkpoint. Current code determines implementation status; the progress review provides historical design context.

HOI4 submod that ports the League of Legends / Runeterra universe into Hearts of Iron IV. Depends on a base "Runeterra" mod (see `descriptor.mod`) — this mod adds/patches content on top of it, with a focus on Shurima, Targon, Void/Icathia, Xerath, and Nazumah.

Folder layout below is dictated by the HOI4 (Clausewitz engine) mod convention — files must live in the exact folder the engine expects or they won't load. A few folders are this project's own working areas and aren't read by the game at all; those are called out explicitly.

## Git-ignored (local only, not in the repo)
`.gitignore` excludes `gfx/`, `_info/`, `folder-alias.json`, `.vscode/`, and `NOTES and USEFUL CODE LINES.txt`. Don't expect changes there to show up in `git status`/diffs, and don't assume they're backed up anywhere but this machine.

## Engine-read folders — non-obvious notes

- **`interface/`** — `.gfx` files bind sprite names to art files under `gfx/` (e.g. `focus-SHU_customicons.gfx`); new focus/idea icons or character portraits need a mapping here.
- **`sound/files/`** holds a shortcut/pointer to an external music folder, not the audio itself.
- **`dlc/`, `integrated_dlc/`** — only touch these if a specific DLC feature needs adjusting for compatibility.
- **`descriptor.mod`** — edit only for version bumps, dependency changes, or supported-version updates.

## Non-engine folders (not read by the game)

- **`documentation/`** — official HOI4 scripting reference (effects/triggers/modifiers/console commands), read-only. Look here first for correct effect/trigger syntax before guessing.
- **`_info/`** — personal scratch (lore notes, code library with vanilla-file copies, icon source art, `TODO`). Working notes, not shippable mod content.
- **`HOI4_Modding_Progress_Review.md`** — the standing project status doc: what's built per faction/focus-tree, what's in progress. Update this when finishing a substantial chunk of work (a focus tree branch, an event chain) rather than trusting memory of what's done.
- **`NOTES and USEFUL CODE LINES.txt`** — grab-bag of copy-pasteable script snippets and reminders (e.g. the "every_country" trigger pattern, the GFX file layout needed per 3D soldier model). Git-ignored. Check here before re-deriving a snippet from scratch.
- **`README.md`** — currently a placeholder, not authoritative.

## Practical workflow implication

Adding a new piece of country content (e.g. a focus) typically touches four places: `common/national_focus/<tag>_focus.txt` (the focus itself), `localisation/english/focus_<TAG>_..._l_english.yml` (its text), `interface/focus-<TAG>_customicons.gfx` (icon binding), and `gfx/interface/goals/` (the actual icon file) — check all four before considering the work done.
