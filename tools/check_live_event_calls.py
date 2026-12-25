"""Check literal event dispatches in the live Runeterra + Azir loose script layers."""

from pathlib import Path
import collections
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "documentation/completion-audit"
GAME = Path("E:/SteamLibrary/steamapps/common/Hearts of Iron IV")
WS = Path("E:/SteamLibrary/steamapps/workshop/content/394360/3032467701")
KINDS = {
    "country_event",
    "news_event",
    "state_event",
    "unit_leader_event",
    "operative_leader_event",
}
TOKEN = re.compile(r'#[^\n]*|"(?:\\.|[^"\\])*"|[{}=]|[^\s{}="#]+')


def sources():
    files = {}
    for layer in (GAME, WS, ROOT):
        if layer != GAME:
            descriptor = (layer / "descriptor.mod").read_text("utf-8-sig")
            for prefix in re.findall(
                r'(?m)^\s*replace_path\s*=\s*"([^"]+)"', descriptor
            ):
                files = {
                    k: v
                    for k, v in files.items()
                    if not k.startswith(prefix.lower() + "/")
                }
        for folder in ("common", "history", "events", "interface"):
            for path in (layer / folder).rglob("*"):
                if path.suffix.lower() in (".txt", ".gui") and path.is_file():
                    files[path.relative_to(layer).as_posix().lower()] = path
    return files


def scan(files):
    defs = collections.defaultdict(list)
    calls = []
    roots = {}
    namespaces = set()
    for rel, path in files.items():
        raw = path.read_text("utf-8-sig", errors="replace")
        if not re.search(r"\b(?:\w+_event|random_events|events)\s*=", raw):
            continue
        stack = []
        prev = key = ""
        for line, s in enumerate(raw.splitlines(), 1):
            for m in TOKEN.finditer(s):
                token = m[0]
                if token.startswith("#"):
                    break
                parent = stack[-1][0] if stack else ""
                if token == "{":
                    stack.append((key if prev == "=" else "", line))
                elif token == "}":
                    if stack:
                        stack.pop()
                elif token == "=":
                    key = prev
                else:
                    value = token.strip('"')
                    if (
                        prev == "="
                        and key == "add_namespace"
                        and rel.startswith("events/")
                    ):
                        namespaces.add(value)
                    if prev == "=" and key == "id" and parent in KINDS:
                        if rel.startswith("events/") and len(stack) == 1:
                            defs[value].append((parent, rel, line))
                        else:
                            roots[rel, stack[-1][1]] = stack[0][0]
                            calls.append((value, parent, rel, stack[-1][1]))
                    elif prev == "=" and key in KINDS:
                        roots[rel, line] = stack[0][0] if stack else key
                        calls.append((value, key, rel, line))
                    elif parent in ("events", "random_events") and re.fullmatch(
                        r"[\w.-]+\.\d+", value
                    ):
                        calls.append((value, parent, rel, line))
                prev = token
    return defs, calls, namespaces, roots


def verify_occupation(files, defs, calls):
    def read(rel):
        return files[rel].read_text("utf-8-sig")

    source = (GAME / "events/LAR_occupation.txt").read_text("utf-8-sig")
    block = source[
        source.index("country_event = {") : source.index("# create uprising")
    ].strip()
    event = read("events/azir_occupation_uprising.txt")
    assert "\n".join(line.rstrip() for line in block.splitlines()) in event
    for i, modifier in ((1, "compliance"), (2, "resistance")):
        name = f"occupied_countries.{i}"
        assert len(defs[name]) == 1 and defs[name][0][0] == "country_event", name
        caller = f"common/resistance_compliance_modifiers/{modifier}_modifiers.txt"
        assert any(c[:3] == (name, "country_event", caller) for c in calls), caller
    assert re.search(
        r"id\s*=\s*occupied_countries\.1\s+days\s*=\s*2\b",
        read("common/resistance_compliance_modifiers/compliance_modifiers.txt"),
    )
    assert "instantiate_collaboration_government = {" in read(
        "common/scripted_effects/00_scripted_effects.txt"
    )
    assert "is_available_to_collaboration_government = {" in read(
        "common/scripted_triggers/00_scripted_triggers.txt"
    )
    assert "id = autonomy_collaboration_government" in read(
        "common/autonomous_states/lar_collaboration_government.txt"
    )
    assert "GetCollaborationGovernmentEventPicture" in read(
        "common/scripted_localisation/00_scripted_localisation.txt"
    )
    loc = (GAME / "localisation/english/lar_events_l_english.yml").read_text(
        "utf-8-sig"
    )
    for key in ("title", "desc", "a", "b", "c", "c_tt"):
        assert f"occupied_countries.1.{key}:" in loc, key


def main():
    files = sources()
    defs, calls, namespaces, roots = scan(files)
    missing = [c for c in calls if c[0] not in defs]
    duplicates = [k for k, v in defs.items() if len(v) > 1]
    mismatches = [
        c for c in calls if c[0] in defs and c[1] in KINDS and defs[c[0]][0][0] != c[1]
    ]
    undeclared = sorted({k.rsplit(".", 1)[0] for k in defs} - namespaces)
    print(
        len(files),
        "files,",
        len(defs),
        "definitions,",
        len(calls),
        "dispatches,",
        len(missing),
        "unresolved calls to",
        len({c[0] for c in missing}),
        "targets",
    )
    print(
        "Duplicate IDs:",
        duplicates,
        "type mismatches:",
        mismatches,
        "missing namespaces:",
        undeclared,
    )
    verify_occupation(files, defs, calls)
    print("PASS occupation callbacks, vanilla offer, helpers and six English keys")
    ledger = OUT / "event-live.json"
    # File fingerprints force a fresh guard review even if an event ID stays unchanged.
    hashes = {
        rel: hashlib.sha256(files[rel].read_bytes()).hexdigest()
        for rel in {c[2] for c in missing}
    }
    rows = [
        dict(
            target=k,
            kind=kind,
            file=rel,
            line=line,
            source_root=roots.get((rel, line)),
            layer="Game"
            if files[rel].is_relative_to(GAME)
            else "Workshop"
            if files[rel].is_relative_to(WS)
            else "Azir",
        )
        for k, kind, rel, line in sorted(missing)
    ]
    if sys.argv[1:] == ["--write"]:
        ledger.write_text(
            json.dumps(dict(sha256=hashes, calls=rows), indent=2, sort_keys=True)
            + "\n",
            encoding="utf8",
        )
    expected = json.loads(ledger.read_text("utf8"))

    def index(records):
        return collections.Counter(
            (x["layer"], x["file"], x["kind"], x["target"]) for x in records
        )

    actual = index(rows)
    reviewed = index(expected["calls"])
    assert not duplicates and not mismatches and not undeclared
    assert actual == reviewed, dict(new=actual - reviewed, removed=reviewed - actual)
    assert hashes == expected["sha256"], (
        "Caller source changed. Recheck guards before refreshing the ledger."
    )
    print("Unresolved caller inventory matches the reviewed list.")


if __name__ == "__main__":
    main()
