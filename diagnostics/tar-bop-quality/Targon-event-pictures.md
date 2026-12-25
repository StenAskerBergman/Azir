# Targon event pictures and voice cues

Static inventory of 58 country event definitions in [Targon events](../../events/Targon_events.txt) and [unified events](../../events/TAR_unified_events.txt), including legacy scenes. Counts cover explicit bindings. Reachability and in-game display require separate checks.

Two Remembrance events use dedicated LoR art. 46 definitions use shared report sprites, nine omit a picture, and the Leona speech references a sprite I could not find in local interface files. Voice cues below cover direct scoped sound effects only.

## Scenes to review

- Both Aphelios operations call tar_unified.32. Only the description changes. Neither branch names an assassination target.
- Daylight's Spear calls tar_unified.12 to decide restraint or escalation. A mobilization cue here would precede the decision to go to war.
- TAR_eclipse.1 permits a delay or withdrawal. The Solari call belongs after TAR_begin_eclipse succeeds with the player on the Solari side and Rahvun present. [Media notes](<../../documentation/Lore/Targon/Targon media and placement.md>)
- The third Remembrance scene and Footprints in the Snow still lack dedicated illustrations.

## Inventory

| Event | Title | Picture | Voice cue |
|---|---|---|---|
| targon.1 | Our Past | GFX_report_event_generic_conference | — |
| targon.3 | Our Origins | GFX_report_event_generic_parliament | — |
| targon.9 | The Solari Decide | GFX_report_event_generic_parliament | — |
| targon.10 | Enforce Solar Law | GFX_report_event_generic_parliament | — |
| targon.20 | Leadership of Targon | GFX_report_event_generic_parliament | — |
| targon.11 | A Divided Targon | None | — |
| targon.12 | Promises of Reform | None | — |
| targon.13 | The Lunari Choice | None | — |
| targon.102 | The Eclipse Begins | GFX_report_event_generic_rally | — |
| targon.101 | A Voice from the Shadows | GFX_report_event_generic_rally | — |
| targon.100 | Leona Addresses Targon | GFX_event_TAR_leona_speech | — |
| TAR_reformers.1 | The Reform Question | GFX_report_event_generic_conference | — |
| targon.16 | In the Shadow of the Sun | GFX_TAR_remembrance_aphelios_card | TAR_remembrance_alune |
| targon.17 | Diana's Call | GFX_TAR_remembrance_diana_card | TAR_remembrance_diana |
| targon.18 | The Defectors at the Door | None | — |
| TAR_doctrines.1 | Offer Pilgrim Escorts | None | — |
| TAR_doctrines.2 | Offer Night Shelters | None | — |
| TAR_doctrines.3 | Offer Joint Pass Drills | None | — |
| TAR_eclipse.1 | The Eclipse Council | None | — |
| TAR_eclipse.2 | The Standards Come Down | None | — |
| tar_unified.1 | Diana's Answer | GFX_report_event_generic_read_write | — |
| tar_unified.2 | Give Your Word | GFX_report_event_generic_conference | — |
| tar_unified.10 | The Clans Reply | GFX_report_event_soldiers_marching | — |
| tar_unified.11 | Hold the Light | GFX_report_event_generic_rally | — |
| tar_unified.12 | Daylight's Spear | GFX_report_event_military_planning | — |
| tar_unified.13 | Leona's Dawn | GFX_report_event_journalists_speech | — |
| tar_unified.14 | Divine Mandate | GFX_report_event_generic_parliament | — |
| tar_unified.15 | The Warrant Expires | GFX_report_event_generic_army | — |
| tar_unified.16 | The Inquiry Concludes | GFX_report_event_generic_read_write | — |
| tar_unified.20 | Leona's Pledges | GFX_report_event_generic_conference | — |
| tar_unified.21 | A Pledge Falls Due | GFX_report_event_generic_read_write | — |
| tar_unified.22 | A Pledge Broken | GFX_report_event_generic_rally | — |
| tar_unified.23 | The Cure Period Ends | GFX_report_event_generic_army | — |
| tar_unified.24 | The Temples Open | GFX_report_event_generic_rally | — |
| tar_unified.25 | The Prisoners Come Home | GFX_report_event_generic_read_write | — |
| tar_unified.26 | The Road to Diana | GFX_report_event_soldiers_marching | — |
| tar_unified.27 | The Accord Is Honoured | GFX_report_event_generic_sign_treaty1 | — |
| tar_unified.30 | The Cells | GFX_report_event_military_planning | — |
| tar_unified.31 | The Clan Assemblies Answer | GFX_report_event_generic_conference | — |
| tar_unified.32 | A Message Through Aphelios | GFX_report_event_generic_army | — |
| tar_unified.33 | Terms for the Solari | GFX_report_event_generic_sign_treaty2 | — |
| tar_unified.40 | Pantheon's Demands | GFX_report_event_generic_conference | — |
| tar_unified.41 | The Orders Accept | GFX_report_event_generic_sign_treaty1 | — |
| tar_unified.42 | An Order Refuses | GFX_report_event_generic_army | — |
| tar_unified.44 | The Clans Seat Atreus | GFX_report_event_generic_rally | — |
| tar_unified.50 | The Relief Commission | GFX_report_event_generic_conference | — |
| tar_unified.51 | The Corridor Holds | GFX_report_event_generic_rally | — |
| tar_unified.52 | The Corridor Lapses | GFX_report_event_generic_read_write | — |
| tar_unified.53 | Rakkor Mediation | GFX_report_event_generic_conference | — |
| tar_unified.60 | Prepare for Eclipse | GFX_report_event_military_planning | — |
| tar_unified.70 | Targon Asks for Passage | GFX_report_event_generic_sign_treaty2 | — |
| tar_unified.71 | Our Neighbour Accepts | GFX_report_event_generic_sign_treaty1 | — |
| tar_unified.72 | Our Neighbour Refuses | GFX_report_event_generic_read_write | — |
| tar_unified.75 | The Crusade of Light | GFX_report_event_generic_army | — |
| tar_unified.76 | The Terms Are Accepted | GFX_report_event_soldiers_marching | — |
| tar_unified.77 | The Terms Are Refused | GFX_report_event_generic_read_write | — |
| tar_unified.80 | The Other Side of the Mountain | GFX_report_event_generic_parliament | — |
| tar_unified.90 | Footprints in the Snow | GFX_report_event_military_planning | — |
