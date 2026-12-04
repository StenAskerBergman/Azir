"""Reproduce OWB warship hulls, naval units, native designer layouts and art."""
import argparse
import re

from check_champion_formation_links import strip_comments, direct_blocks
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions, inherited_file
from import_owb_naval_modules import MODULES, PARTS, PART_FILE
from import_owb_support import localization, rename_atoms, equipment_links, unit_categories
from import_owb_tech_levels import ROOT, SOURCE, GAME, ASSETS
from owb_research_ids import inventory, HULL_FAMILIES, SHIP_UNITS, NAVAL_MODULE_FAMILIES


def check_defaults(hulls, modules, equipment_ids):
    """Resolve the source's parent slots, explicit aliases and inherited defaults."""
    designs = {}
    issues = set()
    for key, body in hulls.items():
        lineage = re.search(r"\bparent\s*=\s*(\w+)", body) or re.search(r"\barchetype\s*=\s*(\w+)", body)
        slots, defaults = (d.copy() for d in designs[lineage[1]]) if lineage else ({}, {})
        groups = dict(direct_blocks(body))
        slot_block = groups.get("module_slots", "")
        for slot, spec in direct_blocks(slot_block):
            slots[slot] = set(dict(direct_blocks(spec))["allowed_module_categories"].split())
        for slot, alias in re.findall(r"(?m)^\s*(\w+_slot(?:_\d+)?)\s*=\s*(\w+)\b", slot_block):
            if alias != "inherit":
                slots[slot] = slots[alias]
        defaults.update(re.findall(r"(\w+)\s*=\s*(\w+)", groups.get("default_modules", "")))
        for slot, module in defaults.items():
            if module != "empty" and modules[module] not in slots.get(slot, set()):
                issues.add((key, slot, module))
        designs[key] = slots, defaults
    expected = {(equipment_ids["ship_hull_medium_2"], "front_1_custom_slot", "medium_ship_subsurface_module_1")}
    if issues != expected:
        raise ValueError(f"Review OWB default fittings: {sorted(issues)}")


