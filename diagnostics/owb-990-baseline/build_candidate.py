"""Build an unregistered OWB research and unit staging package for Runeterra 990."""

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_owb_reference import imported_outputs
from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from owb_research_ids import DOMAINS, SOURCE, WORKSHOP, inventory

OFFSET = 2275 - 990
CALENDAR = re.compile(
    rb'(?im)(?P<prefix>\b(?:start_year|year|date|start_date|end_date)\s*[<>=]{1,2}\s*"?)'
    rb'(?P<year>22\d{2}|23\d{2}|2400)(?!\d)'
)
CAPS = re.compile(r"\b(?:caps_\w+|add_caps|update_caps|has_sufficient_caps)\b", re.I)
ID = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
OOB = re.compile(r'\b(?:oob|load_oob)\s*=\s*(?:"([^"]+)"|([\w.-]+))')
CALLER_FOLDERS = ("common", "events", "history", "interface", "localisation")
CATALOG_COUNTS = {"technologies": 1095, "sub_units": 124, "equipments": 321, "equipment_modules": 108}


def excluded(relative):
    name = Path(relative).name.lower()
    return (
        relative == "descriptor.mod"
        or relative.startswith("common/bookmarks/")
        or name.startswith("enc_")
        or any(word in name for word in ("enclave_research", "coring", "research_caps", "research_bankruptcy"))
        or name in {"owb_research_test.txt", "owb_research_scenario_l_english.yml"}
    )


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def safe_write(root, relative, data):
    path = root / relative
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Unexpected output path: {relative}")
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise ValueError(f"Existing output differs: {path}. Use a fresh diagnostics directory.")
    if not path.exists():
        path.write_bytes(data)


def adapt_calendar(relative, data):
    if not (relative.startswith(("common/", "events/", "history/")) and relative.endswith((".txt", ".lua"))):
        return data, 0
    return CALENDAR.subn(
        lambda match: match["prefix"] + str(int(match["year"]) - OFFSET).encode(),
        data,
    )


def collect_payload(reference):
    rows = {}
    imports = imported_outputs()
    for relative, frozen in imports.items():
        live = (ROOT / relative).read_bytes()
        if live != frozen:
            raise ValueError(f"Live imported source changed from the reproducible baseline: {relative}")
        rows[relative] = ("Azir import", frozen)
    for path in sorted(reference.rglob("*")):
        if path.is_file():
            rows[path.relative_to(reference).as_posix()] = ("2275 comparison", path.read_bytes())
    return {
        rel: (owner, original, *adapt_calendar(rel, original))
        for rel, (owner, original) in sorted(rows.items())
        if not excluded(rel)
    }, [(rel, owner) for rel, (owner, _) in sorted(rows.items()) if excluded(rel)]


def catalog_rows(payload):
    expected = inventory()
    providers = {domain: {} for domain in CATALOG_COUNTS}
    for relative, (_, _, data, _) in payload.items():
        domain = DOMAINS.get(Path(relative).parent.as_posix())
        if not domain or not relative.endswith(".txt"):
            continue
        for ident, body in definitions(data.decode("utf-8-sig"), domain).items():
            if ident in providers[domain]:
                raise ValueError(f"Duplicate {domain} ID in payload: {ident}")
            providers[domain][ident] = (relative, body)
    rows = []
    for domain, records in expected.items():
        assert len(records) == CATALOG_COUNTS[domain]
        assert providers[domain].keys() == {record["target"] for record in records.values()}, domain
        for ident, record in records.items():
            target = record["target"]
            path, body = providers[domain][target]
            year = re.search(r"\b(?:start_year|year)\s*=\s*(\d+)", body)
            rows.append((domain, ident, target, path, "; ".join(record["source"]), year[1] if year else ""))
    return providers, rows


