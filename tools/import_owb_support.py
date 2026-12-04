"""Import OWB support companies and the complete equipment families that supply them."""
from __future__ import annotations

import argparse
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions
from import_owb_tech_levels import WORKSHOP, SOURCE, ROOT, GAME, named_block
from owb_research_ids import SUPPORT_EQUIPMENT, SUPPORT_UNITS, inventory


def rename_atoms(text, mapping):
    """Rewrite exact script IDs while preserving strings, comments and type names."""
    tokens = r'#[^\r\n]*|"(?:\\.|[^"\\])*"|\b\w+\b'
    return re.sub(tokens, lambda match: mapping.get(match[0], match[0]), text)


def map_support_types(body, units):
    """Keep template exclusions attached to the imported company's support group."""
    def replace(match):
        key = match[2]
        return match[1] + (units[key]["target"] if key in units else key)

    return re.sub(r"(?m)^(\s*same_support_type\s*=\s*)(\w+)", replace, body)


def localization(paths, mapping, extra_keys):
    want = {key + suffix: target + suffix for key, target in mapping.items()
            for suffix in ("", "_short", "_desc")}
    want.update({key: key for key in extra_keys})
    selected = {}
    for path in paths:
        for line in path.read_text("utf-8-sig").splitlines():
            match = re.match(r"(\s*)([\w.-]+)(:.*)", line)
            if match and match[2] in want:
                # Keep any localized cross-reference attached to the imported definition.
                body = re.sub(r"\$(\w+)\$", lambda m: "$" + want.get(m[1], m[1]) + "$", match[3])
                selected[match[2]] = match[1] + want[match[2]] + body
    return ("l_english:\n" + "\n".join(selected.values()) + "\n").encode("utf-8-sig"), selected.keys()


def unit_categories(units, own_file, extra=()):
    used = {c for body in units.values() for prop, group in direct_blocks(body)
            if prop == "categories" for c in group.split()}
    used.update(extra)
    files = {}
    for layer in (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT):
        for path in (layer / "common/unit_tags").glob("*.txt"):
            if path.name != own_file:
                files[path.name] = path
    for path in files.values():
        for prop, body in direct_blocks(strip_comments(path.read_text("utf-8-sig"))):
            if prop == "sub_unit_categories":
                used.difference_update(body.split())
    return sorted(used)


def equipment_links(equipment, units):
    resources = definitions((ROOT / "common/resources/owb_production_resources.txt").read_text("utf-8-sig"),
                            "resources")
    for ident, body in equipment.items():
        links = re.findall(r"\b(?:parent|archetype)\s*=\s*(\w+)", body)
        if missing := set(links) - equipment.keys():
            raise ValueError(f"{ident} points to missing equipment {missing}")
        for prop, group in direct_blocks(body):
            if prop == "resources":
                if missing := set(re.findall(r"(\w+)\s*=", group)) - resources.keys():
                    raise ValueError(f"{ident} requires undefined materials {missing}")
    for ident, body in units.items():
        groups = dict(direct_blocks(body))
        need = set(re.findall(r"(\w+)\s*=", groups["need"]))
        need.update(groups.get("essential", "").split())
        need.update(re.findall(r"\btransport\s*=\s*(\w+)", body))
        if missing := need - equipment.keys():
            raise ValueError(f"{ident} requires undefined equipment {missing}")


def source_outputs():
    catalog = inventory()
    outputs = {}
    eq_map, unit_map = {}, {}
    equipment, units = {}, {}
    for folder, files, domain, mapping, records in [
        (EQUIPMENT_DIR, SUPPORT_EQUIPMENT, "equipments", eq_map, equipment),
        ("common/units", SUPPORT_UNITS, "sub_units", unit_map, units),
    ]:
        sources = {}
        for filename in files:
            src = SOURCE / folder / (filename + ".txt")
            text = src.read_bytes().decode("utf-8")
            sources[filename] = text
            for key in definitions(text.lstrip("\ufeff"), domain):
                mapping[key] = catalog[domain][key]["target"]
        replacements = {key: value for key, value in (eq_map | mapping).items() if key != value}
        for filename, text in sources.items():
            adapted = rename_atoms(text, replacements)
            reverse = {value: key for key, value in replacements.items()}
            if rename_atoms(adapted, reverse) != text:
                raise ValueError(f"Non-reversible identifier change in {filename}")
            outputs[f"{folder}/owb_{filename}.txt"] = adapted.encode("utf-8")
            records.update(definitions(adapted.lstrip("\ufeff"), domain))
    equipment_links(equipment, units)
    categories = unit_categories(units, "owb_support_categories.txt")
    outputs["common/unit_tags/owb_support_categories.txt"] = (
        "sub_unit_categories = {\n\t" + "\n\t".join(categories) + "\n}\n").encode()
    loc_dir = SOURCE / "localisation/replace"
    loc, names = localization([loc_dir / "replace_equipment_l_english.yml",
                               loc_dir / "fallout_equipment_l_english.yml",
                               loc_dir / "fallout_units_l_english.yml"], eq_map | unit_map, categories)
    missing_names = set(eq_map | unit_map) - names
    if missing_names != {"bubblefish_heavy_motorized_equipment"}:
        raise ValueError(f"Review source localization coverage {missing_names}")
    outputs["localisation/english/owb_support_l_english.yml"] = loc
    source_gfx = (SOURCE / "interface/z_fallout_units.gfx").read_text("utf-8-sig")
    icons = []
    for unit, target in unit_map.items():
        for sprite in re.findall(rf'name\s*=\s*"(GFX_unit_{unit}_\w+)"', source_gfx):
            block = named_block(source_gfx, "spriteType", sprite)
            texture = re.search(r'texturefile\s*=\s*"([^"]+)"', block, re.I)[1]
            asset = "gfx/interface/owb_baseline/" + texture.removeprefix("gfx/interface/")
            src = SOURCE / texture
            if not src.is_file():
                src = GAME / texture
            outputs[asset] = src.read_bytes()
            icons.append(block.replace(sprite, sprite.replace(f"GFX_unit_{unit}_", f"GFX_unit_{target}_"))
                         .replace(texture, asset))
    outputs["interface/owb_support_counters.gfx"] = ("spriteTypes = {\n" + "\n".join(icons) + "\n}\n").encode()
    return outputs, eq_map, unit_map


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs, equipment, companies = source_outputs()
    changes = []
    for rel, data in outputs.items():
        path = ROOT / rel
        if path.is_file() and path.read_bytes() == data:
            continue
        changes.append(rel)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if args.check and changes:
        raise SystemExit("OWB support differs:\n" + "\n".join(changes))
    print(f"{len(equipment)} equipment definitions, {len(companies)} support companies, {len(changes)} differences.")


if __name__ == "__main__":
    main()
