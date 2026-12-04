"""Emit the original OWB coring runtime as an opt-in, identity-safe preview."""

from __future__ import annotations

import re
from pathlib import Path

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_support import rename_atoms
from import_owb_tech_levels import ROOT, SOURCE
from owb_coring_identity import TOKEN_FILE, build_coring_identity, rewrite_game_identities
from validate_rt_research_tabs import LAYERS


CORE_TRIGGERS = (
    ("common/scripted_triggers/coring_button_scripted_triggers.txt", None),
    ("common/scripted_triggers/coring_efficiency_scripted_triggers.txt", None),
    ("common/scripted_triggers/state_triggers.txt", "is_coastal_to_the_pacific_ocean"),
    ("common/scripted_triggers/state_triggers.txt", "is_texan_state"),
    ("common/scripted_triggers/state_triggers.txt", "is_red_river_economic_zone"),
    ("common/scripted_triggers/state_triggers.txt", "is_taming_the_wilds_target"),
    ("common/scripted_triggers/state_triggers.txt", "is_war_against_crime_target"),
    ("common/scripted_triggers/diplomacy_scripted_triggers.txt", "calculate_land_distance_of_prev"),
    ("common/scripted_triggers/diplomacy_scripted_triggers.txt", "within_reachable_land_distance_of_prev"),
)

CORE_EFFECTS = (
    ("common/scripted_effects/coring_button_scripted_effects.txt", None),
    ("common/scripted_effects/on_core_scripted_effects.txt", "on_core"),
    ("common/scripted_effects/00_scripted_effects.txt", "add_state_population"),
    ("common/scripted_effects/zzz_fallout_mapmodes_scripted_effects.txt",
     "fallout_update_custom_map_modes_effects"),
)

CORE_MODIFIERS = (
    ("common/modifier_definitions/_coring_modifiers_definitions.txt", None),
    ("common/modifier_definitions/coring_cost_modifier_definitions.txt", None),
    ("common/modifier_definitions/distance_modifiers_definitions.txt", "diplomacy_distance"),
    ("common/modifier_definitions/distance_modifiers_definitions.txt", "diplomacy_distance_factor"),
    ("common/modifier_definitions/exodus_modifier_definitions.txt", "exodus_occupier_appeal"),
    ("common/modifier_definitions/exodus_modifier_definitions.txt", "exodus_national_appeal"),
)

CORE_DYNAMIC_MODIFIERS = (
    ("common/dynamic_modifiers/0_dynamic_modifiers.txt", "state_pacification_modifier"),
    ("common/dynamic_modifiers/res_dynamic_modifiers.txt", "res_coring_dynamic_modifier"),
    ("common/dynamic_modifiers/attis_dynamic_modifiers.txt", "shale_secret_dynamic_modifier"),
)

CORE_MAP_MODES = {
    "fallout_core_map_mode",
    "fallout_diplomatic_range_map_mode",
    "fallout_core_creation_map_mode",
}

MAPMODE_TOOLTIP_REPAIRS = {
    "fallout_core_creation_map_mode_tt_delayed_res":
        r"$ADD_CORE_RES_TT$ \n--------------\n$ADD_CORE_RES_TT_DELAYED$",
    "fallout_core_creation_map_mode_tt_delayed_ton":
        r"$ADD_CORE_TON_TT$ \n--------------\n$ADD_CORE_TON_TT_DELAYED$",
}


def _read(relative: str) -> str:
    path = SOURCE / relative
    if not path.is_file():
        raise FileNotFoundError(f"Missing OWB coring source dependency: {path}")
    return path.read_text(encoding="utf-8-sig")


def _raw_named_blocks(text: str, names: set[str] | None = None) -> list[str]:
    """Return direct named source blocks, preserving their bodies and all mechanics."""
    blocks = []
    for name, body in direct_blocks(strip_comments(text)):
        if names is None or name in names:
            blocks.append(f"{name} = {{{body}\n}}")
    if names is not None:
        found = {match.group(1) for block in blocks
                 if (match := re.match(r"\s*([\w.]+)\s*=", block))}
        missing = names - found
        if missing:
            raise ValueError(f"Missing source blocks: {sorted(missing)}")
    return blocks


