"""Add OWB's money modifiers to existing host policies without replacing their other effects."""
from pathlib import Path
import re

from owb_economy_runtime import assignments, read, replace_spans


def ideas(text, groups=None):
    for root in assignments(text):
        if root.key != "ideas" or not root.value.startswith("{"):
            continue
        root_offset = root.value_start + 1
        for group in assignments(root.value[1:-1]):
            if not group.value.startswith("{"):
                continue
            if groups is not None and group.key not in groups:
                continue
            offset = root_offset + group.value_start + 1
            for item in assignments(group.value[1:-1]):
                if item.value.startswith("{"):
                    yield item.key, offset + item.value_start, item.value


def money_fields(body):
    fields = {}
    for modifier in assignments(body[1:-1]):
        if modifier.key == "modifier" and modifier.value.startswith("{"):
            fields.update((field.key, field.value) for field in assignments(modifier.value[1:-1])
                          if field.key.startswith(("caps_", "evolution_")))
    return fields


def build_policies(source: Path, layers, outputs):
    original = read(source / "common/ideas/gov_economic.txt")
    constants = {item.key: item.value for item in assignments(original) if item.key.startswith("@")}
    source_fields = {key: money_fields(body) for key, _, body in ideas(original, {"economy", "trade_laws"})}
    source_fields = {key: fields for key, fields in source_fields.items() if fields}
    candidate = re.compile(r"(?m)^\s*(?:" + "|".join(map(re.escape, source_fields)) + r")\s*=\s*\{")
    effective = {}
    for layer in layers:
        for path in sorted((layer / "common/ideas").glob("*.txt")):
            effective[path.name.lower()] = path
    installed = {}
    for path in effective.values():
        text = read(path)
        if not candidate.search(text):
            continue
        edits = []
        for key, body_offset, body in ideas(text):
            wanted = source_fields.get(key)
            if not wanted:
                continue
            if key in installed:
                raise ValueError(f"Ambiguous host money policy {key}: {installed[key]} and {path}")
            installed[key] = str(path)
            modifiers = [item for item in assignments(body[1:-1]) if item.key == "modifier"]
            if len(modifiers) != 1:
                raise ValueError(f"Expected one host policy modifier block for {key}")
            modifier = modifiers[0]
            inner_offset = body_offset + 1 + modifier.value_start + 1
            existing = {item.key: item for item in assignments(modifier.value[1:-1])}
            added = []
            for field, raw_value in wanted.items():
                value = re.sub(r"@\w+", lambda match: constants[match[0]], raw_value)
                if field in existing:
                    entry = existing[field]
                    edits.append((inner_offset + entry.value_start, inner_offset + entry.value_end, value))
                else:
                    added.append(f"\n\t\t\t\t{field} = {value}")
            if added:
                end = inner_offset + len(modifier.value) - 2
                edits.append((end, end, "".join(added) + "\n\t\t\t"))
        if edits:
            relative = "common/ideas/" + path.name
            outputs[relative] = replace_spans(text, edits).encode("utf-8-sig")
            rebuilt = {key: money_fields(body) for key, _, body in ideas(outputs[relative].decode("utf-8-sig"))}
            for key in rebuilt.keys() & source_fields.keys():
                for field, value in source_fields[key].items():
                    expected = re.sub(r"@\w+", lambda match: constants[match[0]], value)
                    if rebuilt[key].get(field) != expected:
                        raise ValueError(f"Money policy transplant failed: {key}.{field}")
    return installed
