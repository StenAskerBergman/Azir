"""Verify the complete economy overlay against its source and loaded research baseline."""
import argparse
import json
from pathlib import Path
import re

from build_owb_economy import BASE, GAME, HOST, ROOT, SOURCE, WORKSHOP, build
from check_owb_economy_runtime import check_runtime
from owb_economy_currencies import check_currencies
from owb_economy_runeterra_theme import check_theme
from owb_economy_map import validate_map
from owb_economy_presentation import _extract_blocks
from owb_economy_runtime import assignments, read, tokens


def functions(paths):
    result = {}
    for path in paths:
        text = read(path)
        for item in assignments(text):
            if item.key == "defined_text":
                names = [entry.value.strip('"') for entry in assignments(item.value[1:-1]) if entry.key == "name"]
                if names:
                    result[names[0]] = path
    return result


def check(source=SOURCE, host=HOST, base=BASE, preview=None):
    outputs = build(source, host, base)
    if preview:
        for relative, expected in outputs.items():
            actual = preview / relative
            if not actual.is_file() or actual.read_bytes() != expected:
                raise ValueError(f"Regeneration differs: {actual}")
    catalogue = json.loads((ROOT / "documentation/OWB Economy Research Aliases.json").read_text("utf-8"))
    report = json.loads(outputs["owb_economy_build_report.json"])
    presentation = report["presentation"]
    runtime = check_runtime(source, outputs, catalogue=catalogue, base=base,
                            vendor_equipment=presentation["market_equipment_target_ids"])
    validate_map(outputs)
    currencies = check_currencies(outputs)
    for field in ("missing_source_files", "missing_textures", "external_gfx_references",
                  "missing_market_equipment_target_ids"):
        if presentation.get(field):
            raise ValueError(f"Economy presentation has {field}: {presentation[field]}")
    all_text = "\n".join(" ".join(token[0] for token in tokens(raw.decode("utf-8-sig", errors="replace")))
                         for key, raw in outputs.items() if key.endswith((".txt", ".gui", ".gfx", ".yml")))
    layers = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", host, base)
    check_theme(outputs, layers, source)
    effective_sound = {}
    for layer in layers:
        for path in (layer / "sound").glob("*.asset"):
            effective_sound[path.relative_to(layer).as_posix()] = read(path)
    effective_sound.update((key, raw.decode("utf-8-sig")) for key, raw in outputs.items()
                           if key.startswith("sound/") and key.endswith(".asset"))
    sound_effects = {field.value.strip('"') for text in effective_sound.values()
                     for item in assignments(text) if item.key == "soundeffect"
                     for field in assignments(item.value[1:-1]) if field.key == "name"}
    required_caps_sounds = {"ui_items_bottlecaps_down_02", "ui_items_bottlecaps_up_01", "ui_items_bottlecaps_up_02"}
    if not required_caps_sounds <= sound_effects:
        raise ValueError(f"Inherited caps sound effects are masked: {required_caps_sounds - sound_effects}")
    effective_functions = {}
    for layer in layers:
        for path in (layer / "common/scripted_localisation").glob("*.txt"):
            effective_functions[path.relative_to(layer).as_posix()] = read(path)
    effective_functions.update((key, raw.decode("utf-8-sig")) for key, raw in outputs.items()
                               if key.startswith("common/scripted_localisation/") and key.endswith(".txt"))
    defined = set()
    for text in effective_functions.values():
        for item in assignments(text):
            if item.key == "defined_text":
                defined.update(entry.value.strip('"') for entry in assignments(item.value[1:-1]) if entry.key == "name")
    source_functions = functions((source / "common/scripted_localisation").glob("*.txt"))
    referenced = {part.rsplit(".", 1)[-1] for part in re.findall(r"\[([A-Za-z_][\w.:]*)\]", all_text)}
    missing = (referenced & source_functions.keys()) - defined
    if missing:
        raise ValueError("Missing source localization functions: " + str({key: str(source_functions[key]) for key in sorted(missing)}))
    names = {name for key, raw in outputs.items() if key.endswith(".gfx")
             for name, _ in _extract_blocks(raw.decode("utf-8-sig"))}
    if any(not name.startswith(("GFX_owb_economy_", "GFX_idea_owb_economy_", "owb_economy_")) for name in names):
        raise ValueError("Economy art registration leaks into the host namespace")
    for relative, raw in outputs.items():
        if relative.endswith(".gfx"):
            for path in re.findall(r'\bpath\s*=\s*"(gfx/interface/owb_economy/fonts/[^"\n]+)"', raw.decode("utf-8-sig")):
                if any(path + ext not in outputs for ext in (".dds", ".fnt")):
                    raise ValueError(f"Private font binding has no physical asset pair: {path}")
        if relative.endswith((".txt", ".gui", ".gfx", ".asset", ".lua", ".yml")):
            if b"\xef\xbb\xbf" in (raw[3:] if relative.endswith(".yml") else raw):
                raise ValueError(f"Unexpected script encoding marker: {relative}")
        if relative.endswith(".yml") and not raw.startswith(b"\xef\xbb\xbf"):
            raise ValueError(f"Localization is missing its UTF-8 marker: {relative}")
        if relative.endswith((".txt", ".gui", ".gfx")):
            stack = 0
            for match in tokens(raw.decode("utf-8-sig")):
                stack += (match[0] == "{") - (match[0] == "}")
                if stack < 0:
                    raise ValueError(f"Unexpected closing brace: {relative}")
            if stack:
                raise ValueError(f"Unclosed script block: {relative}")
    print(f"PASS: {len(outputs)} regenerated files, {runtime[0]} runtime scripts, {runtime[1]} registrations, "
          f"{len(names)} private art/font bindings, {len(report['policy_modifiers'])} host money policies, {currencies} Runeterra currencies.")
    print(f"PASS: {len(referenced & source_functions.keys())} referenced source localization functions resolve; "
          f"{len(presentation['market_equipment_target_ids'])} market equipment targets resolve.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path)
    args = parser.parse_args()
    check(preview=args.preview)
