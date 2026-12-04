"""Audit and fit Runeterra's scripted division templates to the OWB designer."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import re
import sys
from pathlib import Path

from import_owb_tech_levels import GAME, ROOT, SOURCE, WORKSHOP
from validate_hoi4_mod import matching_brace


PREVIEW = Path("E:/Local Repo/Runeterra-diagnostics/owb-creature-research-preview")
RUNETERRA = WORKSHOP / "3032467701"
QUARIOR = WORKSHOP / "3297129305"
QUOTED = r'"(?:\\.|[^"\\])*"'
TEMPLATES = re.compile(rf'{QUOTED}|\b(division_template|add_units_to_division_template|target_template)\s*=\s*\{{')
COMMENTS = re.compile(rf'{QUOTED}|#[^\r\n]*')
ENTRY = re.compile(rf'{QUOTED}|([\w:.@-]+)\s*=\s*({QUOTED}|\{{|[^\s{{}}]+)')
SECTIONS = ("regiments", "support", "regimental_support")
STOCK_COUNTRY_SCRIPTS = {
    "common/ai_templates/templates_GER.txt",
    "common/ai_templates/templates_ITA.txt",
    "common/ideas/british_raj_goe.txt",
    "common/on_actions/13_goe_on_actions.txt",
    "common/on_actions/16_taog_on_actions.txt",
    "common/raids/naval_commando_raids.txt",
    *(f"common/scripted_effects/{tag}_scripted_effects.txt"
      for tag in ("DEN", "INS", "JAP", "NOR", "ROM", "SIA", "SOV")),
}


@dataclass(frozen=True)
class Field:
    name: str
    value: str
    start: int
    end: int


def mask_comments(source):
    return COMMENTS.sub(lambda match: " " * len(match[0]) if match[0].startswith("#") else match[0], source)


def fields(source, start, end):
    while match := ENTRY.search(source, start, end):
        start = match.end()
        if match[1] is None:
            continue
        if match[2] == "{":
            closing = matching_brace(source, match.start(2))
            if closing is None or closing >= end:
                raise ValueError(f"unclosed {match[1]} block")
            yield Field(match[1], "{", start, closing)
            start = closing + 1
        else:
            yield Field(match[1], match[2], match.start(2), match.end(2))


def layered_files(*layers, folders):
    files = {}
    for layer in layers:
        descriptor = layer / "descriptor.mod"
        if descriptor.is_file():
            for replace in re.findall(r'replace_path\s*=\s*"([^"]+)"', descriptor.read_text("utf-8-sig")):
                prefix = replace.lower().rstrip("/") + "/"
                files = {key: value for key, value in files.items() if not key.startswith(prefix)}
        for folder in folders:
            for path in (layer / folder).rglob("*.txt"):
                if not path.is_file():
                    continue
                relative = path.relative_to(layer)
                files[relative.as_posix().lower()] = (layer, relative, path)
    return files.values()


def groups(layers):
    result = {}
    for _, _, path in layered_files(*layers, folders=("common/units",)):
        if path.parent.name != "units":
            continue
        source = mask_comments(read(path)[0])
        for wrapper in fields(source, 0, len(source)):
            if wrapper.name == "sub_units" and wrapper.value == "{":
                for unit in fields(source, wrapper.start, wrapper.end):
                    if unit.value == "{":
                        for entry in fields(source, unit.start, unit.end):
                            if entry.name == "group":
                                result[unit.name] = entry.value
                                break
    return result


def read(path):
    data = path.read_bytes()
    try:
        return data.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return data.decode("cp1252"), "cp1252"


def dimensions(layers):
    source = (SOURCE / "common/defines/01_defines.lua").read_text("utf-8-sig")
    keys = r"(?:MAX_(?:DIVISION_BRIGADE|DIVISION_SUPPORT|REGIMENTAL_SUPPORT|HQ_BATTALION|HQ_SUPPORT|HQ_REGIMENTAL_SUPPORT)_(?:WIDTH|HEIGHT)|MIN_DIVISION_BRIGADE_HEIGHT)"
    assignment = re.compile(rf"(?m)^\s*NDefines\.NMilitary\.({keys})\s*=\s*(\d+)\b")
    expected = dict(assignment.findall(source))
    if len(expected) != 13:
        raise ValueError("Check the installed OWB division designer dimensions")
    files = {}
    for layer in layers:
        files.update({p.name.lower(): p for p in (layer / "common/defines").glob("*.lua")})
    effective = {}
    for name in sorted(files):
        effective.update(assignment.findall(read(files[name])[0]))
    for key, value in expected.items():
        if effective.get(key) != value:
            raise ValueError(f"{key}: expected OWB value {value}, found {effective.get(key)}")
    limits = {}
    for hq in (False, True):
        labels = ("HQ_BATTALION", "HQ_SUPPORT", "HQ_REGIMENTAL_SUPPORT") if hq else (
            "DIVISION_BRIGADE", "DIVISION_SUPPORT", "REGIMENTAL_SUPPORT")
        for section, label in zip(SECTIONS, labels):
            limits[hq, section] = tuple(
                int(re.search(rf"\bMAX_{label}_{axis}\s*=\s*(\d+)", source)[1])
                for axis in ("WIDTH", "HEIGHT"))
    return limits


def pack(entries, unit_groups, section, width, height):
    positions = [position for _, position in entries]
    known_groups = {unit: unit_groups.get(unit) for unit, _ in entries}
    columns = defaultdict(set)
    if section == "regiments":
        for unit, (x, _) in entries:
            columns[x].add(known_groups[unit])
    valid = (len(set(positions)) == len(positions) and
             all(0 <= x < width and 0 <= y < height for x, y in positions))
    if valid and not any(len(column) > 1 for column in columns.values()):
        return positions
    if not height or not width:
        raise ValueError(f"{section} contains {len(entries)} entries with no OWB slots")
    if section != "regiments":
        if len(entries) > width * height:
            raise ValueError(f"{len(entries)} {section} entries exceed {width * height} slots")
        free = ((x, y) for x in range(width) for y in range(height) if (x, y) not in positions)
        return [(x, y) if 0 <= x < width and 0 <= y < height else next(free) for x, y in positions]
    unknown = {unit for unit in known_groups if known_groups[unit] is None}
    if unknown:
        raise ValueError(f"unresolved battalion groups {', '.join(sorted(unknown))}")
    by_group = defaultdict(list)
    for index in sorted(range(len(entries)), key=positions.__getitem__):
        by_group[known_groups[entries[index][0]]].append(index)
    group_counts = {group: len(indices) for group, indices in by_group.items()}
    needed = sum((count + height - 1) // height for count in group_counts.values())
    if needed > width:
        raise ValueError(f"{len(entries)} battalions {group_counts} require {needed} columns of {height} (OWB allows {width})")
    if not any(len(column) > 1 for column in columns.values()):
        # Keep valid placements where the available rows and compatible columns suffice.
        used = {(x, y) for x, y in positions if 0 <= x < width and 0 <= y < height}
        owners = {x: next(iter(columns[x])) for x, _ in used}
        preserved = positions.copy()
        for index, (unit, position) in enumerate(entries):
            if position in used:
                continue
            group = known_groups[unit]
            free = ((x, y) for x in range(width) for y in range(height)
                    if owners.get(x, group) == group and (x, y) not in used)
            slot = next(free, None)
            if slot is None:
                break
            preserved[index] = slot
            used.add(slot)
            owners[slot[0]] = group
        else:
            return preserved
    result = positions.copy()
    offset = 0
    for indices in by_group.values():
        for index, entry in enumerate(indices):
            result[entry] = (offset + index // height, index % height)
        offset += (len(indices) + height - 1) // height
    return result


def audit(source, unit_groups, limits, check_ai=False):
    clean = mask_comments(source)
    results, conflicts, replacements = [], [], []
    checked = Counter()
    for match in TEMPLATES.finditer(clean):
        # The first alternative consumes quoted commands without treating them as script.
        kind = match[1]
        if kind is None or (kind == "target_template" and not check_ai):
            continue
        checked[kind] += 1
        start = match.end()
        line = clean.count("\n", 0, match.start()) + 1
        closing = matching_brace(clean, start - 1)
        if closing is None:
            conflicts.append((line, kind, "unclosed template"))
            continue
        direct = list(fields(clean, start, closing))
        name = next((field.value for field in direct if field.name in ("name", "template_name", "localization_key")), kind)
        hq = any(field.name == "is_army_hq" and field.value == "yes" for field in direct)
        edits = []
        for field in direct:
            if field.name not in SECTIONS or field.value != "{":
                continue
            entries = list(fields(clean, field.start, field.end))
            width, height = limits[hq, field.name]
            try:
                if kind == "target_template":
                    counts = Counter()
                    for entry in entries:
                        group = unit_groups[entry.name] if field.name == "regiments" else field.name
                        counts[group] += int(entry.value)
                    if counts and (not height or sum((count + height - 1) // height for count in counts.values()) > width):
                        raise ValueError(f"AI {field.name} target {dict(counts)} exceeds {width}x{height}")
                    continue
                if kind == "add_units_to_division_template":
                    cols = Counter(int(entry.value) for entry in entries)
                    if any(not 0 <= col < width or count > height for col, count in cols.items()):
                        raise ValueError(f"{field.name} additions {dict(cols)} exceed {width}x{height}")
                    continue
                slots = []
                spans = []
                for entry in entries:
                    coords = {part.name: part for part in fields(clean, entry.start, entry.end)}
                    x, y = coords["x"], coords["y"]
                    slots.append((entry.name, (int(x.value), int(y.value))))
                    spans.append((x, y))
                if len({position for _, position in slots}) != len(slots):
                    raise ValueError(f"{field.name} has duplicate coordinates")
                for (unit, before), after, coord_fields in zip(slots, pack(slots, unit_groups, field.name, width, height), spans):
                    for original, new, coordinate in zip(before, after, coord_fields):
                        if original != new:
                            edits.append((coordinate.start, coordinate.end, str(new)))
            except (ValueError, KeyError) as error:
                conflicts.append((line, name, str(error)))
        if edits:
            results.append((line, name))
            replacements.extend(edits)
    for start, end, value in sorted(replacements, reverse=True):
        source = source[:start] + value + source[end:]
    return source, results, conflicts, checked


def main():
    sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Write safe coordinate changes to Azir or its preview")
    parser.add_argument("--ai", action="store_true", help="Also audit reachable AI template targets")
    parser.add_argument("--include-stock", action="store_true", help="Also audit stock HOI4 formations without writing changes")
    args = parser.parse_args()
    if args.include_stock and args.apply:
        parser.error("--include-stock is for diagnostics only")
    base = (GAME, RUNETERRA, QUARIOR, ROOT)
    layers = (*base, PREVIEW)
    limits = dimensions(base)
    if PREVIEW.is_dir():
        dimensions(layers)
    folders = ("history", "common", "events")
    host_groups = groups(base)
    preview_groups = groups(layers)
    changes, conflicts = [], []
    by_layer = Counter()
    checked = Counter()
    regular = layered_files(*base, folders=folders)
    preview = (item for item in layered_files(*layers, folders=folders) if item[0] == PREVIEW)
    for layer, relative, path in (*regular, *preview):
        if not args.include_stock and (layer == GAME or relative.as_posix() in STOCK_COUNTRY_SCRIPTS):
            continue
        source, encoding = read(path)
        if "division_template" not in source and (not args.ai or "target_template" not in source):
            continue
        result, fitted, issues, inspected = audit(
            source, preview_groups if layer == PREVIEW else host_groups, limits, args.ai)
        checked.update(inspected)
        for line, name, reason in issues:
            conflicts.append((layer.name, relative, line, name, reason))
        if fitted:
            changes.append((layer, relative, path, source.encode(encoding), result.encode(encoding)))
            by_layer[layer.name] += len(fitted)
            for line, name in fitted:
                print(f"FIT {layer.name}/{relative}:{line} {name}")
    for layer, relative, line, name, reason in conflicts:
        print(f"BLOCKED {layer}/{relative}:{line} {name}: {reason}")
    ai_count = f", and {checked['target_template']} AI targets" if args.ai else ""
    print(f"Checked {checked['division_template']} templates, "
          f"{checked['add_units_to_division_template']} template additions{ai_count}.")
    print(f"{sum(by_layer.values())} templates in {len(changes)} files need coordinate changes. "
          f"{len(conflicts)} require review.")
    if by_layer:
        print(f"Templates to fit by source: {dict(by_layer)}.")
    if args.apply and not conflicts:
        for layer, relative, path, original, result in changes:
            destination = (PREVIEW if layer == PREVIEW else ROOT) / relative
            if path.read_bytes() != original or (destination != path and destination.exists()):
                raise ValueError(f"Source or destination changed while checking {path}")
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(result)
    return bool(conflicts or (changes and not args.apply))


if __name__ == "__main__":
    raise SystemExit(main())
