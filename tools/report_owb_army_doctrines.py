"""Reproduce the installed OWB army doctrine tables and graphs in GUI order."""
import argparse
import re
from collections import Counter
from html import escape
from pathlib import Path

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from import_owb_tech_levels import ROOT, SOURCE, named_block


REPORT = ROOT / "documentation/OWB Army Doctrines.md"
PAGE = "fallout_land_doctrine_folder"
LOC = SOURCE / "localisation"
TECH_LOC = LOC / "english/Technology_and_Equipment"


def english(path):
    return dict(re.findall(r'^\s*([\w.-]+):\d*\s*"(.*)"\s*(?:#.*)?$', path.read_text("utf-8-sig"), re.M))


def visible(value):
    value = re.sub("§.", "", value).replace(r'\"', '"').replace(r"\n", "\n").strip("\n")
    return escape(value, quote=False).replace("|", "&#124;").replace("\n", "<br>")


def page_widgets(root):
    gui = (root / "interface/countrytechtreeview.gui").read_text("utf-8-sig")
    panel = named_block(strip_comments(gui), "containerWindowType", PAGE)
    widgets = {}
    for kind, body in direct_blocks(panel[panel.index("{") + 1:-1]):
        if kind.lower() not in ("instanttextboxtype", "gridboxtype"):
            continue
        props = dict(re.findall(r'\b(name|text|pdx_tooltip)\s*=\s*"([^"]+)"', body.split("background =")[0]))
        position = re.search(r'position\s*=\s*\{\s*x\s*=\s*(-?\d+)\s+y\s*=\s*(-?\d+)', body)
        widgets[props["name"]] = (int(position[1]), int(position[2]), props)
    return widgets


