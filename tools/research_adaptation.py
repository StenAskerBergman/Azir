"""Review one HOI4 research sequence, prepare original icons, and apply a reviewed tier."""
import argparse
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import re
import tempfile

from PIL import Image

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import ROOT, SOURCE
from report_owb_equipment import read_english


SPRITE = r'(\bname\s*=\s*"GFX_{id}_medium"\s+texturefile\s*=\s*")([^"]+)(")'
FIELD = re.compile(r'"(?:\\.|[^"\\])*"|[{}=]|[^\s{}=]+')
METADATA = {"path", "dependencies", "folder", "categories", "ai_will_do",
            "research_cost", "start_year", "xp_research_type", "xp_boost_cost",
            "xp_research_bonus", "allow", "potential", "show_equipment_icon"}
MODIFIERS = {
    "training_time_army_factor": "army training time", "army_org_factor": "army organisation",
    "army_morale_factor": "army recovery rate", "army_speed_factor": "army speed",
    "land_reinforce_rate": "land reinforcement rate", "reliability": "reliability",
    "defense": "defence", "breakthrough": "breakthrough", "max_dig_in_factor": "max entrenchment",
    "dig_in_speed_factor": "dig-in speed", "experience_gain_army_factor": "army experience gain",
    "soft_attack": "soft attack", "hard_attack": "hard attack", "ap_attack": "piercing",
}
UNLOCKS = {"enable_equipments": "equipment", "enable_subunits": "battalion/support",
           "enable_equipment_modules": "equipment module"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write(path, data):
    if path.is_file() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        handle.write(data)
    try:
        os.replace(handle.name, path)
    finally:
        Path(handle.name).unlink(missing_ok=True)


def text(path):
    return path.read_text("utf-8-sig")


def definitions(path):
    blocks = dict(direct_blocks(strip_comments(text(path))))
    return dict(direct_blocks(blocks["technologies"]))


def fields(body):
    """Keep ordered and repeated top-level fields, including game-script blocks."""
    tokens = FIELD.findall(body)
    i = 0
    while i < len(tokens):
        key, equals, first = tokens[i:i + 3]
        if equals != "=":
            raise ValueError(f"Expected assignment for {key}")
        i += 3
        if first != "{":
            yield key, first
            continue
        start, depth = i, 1
        while depth and i < len(tokens):
            depth += (tokens[i] == "{") - (tokens[i] == "}")
            i += 1
        if depth:
            raise ValueError(f"Unclosed block for {key}")
        yield key, " ".join(tokens[start:i - 1])


def effect(key, value):
    if key in MODIFIERS:
        amount = 100 * float(value)
        unit = "%" if key != "land_reinforce_rate" else (
            " percentage point" if abs(amount) == 1 else " percentage points")
        return f"{amount:+g}{unit} {MODIFIERS[key]}"
    if key in UNLOCKS:
        return f"unlocks {UNLOCKS[key]} " + ", ".join(f"`{ident}`" for ident in value.split())
    if key.startswith("category_"):
        scope = key.removeprefix("category_").replace("_", " ")
        if "=" in value:
            return f"{scope}: " + ", ".join(effect(k, v) for k, v in fields(value))
    return f"`{key} = {value}`"


def trace(body):
    current = list(fields(body))
    values = dict(current)
    return (
        [effect(key, value) for key, value in current if key not in METADATA],
        [dict(fields(value))["leads_to_tech"] for key, value in current
         if key == "path" and "leads_to_tech" in dict(fields(value))],
        dict(fields(values.get("dependencies", ""))),
        values.get("folder", ""),
    )


def sprite_pattern(ident):
    return re.compile(SPRITE.format(id=re.escape(ident)), re.IGNORECASE)


def bindings(path, ident):
    matches = list(sprite_pattern(ident).finditer(text(path)))
    if len(matches) != 1:
        raise ValueError(f"{path}: expected one sprite binding for {ident}, found {len(matches)}")
    return matches[0][2]


def icon_paths(work, ident):
    folder = work / "icons" / ident
    return folder / "source.png", folder / "preview.png", folder / "provenance.json"


def prepare_icon(work, ident, source, origin, prompt, size):
    native_source, preview, record = icon_paths(work, ident)
    if not origin.strip() or not prompt.strip():
        raise ValueError("An original asset needs source and prompt provenance")
    raw = source.read_bytes()
    with Image.open(BytesIO(raw)) as opened:
        if opened.format != "PNG":
            raise ValueError("Expected an original transparent PNG")
        image = opened.convert("RGBA")
    alpha = image.getchannel("A")
    if alpha.getextrema()[0] != 0 or not alpha.getbbox():
        raise ValueError("Expected a visible subject on a transparent background")
    if native_source.exists() and native_source.read_bytes() != raw:
        raise ValueError(f"{ident} already has source art. Archive its icon folder before replacing it.")
    image = image.crop(alpha.getbbox())
    image.thumbnail((max(1, size[0] - 6), max(1, size[1] - 6)), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", size)
    canvas.paste(image, ((size[0] - image.width) // 2, (size[1] - image.height) // 2))
    data = BytesIO()
    canvas.save(data, format="PNG")
    info = {"origin": origin, "prompt": prompt, "source_sha256": digest(raw),
            "preview_sha256": digest(data.getvalue()), "native_size": list(size)}
    record_data = (json.dumps(info, indent=2) + "\n").encode()
    if record.exists() and record.read_bytes() != record_data:
        raise ValueError(f"{ident} already has different provenance")
    for path, contents in ((native_source, raw), (preview, data.getvalue()), (record, record_data)):
        write(path, contents)
    print(preview)


def references(root, ids, directories, omit):
    pattern = re.compile(r"\b(" + "|".join(map(re.escape, sorted(ids))) + r")\b")
    found = {ident: set() for ident in ids}
    for folder in directories:
        for path in sorted((root / folder).rglob("*.txt")):
            if path == omit or not path.is_file():
                continue
            raw = path.read_text("utf-8-sig", errors="replace")
            if not pattern.search(raw):
                continue
            for match in pattern.finditer(strip_comments(raw)):
                found[match[1]].add(path.relative_to(root).as_posix())
    return found


def inspect_icon(work, ident):
    original, preview, provenance = icon_paths(work, ident)
    if not provenance.is_file():
        return None
    info = json.loads(text(provenance))
    if (digest(original.read_bytes()) != info["source_sha256"]
            or digest(preview.read_bytes()) != info["preview_sha256"]):
        raise ValueError(f"{ident}: icon files differ from recorded provenance")
    return info


def snapshot(nodes, live, work):
    payload = [{"decision": row, "mechanics": live.get(row["id"]),
                "art": inspect_icon(work, row["id"])} for row in nodes]
    return digest(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode())


def review_text(root, work, plan, live):
    loc = read_english([root / plan["localisation"]])
    lines = [f'# {plan["title"]} — text review', "",
             "Existing effects come from the live script. New nodes show their proposed effects.",
             "Descriptions are drafts unless already approved in the sequence manifest.", ""]
    deferred = set(plan.get("deferred_tiers", []))
    for tier in dict.fromkeys(row["tier"] for row in plan["nodes"]):
        if tier in deferred:
            continue
        lines += [f"## {tier}", "",
                  "| Research Name | Draft Description | Existing Effects |",
                  "|---|---|---|"]
        for row in (row for row in plan["nodes"] if row["tier"] == tier):
            name = row["title"]
            ident = row["id"]
            if ident in live:
                gains = []
                for value in trace(live[ident])[0]:
                    tooltip = re.fullmatch(r"`on_research_complete = custom_effect_tooltip = (\w+)`", value)
                    if tooltip and tooltip[1] in loc:
                        label = re.sub(r"§.", "", loc[tooltip[1]])
                        value = re.sub(r"^Unlocks Decision:\s*(.+)$", r"Can unlock the \1 decision", label)
                    gains.append(value)
                effects = ". ".join(gains) or "No direct effect in this block"
            else:
                proposed = re.sub(r" \(`[^`]+`\)", "", row.get("proposed_effect", "Effect pending"))
                effects = f"New node. **Proposed** · {proposed}"
            cells = (name, row["description"], effects)
            lines.append("| " + " | ".join(" ".join(cell.splitlines()).replace("|", r"\|")
                                            for cell in cells) + " |")
        lines.append("")
    if deferred:
        lines += ["Deferred for this pass: " + ", ".join(sorted(deferred)) + ".", ""]
    path = work / "Text Review.md"
    write(path, "\n".join(lines).encode())
    print(path)


def review(root, work, plan, live, source):
    loc = read_english([root / plan["localisation"]])
    frozen = read_english([SOURCE / path for path in plan["reference_localisation"]])
    ids = {row["id"] for row in plan["nodes"] if row["id"] in live}
    if floor := plan.get("complete_row"):
        row_ids = {ident for ident, body in live.items()
                   if re.search(rf"\bx\s*=\s*{re.escape(floor)}(?!\w)", trace(body)[3])}
        if missing := row_ids - ids:
            raise ValueError(f"Unreviewed live nodes on {floor}: {', '.join(sorted(missing))}")
    gates = {gate for ident in ids for gate in trace(live[ident])[2]}
    unlocked = {item for ident in ids for key, value in fields(live[ident])
                if key in UNLOCKS for item in value.split()}
    consumers = references(root, ids | gates | unlocked, ["common", "events", "history/countries"],
                           root / plan["technology"])
    lines = [f'# {plan["title"]}', "", plan["scope"], "",
             f'Live script: `{plan["technology"]}`. OWB reference: `{plan["reference_technology"]}`.', "",
             plan["layout"], ""]
    if not unlocked:
        lines += ["This sequence has no direct equipment, module or battalion unlocks.", ""]
    queue = []
    for tier in dict.fromkeys(row["tier"] for row in plan["nodes"]):
        rows = [row for row in plan["nodes"] if row["tier"] == tier]
        lines += [f"## {tier}", ""]
        deferred = tier in plan.get("deferred_tiers", [])
        if deferred:
            lines += ["Deferred for this pass. Existing references and earlier drafts are recorded below.", ""]
        for row in rows:
            ident = row["id"]
            label = loc.get(ident, "new node")
            lines += [f'**{row["slot"]}. {row["title"]}** - ({label}) · {row["title_status"]} title']
            if ident in live:
                effects, follow, needs, position = trace(live[ident])
                lines.append("- Live gain: " + ("; ".join(effects) or "No direct effect in this block"))
                if row.get("note"):
                    lines.append(f'- {row["note"]}')
                lines.append("- Requires " + (", ".join(f"`{k} = {v}`" for k, v in needs.items()) or "no explicit access gate")
                             + ". Leads to " + (", ".join(f"`{k}`" for k in follow) or "end of branch")
                             + f". Live placement: `{position}`.")
                original_id = row.get("reference_id", ident)
                art = bindings(root / plan["sprites"], ident)
                if original_id in source:
                    original = source[original_id]
                    old_art = bindings(SOURCE / plan["reference_sprites"], original_id)
                    lines.append(f'- OWB reference: **{frozen.get(original_id, original_id)}** · '
                                 f'`{original_id}` · `{old_art}` · script SHA-256 `{digest(original.encode())[:12]}`')
                lines.append(f'- Live icon: `{art}`')
                if consumers[ident]:
                    lines.append("- Other script references: " + ", ".join(f"`{p}`" for p in sorted(consumers[ident])))
            else:
                if proposed := row.get("proposed_effect"):
                    lines.append(f"- Proposed in-game effect: {proposed}")
                lines.append(f'- Open implementation decisions: {row["mechanics_note"]}')
            lines.append(f'- Description ({row["description_status"]}): {row["description"]}')
            if info := inspect_icon(work, ident):
                rel = icon_paths(work, ident)[1].relative_to(work).as_posix()
                lines.append(f'- Original icon preview ({info["native_size"][0]} × {info["native_size"][1]}): ![{row["title"]}]({rel})')
            else:
                lines.append(f'- Icon brief: {row["motif"]}.')
                if not deferred:
                    queue.append({"id": ident, "title": row["title"], "prompt": art_prompt(plan, row)})
            lines.append("")
        lines += [f"Tier review fingerprint: `{snapshot(rows, live, work)}`", ""]
    relevant = {gate: paths for gate, paths in consumers.items() if gate in gates and paths}
    lines += ["## Access gate references", ""]
    lines += [f"- `{gate}` · " + ", ".join(f"`{p}`" for p in sorted(paths))
              for gate, paths in sorted(relevant.items())]
    if unlocked:
        lines += ["", "## Equipment and unit references", ""]
        for ident in sorted(unlocked):
            paths = sorted(consumers[ident])
            links = ", ".join(f"`{path}`" for path in paths)
            lines.append(f"- `{ident}` · {links or 'No local definition or consumer found'}")
    write(work / "Review.md", ("\n".join(lines) + "\n").encode())
    write(work / "Icon briefs.json", (json.dumps(queue, indent=2, ensure_ascii=False) + "\n").encode())
    print(f'{len(plan["nodes"])} nodes, {len(queue)} waiting for drafted icons. {work / "Review.md"}')


def art_prompt(plan, row):
    return f'{plan["art_direction"]} Subject: {row["motif"]}.'


def replace_one(source, pattern, substitute, label):
    result, count = re.subn(pattern, substitute, source)
    if count != 1:
        raise ValueError(f"{label}: expected exactly one matching line, found {count}")
    return result


def apply_tier(root, work, plan, live, tier, commit):
    rows = [row for row in plan["nodes"] if row["tier"] == tier]
    if not rows or any(row["id"] not in live for row in rows):
        raise ValueError("Tier must exist in the live tree before applying a reskin")
    if plan.get("approved_tiers", {}).get(tier) != snapshot(rows, live, work):
        raise ValueError("Tier has no matching author-approved review fingerprint")
    loc_path, gfx_path = (root / plan[key] for key in ("localisation", "sprites"))
    originals = {path: path.read_bytes() for path in (loc_path, gfx_path)}
    outputs = {}
    loc, gfx = (data.decode("utf-8-sig") for data in originals.values())
    for row in rows:
        ident = row["id"]
        provenance = inspect_icon(work, ident)
        if not provenance or row["title_status"] != "author-approved" or row["description_status"] != "author-approved":
            raise ValueError(f"{ident}: missing approved copy or prepared art")
        for key, value in ((ident, row["title"]), (ident + "_desc", row["description"])):
            if any(char in value for char in '\r\n"\\'):
                raise ValueError(f"{key}: unsupported characters in localization")
            pattern = rf'(?m)^([ \t]*{re.escape(key)}:\d*[ \t]*)"[^\r\n]*?"(?=[ \t]*(?:#.*)?\r?$)'
            loc = replace_one(loc, pattern, lambda m: f'{m[1]}"{value}"', key)
        target = f"gfx/interface/runeterra_research/{ident}.dds"
        preview = icon_paths(work, ident)[1]
        payload = BytesIO()
        with Image.open(preview) as image, Image.open(root / bindings(gfx_path, ident)) as native:
            if image.size != native.size:
                raise ValueError(f"{ident}: preview no longer matches the native dimensions")
            image.convert("RGBA").save(payload, format="DDS")
        path = root / target
        if path.exists() and path.read_bytes() != payload.getvalue():
            raise ValueError(f"{path}: refusing to overwrite distinct art")
        outputs[path] = payload.getvalue()
        gfx = replace_one(gfx, sprite_pattern(ident), lambda m: f"{m[1]}{target}{m[3]}", ident)
    for path, content in ((loc_path, loc), (gfx_path, gfx)):
        encoding = "utf-8-sig" if originals[path].startswith(b"\xef\xbb\xbf") else "utf-8"
        outputs[path] = content.encode(encoding)
    if not commit:
        print(f"Preflight passed for {tier}: {len(outputs)} paths. Use --write to apply.")
        return
    before = {path: path.read_bytes() if path.exists() else None for path in outputs}
    if any(before[path] != raw for path, raw in originals.items()):
        raise ValueError("Shared bindings or localisation changed during preflight")
    written = []
    try:
        for path, raw in outputs.items():
            write(path, raw)
            written.append(path)
    except OSError:
        for path in reversed(written):
            if before[path] is None:
                path.unlink()
            else:
                write(path, before[path])
        raise
    print(f"Applied {tier}: {len(rows)} nodes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, default=ROOT)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("review")
    commands.add_parser("review-text", help="Write a three-column text review without art")
    prepare = commands.add_parser("prepare-icon")
    prepare.add_argument("id")
    prepare.add_argument("source", type=Path)
    prepare.add_argument("--origin", required=True)
    prepare.add_argument("--prompt", help="Exact prompt when it differs from the generated brief")
    apply = commands.add_parser("apply")
    apply.add_argument("tier")
    apply.add_argument("--write", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    work = args.manifest.resolve().parent
    plan = json.loads(text(args.manifest))
    nodes = {row["id"]: row for row in plan["nodes"]}
    if not nodes or len(nodes) != len(plan["nodes"]) or any(not re.fullmatch(r"\w+", ident) for ident in nodes):
        raise ValueError("Manifest technology IDs must be unique script identifiers")
    live = definitions(root / plan["technology"])
    if args.command == "review":
        review(root, work, plan, live, definitions(SOURCE / plan["reference_technology"]))
    elif args.command == "review-text":
        review_text(root, work, plan, live)
    elif args.command == "prepare-icon":
        row = nodes[args.id]
        original_id = row.get("reference_id", args.id)
        if original_id in definitions(SOURCE / plan["reference_technology"]):
            original = SOURCE / bindings(SOURCE / plan["reference_sprites"], original_id)
            with Image.open(original) as inherited, Image.open(args.source) as candidate:
                # Reject re-encoded copies as well as a raw DDS passed as input.
                if (inherited.size == candidate.size
                        and inherited.convert("RGBA").tobytes() == candidate.convert("RGBA").tobytes()):
                    raise ValueError("OWB reference art cannot be used as a replacement")
        if args.id in live:
            with Image.open(root / bindings(root / plan["sprites"], args.id)) as native:
                size = native.size
        else:
            size = tuple(plan["new_icon_size"])
        prepare_icon(work, args.id, args.source, args.origin, args.prompt or art_prompt(plan, row), size)
    else:
        apply_tier(root, work, plan, live, args.tier, args.write)


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError) as error:
        raise SystemExit(str(error))
