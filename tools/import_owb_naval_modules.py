"""Install and compare the complete installed OWB ship module catalogue."""
import argparse
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from import_owb_support import localization, rename_atoms
from import_owb_tech_levels import WORKSHOP, ASSETS, GAME, ROOT, SOURCE, named_block
from owb_research_ids import NAVAL_MODULE_FAMILIES, inventory


MODULES = "common/units/equipment/modules"
PARTS = "common/units/critical_parts"
PART_FILE = "owb_ship_critical_parts.txt"


def build():
    catalog = inventory()["equipment_modules"]
    if any(key != row["target"] for key, row in catalog.items()):
        raise ValueError("Review module IDs shared with another layer")
    layers = [GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT]
    original = (SOURCE / PARTS / "00_critical_parts.txt").read_text("utf-8-sig")
    parts = definitions(original, "critical_parts")
    host_parts = set()
    for layer in layers:
        for path in (layer / PARTS).glob("*.txt"):
            if path != ROOT / PARTS / PART_FILE:
                host_parts.update(definitions(path.read_text("utf-8-sig"), "critical_parts"))
    part_ids = {k: "owb_" + k if k in host_parts else k for k in parts}
    if host_parts.intersection(part_ids.values()):
        raise ValueError("A namespaced critical part already exists")
    outputs = {}
    def preserve(path, script, mapping):
        mapped = rename_atoms(script, mapping)
        if rename_atoms(mapped, {v: k for k, v in mapping.items()}) != script:
            raise ValueError(f"{path}: non-reversible critical part substitution")
        outputs[path] = mapped.encode("utf-8")
    preserve(f"{PARTS}/{PART_FILE}", original, part_ids)

    modules = {}
    for family in NAVAL_MODULE_FAMILIES:
        raw = (SOURCE / MODULES / f"00_ship_modules_{family}.txt").read_text("utf-8-sig")
        entries = definitions(raw, "equipment_modules")
        if modules.keys() & entries.keys():
            raise ValueError(f"Duplicate module in {family}")
        modules.update(entries)
        # Source categories also occur on vanilla slots (notably destroyer engines).
        # Imported hull slots use the corresponding OWB categories.
        family_categories = {re.search(r"\bcategory\s*=\s*(\w+)", body)[1] for body in entries.values()}
        preserve(f"{MODULES}/owb_ship_modules_{family}.txt", raw,
                 part_ids | {k: "owb_" + k for k in family_categories})
    if modules.keys() != catalog.keys() or len(modules) != 108:
        raise ValueError("Module catalogue differs from the installed OWB inventory")
    resources = definitions((ROOT / "common/resources/owb_production_resources.txt").read_text("utf-8-sig"), "resources")
    art = (SOURCE / "interface/equipmentdesignermoduleicons.gfx").read_text("utf-8-sig")
    bindings = {}
    categories = set()
    for key, body in modules.items():
        targets = set(re.findall(r"\b(?:parent|module)\s*=\s*(\w+)", body))
        if targets - modules.keys():
            raise ValueError(f"{key}: unresolved parent or conversion")
        for prop, group in direct_blocks(body):
            if prop == "critical_parts" and set(group.split()) - parts.keys():
                raise ValueError(f"{key}: unresolved critical part")
            if prop == "build_cost_resources" and set(re.findall(r"(\w+)\s*=", group)) - resources.keys():
                raise ValueError(f"{key}: unresolved resource")
        categories.add(re.search(r"\bcategory\s*=\s*(\w+)", body)[1])
        choices = [key] + re.findall(r"\bgfx\s*=\s*(\w+)", body)
        found = False
        for ident in choices:
            for prefix in ("GFX_SMI_", "GFX_EMI_"):
                name = prefix + ident
                if f'"{name}"' not in art:
                    continue
                found = True
                if name in bindings:
                    continue
                sprite = named_block(art, "spriteType", name)
                texture = re.search(r'texturefile\s*=\s*"([^"]+)"', sprite, re.I)[1]
                src = SOURCE / texture
                if src.is_file():
                    target = ASSETS + "/" + texture.removeprefix("gfx/interface/")
                    outputs[target] = src.read_bytes()
                    sprite = sprite.replace(texture, target)
                elif not (GAME / texture).is_file():
                    raise ValueError(f"{name}: missing {texture}")
                bindings[name] = sprite
        if not found:
            raise ValueError(f"{key}: no source module icon")
    outputs["interface/owb_ship_module_icons.gfx"] = (
        "spriteTypes = {\n" + "\n".join(bindings[k] for k in sorted(bindings)) + "\n}\n").encode()
    names = {k: k for k in modules}
    titles = {f"EQ_MOD_CAT_{k}_TITLE": f"EQ_MOD_CAT_owb_{k}_TITLE" for k in categories}
    loc, found = localization([GAME / "localisation/english/unit_l_english.yml",
                               SOURCE / "localisation/replace/technology_navalmodules_l_english.yml",
                               SOURCE / "localisation/replace/replace_navy_stuff_l_english.yml"],
                              names | part_ids | titles, [])
    if missing := (modules.keys() | titles.keys()) - found:
        raise ValueError(f"Review missing module labels: {missing}")
    outputs["localisation/english/owb_ship_modules_l_english.yml"] = loc
    for filename in ("tech_support", "tech_naval_modules", "tech_naval"):
        source = (SOURCE / f"common/technologies/{filename}.txt").read_text("utf-8-sig")
        enabled = {k for body in definitions(source, "technologies").values()
                   for prop, group in direct_blocks(body) if prop == "enable_equipment_modules" for k in group.split()}
        if missing := enabled - modules.keys():
            raise ValueError(f"{filename}: unknown module unlocks {missing}")
        if filename == "tech_support" and enabled != {f"ship_pd_module_{i}" for i in range(2, 8)}:
            raise ValueError("Review Support point defence unlocks")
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
        raise SystemExit("OWB ship modules differ:\n" + "\n".join(changed))
    print(f"108 modules and 13 critical parts verified across {len(outputs)} files, {len(changed)} differences.")


if __name__ == "__main__":
    main()