def _nested_block(text: str, path: tuple[str, ...]) -> str:
    blocks = dict(direct_blocks(strip_comments(text)))
    name = path[0]
    if name not in blocks:
        raise ValueError(f"Missing source block {name}")
    body = blocks[name]
    for name in path[1:]:
        child = dict(direct_blocks(body))
        if name not in child:
            raise ValueError(f"Missing source block {'/'.join(path)}")
        body = child[name]
    return f"{path[-1]} = {{{body}\n}}"


def _selected_blocks(specs, *, context: str, geography: bool = False) -> list[str]:
    result = []
    for relative, name in specs:
        raw = _read(relative)
        if name is None:
            blocks = _raw_named_blocks(raw)
        else:
            blocks = _raw_named_blocks(raw, {name})
        for block in blocks:
            result.append(rewrite_game_identities(
                block, context=context, source_geography=geography))
    return result


def _country_event(text: str, event_id: str) -> str:
    for kind, body in direct_blocks(strip_comments(text)):
        if kind != "country_event":
            continue
        match = re.search(r"(?m)^\s*id\s*=\s*([^\s#]+)", body)
        if match and match.group(1) == event_id:
            return f"country_event = {{{body}\n}}"
    raise ValueError(f"Missing source country event {event_id}")


def _map_mode_blocks() -> list[str]:
    outer = dict(direct_blocks(strip_comments(_read("common/map_modes/fallout_map_modes.txt"))))
    if "scripted_map_modes" not in outer:
        raise ValueError("Missing source scripted_map_modes wrapper")
    modes = _raw_named_blocks(outer["scripted_map_modes"], CORE_MAP_MODES)
    return [rewrite_game_identities(block, context="effect") for block in modes]


def _constants(relative_paths, scripts: list[str]) -> str:
    referenced = {"@" + name for name in re.findall(r"(?<!\w)@(\w+)", "\n".join(scripts))}
    found = {}
    ordered = []
    for relative in relative_paths:
        for line in _read(relative).splitlines():
            match = re.match(r"\s*(@\w+)\s*=\s*(.*?)\s*$", line)
            if not match:
                continue
            name, value = match.groups()
            if name in found and found[name] != value:
                raise ValueError(f"Conflicting OWB coring constant {name}")
            if name not in found:
                ordered.append((name, value))
            found[name] = value
    missing = referenced - found.keys()
    if missing:
        raise ValueError(f"Missing source coring constants: {sorted(missing)}")
    return "".join(f"{name} = {found[name]}\n" for name, _ in ordered if name in referenced)


def _scripted_localisation_blocks(relative: str, names: set[str]) -> list[str]:
    text = strip_comments(_read(relative))
    result = []
    for kind, body in direct_blocks(text):
        if kind != "defined_text":
            continue
        name = re.search(r"(?m)^\s*name\s*=\s*([\w.]+)", body)
        if name and name.group(1) in names:
            if name.group(1) == "GetFalloutCoreCreationMapModeTooltipDelayed":
                body, count = re.subn(
                    r"(\badd_core_ton_visibility_trigger\s*=\s*yes\b.*?\blocalization_key\s*=\s*)"
                    r"fallout_core_creation_map_mode_tt_delayed_res\b",
                    r"\g<1>fallout_core_creation_map_mode_tt_delayed_ton", body, flags=re.S)
                if count != 1:
                    raise ValueError("Review the original food-coring tooltip branch")
            block = f"defined_text = {{{body}\n}}"
            result.append(rewrite_game_identities(block, context="trigger"))
    found = {match.group(1) for block in result
             if (match := re.search(r"(?m)^\s*name\s*=\s*([\w.]+)", block))}
    if missing := names - found:
        raise ValueError(f"Missing scripted mapmode localization: {sorted(missing)}")
    return result


def _existing_named_outputs(outputs: dict[str, bytes], directory: str) -> dict[str, str]:
    records = {}
    for relative, data in outputs.items():
        if relative.startswith(directory.rstrip("/") + "/") and relative.endswith(".txt"):
            for name, body in direct_blocks(strip_comments(data.decode("utf-8-sig"))):
                if name in records and records[name] != body:
                    raise ValueError(f"Conflicting preview definition {name} in {directory}")
                records[name] = body
    folder = ROOT / directory
    if folder.is_dir():
        for path in folder.glob("*.txt"):
            for name, body in direct_blocks(strip_comments(path.read_text(encoding="utf-8-sig"))):
                if name in records and records[name] != body:
                    raise ValueError(f"Conflicting host definition {name} in {path}")
                records[name] = body
    return records


