"""Build a closed OWB caps and node presentation slice from a frozen source."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Mapping


GUI_FILES = tuple(f"interface/{name}" for name in (
    "caps_information_gui.gui", "caps_market_gui.gui", "caps_ledger.gui",
    "caps_scripted_diplo_gui.gui", "nodes_mapmode_gui.gui", "state_node_view.gui",
    "node_route_ledger.gui", "node_global_map.gui", "caps_alerts_popups.gui"))
SCRIPT_FILES = tuple(f"common/scripted_guis/{name}" for name in (
    "_caps_info_guis.txt", "_caps_scripted_diplo_action_scripted_guis.txt",
    "_node_mapview_gui.txt", "_node_state_view_gui.txt", "__trade_ledger_gui.txt",
    "_organization_market_gui.txt", "caps_ledger_scripted_gui.txt"))
SCRIPT_LOC_FILES = tuple(f"common/scripted_localisation/{name}" for name in (
    "_caps_scripted_localization.txt", "caps_ledger_scripted_localisation.txt",
    "_nodes_scripted_localization.txt", "_organization_scripted_localization.txt",
    "node_map_mode_scripted_localisation.txt", "caps_raider_decisions_scripted_localization.txt"))
LOC_FILES = tuple(f"localisation/english/{name}" for name in (
    "caps_l_english.yml", "caps_scripted_diplo_l_english.yml", "organization_l_english.yml",
    "trade_ledger_l_english.yml", "trade_nodes_l_english.yml", "zzz_fallout_mapmodes_l_english.yml"))
OTHER_FILES = ("common/map_modes/nodes_mapmodes.txt",
               "common/scripted_diplomatic_actions/caps_scripted_diplomatic_actions.txt")
BASE_FILES = GUI_FILES + SCRIPT_FILES + SCRIPT_LOC_FILES + LOC_FILES + OTHER_FILES
DORMANT_GFX_LOCALIZATION = {
    "GFX_market_gun_runner", "GFX_market_motorized_runner", "GFX_market_slave_runner",
}
KNOWN_SOURCE_MISSING_IDEAS = {
    "GFX_idea_disjointed_government": ("common/ideas/caps_ideas.txt", "disjointed_government", 2),
    "GFX_idea_gov_idea_caps": ("common/ideas/gov_economic.txt", "gov_idea_caps", 1),
}


def _destination(rel: str) -> str:
    p = Path(rel)
    return (p.parent / f"azir_owb_economy_{p.name.lstrip('_')}").as_posix()


def _decode(data: bytes) -> str:
    return data.decode("utf-8-sig")


def _extract_blocks(text: str) -> list[tuple[str, str]]:
    """Return direct children of spriteTypes, using direct name fields only."""
    token_re = re.compile(r'(?P<comment>\#[^\n]*)|(?P<quoted>"(?:\\.|[^"\\])*"?)|(?P<word>[A-Za-z_][\w.-]*)|(?P<symbol>[{}=])')
    stream = [m for m in token_re.finditer(text) if m.lastgroup != "comment"]
    def value_end(index: int) -> int:
        if stream[index].group() != "{":
            return index + 1
        depth, j = 1, index + 1
        while j < len(stream) and depth:
            depth += (stream[j].group() == "{") - (stream[j].group() == "}")
            j += 1
        if depth:
            raise ValueError("Unclosed GFX block")
        return j
    root = None
    for i in range(len(stream) - 2):
        if stream[i].group() == "spriteTypes" and stream[i + 1].group() == "=" and stream[i + 2].group() == "{":
            root = i + 2
            break
    if root is None:
        return []
    out, i = [], root + 1
    while i < len(stream) and stream[i].group() != "}":
        if i + 2 >= len(stream) or stream[i + 1].group() != "=":
            i += 1
            continue
        end = value_end(i + 2)
        block_start, block_end = stream[i].start(), stream[end - 1].end()
        block = text[block_start:block_end]
        if stream[i + 2].group() == "{":
            j = i + 3
            while j + 2 < end - 1:
                if stream[j].group() == "name" and stream[j + 1].group() == "=":
                    name = stream[j + 2].group().strip('"')
                    if name:
                        out.append((name, block))
                        break
                if stream[j + 1].group() == "=":
                    j = value_end(j + 2)
                else:
                    j += 1
        i = end
    return out


def _references(data: bytes) -> set[str]:
    return set(re.findall(r"\bGFX_[A-Za-z0-9_]+", _without_comments(_decode(data))))


def _without_comments(text: str) -> str:
    cleaned = []
    quoted = escaped = comment = False
    for char in text:
        if comment:
            if char == "\n":
                comment = False
                cleaned.append(char)
            continue
        if quoted:
            cleaned.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
            continue
        if char == '"':
            quoted = True
            cleaned.append(char)
        elif char == "#":
            comment = True
        else:
            cleaned.append(char)
    return "".join(cleaned)


def _defined_text_blocks(text: str) -> list[tuple[str, str]]:
    """Return direct named defined_text blocks, preserving source text exactly."""
    token_re = re.compile(r'(?P<comment>\#[^\n]*)|(?P<quoted>"(?:\\.|[^"\\])*"?)|(?P<word>[A-Za-z_][\w.-]*)|(?P<symbol>[{}=])')
    stream = [m for m in token_re.finditer(text) if m.lastgroup != "comment"]
    out = []
    for i in range(len(stream) - 2):
        if stream[i].group() != "defined_text" or stream[i + 1].group() != "=" or stream[i + 2].group() != "{":
            continue
        depth, j = 1, i + 3
        while j < len(stream) and depth:
            depth += (stream[j].group() == "{") - (stream[j].group() == "}")
            j += 1
        if depth:
            raise ValueError("Unclosed defined_text block")
        end_index = j
        name = None
        k = i + 3
        while k + 1 < end_index - 1:
            if stream[k].group() == "name" and stream[k + 1].group() == "=":
                name = stream[k + 2].group().strip('"')
                break
            if stream[k + 1].group() == "=":
                value = k + 2
                if stream[value].group() == "{":
                    nested = 1
                    value += 1
                    while value < end_index - 1 and nested:
                        nested += (stream[value].group() == "{") - (stream[value].group() == "}")
                        value += 1
                else:
                    value += 1
                k = value
            else:
                k += 1
        if name:
            out.append((name, text[stream[i].start():stream[end_index - 1].end()]))
    return out


def _function_references(text: str, known: set[str]) -> set[str]:
    # Source comments often retain old ledger strings; they are not live UI calls.
    text = _without_comments(text)
    refs = set()
    for match in re.finditer(r"\[([A-Za-z0-9_.]+)", text):
        candidate = match.group(1).rsplit(".", 1)[-1]
        if candidate in known:
            refs.add(candidate)
    return refs


def _rewrite_aliases(data: bytes, root: Path) -> tuple[bytes, list[str], list[str]]:
    """Prefix only Key1 values that form known source equipment IDs with Key2."""
    aliases_path = Path(__file__).resolve().parents[1] / "documentation" / "OWB Economy Research Aliases.json"
    if not aliases_path.exists():
        aliases_path = root.parent / "documentation" / "OWB Economy Research Aliases.json"
    aliases = json.loads(aliases_path.read_text(encoding="utf-8"))
    equipment_ids = aliases.get("equipments", {})
    text = _decode(data)
    key1 = re.compile(r'(?m)^(\s*([A-Za-z0-9_]+Key1):0\s+")([^"]*)(")')
    key2 = re.compile(r'(?m)^\s*([A-Za-z0-9_]+Key2):0\s+"([^"]*)"')
    pairs = {m.group(1)[:-4]: m.group(2) for m in key2.finditer(text)}
    changed = []
    targets = []
    def sub(m: re.Match[str]) -> str:
        base, value = m.group(2)[:-4], m.group(3)
        suffix = pairs.get(base)
        if suffix is None or value + suffix not in equipment_ids:
            return m.group(0)
        target = equipment_ids[value + suffix].get("target", value + suffix)
        if not target.endswith(suffix):
            return m.group(0)
        new = target[:-len(suffix)]
        changed.append(f"{base}: {value}{suffix} -> {new}{suffix}")
        targets.append(target)
        return m.group(1) + new + m.group(4)
    text = key1.sub(sub, text)
    return text.encode("utf-8-sig"), changed, targets


DEFAULT_EFFECTIVE_LAYERS = (
    Path(r"E:\SteamLibrary\steamapps\common\Hearts of Iron IV"),
    Path(r"E:\SteamLibrary\steamapps\workshop\content\394360\3032467701"),
    Path(r"E:\SteamLibrary\steamapps\workshop\content\394360\3297129305"),
    Path(r"C:\Users\stena\Documents\Paradox Interactive\Hearts of Iron IV\mod\Azir"),
    Path(r"E:\Local Repo\Runeterra-diagnostics\owb-creature-research-preview"),
)


def build_presentation(source: Path, outputs: dict[str, bytes], *,
                        effective_layers: tuple[Path, ...] = DEFAULT_EFFECTIVE_LAYERS) -> dict[str, object]:
    """Add namespaced source GUIs, localization, GFX bindings, and texture assets."""
    source = Path(source)
    selected: dict[str, bytes] = {}
    missing = []
    aliases_changed: list[str] = []
    market_target_ids: set[str] = set()
    for rel in BASE_FILES:
        path = source / rel
        if not path.is_file():
            missing.append(rel)
            continue
        data = path.read_bytes()
        if rel.endswith("organization_l_english.yml"):
            data, changes, targets = _rewrite_aliases(data, source)
            aliases_changed.extend(changes)
            market_target_ids.update(targets)
        selected[_destination(rel)] = data

    # Resolve every source-defined localization-function call reachable from the
    # selected GUI, scripted GUI, and shipped labels. Functions in files already
    # included above need no duplicate copy; missing blocks are emitted narrowly.
    function_catalog: dict[str, tuple[str, str]] = {}
    for path in sorted((source / "common/scripted_localisation").glob("*.txt")):
        for name, block in _defined_text_blocks(_decode(path.read_bytes())):
            function_catalog[name] = (path.relative_to(source).as_posix(), block)
    known_functions = set(function_catalog)
    included_function_files = set(SCRIPT_LOC_FILES)
    included_functions = set()
    for rel in included_function_files:
        path = source / rel
        if path.is_file():
            included_functions.update(name for name, _ in _defined_text_blocks(_decode(path.read_bytes())))
    active_texts = [_decode(data) for rel, data in selected.items()
                    if rel.endswith((".gui", ".txt", ".yml"))]
    pending_functions = set().union(*(_function_references(text, known_functions) for text in active_texts))
    checked_functions: set[str] = set()
    imported_functions: dict[str, list[str]] = {}
    while pending_functions:
        name = min(pending_functions)
        pending_functions.remove(name)
        if name in checked_functions:
            continue
        checked_functions.add(name)
        relative, block = function_catalog[name]
        if name not in included_functions:
            destination = _destination(relative)
            existing = selected.get(destination, b"")
            prefix = existing if not existing or existing.endswith(b"\n") else existing + b"\n"
            encoded = block.encode("utf-8-sig") if not existing else block.encode("utf-8")
            selected[destination] = prefix + encoded + b"\n"
            included_functions.add(name)
            imported_functions.setdefault(relative, []).append(name)
        pending_functions.update(_function_references(block, known_functions) - checked_functions)

    gfx_refs: set[str] = set()
    idea_pictures: set[str] = set()
    for rel, data in selected.items():
        gfx_refs.update(_references(data))
        # Some GUI files declare a sprite inline, without a companion .gfx entry.
        gfx_refs.update(re.findall(r'(?m)\bname\s*=\s*(GFX_[A-Za-z0-9_]+)', _decode(data)))
        if rel.endswith(".yml"):
            for icon in re.findall(r"£([A-Za-z0-9_]+)", _decode(data)):
                if not icon.startswith("GFX_"):
                    gfx_refs.add("GFX_" + icon)
    # Runtime output can add idea/event images after the first presentation pass.
    for rel, data in outputs.items():
        if rel.endswith((".gui", ".txt", ".yml", ".gfx")):
            text = _without_comments(_decode(data))
            gfx_refs.update(_references(data))
            gfx_refs.update(re.findall(r'(?m)\bname\s*=\s*(GFX_[A-Za-z0-9_]+)', text))
            if rel.startswith("common/ideas/"):
                for name in re.findall(r'(?m)^\s*picture\s*=\s*([A-Za-z0-9_]+)', text):
                    if not name.startswith("GFX_"):
                        idea_pictures.add(name)
                        gfx_refs.add("GFX_idea_" + name)

    # Keep only source registrations actually referenced by this slice. Preserve each
    # source file's declaration order and original blocks.
    gfx_files = sorted((source / "interface").glob("**/*.gfx"))
    found: dict[str, list[tuple[str, str]]] = {}
    sprite_to_file: dict[str, Path] = {}
    for gfx in gfx_files:
        blocks = _extract_blocks(_decode(gfx.read_bytes()))
        found[gfx.relative_to(source).as_posix()] = blocks
        for name, _ in blocks:
            sprite_to_file.setdefault(name, gfx)
    # Fonts used directly by the selected GUI trees/localization are source-owned too.
    font_refs = set()
    for data in selected.values():
        font_refs.update(re.findall(r'(?mi)\b(?:button)?font\s*=\s*"([^"]+)"', _decode(data)))
    fonts = {name for name in font_refs if name in sprite_to_file and
             any(block.lstrip().startswith("bitmapfont") for n, block in found[sprite_to_file[name].relative_to(source).as_posix()] if n == name)}
    required = {name for name in gfx_refs if name in sprite_to_file}
    required.update(fonts)
    gfx_outputs: dict[str, list[str]] = {}
    texture_paths: set[str] = set()
    for source_rel, blocks in found.items():
        kept = [(name, block) for name, block in blocks if name in required]
        if not kept:
            continue
        text = "spriteTypes = {\n" + "\n".join(block for _, block in kept) + "\n}\n"
        outrel = _destination(source_rel)
        selected[outrel] = text.encode("utf-8-sig")
        gfx_outputs[outrel] = [name for name, _ in kept]
        for _, block in kept:
            texture_paths.update(path for path in re.findall(r'"(gfx/[^"\n]+)"', block)
                                 if Path(path).suffix.lower() not in {".lua", ".gui", ".gfx"})

    # HOI's idea picture convention resolves GFX_idea_<picture> against the
    # corresponding picture texture. Preserve a source-owned picture where it
    # exists and generate only its matching private sprite registration.
    generated_idea_bindings = []
    generated_idea_assets: dict[str, str] = {}
    source_idea_picture_missing_candidates: dict[str, str] = {}
    for picture in sorted(idea_pictures):
        selector = "GFX_idea_" + picture
        if selector in sprite_to_file:
            continue
        asset = source / "gfx/interface/ideas" / (picture + ".dds")
        if not asset.is_file():
            source_idea_picture_missing_candidates[selector] = asset.relative_to(source).as_posix()
            continue
        raw = asset.read_bytes()
        rel = asset.relative_to(source).as_posix()
        newrel = (Path("gfx/interface/owb_economy") / Path(rel).relative_to("gfx")).as_posix()
        selected[newrel] = raw
        generated_idea_bindings.append(selector)
        generated_idea_assets[selector] = rel
    if generated_idea_bindings:
        entries = []
        for picture in sorted(idea_pictures):
            selector = "GFX_idea_" + picture
            if selector not in generated_idea_bindings:
                continue
            source_rel = f"gfx/interface/ideas/{picture}.dds"
            texture = (Path("gfx/interface/owb_economy") / Path(source_rel).relative_to("gfx")).as_posix()
            entries.append(f'\tspriteType = {{\n\t\tname = "{selector}"\n\t\ttexturefile = "{texture}"\n\t}}')
        outrel = "interface/azir_owb_economy_idea_picture_bindings.gfx"
        selected[outrel] = ("spriteTypes = {\n" + "\n".join(entries) + "\n}\n").encode("utf-8-sig")
        gfx_outputs[outrel] = generated_idea_bindings

    # Source texture/font paths are moved below a private directory. Repoint paths in
    # copied GFX text; byte-identical assets already supplied by another slice are reused.
    asset_rewrites: dict[str, str] = {}
    asset_missing = []
    inherited_assets: dict[str, str] = {}
    for old in sorted(texture_paths):
        normalized = old.replace("\\", "/").replace("//", "/")
        exact = source / normalized
        if exact.is_file():
            assets = [exact]
        elif Path(normalized).suffix:
            assets = []
        else:
            assets = [Path(str(exact) + ext) for ext in (".dds", ".fnt", ".tga", ".png")]
            assets = [p for p in assets if p.is_file()]
        if not assets:
            extensions = (Path(normalized).suffix,) if Path(normalized).suffix else (".dds", ".fnt", ".tga", ".png")
            inherited = None
            for layer in effective_layers:
                for ext in extensions:
                    candidate = Path(layer) / (normalized if Path(normalized).suffix else normalized + ext)
                    if candidate.is_file():
                        inherited = f"{layer}:{candidate.relative_to(layer).as_posix()}"
                        break
                if inherited:
                    break
            if inherited:
                inherited_assets[old] = inherited
            else:
                asset_missing.append(old)
            continue
        mapped = []
        for asset in assets:
            raw = asset.read_bytes()
            digest = hashlib.sha256(raw).digest()
            reused = next((k for k, v in outputs.items() if hashlib.sha256(v).digest() == digest), None)
            if reused:
                newrel = re.sub(r"\\", "/", reused)
            else:
                rel = asset.relative_to(source).as_posix()
                newrel = (Path("gfx/interface/owb_economy") / Path(rel).relative_to("gfx")).as_posix()
                selected[newrel] = raw
            mapped.append(newrel)
        # An extensionless font declaration addresses a shared .dds/.fnt basename.
        # Textures with explicit extensions retain that extension in their GFX path.
        asset_rewrites[old] = mapped[0] if Path(normalized).suffix else re.sub(r"\.(dds|fnt|tga|png)$", "", mapped[0], flags=re.I)
    for rel, data in list(selected.items()):
        if rel.endswith(".gfx"):
            txt = _decode(data)
            for old, new in asset_rewrites.items():
                txt = txt.replace(f'"{old}"', f'"{new}"')
            selected[rel] = txt.encode("utf-8-sig")

    outputs.update(selected)
    inherited_gfx: dict[str, str] = {}
    for layer in effective_layers:
        interface = Path(layer) / "interface"
        if not interface.is_dir():
            continue
        for gfx in interface.glob("**/*.gfx"):
            try:
                names = {name for name, _ in _extract_blocks(_decode(gfx.read_bytes()))}
            except (OSError, UnicodeError, ValueError):
                continue
            for name in names & gfx_refs:
                inherited_gfx.setdefault(name, str(gfx))
    # GFX_transparent_bg is a GUI widget name, not a sprite field. The market
    # selectors are returned only by an uncalled source scripted-localization helper.
    gfx_refs.discard("GFX_transparent_bg")
    dormant_gfx = sorted(gfx_refs & DORMANT_GFX_LOCALIZATION)
    unresolved_candidates = gfx_refs - set(sprite_to_file) - set(inherited_gfx) - \
        DORMANT_GFX_LOCALIZATION - set(generated_idea_bindings)
    known_source_missing_gfx = {}
    known_source_missing_gfx_caller_mismatches = {}
    for selector, (relative, picture, expected_count) in KNOWN_SOURCE_MISSING_IDEAS.items():
        caller = source / relative
        caller_text = _without_comments(_decode(caller.read_bytes())) if caller.is_file() else ""
        matches = list(re.finditer(r'(?m)^\s*picture\s*=\s*' + re.escape(picture) + r'\s*$', caller_text))
        lines = [caller_text.count("\n", 0, match.start()) + 1 for match in matches]
        texture_rel = f"gfx/interface/ideas/{picture}.dds"
        physical_exists = any((Path(layer) / texture_rel).is_file()
                              for layer in (source, *effective_layers))
        if selector in unresolved_candidates and len(matches) == expected_count and not physical_exists:
            known_source_missing_gfx[selector] = {
                "caller": relative, "picture": picture, "lines": lines,
                "missing_texture": texture_rel,
                "evidence": "No binding in source or effective game/workshop/host/research layers; no matching DDS in those layers.",
            }
        elif selector in unresolved_candidates:
            known_source_missing_gfx_caller_mismatches[selector] = {
                "caller": relative, "picture": picture, "expected_count": expected_count,
                "actual_lines": lines, "physical_texture_exists": physical_exists,
            }
    if known_source_missing_gfx_caller_mismatches:
        raise ValueError(f"Known source-missing GFX exception no longer matches its caller: {known_source_missing_gfx_caller_mismatches}")
    unresolved = sorted(unresolved_candidates - set(known_source_missing_gfx))
    known_equipment = set()
    for layer in effective_layers:
        equipment_dir = Path(layer) / "common/units/equipment"
        if not equipment_dir.is_dir():
            continue
        for path in equipment_dir.glob("**/*.txt"):
            try:
                known_equipment.update(re.findall(r'(?m)^\s*([A-Za-z0-9_]+)\s*=\s*\{', path.read_text(encoding="utf-8-sig", errors="ignore")))
            except OSError:
                pass
    missing_market_targets = sorted(market_target_ids - known_equipment)
    missing_idea_picture_assets = {
        selector: path for selector, path in source_idea_picture_missing_candidates.items()
        if selector in unresolved or selector in known_source_missing_gfx
    }
    return {"files": len(selected), "missing_source_files": missing,
            "missing_textures": asset_missing, "inherited_textures": inherited_assets, "source_gfx_bindings": gfx_outputs,
            "inherited_gfx_bindings": inherited_gfx, "dormant_scripted_localisation_gfx": dormant_gfx,
            "external_gfx_references": unresolved,
            "generated_idea_picture_bindings": generated_idea_bindings,
            "generated_idea_picture_assets": generated_idea_assets,
            "missing_idea_picture_assets": missing_idea_picture_assets,
            "known_source_missing_gfx": known_source_missing_gfx,
            "known_source_missing_gfx_caller_mismatches": known_source_missing_gfx_caller_mismatches,
            "market_equipment_target_ids": sorted(market_target_ids),
            "missing_market_equipment_target_ids": missing_market_targets,
            "source_localisation_functions_reached": sorted(checked_functions),
            "imported_localisation_function_blocks": imported_functions,
            "aliased_market_equipment_keys": aliases_changed,
            "topbar_hook": "caps_topbar_container via common/scripted_guis/caps_ledger_scripted_gui.txt"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(r"E:\Local Repo\Runeterra-diagnostics\OWB-5.1.13-baseline"))
    args = parser.parse_args()
    outputs: dict[str, bytes] = {}
    report = build_presentation(args.source, outputs)
    print(json.dumps(report, indent=2))
    return int(bool(report["missing_source_files"] or report["missing_market_equipment_target_ids"]))


if __name__ == "__main__":
    raise SystemExit(main())
