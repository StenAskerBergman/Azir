# Agent guidance

Before generating, editing, or delegating image generation for this mod, read and apply the [Image generation protocol](documentation/IMAGE_GENERATION_PROTOCOL.md).

Read [Planner.md](Planner.md) before planning or editing this mod. It contains design and multiplayer constraints, execution rules, recorded repairs and remaining release blockers.

**Coordination · 5 December 2026.** Follow the author's current instructions and recorded decisions in project chats and repository notes. Verify implementation against the live checkout. Trello cards and earlier board procedures are historical references. Work can proceed without card lookup, card assignment, board synchronization or a Trello checkpoint. Use Trello when the author specifically requests it.

Use current code as implementation truth and preserve unrelated work in this local checkout. Follow direct user instructions over documentation. Use [CLAUDE.md](CLAUDE.md) for folder conventions and [the progress review](HOI4_Modding_Progress_Review.md) for historical design context.

Before staging or committing, follow [COMMIT_SCOPE.md](COMMIT_SCOPE.md) and the current `commit-scope.json`. Never infer commit scope from dirty status, folder membership, or an earlier commit request. Never use blanket `git add -A` or `git add .`. Run `python -B tools/check_commit_scope.py` against the final staged index before every commit; a failure blocks the commit. Preserve excluded and unrelated staged work without resetting or unstaging it unless authorized.

## Twin Cities direct editing

Edit [Zaun](common/national_focus/TC_ZAU.txt) and [Piltover](common/national_focus/TC_PLT.txt) directly. These plain HOI4 trees and their associated scripts, localisation, GUI and graphics are authoritative. There is no generation step. Keep historical Twin Cities tooling and catalogues local and excluded from Git. See [the editing guide](<documentation/Twin Cities 990 focus trees.md>) for related files and checks.

## Skills, sub-agents and design decisions

Before assigning work, use the [Agent Model Cost Effectiveness Execution Table](<documentation/Agent Model Cost Effectiveness Execution Table.md>). Default to Light (`low`) and the current chat. Handle non-crucial factions inside the regional assignment. A country list, existing roster of chats or manager title grants no authority to create or wake chats. Group shared work once and skip settings-only messages.

**Author decision, 18 December 2026.** Astra chats may be started, contacted, delegated to or escalated as needed within authorized Azir work. Use the subscription allowance only. The author monitors that allowance. Routine dollar estimates and individual Astra-specific approvals are unnecessary. Additional paid usage requires explicit author authorization.

Start from the outcome the author requested. Choose the smallest set of applicable skills by their descriptions and read their instructions before using them. For example, use `hoi4-read-up` to recover prior intent, `hoi4-gap-finder` to trace a suspected implementation gap, and `runeterra-country-validate` to check an approved country change. A simple task can use one skill or proceed directly.

Delegate to a task-local sub-agent when an independent piece of work can shorten the task or reduce the main agent's reading. Give it a specific question, scope, relevant skill and expected evidence. Assign disjoint files if delegating edits. Keep working on a different part while it runs, then check its evidence and integrate its result. The main agent owns completion.

Follow each authorized task through implementation, recoverable failures and static verification. Make routine implementation choices yourself. When the current request, recorded decisions and source leave a consequential design choice open, ask the author directly in the current chat. Describe the choice in player-facing terms and what each plausible answer would change. Pause the affected work and finish independent work while waiting.

Track an open design question in the relevant country or feature document if it blocks further work. When the author answers, update that same entry with the date, scope and decision, then resume the task. Use Planner.md for project-wide decisions or to point to a new decision document. Consult the entry on future tasks and reopen it only when the author revises it or a new conflict needs their judgment. Track implementation and verification separately from design approval.

## Character lore

Before adding, adapting, or editing a HOI4 character, or changing content that alters their role, actions, or availability, load `$hoi4-character-lore` and complete its lore, prior decisions, and gameplay check before editing. The personal skill is at `~/.codex/skills/hoi4-character-lore/SKILL.md`.

## Completed work

Treat any element the user marks as done as closed. Change it only when the user explicitly asks to reopen or revise that specific element. Keep unrelated completed elements intact when fixing neighboring content, and flag any dependency that would require touching one.

### Author's focus artwork · 26 November 2026

Keep the author's finished or accepted focus art, frames and shine, including intentional choices of vanilla or shared icons. Leave a well-working design in place. Limit rework proposals to generic placeholders or artwork with a specific problem visible at game size. When the history or intent of an icon is unclear, ask the author before treating it as a replacement candidate.

For each candidate, show the existing icon and identify the exact focus, its real reward, and what the player could misread. Country art chats own the candidate and its reason. The manager relays the original and proposed icons at native size, one request at a time. The author permits standalone previews for confirmed generic placeholders without a separate preview request. Show the current icon and the candidate at native size, one focus at a time. Use diagnostics for these previews. Reserve the shared Premade checkout for substantial graph, effect, shared-binding or conflicting design work. The author chooses what enters the live mod. Preserve intentionally generic art and seek direction where intent is unclear. For other redesigns ask before rendering. Get the author's explicit approval for the named focus and chosen version before replacing a live texture, changing its binding, frame or shine, or altering a shared sprite.

## Local HOI4 verification

**Author decision, 15 December 2026.** All future Runeterra playtests use this live local Azir checkout with Workshop Runeterra and optional Runeterra Radio. Quarior is integrated in local Azir. Keep the separate Workshop patch disabled. Run the checked launcher below. Never substitute standalone snapshots, alternate branches or temporary playsets. Hold queued tests until their content is integrated here. Use Fresh for starting maps and new content. Only use a save when testing a specific compatible checkpoint or reload. Earlier standalone test instructions are historical.

Route native launches and playtests through the [Runeterra Play Tester Thread](codex://threads/01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc) (PTT, ID `01a20b9a-d1fe-7c91-94bb-1b4adbe40dbc`). When the author requests an in-game test, or the change needs native evidence that static checks cannot supply, prepare the request below. Send the request as part of the authorized task and let the PTT schedule the launch and record the result. The implementation chat owns static verification and follow-up fixes.

`PT REQUEST: [build or commit and local changes] — [HOI4 version if known] — [test focus] — [playset, country/scenario/save, steps and expected result] — [timing and run count] — [requester]`

Use one launch for a routine startup or deterministic gameplay check. Request repeated launches when the failure is intermittent, the change affects startup reliability, or the author specifies a repeat count. Keep build, playset, launch settings, and success criteria fixed across repeat runs. The PTT records startup, save loading, and in-game behavior separately and runs one HOI4 session at a time.

The user performs all manual and in-game checks for this project. Do not request PC control or operate the HOI4 interface. Run static checks and give the user the changed files, the exact in-game location or steps, and the expected result.

For a user-run test, first run `pwsh -File tools/launch-hoi4.ps1 -Preview` and check that the save and country match the task. The default resumes the newest local `VOI_*.hoi4` save, currently `VOI_990_01_01_12.hoi4`. Name a new prepared save with the same country prefix and it becomes the default by modification time. Keep saves in the HOI4 user directory.

- Resume the prepared Icathia save with `pwsh -File tools/launch-hoi4.ps1`.
- Add `-GameDebug` when debugging is needed. The startup mode is independent.
- Use `-Mode Save -Country TAG` to require a prepared save, or `-Save filename.hoi4` to pin an exact one.
- Use `-Mode Fresh -Country TAG` to start directly as that country. Auto uses this route when no prefixed save exists.
- Use `-Mode Menu` for manual selection. The script uses the active launcher playset and expects the game to be closed before it starts.