def _emit_deduplicated(specs, outputs: dict[str, bytes], directory: str) -> str:
    existing = _existing_named_outputs(outputs, directory)
    new = []
    for relative, name in specs:
        source_text = _read(relative)
        blocks = _raw_named_blocks(source_text) if name is None else _raw_named_blocks(source_text, {name})
        for block in blocks:
            key = re.match(r"\s*([\w.]+)\s*=", block)[1]
            body = dict(direct_blocks(strip_comments(source_text))).get(key)
            if body is None:
                raise ValueError(f"Could not re-read source definition {key}")
            if key in existing:
                if existing[key] != body:
                    raise ValueError(f"Source/preview {directory} definition differs: {key}")
                continue
            existing[key] = body
            new.append(block)
    return "\n\n".join(new) + "\n"


def _localization_lines(keys: set[str], outputs: dict[str, bytes]) -> bytes:
    found = {}
    directory = SOURCE / "localisation/english"
    key_pattern = re.compile(r"(?m)^\s*([\w.]+)\s*:\s*\d*\s*(\"(?:\\.|[^\"\\])*\".*)$")
    for path in sorted(directory.rglob("*.yml")):
        for key, value in key_pattern.findall(path.read_text(encoding="utf-8-sig")):
            if key not in keys:
                continue
            if key in found and found[key] != value:
                raise ValueError(f"Conflicting source localization for coring key {key}")
            found[key] = value
    if missing := keys - found.keys():
        raise ValueError(f"Missing source coring localization: {sorted(missing)}")
    already = {}
    for relative, raw in outputs.items():
        if relative.startswith("localisation/") and relative.endswith(".yml"):
            already.update(dict(key_pattern.findall(raw.decode("utf-8-sig"))))
    loc_dir = ROOT / "localisation/english"
    if loc_dir.is_dir():
        for path in loc_dir.rglob("*.yml"):
            already.update(dict(key_pattern.findall(path.read_text(encoding="utf-8-sig"))))
    for key in keys & already.keys():
        if already[key] != found[key]:
            raise ValueError(f"Source/preview localization differs for coring key {key}")
    added = sorted(keys - already.keys())
    return ("l_english:\n" + "".join(f"  {key}:0 {found[key]}\n" for key in added)).encode("utf-8-sig")


def _mapmode_sprites(outputs: dict[str, bytes]) -> None:
    source = strip_comments(_read("interface/zzz_fallout_mapmodes.gfx"))
    wrapper = dict(direct_blocks(source)).get("spriteTypes")
    if wrapper is None:
        raise ValueError("Missing source mapmode sprite registry")
    selected = []
    texture_paths = set()
    required = {
        f"GFX_mapmode_buttons_{state}_small_{mode}"
        for state in ("selected", "deselected") for mode in CORE_MAP_MODES
    }
    for kind, body in direct_blocks(wrapper):
        name = re.search(r'(?m)^\s*name\s*=\s*"([\w.]+)"', body)
        if name and name.group(1) in required:
            selected.append(f"{kind} = {{{body}\n}}")
            texture = re.search(r'(?m)^\s*textureFile\s*=\s*"([^"]+)"', body, re.I)
            if texture:
                texture_paths.add(texture.group(1).replace("\\", "/"))
    found = set(re.findall(r'(?m)^\s*name\s*=\s*"([\w.]+)"', "\n".join(selected)))
    if missing := required - found:
        raise ValueError(f"Missing source mapmode sprites: {sorted(missing)}")
    outputs["interface/owb_coring_mapmodes.gfx"] = (
        "spriteTypes = {\n" + "\n".join(selected) + "\n}\n").encode("utf-8")
    for relative in sorted(texture_paths):
        path = SOURCE / relative
        if not path.is_file():
            raise FileNotFoundError(f"Missing source mapmode art {path}")
        raw = path.read_bytes()
        if relative in outputs and outputs[relative] != raw:
            raise ValueError(f"Existing preview mapmode art differs from OWB source: {relative}")
        outputs[relative] = raw


