"""Build the unit, equipment-family and research reference from the full OWB copy."""
import argparse
import re
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import ROOT, SOURCE
from owb_research_ids import DOMAINS, SCRIPT_TOKEN, inventory


REPORT = ROOT / "documentation/OWB Unit Equipment and Research.md"
ENABLES = {"enable_equipments": "equipments", "enable_subunits": "sub_units",
           "enable_equipment_modules": "equipment_modules"}


def read_records(folder, domain):
    records, files = {}, {}
    for path in sorted((SOURCE / folder).glob("*.txt")):
        for wrapper, group in direct_blocks(strip_comments(path.read_text("utf-8-sig"))):
            if wrapper != domain:
                continue
            for key, body in direct_blocks(group):
                if key in records:
                    raise ValueError(f"{path}: duplicate {domain} ID {key}")
                records[key], files[key] = body, path
    return records, files


LOC_ENTRY = re.compile(r'^\s*([\w.-]+):\d*\s*"(.*)"\s*(?:#.*)?$')


def read_english(paths):
    names = {}
    for path in paths:
        for line in path.read_text("utf-8-sig").splitlines():
            match = LOC_ENTRY.match(line)
            if match:
                names[match[1]] = match[2]
    return names


def source_english():
    # One Tohono focus and the hidden-tech file both supply a generic technology name.
    # Use the dedicated technology label, then apply OWB's replacement localization.
    base = SOURCE / "localisation"
    return read_english([*sorted((base / "english").rglob("*_l_english.yml")),
                         *sorted((base / "english/Technology_and_Equipment").glob("*_l_english.yml")),
                         *sorted((base / "replace").rglob("*_l_english.yml"))])


def expand(names, key, stack=()):
    if key in stack:
        raise ValueError(f"Circular equipment label {stack + (key,)}")
    value = names.get(key, key)
    return re.sub(r"\$([\w.-]+)\$", lambda m: expand(names, m[1], (*stack, key)), value)


def verify_preview_labels(source, preview):
    files = [f for root in (ROOT, preview) for folder in ("english", "replace")
             for f in sorted((root / "localisation" / folder).rglob("owb*_l_english.yml"))]
    live = read_english(files)
    verified = set()
    for records in inventory().values():
        for key, record in records.items():
            for suffix in ("", "_short", "_desc"):
                original, target = key + suffix, record["target"] + suffix
                if original in source:
                    if target not in live or expand(source, original) != expand(live, target):
                        raise ValueError(f"English localization differs from OWB for {original} -> {target}")
                    verified.add(target)
    print(f"{len(verified)} generic English labels matched OWB, including short names and descriptions.")


def scalar(body, field):
    match = re.search(rf"(?m)^[ \t]*{field}\s*=\s*(\w+)", body)
    return match[1] if match else ""


def demands(body):
    pairs = re.findall(r"(\w+)\s*=\s*([-+]?\d+(?:\.\d+)?)", body)
    if re.sub(r"(\w+)\s*=\s*([-+]?\d+(?:\.\d+)?)", "", body).strip():
        raise ValueError(f"Unrecognized equipment demand {body}")
    return pairs


def research_templates(technologies, units, preview):
    grants = defaultdict(list)
    for tech, body in technologies.items():
        for filename in re.findall(r'\bload_oob\s*=\s*"([^"]+)"', body):
            if tech not in grants[filename]:
                grants[filename].append(tech)
    unit_ids = inventory()["sub_units"] if preview else {}
    templates = []
    for filename, sources in sorted(grants.items()):
        relative = Path("history/units") / (filename + ".txt")
        original = strip_comments((SOURCE / relative).read_text("utf-8-sig"))
        if preview:
            path = preview / relative
            if not path.is_file():
                path = ROOT / relative
            # Only the subunit identifiers at occupied slots may change.
            mapped = re.sub(r'\b(\w+)(?=\s*=\s*\{\s*x\s*=)', lambda m: unit_ids[m[1]]["target"], original)
            if SCRIPT_TOKEN.findall(mapped) != SCRIPT_TOKEN.findall(strip_comments(path.read_text("utf-8-sig"))):
                raise ValueError(f"{filename}: installed research reward differs from OWB")
        for kind, body in direct_blocks(original):
            if kind != "division_template":
                raise ValueError(f"{filename}: unexpected reward block {kind}")
            name = re.search(r'\bname\s*=\s*"([^"]+)"', body)[1]
            composition, equipment = Counter(), Counter()
            for section, slots in direct_blocks(body):
                if section not in ("regiments", "support"):
                    continue
                occupied = set()
                for unit, slot in direct_blocks(slots):
                    coords = dict(demands(slot))
                    coord = (int(coords["x"]), int(coords["y"]))
                    if coord in occupied:
                        raise ValueError(f"{filename}: overlapping {section} slot {coord}")
                    occupied.add(coord)
                    composition[unit] += 1
                    for material, qty in demands(dict(direct_blocks(units[unit]))["need"]):
                        equipment[material] += Decimal(qty)
            if not composition:
                raise ValueError(f"{filename}: empty division template")
            templates.append((relative, name, sources, composition, equipment))
    return templates