def legacy_rows(archive, payload, providers):
    layers = (
        ("Runeterra", WORKSHOP / "3032467701"),
        ("Runeterra - Quarior patch", WORKSHOP / "3297129305"),
        ("Azir", ROOT),
    )
    effective = {}
    for label, root in layers:
        descriptor = (root / "descriptor.mod").read_text(encoding="utf-8-sig")
        name = "Runeterra - Azir" if root == ROOT else label
        if not re.search(rf'(?m)^name\s*=\s*"{re.escape(name)}"\s*$', descriptor):
            raise ValueError(f"{root} is not the expected {name} layer")
        for folder in CALLER_FOLDERS:
            for path in sorted((root / folder).rglob("*")):
                if path.is_file() and path.suffix.casefold() in {".txt", ".yml", ".gui", ".gfx"}:
                    rel = path.relative_to(root).as_posix()
                    effective[rel.casefold()] = (label, rel, path)
    with ZipFile(archive) as source:
        if source.testzip() is not None:
            raise ValueError("The pre-conversion archive failed its ZIP integrity check")
        archived = set(source.namelist()) - {"archive-sha256.json"}

    retired = {}
    definitions_rows = []
    for label, rel, path in effective.values():
        folder = Path(rel).parent.as_posix()
        domain = DOMAINS.get(folder)
        if domain is None or rel in payload:
            continue
        source = strip_comments(path.read_text(encoding="utf-8-sig", errors="replace"))
        for wrapper, block in direct_blocks(source):
            if wrapper != domain:
                continue
            for ident, _ in direct_blocks(block):
                if ident in providers[domain]:
                    action = "Resolve duplicate OWB target provider"
                else:
                    action = "Archive, map or preserve a compatibility route"
                    retired.setdefault(ident, set()).add(domain)
                definitions_rows.append((domain, ident, label, rel, rel in archived, action))
    caller_rows = []
    for label, rel, path in effective.values():
        if rel in payload:
            continue
        definitions_file = Path(rel).parent.as_posix() in DOMAINS
        oob_file = rel.startswith("history/units/")
        for number, line in enumerate(path.read_text(encoding="utf-8-sig", errors="replace").splitlines(), 1):
            line = strip_comments(line).strip()
            if not line:
                continue
            for ident in sorted(set(ID.findall(line)) & retired.keys()):
                relation = "definition or peer dependency" if definitions_file else "reference candidate"
                caller_rows.append((label, rel, number, ident, "; ".join(sorted(retired[ident])), relation, line))
            for match in OOB.finditer(line):
                oob = match[1] or match[2]
                caller_rows.append((label, rel, number, oob, "OOB", "literal OOB reference", line))
            if oob_file and re.match(r'division_template\s*=\s*"', line):
                caller_rows.append((label, rel, number, "", "OOB", "deployed template", line))
    return definitions_rows, caller_rows, sorted(archived)