def _sprite_records(root: Path, requested: set[str]) -> dict[str, list[tuple[str, str]]]:
    records = {}
    folder = root / "interface"
    if not folder.is_dir():
        return records
    for path in folder.rglob("*.gfx"):
        raw = path.read_text(encoding="utf-8-sig", errors="replace")
        if not any(name in raw for name in requested):
            continue
        script = strip_comments(raw)
        try:
            wrappers = [body for kind, body in direct_blocks(script) if kind.lower() == "spritetypes"]
        except ValueError:
            # Some vanilla GFX files use syntax outside the lightweight block
            # parser. Other files are still scanned, and required names remain
            # guarded by _ensure_coring_modifier_sprites.
            continue
        for wrapper in wrappers:
            try:
                sprites = direct_blocks(wrapper)
            except ValueError:
                continue
            for kind, body in sprites:
                name = re.search(r'(?m)^\s*name\s*=\s*"([\w.]+)"', body)
                texture = re.search(r'(?m)^\s*texturefile\s*=\s*"([^"]+)"', body, re.I)
                if name and texture and name.group(1) in requested:
                    records.setdefault(name.group(1), []).append((texture.group(1).replace("\\", "/"), body))
    return records


def _texture_bytes(relative: str, outputs: dict[str, bytes]) -> bytes | None:
    relative = relative.replace("\\", "/")
    if relative in outputs:
        return outputs[relative]
    for root in reversed(LAYERS):
        path = root / relative
        if path.is_file():
            return path.read_bytes()
    return None


def _ensure_coring_modifier_sprites(outputs: dict[str, bytes]) -> None:
    required = {"GFX_idea_generic_psyker", "GFX_idea_apocalypse_now",
                "GFX_faction_peace_rule_no_puppeting"}
    existing = {}
    for relative, raw in outputs.items():
        if not relative.endswith(".gfx"):
            continue
        if not any(name.encode() in raw for name in required):
            continue
        text = strip_comments(raw.decode("utf-8-sig", errors="replace"))
        for kind, wrapper in direct_blocks(text):
            if kind.lower() != "spritetypes":
                continue
            for _, body in direct_blocks(wrapper):
                name = re.search(r'(?m)^\s*name\s*=\s*"([\w.]+)"', body)
                texture = re.search(r'(?m)^\s*texturefile\s*=\s*"([^"]+)"', body, re.I)
                if name and texture:
                    existing.setdefault(name.group(1), []).append(texture.group(1).replace("\\", "/"))

    for root in LAYERS:
        for name, entries in _sprite_records(root, required).items():
            existing.setdefault(name, []).extend(path for path, _ in entries)

    source = strip_comments(_read("interface/z_fallout_ideas.gfx"))
    source_wrapper = dict(direct_blocks(source)).get("spriteTypes", "")
    source_defs = {}
    for kind, body in direct_blocks(source_wrapper):
        name = re.search(r'(?m)^\s*name\s*=\s*"([\w.]+)"', body)
        texture = re.search(r'(?m)^\s*texturefile\s*=\s*"([^"]+)"', body, re.I)
        if name and texture and name.group(1) in required:
            source_defs.setdefault(name.group(1), (kind, body, texture.group(1).replace("\\", "/")))

    add_blocks = []
    for name in sorted(required):
        paths = existing.get(name, [])
        if paths:
            if name in source_defs:
                source_path = SOURCE / source_defs[name][2]
                if not source_path.is_file():
                    raise FileNotFoundError(f"Missing original modifier icon {source_defs[name][2]}")
                source_bytes = source_path.read_bytes()
                if not any((found := _texture_bytes(path, outputs)) == source_bytes for path in paths):
                    raise ValueError(f"Existing sprite {name} does not use original OWB art")
            else:
                if not any(_texture_bytes(path, outputs) for path in paths):
                    raise ValueError(f"Missing inherited modifier sprite asset for {name}")
            continue
        if name not in source_defs:
            raise ValueError(f"Missing effective game/OWB coring modifier sprite {name}")
        kind, body, texture = source_defs[name]
        path = SOURCE / texture
        if not path.is_file():
            raise FileNotFoundError(f"Missing source modifier icon {path}")
        if texture in outputs and outputs[texture] != path.read_bytes():
            raise ValueError(f"Conflicting source modifier icon target {texture}")
        outputs[texture] = path.read_bytes()
        add_blocks.append(f"{kind} = {{{body}\n}}")
    if add_blocks:
        outputs["interface/owb_coring_modifiers.gfx"] = (
            "spriteTypes = {\n" + "\n".join(add_blocks) + "\n}\n").encode("utf-8")


