# Great Library idea presentation

Review-only; no bindings changed. Checked 2026-10-09, main153661e.

The focus and spirit share `SHU_restore_great_library`. The focus description accurately promises a research slot and preparation for a separate decision. The decision `SHU_restore_great_library_dec` costs250PP, requires Nasus to be present, and grants the spirit with `research_speed_factor=0.10`; it grants no slot. The spirit overrides its name with `SHU_great_library_restored_name`, already localized as Restored Great Library, but has no explicit description override.

The existing focus description must remain intact. Local documentation search did not establish a national-spirit description override. Installed vanilla examples of `desc` found in Finland and economic files need full enclosing-block inspection; occurrence alone does not establish applicability to a country idea.

Bounded alternatives:

- Preserve bindings and confirm in HOI4 which description key the spirit actually resolves. If it follows the overridden name, add `SHU_great_library_restored_name_desc` with: "The restored collection gives Shurima's scholars a stronger foundation for study. Access to its learning helps research advance more quickly." This is localization-only once key resolution is evidenced.
- If a country idea accepts an explicit description binding, keep the idea ID and set only that field to the unique restored-name description key after authoritative syntax/source verification and native readback.
- If neither works, propose a separate spirit ID and update the one decision grant only after a caller/save migration audit. This changes bindings and is not the preferred repair.

Acceptance: inspect focus tooltip before completion, decision cost/eligibility, post-decision spirit title/description and10% research modifier, one slot granted by focus only, save reload, and multiplayer. Do not start or operate the user's game without a handoff. No speculative override or renamed ID was applied.

Enclosing vanilla examples inspected 2026-10-09 21:50: Finland desc is nested in on_add/set_rule; economic desc is nested in rule. Neither establishes a country-spirit description override. Preserve the binding until rendered key resolution or authoritative schema is available.