def generate(preview=None):
    db, files = {}, {}
    for folder, domain in DOMAINS.items():
        db[domain], files[domain] = read_records(folder, domain)
    units, equipment = db["sub_units"], db["equipments"]
    technologies, modules = db["technologies"], db["equipment_modules"]
    source = source_english()
    templates = research_templates(technologies, units, preview)
    if preview:
        verify_preview_labels(source, preview)
    names = {key: re.sub(r"§.", "", expand(source, key)).replace(r"\n", " ").replace(r'\"', '"')
             .replace("|", "&#124;") for key in set(units) | set(equipment) | set(technologies) | set(modules)}
    family = {k: scalar(body, "archetype") or k for k, body in equipment.items()}
    if any(scalar(equipment[parent], "is_archetype") != "yes" for parent in family.values()):
        raise ValueError("An OWB model has no declared equipment archetype")
    models = defaultdict(list)
    for key, parent in family.items():
        if key != parent:
            models[parent].append(key)

    def item(key):
        return f"{names[key]} (`{key}`)" if names[key] != key else f"`{key}`"

    def equipment_link(key):
        return f"[{names[key]}](#eq-{family[key]})"

    def equipment_quantity(material, quantity):
        specific = f" · exact model `{material}`" if material != family[material] else ""
        return f"{quantity} × {equipment_link(material)}{specific}"

    def tech_link(key):
        return f"[{names[key]}](#tech-{key})"

    grants = {domain: defaultdict(list) for domain in ENABLES.values()}
    changes = defaultdict(list)
    grant_nodes = {tech for _, _, sources, _, _ in templates for tech in sources}
    incoming = defaultdict(list)
    external = []
    for tech, body in technologies.items():
        for successor in re.findall(r"\bleads_to_tech\s*=\s*(\w+)", body):
            incoming[successor].append(tech)
        for field, block in direct_blocks(body):
            if field in ENABLES:
                grant_nodes.add(tech)
                domain = ENABLES[field]
                limits = re.findall(r'\blimit\s*=\s*\{\s*has_dlc\s*=\s*"([^"]+)"\s*\}', block)
                targets = re.sub(r'\blimit\s*=\s*\{\s*has_dlc\s*=\s*"[^"]+"\s*\}', "", block).split()
                for target in targets:
                    if target in db[domain]:
                        grants[domain][target].append((tech, limits))
                    elif (tech, target) in {("mega_ship_hull_carrier", "ship_hull_mega_carrier"),
                                            ("mega_ship_hull_carrier", "big_ship_deck_space")}:
                        external.append(target)
                    else:
                        raise ValueError(f"Unresolved {tech} {field} target {target}")
            elif field in units:
                for prop, group in direct_blocks(block):
                    if prop == "need":
                        grant_nodes.add(tech)
                        for material, qty in demands(group):
                            material = "implant_equipment" if material == "Implant_equipment" else material
                            changes[field].append(f"{tech_link(tech)} · +{qty} {equipment_link(material)}")

    def tech_grants(domain, key):
        return "<br>".join(tech_link(tech) + (f" · requires {', '.join(limits)}" if limits else "")
                           for tech, limits in grants[domain][key]) or "—"

    lines = ["# OWB unit equipment and research", "",
             "This is the generic OWB 5.1.13 catalogue. The unit tables give base demand per unit and the "
             "technologies that change it. Select an equipment family to see its models, their parent models and "
             "direct research unlocks. Research links lead to the node’s incoming paths, explicit dependencies, "
             "exclusive alternatives and original source file. Country-specific equipment names can differ.", "",
             "A dash in a research column means OWB lists no direct technology grant for that entry. "
             "Starting technology, country grants, designers and other access conditions can still affect availability. "
             "The Active column reproduces the unit’s scripted starting flag.", "",
             "[Units](#units) · [Research-granted divisions](#research-granted-divisions) · "
             "[Equipment families and models](#equipment-families-and-models) · "
             "[Ship modules](#ship-modules) · [Research nodes](#research-nodes)", "", "## Units", ""]
    current = None
    for key, body in units.items():
        path = files["sub_units"][key]
        if path != current:
            if current is not None:
                lines.append("")
            lines += [f"### {path.stem.replace('_', ' ').capitalize()}", "",
                      "| Unit | Active | Base equipment | Essential equipment | Transport | Direct unit unlock | Research changes to demand |",
                      "| --- | --- | --- | --- | --- | --- | --- |"]
            current = path
        fields = dict(direct_blocks(body))
        demand = [equipment_quantity(material, qty) for material, qty in demands(fields["need"])]
        essential = ", ".join(equipment_link(k) for k in fields.get("essential", "").split())
        transport = scalar(body, "transport")
        row = [item(key), scalar(body, "active"), "<br>".join(demand), essential or "—",
               equipment_link(transport) if transport else "—", tech_grants("sub_units", key),
               "<br>".join(changes[key]) or "—"]
        lines.append("| " + " | ".join(row) + " |")

    lines += ["", "## Research-granted divisions", "",
              "Each row links the original division template and the research that can grant it. "
              "Totals add the base equipment demand of every occupied battalion and support slot. "
              "Research and doctrine modifiers can change what the division needs in play.", "",
              "| Template | Research | Composition | Base equipment for the division |",
              "| --- | --- | --- | --- |"]
    for path, name, sources, composition, requirements in templates:
        rows = [f"[{name}](<{(SOURCE / path).as_posix()}>)", "<br>".join(map(tech_link, sources)),
                "<br>".join(f"{n} × {item(unit)}" for unit, n in composition.items()),
                "<br>".join(equipment_quantity(eq, n) for eq, n in requirements.items())]
        lines.append("| " + " | ".join(rows) + " |")
    lines += ["", "## Equipment families and models", "",
              "Each heading is a source archetype. The Parent column gives the model relationship declared by OWB. "
              "A model can have a named parent and a separate research prerequisite.", ""]
    for parent in sorted(models, key=lambda k: (names[k].lower(), k)):
        lines += [f'<a id="eq-{parent}"></a>', "", f"### {item(parent)}", "",
                  f"[Source definitions](<{files['equipments'][parent].as_posix()}>)", "",
                  "| Equipment definition | Parent | Direct equipment unlock |", "| --- | --- | --- |"]
        for key in [parent, *models[parent]]:
            previous = scalar(equipment[key], "parent")
            lines.append(f"| {item(key)} | {item(previous) if previous else '—'} | {tech_grants('equipments', key)} |")
        lines.append("")

    lines += ["## Ship modules", "", "| Module | Slot category | Direct module unlock |", "| --- | --- | --- |"]
    for key, body in modules.items():
        lines.append(f"| {item(key)} | `{scalar(body, 'category')}` | {tech_grants('equipment_modules', key)} |")
    lines += ["", "OWB’s carrier special-project technology also enables the base-game "
              + " and ".join(f"`{key}`" for key in sorted(external)) + " definitions.", ""]
    lines += ["## Research nodes", "",
              "These technologies grant division templates, unlock units, equipment or modules, or change a unit’s equipment demand. "
              "Incoming paths follow arrows drawn by OWB. The Dependencies column gives the separately declared "
              "requirements and their source values. Consult the linked script for additional country, DLC, "
              "reward and availability rules.", ""]
    current = None
    for key in technologies:
        if key not in grant_nodes:
            continue
        path = files["technologies"][key]
        if path != current:
            if current is not None:
                lines.append("")
            lines += [f"### [{path.stem}](<{path.as_posix()}>)", "",
                      "| Research node | Incoming paths | Dependencies | Exclusive alternatives |",
                      "| --- | --- | --- | --- |"]
            current = path
        fields = dict(direct_blocks(technologies[key]))
        deps = demands(fields.get("dependencies", ""))
        row = [f'<a id="tech-{key}"></a>{item(key)}',
               "<br>".join(item(source) for source in incoming[key]) or "—",
               "<br>".join(f"{item(dep)} · {value}" for dep, value in deps) or "—",
               "<br>".join(item(other) for other in fields.get("XOR", fields.get("xor", "")).split()) or "—"]
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--preview", type=Path, help="verify imported generic English localization against OWB")
    args = parser.parse_args()
    data = generate(args.preview).encode("utf-8")
    if args.check:
        if REPORT.read_bytes() != data:
            raise SystemExit(f"Reference differs at {REPORT}")
    else:
        REPORT.write_bytes(data)
    print(REPORT)