def _validate(outputs: dict[str, bytes]) -> None:
    triggers = outputs["common/scripted_triggers/owb_coring_runtime.txt"].decode()
    effects = outputs["common/scripted_effects/owb_coring_runtime.txt"].decode()
    maps = outputs["common/map_modes/owb_coring_runtime.txt"].decode()
    trigger_ids = {name for name, _ in direct_blocks(strip_comments(triggers))}
    effect_ids = {name for name, _ in direct_blocks(strip_comments(effects))}
    map_root = dict(direct_blocks(strip_comments(maps))).get("scripted_map_modes", "")
    map_ids = {name for name, _ in direct_blocks(map_root)}

    required_triggers = {
        "is_coreable", "coring_resistance_compliance_trigger", "coring_can_core_trigger",
        "coring_adjacency_trigger", "coring_political_power_cost_trigger",
        "coring_energy_cost_triggger", "coring_infrastructure_trigger", "coring_equipment_cost_trigger",
        "coring_food_cost_trigger", "add_core_visibility_trigger", "add_core_trigger",
        "add_core_tlaloc_visibility_trigger", "add_core_tlaloc_trigger", "add_core_two_visibility_trigger",
        "add_core_res_visibility_trigger", "add_core_ton_visibility_trigger", "add_core_ton_trigger",
        "add_core_res_trigger", "add_core_two_trigger", "coring_efficiency_trigger",
        "is_coastal_to_the_pacific_ocean", "is_texan_state", "is_red_river_economic_zone",
        "is_taming_the_wilds_target", "is_war_against_crime_target",
        "calculate_land_distance_of_prev", "within_reachable_land_distance_of_prev",
    }
    required_effects = {
        "add_core_effect", "add_core_tlaloc_effect", "add_core_two_effect", "add_core_res_effect",
        "add_core_ton_effect", "decrease_coring_cost_for_prev_cores", "on_core",
        "add_state_population", "fallout_update_custom_map_modes_effects",
    }
    if missing := required_triggers - trigger_ids:
        raise ValueError(f"Missing coring trigger definitions: {sorted(missing)}")
    if missing := required_effects - effect_ids:
        raise ValueError(f"Missing coring effect definitions: {sorted(missing)}")
    if missing := CORE_MAP_MODES - map_ids:
        raise ValueError(f"Missing callback map modes: {sorted(missing)}")

    def output_definition_ids(folder: str) -> set[str]:
        found = set()
        for relative, data in outputs.items():
            if relative.startswith(folder.rstrip("/") + "/") and relative.endswith(".txt"):
                found.update(name for name, _ in direct_blocks(strip_comments(data.decode("utf-8-sig"))))
        return found

    defined_triggers = output_definition_ids("common/scripted_triggers")
    defined_effects = output_definition_ids("common/scripted_effects")
    source_triggers = {
        name for path in (SOURCE / "common/scripted_triggers").glob("*.txt")
        for name, _ in direct_blocks(strip_comments(path.read_text(encoding="utf-8-sig")))
    }
    source_effects = {
        name for path in (SOURCE / "common/scripted_effects").glob("*.txt")
        for name, _ in direct_blocks(strip_comments(path.read_text(encoding="utf-8-sig")))
    }
    callback_text = strip_comments("\n".join((triggers, effects, maps)))
    called = set(re.findall(r"(?m)^\s*([\w.]+)\s*=\s*(?:yes|no|\{)", callback_text))
    # Engine trigger wrappers can occur as blocks in source scripts; they are
    # not source scripted-trigger definitions to import.
    engine_trigger_wrappers = {"custom_trigger_tooltip"}
    missing_triggers = (called & source_triggers) - defined_triggers - engine_trigger_wrappers
    missing_effects = (called & source_effects) - defined_effects
    if missing_triggers:
        raise ValueError(f"Unresolved original scripted trigger calls: {sorted(missing_triggers)}")
    if missing_effects:
        raise ValueError(f"Unresolved original scripted effect calls: {sorted(missing_effects)}")

    # The hidden event/idea and dynamic modifiers called by on_core are part of
    # this closure; do not reduce these to tooltip-only callbacks.
    events = outputs.get("events/owb_coring_runtime.txt", b"").decode("utf-8-sig")
    ideas = outputs.get("common/ideas/owb_coring_runtime.txt", b"").decode("utf-8-sig")
    dynamics = output_definition_ids("common/dynamic_modifiers")
    for event_id in ("fix_coring_manpower.1",):
        if not re.search(rf"(?m)^\s*id\s*=\s*{re.escape(event_id)}\s*$", events):
            raise ValueError(f"Missing original coring country event {event_id}")
    if "coring_manpower_fix" not in ideas:
        raise ValueError("Missing original coring_manpower_fix idea")
    if not {"state_pacification_modifier", "res_coring_dynamic_modifier", "shale_secret_dynamic_modifier"} <= dynamics:
        raise ValueError("Missing original on-core dynamic modifier")
    modifiers = output_definition_ids("common/modifier_definitions")
    modifier_refs = set(re.findall(r"modifier@([\w.]+)", callback_text))
    if missing := modifier_refs - modifiers:
        raise ValueError(f"Unresolved original coring modifier references: {sorted(missing)}")

    # No original numeric state/region references or country tags may bind to Azir IDs.
    combined = strip_comments("\n".join((triggers, effects, maps)))
    if re.search(r"(?m)^\s*(?:state|region)\s*=\s*\d+\b", combined):
        raise ValueError("Untranslated numeric OWB state/region reference in coring output")
    if re.search(r"(?m)^\s*(?:tag|original_tag)\s*=\s*[A-Z]{3}\s*$", combined):
        raise ValueError("Untranslated source country tag in coring output")
    if re.search(r"(?m)^\s*(?:has_completed_focus)\s*=\s*\w+", combined):
        raise ValueError("Untranslated source focus identity in coring output")

    loc = strip_comments(_read("localisation/english/scripted_gui_l_english.yml"))
    for key in ("ADD_CORE_TT", "ADD_CORE_TT_DELAYED", "ADD_CORE_TLALOC_TT",
                "ADD_CORE_TLALOC_TT_DELAYED", "ADD_CORE_TWO_TT", "ADD_CORE_TWO_TT_DELAYED"):
        if not re.search(rf"(?m)^\s*{re.escape(key)}\s*:", loc):
            raise ValueError(f"Missing source coring UI localization {key}")
    output_loc = "\n".join(data.decode("utf-8-sig") for relative, data in outputs.items()
                            if relative.startswith("localisation/") and relative.endswith(".yml"))
    for key in ("add_state_population_tt", "add_state_population_no_state_name_tt", "add_caps_tt",
                "state_pacification_modifier", "state_pacification_modifier_desc",
                "shale_secret_dynamic_modifier", "res_coring_dynamic_modifier",
                "exodus_occupier_appeal", "exodus_national_appeal", "MAPMODE_CONSTANT"):
        if not re.search(rf"(?m)^\s*{re.escape(key)}\s*:", output_loc):
            raise ValueError(f"Missing emitted original coring localization {key}")