def opening_example(providers, output):
    source = (SOURCE / "history/units/NCR_2275.txt").read_text("utf-8-sig")
    template = next(body for key, body in direct_blocks(source)
                    if key == "division_template" and 'name = "NCR Troopers"' in body)
    slots = dict(direct_blocks(template))
    regiments = slots["regiments"].replace("infantry =", "owb_infantry =")
    support = slots["support"]
    assert len(list(direct_blocks(regiments))) == 8
    assert [key for key, _ in direct_blocks(support)] == ["recon_company"]
    old_oob = (ROOT / "history/units/PLT.txt").read_text("utf-8-sig")
    deployed = dict(direct_blocks(old_oob))["units"]
    assert len(list(direct_blocks(deployed))) == 7
    assert set(re.findall(r'division_template\s*=\s*"([^"]+)"', deployed)) == {"Enforcer"}
    assert re.search(r'(?m)^oob\s*=\s*"PLT"', (ROOT / "history/countries/PLT - Piltover.txt").read_text())

    grants = ("infantry_tech_level_tribal", "support_tech_level_tribal", "standard_weaponry_tech",
              "support_weaponry", "recon_company_tech_1")
    ncr_history = SOURCE / "history/countries/NCR - New California Republic.txt"
    ncr_starting = dict(direct_blocks(strip_comments(ncr_history.read_text(encoding="utf-8-sig"))))["set_technology"]
    assert set(grants) <= set(re.findall(r"(\w+)\s*=\s*1\b", ncr_starting))
    tech = providers["technologies"]
    units = providers["sub_units"]
    equipment = providers["equipments"]
    for grant in grants:
        for field, body in direct_blocks(tech[grant][1]):
            if field == "dependencies":
                dependencies = set(re.findall(r"(\w+)\s*=", body))
                # The frozen NCR history seeds these tiers directly behind the source's research block.
                if grant in {"infantry_tech_level_tribal", "support_tech_level_tribal"}:
                    dependencies.discard("blocked_tech_level")
                if not dependencies.issubset(grants):
                    raise ValueError(f"Resolve missing opening tech dependency for {grant}: {dependencies - set(grants)}")
    need = {}
    for ident, count in (("owb_infantry", 8), ("recon_company", 1)):
        fields = dict(direct_blocks(units[ident][1]))
        for archetype, quantity in re.findall(r"(\w+)\s*=\s*(\d+)", fields["need"]):
            assert archetype in equipment
            need[archetype] = need.get(archetype, 0) + count * int(quantity)
    models = ("owb_infantry_equipment_1", "owb_support_equipment_1")
    assert {re.search(r"\barchetype\s*=\s*(\w+)", equipment[model][1])[1] for model in models} == set(need)
    assert all(any(model in body.split() for tech_id in grants for field, body in direct_blocks(tech[tech_id][1])
                   if field == "enable_equipments") for model in models)
    assert all(any(unit in body.split() for tech_id in grants for field, body in direct_blocks(tech[tech_id][1])
                   if field == "enable_subunits") for unit in ("owb_infantry", "recon_company"))
    text = f'division_template = {{\n\tname = "Enforcer"\n\tregiments = {{{regiments}}}\n'
    text += f'\tsupport = {{{support}}}\n}}\n\nunits = {{{deployed}}}\n'
    safe_write(output, "opening-example/history/units/PLT.txt", text.encode())
    fragment = "# Candidate starting grants for the Enforcer example only. Merge during the serial PLT migration.\n"
    fragment += "set_technology = {\n" + "".join(f"\t{grant} = 1\n" for grant in grants) + "}\n"
    safe_write(output, "opening-example/PLT_starting_tech.fragment.txt", fragment.encode())
    return {
        "tag": "PLT", "source_template": "OWB NCR Troopers", "divisions": 7,
        "regiments": 8, "support": 1, "full_strength_per_division": need,
        "starting_grants": grants, "models": models,
        "oob_path": "opening-example/history/units/PLT.txt",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=HERE / "build")
    parser.add_argument("--with-assets", action="store_true", help="Also materialize the hashed graphics and sound files.")
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to(HERE) or output == HERE:
        parser.error("Output must be a subdirectory of this diagnostics package.")
    if not (args.reference / "descriptor.mod").read_text(encoding="utf-8-sig").startswith('name="Azir - OWB Research Preview"'):
        parser.error("Expected the existing 2275 research comparison as the read-only reference.")
    output.mkdir(parents=True, exist_ok=True)
    payload, omitted = collect_payload(args.reference)
    providers, catalog = catalog_rows(payload)
    old, callers, archived = legacy_rows(args.archive, payload, providers)
    caps_links = []
    files = []
    for relative, (origin, original, data, changes) in payload.items():
        asset = relative.startswith(("gfx/", "sound/")) and not relative.endswith((".gfx", ".asset"))
        materialized = args.with_assets or not asset
        if materialized:
            safe_write(output, "stage/" + relative, data)
        files.append((relative, origin, len(data), sha256(original), sha256(data), changes, materialized))
        if relative.endswith((".txt", ".gfx", ".gui", ".lua")):
            for line_no, line in enumerate(data.decode("utf-8-sig", errors="replace").splitlines(), 1):
                if CAPS.search(line):
                    caps_links.append((relative, line_no, line.strip()))
    assert caps_links, "Reassess the documented Caps activation blocker if the reference no longer has links."
    oob = opening_example(providers, output)
    write_csv(output / "catalog.csv", ("domain", "source_id", "candidate_id", "provider", "source_file", "candidate_year"), catalog)
    write_csv(output / "file-manifest.csv", ("path", "origin", "bytes", "reference_sha256", "staged_sha256", "date_edits", "materialized"), files)
    write_csv(output / "excluded-reference-files.csv", ("path", "origin"), omitted)
    write_csv(output / "legacy-definitions.csv", ("domain", "id", "layer", "path", "in_archive", "activation_action"), old)
    write_csv(output / "legacy-callers.csv", ("layer", "path", "line", "id", "domain", "relation", "text"), callers)
    write_csv(output / "archived-paths.csv", ("path",), [(rel,) for rel in archived])
    write_csv(output / "held-caps-links.csv", ("path", "line", "text"), caps_links)
    summary = {"catalog": CATALOG_COUNTS, "files": len(files), "materialized": sum(row[-1] for row in files),
               "excluded": len(omitted), "translated_date_fields": sum(row[-2] for row in files),
               "archive_paths": len(archived), "legacy_definition_rows": len(old), "legacy_caller_rows": len(callers),
               "held_caps_links": len(caps_links), "opening_example": oob}
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
