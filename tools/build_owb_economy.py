"""Build the isolated OWB economy overlay against the verified research preview."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

from owb_economy_currencies import adapt_currencies
from owb_economy_runeterra_theme import apply_theme
from owb_economy_map import build_map
from owb_economy_policies import build_policies
from owb_economy_runtime import (
    adapt_equipment, adapt_identity, assignments, build_runtime, destination,
    fix_macro_booleans, read, replace_spans, tokens as script_tokens,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path("E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline")
HOST = Path("C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir")
# The research overlay is folded into Azir; its old preview (owb-creature-research-preview) is stale and must
# not be loaded over current Azir. Building on Azir itself gives byte-identical economy content.
BASE = HOST
GAME = Path("E:/SteamLibrary/steamapps/common/Hearts of Iron IV")
WORKSHOP = Path("E:/SteamLibrary/steamapps/workshop/content/394360")
NAME = "Azir - OWB Economy Preview"


def build_decisions(source, outputs):
    chosen = set()
    for relative in ("common/decisions/_caps_base_decisions.txt", "common/decisions/_caps_raider_decisions.txt"):
        script = read(source / relative)
        chosen.update(item.key for item in assignments(script) if item.value.startswith("{"))
        outputs[destination(relative)] = script.encode("utf-8-sig")
    categories = []
    for path in sorted((source / "common/decisions/categories").glob("*.txt")):
        text = read(path)
        categories.extend(text[item.start:item.end] for item in assignments(text) if item.key in chosen)
    registered = {item.key for item in assignments("\n".join(categories))}
    if registered != chosen:
        raise ValueError(f"Missing original economy decision categories: {chosen - registered}")
    outputs["common/decisions/categories/owb_research_caps.txt"] = ("\n\n".join(categories) + "\n").encode("utf-8-sig")
    outputs["common/decisions/owb_research_caps.txt"] = b"# Replaced by the complete OWB economy decisions.\n"


def sound_assets(source, outputs, base=BASE, host=HOST):
    text = "\n".join(raw.decode("utf-8-sig", errors="replace") for key, raw in outputs.items()
                     if key.endswith((".txt", ".gui")))
    needed = set(re.findall(r'\b(?:scoped_sound_effect|show_sound|hide_sound|clicksound)\s*=\s*"?([\w.-]+)', text))
    index = {}
    inherited = set()
    for layer in (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", host, base):
        for path in (layer / "sound").glob("*.asset"):
            inherited.update(re.findall(r'\bname\s*=\s*"([^"]+)"', read(path)))
    for path in sorted((source / "sound").glob("*.asset")):
        script = read(path)
        for item in assignments(script):
            if not item.value.startswith("{"):
                continue
            names = [entry.value.strip('"') for entry in assignments(item.value[1:-1]) if entry.key == "name"]
            if names:
                index[names[0]] = (item.key, script[item.start:item.end], path)
    selected = {}
    pending = sorted(needed)
    while pending:
        name = pending.pop()
        if name in selected or name in inherited or name not in index:
            continue
        kind, block, path = index[name]
        selected[name] = (kind, block)
        pending.extend(re.findall(r'\bsound\s*=\s*"?([\w.-]+)', block))
        for filename in re.findall(r'\bfile\s*=\s*"([^"]+)"', block):
            relative = filename if filename.startswith("sound/") else "sound/" + filename
            original = source / relative
            if not original.is_file():
                raise ValueError(f"Missing economy sound {relative} referenced by {path}")
            outputs[relative] = original.read_bytes()
    assets = "\n\n".join(selected[name][1] for name in sorted(selected)) + "\n"
    # Keep the research overlay's inherited caps samples and effects visible.
    # Reusing its filenames would mask the registrations skipped above.
    outputs["sound/azir_owb_economy_soundeffects.asset"] = assets.encode("utf-8")


def private_art_bindings(outputs):
    """Keep the source artwork while isolating its registrations from the host UI."""
    from owb_economy_presentation import _extract_blocks
    names = {name for relative, raw in outputs.items() if relative.endswith(".gfx")
             for name, _ in _extract_blocks(raw.decode("utf-8-sig"))}
    mapping = {}
    for name in names:
        if name.startswith("GFX_idea_"):
            mapping[name] = "GFX_idea_owb_economy_" + name.removeprefix("GFX_idea_")
        elif name.startswith("GFX_"):
            mapping[name] = "GFX_owb_economy_" + name.removeprefix("GFX_")
        else:
            mapping[name] = "owb_economy_" + name
    # Rename registered identifiers, never a basename inside an asset path.
    pattern = re.compile(r"(?<![\w/\\.])(?:" + "|".join(map(re.escape, sorted(mapping, key=len, reverse=True))) + r")(?![\w/\\.])")
    for relative, raw in list(outputs.items()):
        if not relative.endswith((".txt", ".gui", ".gfx", ".yml")):
            continue
        text = raw.decode("utf-8-sig")
        if relative.startswith("common/ideas/"):
            text = re.sub(r"\bpicture\s*=\s*(\w+)",
                          lambda match: "picture = " + mapping.get("GFX_idea_" + match[1],
                                      "GFX_idea_" + match[1]).removeprefix("GFX_idea_"), text)
        text = re.sub(r"£(\w+)", lambda match: "£" + mapping.get("GFX_" + match[1],
                      "GFX_" + match[1]).removeprefix("GFX_"), text)
        outputs[relative] = pattern.sub(lambda match: mapping[match[0]], text).encode("utf-8-sig")
    return mapping


def reuse_baseline_modifiers(outputs, base):
    existing = {}
    folders = ("common/modifier_definitions", "common/dynamic_modifiers")
    for folder in folders:
        for path in (base / folder).glob("*.txt"):
            if path.relative_to(base).as_posix() in outputs:
                continue
            for item in assignments(read(path)):
                existing[folder, item.key] = [token[0] for token in script_tokens(item.value)]
    reused = []
    for relative, raw in list(outputs.items()):
        folder = Path(relative).parent.as_posix()
        if folder not in folders:
            continue
        text = raw.decode("utf-8-sig")
        edits = []
        for item in assignments(text):
            identity = (folder, item.key)
            if identity in existing:
                if [token[0] for token in script_tokens(item.value)] != existing[identity]:
                    raise ValueError(f"Economy modifier conflicts with research baseline: {item.key}")
                edits.append((item.start, item.end, f"# {item.key} is inherited unchanged from the research baseline."))
                reused.append(item.key)
        if edits:
            outputs[relative] = replace_spans(text, edits).encode("utf-8-sig")
    return reused


def inherit_coring_adapter(outputs, base):
    """Use the already verified coring closure, including its source-ID and tooltip repairs."""
    inherited = {}
    folders = ("common/scripted_triggers", "common/scripted_effects", "common/scripted_localisation")
    for folder in folders:
        for path in (base / folder).glob("owb_coring_*.txt"):
            for item in assignments(read(path)):
                if folder.endswith("scripted_localisation"):
                    if item.key != "defined_text":
                        continue
                    name = next((field.value.strip('"') for field in assignments(item.value[1:-1]) if field.key == "name"), None)
                else:
                    name = item.key
                if name:
                    inherited[folder, name] = path.name
    reused = []
    for relative, raw in list(outputs.items()):
        folder = Path(relative).parent.as_posix()
        if folder not in folders or relative == "common/scripted_effects/owb_runeterra_trade_centres.txt":
            continue
        text = raw.decode("utf-8-sig")
        edits = []
        for item in assignments(text):
            if folder.endswith("scripted_localisation"):
                if item.key != "defined_text":
                    continue
                name = next((field.value.strip('"') for field in assignments(item.value[1:-1]) if field.key == "name"), None)
            else:
                name = item.key
            if (folder, name) in inherited:
                edits.append((item.start, item.end, f"# {name} inherits the verified coring adapter."))
                reused.append(f"{folder}/{name}")
        if edits:
            outputs[relative] = replace_spans(text, edits).encode("utf-8-sig")
    return reused


def complete_runtime_localization(source, outputs, source_tags, catalogue):
    """Close display/meta-effect callbacks introduced by the runtime, not only GUI files."""
    index = {}
    for path in (source / "common/scripted_localisation").glob("*.txt"):
        text = read(path)
        for item in assignments(text):
            if item.key == "defined_text":
                name = next((field.value.strip('"') for field in assignments(item.value[1:-1]) if field.key == "name"), None)
                if name:
                    index[name] = (path, text[item.start:item.end])
    included = set()
    for relative, raw in outputs.items():
        if relative.startswith("common/scripted_localisation/"):
            for item in assignments(raw.decode("utf-8-sig")):
                if item.key == "defined_text":
                    included.update(field.value.strip('"') for field in assignments(item.value[1:-1]) if field.key == "name")
    additions = []
    while True:
        text = "\n".join(" ".join(match[0] for match in script_tokens(raw.decode("utf-8-sig")))
                         for key, raw in outputs.items() if key.endswith((".txt", ".gui", ".yml")))
        called = {name.rsplit(".", 1)[-1] for name in re.findall(r"\[([A-Za-z_][\w.:]*)\]", text)}
        missing = (called & index.keys()) - included
        if not missing:
            break
        blocks = []
        for name in sorted(missing):
            path, block = index[name]
            block = adapt_identity(block, source_tags, {"1": 52}, {}, set(), str(path))
            blocks.append(adapt_equipment(block, catalogue, {}))
            additions.append(name)
        relative = "common/scripted_localisation/azir_owb_economy_runtime_callbacks.txt"
        outputs[relative] = (outputs.get(relative, b"").decode("utf-8-sig") + "\n\n".join(blocks) + "\n").encode("utf-8-sig")
        included.update(missing)
    return additions


def economy_catalogue(base):
    """Follow the loaded infantry model when the host consolidates archetypes."""
    catalogue = json.loads((ROOT / "documentation/OWB Economy Research Aliases.json").read_text("utf-8"))
    equipment = catalogue["equipments"]
    model = equipment["infantry_equipment_1"]["target"]
    source = base / "common/units/equipment/owb_inf_infantry_eq.txt"
    records = assignments(read(source))
    models = next(item for item in records if item.key == "equipments")
    infantry = next(item for item in assignments(models.value[1:-1]) if item.key == model)
    archetype = next(item.value for item in assignments(infantry.value[1:-1]) if item.key == "archetype")
    if archetype not in {"infantry_equipment", "owb_infantry_equipment"}:
        raise ValueError(f"Unknown economy infantry archetype {archetype}")
    equipment["infantry_equipment"]["target"] = archetype
    return catalogue


def build(source=SOURCE, host=HOST, base=BASE):
    from owb_economy_presentation import build_presentation

    if not (base / "descriptor.mod").is_file():
        raise ValueError(f"Missing research baseline {base}")
    catalogue = economy_catalogue(base)
    outputs = {}
    build_map(outputs)
    layers = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", host, base)
    existing_tags = {item.key for layer in layers
                     for path in (layer / "common/country_tags").glob("*.txt")
                     for item in assignments(read(path))}
    if "OEV" in existing_tags:
        raise ValueError("The off-map OWB market producer tag OEV conflicts with the effective host")
    presentation = build_presentation(source, outputs, effective_layers=layers)
    if presentation.get("missing_source_files"):
        raise ValueError(f"Missing original economy presentation files: {presentation['missing_source_files']}")
    build_decisions(source, outputs)
    # Compile source UI/decision IDs before the runtime resolves their callbacks.
    tags = {item.key for path in (source / "common/country_tags").glob("*.txt") for item in assignments(read(path))}
    deviations = set()
    for relative, raw in list(outputs.items()):
        if not relative.endswith(".txt") or not relative.startswith("common/"):
            continue
        if relative == "common/scripted_effects/owb_runeterra_trade_centres.txt":
            continue  # These numbers are verified Runeterra state IDs.
        text = adapt_identity(raw.decode("utf-8-sig"), tags, {"1": 52}, {}, deviations, relative)
        text = re.sub(r"\b(has_completed_focus|has_focus_tree)\s*=\s*(\w+)",
                      lambda match: "has_country_flag = owb_coring_source_" +
                      ("focus_" if match[1] == "has_completed_focus" else "focus_tree_") + match[2], text)
        # Source-only debug state 30 must not target an unrelated Runeterra state.
        text = re.sub(r"\btargets\s*=\s*\{\s*30\s*\}", "targets = { }", text)
        outputs[relative] = fix_macro_booleans(adapt_equipment(text, catalogue, {})).encode("utf-8-sig")
    deviations.update(build_runtime(source, outputs, catalogue, states={1: 52},
                                    vendor_equipment=presentation["market_equipment_target_ids"], resources={
        key: key for key in ("water", "metal", "circuitry", "energy", "advanced")
    }))
    for size in ("", "medium/", "small/"):
        flag = source / f"gfx/flags/{size}USA.tga"
        if not flag.is_file():
            raise ValueError(f"Missing original off-map vendor flag: {flag}")
        outputs[f"gfx/flags/{size}OEV.tga"] = flag.read_bytes()
    vendor_labels = [re.sub(r"^(\s*)USA_", r"\1OEV_", line)
                     for line in read(source / "localisation/english/countries_l_english.yml").splitlines()
                     if re.match(r"\s*USA_\w+:\d+", line)]
    if not vendor_labels:
        raise ValueError("Missing original off-map vendor country labels")
    outputs["localisation/english/owb_economy_vendor_l_english.yml"] = (
        'l_english:\n' + '\n'.join(vendor_labels) +
        '\n OEV:0 "$OEV_elites$"\n OEV_DEF:0 "$OEV_elites_DEF$"\n OEV_ADJ:0 "$OEV_elites_ADJ$"\n').encode("utf-8-sig")
    # Runtime idea/event pictures must participate in the same asset closure.
    compiled_scripts = {key: raw for key, raw in outputs.items()
                        if key.endswith(".txt") and key.startswith(("common/", "events/"))}
    presentation = build_presentation(source, outputs, effective_layers=layers)
    outputs.update(compiled_scripts)
    if presentation.get("missing_source_files") or presentation.get("missing_textures"):
        raise ValueError(f"Incomplete economy presentation: {presentation}")
    outputs["common/scripted_localisation/owb_research_caps.txt"] = b"# Replaced by the complete OWB economy localization selectors.\n"
    runtime_localization = complete_runtime_localization(source, outputs, tags, catalogue)
    policies = build_policies(source, layers[:-1], outputs)
    outputs["localisation/english/owb_economy_host_labels_l_english.yml"] = (
        'l_english:\n owb_caps_military_pay:0 "$army_wages_laws$"\n').encode("utf-8-sig")
    inherited_coring = inherit_coring_adapter(outputs, base)
    reused_modifiers = reuse_baseline_modifiers(outputs, base)
    sound_assets(source, outputs, base, host)
    art_bindings = private_art_bindings(outputs)
    currencies = adapt_currencies(outputs, existing_tags)
    theme = apply_theme(outputs, layers)
    script = "\n".join(raw.decode("utf-8-sig", errors="replace") for key, raw in outputs.items()
                       if key.endswith(".txt"))
    tokens = sorted(set(re.findall(r"\bowb_coring_source_[A-Za-z0-9_]+\b", script)))
    outputs["common/synchronized_dynamic_tokens/zz_owb_economy_tokens.txt"] = (
        "# Source identity tokens used by the economy copy.\n" + "\n".join(tokens) + "\n").encode("utf-8")
    outputs["descriptor.mod"] = (f'name="{NAME}"\nversion="1"\n'
                                 'dependencies={ "Runeterra - Azir" }\n'
                                 'supported_version="1.20.*"\n').encode("utf-8")
    report = {
        "source": str(source), "research_baseline": str(base), "host": str(host),
        "scheduler_state": 52,
        "policy_modifiers": policies,
        "identity_adjustments": sorted(deviations),
        "presentation": presentation,
        "private_art_bindings": art_bindings,
        "inherited_identical_modifiers": reused_modifiers,
        "inherited_coring_adapter": inherited_coring,
        "runtime_localization_callbacks": runtime_localization,
        "runeterra_currencies": currencies,
        "runeterra_theme": theme,
        "native_acceptance": "pending observed gameplay and screenshots",
    }
    # Native script/UI parsers reject BOM tokens, including source markers moved
    # inside a file while dependencies are concatenated. Only localization needs
    # the UTF-8 marker; normalize all generated script text at the emission seam.
    for relative, raw in list(outputs.items()):
        if relative.endswith((".txt", ".gui", ".gfx", ".asset", ".lua", ".yml")):
            text = raw.decode("utf-8-sig", errors="surrogateescape").replace("\ufeff", "")
            encoding = "utf-8-sig" if relative.endswith(".yml") else "utf-8"
            outputs[relative] = text.encode(encoding, errors="surrogateescape")
    outputs["owb_economy_build_report.json"] = (json.dumps(report, indent=2, sort_keys=True) + "\n").encode("utf-8")
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--host", type=Path, default=HOST)
    parser.add_argument("--research-base", type=Path, default=BASE)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--register-preview", action="store_true")
    args = parser.parse_args()
    output = args.output.resolve()
    if output in {ROOT.resolve(), args.host.resolve(), args.source.resolve(), args.research_base.resolve()}:
        raise ValueError("Build the economy into its own overlay directory")
    outputs = build(args.source, args.host, args.research_base)
    old_manifest = output / "owb_economy_manifest.json"
    if not args.check and old_manifest.is_file():
        old_paths = json.loads(old_manifest.read_text("utf-8"))
        for relative in set(old_paths) - outputs.keys():
            target = output / relative
            if not target.resolve().is_relative_to(output):
                raise ValueError(f"Invalid prior generated path {relative}")
            if target.is_file():
                target.unlink()
    for relative, data in outputs.items():
        target = output / relative
        if not target.resolve().is_relative_to(output):
            raise ValueError(f"Invalid output path {relative}")
        if args.check:
            if not target.is_file() or target.read_bytes() != data:
                raise ValueError(f"Economy build differs at {target}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    hashes = {key: hashlib.sha256(data).hexdigest() for key, data in sorted(outputs.items())}
    manifest = (json.dumps(hashes, indent=2, sort_keys=True) + "\n").encode("utf-8")
    if args.check:
        if (output / "owb_economy_manifest.json").read_bytes() != manifest:
            raise ValueError("Economy manifest differs")
    else:
        (output / "owb_economy_manifest.json").write_bytes(manifest)
    if args.register_preview:
        if args.check:
            raise ValueError("Do not register while checking")
        descriptor = outputs["descriptor.mod"].decode() + f'path="{output.as_posix()}"\n'
        (args.host.parent / "azir_owb_economy_preview.mod").write_text(descriptor, encoding="utf-8")
    print(f"Verified {len(outputs)} isolated economy files.")


if __name__ == "__main__":
    main()