def build_coring_runtime(catalog: dict, outputs: dict[str, bytes]) -> None:
    """Emit a closed source coring callback path; identity assignments remain opt-in."""
    equipment_map = {}
    for source_id in ("motorized_equipment", "infantry_equipment"):
        if source_id not in catalog.get("equipments", {}):
            raise ValueError(f"Missing OWB coring equipment mapping for {source_id}")
        equipment_map[source_id] = catalog["equipments"][source_id]["target"]

    def map_equipment(script: str) -> str:
        return rename_atoms(script, equipment_map)

    triggers = []
    for relative, name in CORE_TRIGGERS:
        geography = relative.endswith("state_triggers.txt")
        triggers.extend(map_equipment(block) for block in _selected_blocks(
            ((relative, name),), context="trigger", geography=geography))
    effects = [map_equipment(block) for block in _selected_blocks(CORE_EFFECTS, context="effect")]
    modifiers = _emit_deduplicated(CORE_MODIFIERS, outputs, "common/modifier_definitions")
    dynamic_modifiers = _emit_deduplicated(CORE_DYNAMIC_MODIFIERS, outputs, "common/dynamic_modifiers")

    idea_file = _read("common/ideas/zzz_minor_nation_ideas.txt")
    idea = _nested_block(idea_file, ("ideas", "country", "coring_manpower_fix"))
    event = _country_event(_read("events/generic_events.txt"), "fix_coring_manpower.1")
    map_modes = ["scripted_map_modes = {", *(_map_mode_blocks()), "}"]

    trigger_code = "\n\n".join(triggers)
    trigger_constants = _constants(
        ("common/scripted_triggers/coring_button_scripted_triggers.txt",
         "common/scripted_triggers/coring_efficiency_scripted_triggers.txt"), [trigger_code])
    outputs["common/scripted_triggers/owb_coring_runtime.txt"] = (
        trigger_constants + trigger_code + "\n").encode("utf-8")
    effect_code = "\n\n".join(effects)
    effect_constants = _constants(("common/scripted_effects/on_core_scripted_effects.txt",), [effect_code])
    outputs["common/scripted_effects/owb_coring_runtime.txt"] = (
        effect_constants + effect_code + "\n").encode("utf-8")
    outputs["common/modifier_definitions/owb_coring_runtime.txt"] = (
        modifiers.encode("utf-8"))
    outputs["common/dynamic_modifiers/owb_coring_runtime.txt"] = (
        dynamic_modifiers.encode("utf-8"))
    outputs["common/ideas/owb_coring_runtime.txt"] = (
        "ideas = {\n\tcountry = {\n\t" + idea.replace("\n", "\n\t") + "\n\t}\n}\n").encode("utf-8")
    outputs["events/owb_coring_runtime.txt"] = ("add_namespace = fix_coring_manpower\n" + event + "\n").encode("utf-8")
    outputs["common/map_modes/owb_coring_runtime.txt"] = ("\n".join(map_modes) + "\n").encode("utf-8")

    mapmode_loc_names = {
        "GetFalloutCoreMapModeTooltip", "GetFalloutCoreMapModeTooltipDelayed",
        "GetFalloutDiplomaticRangeMapModeTooltip", "GetFalloutDiplomaticRangeMapModeTooltipDelayed",
        "GetFalloutCoreCreationMapModeTooltip", "GetFalloutCoreCreationMapModeTooltipDelayed",
    }
    core_loc_names = {
        "coring_button_label_name_scripted_loc", "coring_button_bonus_effect_scripted_loc",
        "caps_per_infra_from_coring_raider_tt", "cp_per_infra_from_coring_raider_tt",
        "equ_per_infra_from_coring_raider_tt",
    }
    core_script_loc_blocks = _scripted_localisation_blocks(
        "common/scripted_localisation/coring_button_scripted_loc.txt", core_loc_names)
    mapmode_script_loc_blocks = _scripted_localisation_blocks(
        "common/scripted_localisation/zzz_fallout_mapmodes_scripted_localisation.txt", mapmode_loc_names)
    script_loc_blocks = [*core_script_loc_blocks, *mapmode_script_loc_blocks]
    outputs["common/scripted_localisation/owb_coring_runtime.txt"] = (
        "\n\n".join(script_loc_blocks) + "\n").encode("utf-8")

    loc_keys = {"add_state_population_tt", "add_state_population_no_state_name_tt", "add_caps_tt",
                "state_pacification_modifier", "res_coring_dynamic_modifier", "shale_secret_dynamic_modifier",
                "state_pacification_modifier_desc", "exodus_occupier_appeal", "exodus_national_appeal",
                "MAPMODE_CONSTANT"}
    loc_keys.update(re.findall(
        r"\b(?:custom_trigger_tooltip|custom_effect_tooltip|tooltip)\s*=\s*([\w.]+)",
        trigger_code + "\n" + effect_code))
    loc_keys.update({"fallout_core_map_mode", "MAPMODE_FALLOUT_CORE_MAP_MODE",
                     "fallout_diplomatic_range_map_mode", "MAPMODE_FALLOUT_DIPLOMATIC_RANGE_MAP_MODE",
                     "fallout_core_creation_map_mode", "MAPMODE_FALLOUT_CORE_CREATION_MAP_MODE"})
    mapmode_prefixes = ("fallout_core_map_mode", "fallout_diplomatic_range_map_mode",
                        "fallout_core_creation_map_mode", "MAPMODE_FALLOUT_CORE_MAP_MODE",
                        "MAPMODE_FALLOUT_DIPLOMATIC_RANGE_MAP_MODE", "MAPMODE_FALLOUT_CORE_CREATION_MAP_MODE")
    mapmode_loc = SOURCE / "localisation/english/zzz_fallout_mapmodes_l_english.yml"
    mapmode_keys = re.findall(r"(?m)^\s*([\w.]+)\s*:\s*\d*\s*(\"(?:\\.|[^\"\\])*\".*)$",
                              mapmode_loc.read_text(encoding="utf-8-sig"))
    loc_keys.update(key for key, _ in mapmode_keys if key.startswith(mapmode_prefixes))
    # Reuse the original method-specific title and breakdown for the two missing entries.
    outputs["localisation/english/owb_coring_tooltip_repairs_l_english.yml"] = (
        "l_english:\n" + "".join(f' {key}:0 "{value}"\n'
                                for key, value in MAPMODE_TOOLTIP_REPAIRS.items())
    ).encode("utf-8-sig")
    all_source_loc_keys = set()
    key_pattern = re.compile(r"(?m)^\s*([\w.]+)\s*:\s*\d*\s*(\"(?:\\.|[^\"\\])*\".*)$")
    for path in (SOURCE / "localisation/english").rglob("*.yml"):
        all_source_loc_keys.update(key for key, _ in key_pattern.findall(path.read_text(encoding="utf-8-sig")))
    mapmode_script_loc_text = strip_comments("\n".join(mapmode_script_loc_blocks))
    mapmode_references = set(re.findall(r"\blocalization_key\s*=\s*['\"]?([\w.]+)", mapmode_script_loc_text))
    missing_mapmode_keys = mapmode_references - all_source_loc_keys - MAPMODE_TOOLTIP_REPAIRS.keys()
    if missing_mapmode_keys:
        raise ValueError(f"Missing source mapmode localization: {sorted(missing_mapmode_keys)}")
    outputs["localisation/english/owb_coring_runtime_l_english.yml"] = _localization_lines(loc_keys, outputs)
    _mapmode_sprites(outputs)
    _ensure_coring_modifier_sprites(outputs)

    # Keep the existing research caps implementation only if it is byte-equivalent
    # in parsed behavior to the frozen OWB source effect.
    caps_path = "common/scripted_effects/owb_research_caps.txt"
    if caps_path not in outputs:
        raise ValueError("Build the complete OWB caps runtime before coring callbacks")
    source_caps = dict(direct_blocks(strip_comments(_read("common/scripted_effects/caps_scripted_effects.txt"))))
    preview_caps = dict(direct_blocks(strip_comments(outputs[caps_path].decode("utf-8-sig"))))
    for name in ("add_caps", "check_bankrupt", "update_caps_income", "update_caps_expense",
                 "update_caps", "clean_caps_income_arrays", "clean_caps_expense_arrays",
                 "apply_indexed_income_modifiers_effect", "apply_indexed_expense_modifiers_effect"):
        if preview_caps.get(name) != source_caps.get(name):
            raise ValueError(f"Preview caps helper differs from original OWB: {name}")

    build_coring_identity(outputs)
    from owb_coring_identity import add_coring_tokens

    add_coring_tokens(outputs, set(equipment_map.values()))
    token_file = outputs[TOKEN_FILE].decode("utf-8-sig")
    for source_id, target in equipment_map.items():
        if not re.search(rf"(?m)^\s*{re.escape(target)}\s*$", token_file):
            raise ValueError(f"Coring equipment target is not registered as a synchronized token: {source_id} -> {target}")
    emitted_script = strip_comments("\n".join((outputs["common/scripted_triggers/owb_coring_runtime.txt"].decode(),
                                                 outputs["common/scripted_effects/owb_coring_runtime.txt"].decode())))
    for source_id in equipment_map:
        if re.search(rf"(?<!\w){re.escape(source_id)}(?!\w)", emitted_script):
            raise ValueError(f"Unmapped OWB core equipment reference remains: {source_id}")
    _validate(outputs)
    print("OWB coring runtime: source callbacks, costs, on-core rewards, and mapmode refresh closure emitted.")