def generate(preview):
    loc = english(TECH_LOC / "technology_doctrines_l_english.yml")
    loc.update(english(TECH_LOC / "technology_robotics_l_english.yml"))
    loc.update(english(LOC / "replace/technology_engineering_l_english.yml"))
    widgets = page_widgets(SOURCE)
    records = definitions((SOURCE / "common/technologies/tech_fallout_land_doctrine.txt").read_text("utf-8-sig"),
                          "technologies")
    grids = sorted((x, key.removesuffix("_tree")) for key, (x, _, props) in widgets.items() if "text" not in props)
    roots = {root for _, root in grids}
    positions, edges, excludes, dependencies, tooltips = {}, {}, {}, {}, {}
    for key, body in records.items():
        fields = dict(direct_blocks(body))
        xy = re.search(r"position\s*=\s*\{\s*x\s*=\s*(-?\d+)\s+y\s*=\s*(-?\d+)", fields["folder"])
        positions[key] = (int(xy[2]), int(xy[1]))
        edges[key] = re.findall(r"\bleads_to_tech\s*=\s*(\w+)", body)
        excludes[key] = set(fields.get("XOR", "").split())
        dependencies[key] = re.findall(r"(\w+)\s*=", fields.get("dependencies", ""))
        tooltips[key] = re.findall(r"\bcustom_(?:effect|modifier)_tooltip\s*=\s*(\w+)", body)

    if preview:
        live = english(preview / "localisation/english/owb_creature_research_l_english.yml")
        installed_widgets = page_widgets(preview)
        for key, (x, y, props) in widgets.items():
            ix, iy, current = installed_widgets[key]
            if (x, y) != (ix, iy):
                raise ValueError(f"{key} moved from {(x, y)} to {(ix, iy)}")
            for field in ("text", "pdx_tooltip"):
                if field in props and loc[props[field]] != live[current[field]]:
                    raise ValueError(f"{key} has different {field} text in the preview")
        for key in records:
            for label in (key, key + "_desc", *tooltips[key]):
                if loc[label] != live[label]:
                    raise ValueError(f"{label} differs in the preview")

    lines = ["# Old World Blues army doctrines", "",
             "OWB 5.1.13 places these five doctrines side by side. Each opening technology excludes the other four. "
             "The tables follow the screen from left to right and each tree from top to bottom. "
             "Titles, descriptions and hover text use OWB’s English wording. Color codes are omitted and "
             "stockpile expressions retain their source placeholders.", "",
             "In each graph, arrows follow research paths and dotted lines between alternatives mark exclusive "
             "choices. Boxes marked *External* connect additional prerequisites from other research pages.", ""]
    locks = {}
    for key, body in records.items():
        allow = dict(direct_blocks(body)).get("allow", "")
        if allow:
            pattern = r"NOT\s*=\s*\{\s*has_tech\s*=\s*(\w+)\s*\}"
            if re.sub(pattern, "", allow).strip():
                raise ValueError(f"Review the research conditions for {key}")
            locks[key] = re.findall(pattern, allow)
    if set(locks) != roots | {"mechanized_offensive_doctrine"} or any(
            locks[root] != ["grunt_level_radio_unlock_tech", "advanced_cnc_focus_doctrine"] for root in roots
    ) or locks["mechanized_offensive_doctrine"] != ["grunt_level_radio_unlock_tech"]:
        raise ValueError("The opening or Mechanised Forces research conditions have changed")
    lines += ["Owning **Portable Radios** or **Robotic Commander Proxies** blocks selection of each opening "
              "technology. Portable Radios also blocks **Mechanised Forces** in Conventional Warfare.", ""]
    covered = Counter()
    for index, (left, root) in enumerate(grids):
        right = grids[index + 1][0] if index + 1 < len(grids) else float("inf")
        column = sorted((y, x, props) for x, y, props in widgets.values() if left <= x < right and "text" in props)
        title, introduction, *captions = [props for _, _, props in column]
        lines += ["## " + visible(loc[title["text"]]), "", visible(loc[introduction["text"]]), ""]
        if captions:
            lines += ["| Branch caption | Hover text |", "| --- | --- |"]
            lines += [f"| {visible(loc[p['text']])} | {visible(loc[p['pdx_tooltip']])} |" for p in captions]
            lines.append("")

        members, pending = set(), [root]
        while pending:
            key = pending.pop()
            if key not in members:
                members.add(key)
                pending.extend(edges[key])
        covered.update(members)
        if excludes[root] != roots - {root}:
            raise ValueError(f"Different opening exclusions for {root}")
        cells = {positions[key]: key for key in members}
        if len(cells) != len(members) or {x for _, x in cells} != {-2, 0, 2}:
            raise ValueError(f"Review the {root} grid layout")
        lines += ["| Left | Centre | Right |", "| --- | --- | --- |"]
        for y in sorted({y for y, _ in cells}):
            row = []
            for x in (-2, 0, 2):
                key = cells.get((y, x))
                row.append(f"**{visible(loc[key])}**<br>{visible(loc[key + '_desc'])}" if key else "")
            lines.append("| " + " | ".join(row) + " |")
        ordered = sorted(members, key=positions.get)
        effects = [(key, tip) for key in ordered for tip in tooltips[key]]
        if effects:
            lines += ["", "| Technology | Additional effect text |", "| --- | --- |"]
            lines += [f"| {visible(loc[key])} | {visible(loc[tip])} |" for key, tip in effects]
        lines += ["", "```mermaid", "flowchart TD"]
        for key in ordered:
            lines.append(f'  {key}["{visible(loc[key]).replace(chr(34), "#quot;")}"]')
        for key in sorted({dep for node in members for dep in dependencies[node]}):
            lines.append(f'  {key}["External · {visible(loc[key])}"]')
        for key in ordered:
            for child in edges[key]:
                lines.append(f"  {key} --> {child}")
            for dep in dependencies[key]:
                lines.append(f"  {dep} --> {key}")
        excluded_pairs = {tuple(sorted((key, other))) for key in members for other in excludes[key] & members}
        for a, b in sorted(excluded_pairs):
            lines.append(f"  {a} -.- {b}")
        lines += ["```", ""]
    if covered != Counter(records.keys()):
        raise ValueError("Each installed doctrine technology must occur in one table and graph")
    lines += ["## Installed sources", ""]
    for label, path in (("Doctrine definitions", SOURCE / "common/technologies/tech_fallout_land_doctrine.txt"),
                        ("Screen layout", SOURCE / "interface/countrytechtreeview.gui"),
                        ("English wording", TECH_LOC / "technology_doctrines_l_english.yml")):
        lines.append(f"- [{label}](<{path.as_posix()}>)")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--preview", type=Path, help="also verify every doctrine label and GUI text binding")
    args = parser.parse_args()
    data = generate(args.preview).encode("utf-8")
    if args.check:
        if REPORT.read_bytes() != data:
            raise SystemExit(f"Doctrine reference differs at {REPORT}")
    else:
        REPORT.write_bytes(data)
    print(REPORT)
