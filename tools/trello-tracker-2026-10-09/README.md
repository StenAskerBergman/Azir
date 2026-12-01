# Runeterra local tracker

Open `index.html` directly in a browser, or use the Codex browser panel at http://127.0.0.1:8766/index.html while the local server is running.

To restart the server from the Azir checkout:

```powershell
python -B -m http.server 8766 --bind 127.0.0.1 --directory tools/trello-tracker-2026-10-09
```

Click a card to edit its title, description, list, archived state or local notes. New task / playtest feedback adds a card to TODO. Use Export working board to save a JSON backup; Import working board restores that file. Give the exported JSON to Codex for future work. Browser storage is separate between Chrome, Codex, file URLs and localhost ports. The original JSON remains untouched. This is a local HTML tracker, not a native Codex Kanban database or a Trello sync.

Snapshot: 7 lists, 119 cards (112 active, 7 archived), 45 nonempty descriptions, 6 labels, 3 members, 781 activity records. Counts include divider cards; Trello's displayed list totals omit dividers. No current comments, attachments or checklists were exported; comment/attachment badges also report zero. Historical attachment add/delete actions remain in the raw JSON, but deleted attachment files are absent. Exported history completeness beyond the 781 records is unverified. All raw card metadata and board fields are retained in the original export and embedded working data; the UI displays a subset.

Verified: downloaded through Trello's signed-in Export as JSON control; rendered columns and Moonstone description/member/source/activity; saved an unchanged card and reloaded successfully. No Trello edits, game control, public publication, staging or commits.