def build():
    catalog = inventory()
    outputs = {}
    source_hulls = {}
    for family in HULL_FAMILIES:
        filename = f"ship_hull_{family}.txt"
        source_hulls[filename] = (SOURCE / EQUIPMENT_DIR / filename).read_bytes().decode("utf-8")
    equipment_ids = {k: catalog["equipments"][k]["target"] for raw in source_hulls.values()
                     for k in definitions(raw, "equipments")}

    modules = {}
    for family in NAVAL_MODULE_FAMILIES:
        path = ROOT / MODULES / f"owb_ship_modules_{family}.txt"
        for key, body in definitions(path.read_text("utf-8-sig"), "equipment_modules").items():
            modules[key] = re.search(r"\bcategory\s*=\s*(\w+)", body)[1]
    categories = {key.removeprefix("owb_"): key for key in modules.values()}
    parts = definitions((ROOT / PARTS / PART_FILE).read_text("utf-8-sig"), "critical_parts")
    part_ids = {k.removeprefix("owb_"): k for k in parts}
    upgrades_rel = f"{EQUIPMENT_DIR}/upgrades/naval_upgrades.txt"
    own = ROOT / upgrades_rel
    effective = own if own.exists() else inherited_file(upgrades_rel)
    original_upgrades, installed_upgrades = [definitions(f.read_text("utf-8-sig"), "upgrades")
                                             for f in (SOURCE / upgrades_rel, effective)]

    def preserve(path, raw, mapping):
        mapped = rename_atoms(raw, mapping)
        if rename_atoms(mapped, {v: k for k, v in mapping.items()}) != raw:
            raise ValueError(f"{path}: non-reversible substitution")
        outputs[path] = mapped.encode()
        return mapped

    hulls, units = {}, {}
    for filename, raw in source_hulls.items():
        mapped = preserve(f"{EQUIPMENT_DIR}/owb_{filename}", raw, equipment_ids | categories)
        hulls.update(definitions(mapped, "equipments"))
    for hull, body in hulls.items():
        for field, group in direct_blocks(body):
            if field == "default_modules":
                targets = set(re.findall(r"=\s*(\w+)", group)) - {"empty"}
                if missing := targets - modules.keys():
                    raise ValueError(f"{hull}: unresolved default modules {missing}")
            if field == "upgrades":
                for key in group.split():
                    if original_upgrades[key].split() != installed_upgrades[key].split():
                        raise ValueError(f"{hull}: {key} differs from OWB")
            if field == "module_slots":
                for slot, spec in direct_blocks(group):
                    allowed = dict(direct_blocks(spec))["allowed_module_categories"].split()
                    if set(allowed) - set(modules.values()):
                        raise ValueError(f"{hull}: unknown module category in {slot}")
    check_defaults(hulls, modules, equipment_ids)
    for filename in SHIP_UNITS:
        raw = (SOURCE / f"common/units/{filename}.txt").read_bytes().decode("utf-8")
        script = preserve(f"common/units/owb_{filename}.txt", raw, equipment_ids | part_ids)
        units.update(definitions(script, "sub_units"))
    for key, body in units.items():
        if key != catalog["sub_units"][key]["target"]:
            raise ValueError(f"Ship unit ID collision for {key}")
        if set(dict(direct_blocks(body))["critical_parts"].split()) - parts.keys():
            raise ValueError(f"{key}: unresolved critical damage")
    equipment_links(hulls, units)
    cat_file = "owb_ship_categories.txt"
    research_categories = set()
    for filename in ("tech_naval", "tech_naval_modules"):
        techs = definitions((SOURCE / f"common/technologies/{filename}.txt").read_text("utf-8-sig"), "technologies")
        for body in techs.values():
            research_categories.update(k for k, _ in direct_blocks(body) if k.startswith("category_"))
    missing_categories = unit_categories(units, cat_file, research_categories)
    if missing_categories:
        outputs["common/unit_tags/" + cat_file] = (
            "sub_unit_categories = {\n" + "\n".join("\t" + k for k in missing_categories) + "\n}\n").encode()
    loc_dir = SOURCE / "localisation"
    names = equipment_ids | {k: k for k in units}
    loc, found = localization([GAME / "localisation/english/equip_naval_l_english.yml",
                               loc_dir / "replace/fallout_units_l_english.yml",
                               loc_dir / "replace/replace_navy_stuff_l_english.yml",
                               loc_dir / "english/fallout_naval_equipment_unique_l_english.yml"], names, missing_categories)
    if missing := names.keys() - found:
        raise ValueError(f"Review unnamed ship records {missing}")
    outputs["localisation/english/owb_ships_l_english.yml"] = loc

    # Keep the native map actors. Their source names point at standard game ship meshes.
    entity_file = SOURCE / "gfx/entities/units_ships.asset"
    actors = []
    for kind, body in direct_blocks(strip_comments(entity_file.read_text("utf-8-sig"))):
        if kind == "entity" and re.match(r'\s*name\s*=\s*"(' + "|".join(units) + r')_entity"', body):
            actors.append(f"entity = {{{body}}}")
    if len(actors) != len(units):
        raise ValueError("Missing OWB map actor")
    outputs["gfx/entities/owb_ships.asset"] = ("\n\n".join(actors) + "\n").encode()

    designer_sprites = set()
    for family in HULL_FAMILIES:
        key = f"ship_hull_{family}"
        target = equipment_ids[key]
        path = f"interface/equipmentdesigner/ships/{key}.gui"
        gui = (SOURCE / path).read_text("utf-8-sig")
        gui = gui.replace(f'"equipment_designer_{key}"', f'"equipment_designer_{target}"')
        gui = re.sub(r'(\bname\s*=\s*")(\w+)(@highlight)?(")',
                     lambda m: m[1] + categories.get(m[2], m[2]) + (m[3] or "") + m[4], gui)
        used = set(re.findall(r'\bspriteType\s*=\s*"(GFX_(?:SM|SD)_[^"]+)"', strip_comments(gui)))
        designer_sprites.update(used)
        for name in used:
            gui = gui.replace(f'"{name}"', '"' + name.replace("GFX_", "GFX_owb_", 1) + '"')
        outputs[f"interface/equipmentdesigner/ships/owb_{key}.gui"] = gui.encode()

    bindings = {}
    def add_sprite(kind, body, name, target):
        texture = re.search(r'\btexturefile\s*=\s*"([^"]+)"', body, re.I)[1]
        asset = ASSETS + "/" + texture.removeprefix("gfx/interface/")
        src = SOURCE / texture
        if not src.is_file():
            src = GAME / texture
        outputs[asset] = src.read_bytes()
        bindings[target] = f"{kind} = {{" + body.replace(f'"{name}"', f'"{target}"').replace(texture, asset) + "}"

    src_files = ["z_fallout_naval_equipment", "z_fallout_subuniticons", "navalcombat", "z_fallout_texticons",
                 "equipmentdesignermodules", "equipmentdesignerview"]
    for filename in src_files:
        rel = f"interface/{filename}.gfx"
        path = SOURCE / rel
        if not path.is_file():
            path = GAME / rel
        for wrapper, group in direct_blocks(strip_comments(path.read_text("utf-8-sig"))):
            if wrapper.lower() != "spritetypes":
                continue
            for kind, body in direct_blocks(group):
                match = re.search(r'\bname\s*=\s*"([^"]+)"', body)
                if not match:
                    continue
                name = match[1]
                if name in designer_sprites:
                    add_sprite(kind, body, name, name.replace("GFX_", "GFX_owb_", 1))
                elif filename == "z_fallout_naval_equipment":
                    key = name.removeprefix("GFX_").removesuffix("_medium")
                    add_sprite(kind, body, name, f"GFX_{equipment_ids[key]}_medium")
                elif any(unit in name for unit in units):
                    add_sprite(kind, body, name, name)
    for name in designer_sprites:
        if name.replace("GFX_", "GFX_owb_", 1) not in bindings:
            raise ValueError(f"Missing ship designer sprite {name}")
    outputs["interface/owb_ship_art.gfx"] = ("spriteTypes = {\n" + "\n".join(bindings.values()) + "\n}\n").encode()
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs = build()
    changed = []
    for rel, data in outputs.items():
        path = ROOT / rel
        if path.is_file() and path.read_bytes() == data:
            continue
        changed.append(rel)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if args.check and changed:
        raise SystemExit("OWB ships differ:\n" + "\n".join(changed))
    print(f"22 hull definitions, four ship units, {len(outputs)} files, {len(changed)} differences.")


if __name__ == "__main__":
    main()
