# Character Portrait Generator

Run `python tools/generate_character_portraits.py` from any working directory. The script reads source images under `raw_portraits/`, creates large and small DDS assets, and writes the corresponding sprite, generic-pool, character, localization, and history-recruit definitions.

## Optional character metadata

Place `characters.csv` in the mod root. It is optional; without it, the generator uses filename-derived names and roles with skill defaults of 2. CSV headers are case-insensitive. A row can match the generated character ID (`NOX_pol_swain`) or the source filename (`pol_swain.png`). Leave a field blank to use its default.

```csv
id,filename,name,roles,gender,sub_ideology,advisor_slot,ledger,idea_token,traits,army_traits,advisor_traits,skill,attack_skill,defense_skill,planning_skill,logistics_skill
BLG_okoa_tenkari,okoa_tenkari.png,Okoa Tenkari,army;advisor,male,,high_command,army,BLG_hc_okoa_tenkari,,army_regrouping_1,army_regrouping_1,3,4,3,3,2
```

`roles` accepts one or more of `army`, `navy`, `political`, and `advisor`, separated with semicolons, commas, or vertical bars. `role` remains a supported single-role alias. This allows one character definition to contain both `corps_commander` or `navy_leader` and `advisor` blocks.

`traits` supplies a shared trait list. Prefer role-specific columns (`army_traits`, `navy_traits`, `political_traits`, or `advisor_traits`) when a character has multiple roles with different trait types. Separate traits with semicolons, commas, or vertical bars.

The `skill` value applies to command roles. Role-specific skill columns are `attack_skill`, `defense_skill`, `planning_skill`, `logistics_skill`, `maneuvering_skill`, and `coordination_skill`. Short aliases without `_skill` remain accepted for existing CSVs.

For political characters, `sub_ideology` sets the game's `ideology` field. The older `ideology` CSV column remains an alias. For advisors, set `advisor_slot`; high-command advisors must also set `idea_token` to an idea that exists in the mod. Army or navy commanders who also have the `advisor` role default to the `high_command` slot. Their ledger defaults to `army` or `navy` from their command role; set `ledger` explicitly when the character belongs in another Officer Corps section.

## Generated-file safety

The generator only processes source images in `raw_portraits/`; existing authored images elsewhere under `gfx/leaders/` are not treated as new characters. Generated character definitions use separate `*_generated_characters.txt` files so they do not replace hand-authored tag files. Generated outputs carry a marker, and the script refuses to overwrite an existing unmarked file. History files receive only the marked recruitment block, with manual recruit entries preserved.

Named operative definitions are not emitted by this generator. Operative images can still be placed in generic portrait pools using the filename conventions.
