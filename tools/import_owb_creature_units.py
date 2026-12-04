"""Install source creature battalions, template rewards, counters and map actors."""
from __future__ import annotations

import argparse
from pathlib import Path
import re

from import_owb_creature_equipment import definitions, source_outputs as equipment_outputs
from import_owb_tech_levels import WORKSHOP, ROOT, SOURCE, GAME, named_block
from check_champion_formation_links import strip_comments, direct_blocks
from validate_hoi4_mod import matching_brace


MODEL_DIR = "gfx/models/owbentity"


def model_record(text, kind, name):
    # Keep offsets and the original source text, including comments containing braces.
    masked = re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*',
                    lambda m: " " * len(m[0]) if m[0].startswith("#") else m[0], text)
    pattern = rf'(?m)^[ \t]*{kind}\s*=\s*(\{{)\s*name\s*=\s*"{re.escape(name)}"'
    matches = list(re.finditer(pattern, masked))
    if len(matches) != 1:
        raise ValueError(f"Expected one {kind} named {name}, found {len(matches)}")
    match = matches[0]
    end = matching_brace(masked, match.start(1))
    if end is None:
        raise ValueError(f"Unclosed {kind} named {name}")
    return text[match.start():end + 1]


def model_outputs(sprites, family="creature", include_levels=False, extra_entities=""):
    outputs = {}
    source_dir = SOURCE / MODEL_DIR
    jango = (source_dir / "jango_owb_base_entity.asset").read_text("utf-8-sig")
    infantry = (source_dir / "owb_base_entity.asset").read_text("utf-8-sig")
    entities, meshes = {}, set()
    source_entities = "\n".join((infantry, jango, extra_entities))
    vanilla = (GAME / "gfx/entities/units_infantry.asset").read_text("utf-8-sig")

    def use_entity(name):
        if name in entities:
            return
        pattern = rf'\bname\s*=\s*"{name}"'
        if not re.search(pattern, source_entities):
            if not re.search(pattern, vanilla):
                raise ValueError(f"Unknown actor attachment {name}")
            return
        text = model_record(source_entities, "entity", name)
        meshes.update(re.findall(r'\bpdxmesh\s*=\s*"([^"]+)"', strip_comments(text)))
        children = re.findall(r'=\s*"(\w+_entity)"', strip_comments(text))
        for other in children:
            if other != name:
                use_entity(other)
        entities[name] = text

    if include_levels:
        variants = re.findall(r'\bname\s*=\s*"((?:' + "|".join(sorted(sprites)) + r')_\d+)_entity"', infantry + jango)
        sprites = sprites | set(variants)
    for sprite in sorted(sprites - {"infantry"}):
        use_entity(sprite + "_entity")
    outputs[f"{MODEL_DIR}/owb_{family}_units.asset"] = ("\n\n".join(entities.values()) + "\n").encode()
    animation_ids = set()
    mesh_defs = []
    for path in sorted(source_dir.rglob("*.gfx")):
        source = path.read_text("utf-8-sig")
        for name in sorted(meshes.copy()):
            if not re.search(rf'\bname\s*=\s*"{name}"', source):
                continue
            mesh = model_record(source, "pdxmesh", name)
            mesh_defs.append(mesh)
            meshes.remove(name)
            mesh_path = re.search(r'\bfile\s*=\s*"([^"]+)"', mesh)[1]
            outputs[mesh_path] = (SOURCE / mesh_path).read_bytes()
            clean = strip_comments(mesh)
            animation_ids.update(re.findall(r'\btype\s*=\s*"([^"]+)"', clean))
            for texture in re.findall(r'\btexture_\w+\s*=\s*"([^"]+)"', clean):
                asset = (Path(mesh_path).parent / texture).as_posix()
                src = SOURCE / asset
                if not src.is_file():
                    # The empty laser beam mesh names textures from OWB's power armour directory.
                    matches = list(source_dir.rglob(texture))
                    if len(matches) != 1:
                        raise ValueError(f"{name}: ambiguous or missing mesh texture {texture}: {matches}")
                    src = matches[0]
                outputs[asset] = src.read_bytes()
    if meshes:
        raise ValueError(f"Unknown source meshes {meshes}")
    outputs[f"{MODEL_DIR}/owb_{family}_units.gfx"] = ("objectTypes = {\n" + "\n".join(mesh_defs) + "\n}\n").encode()
    animations = []
    for path in sorted(source_dir.glob("*anim*.asset")):
        source = path.read_text("utf-8-sig")
        for name in sorted(animation_ids.copy()):
            if not re.search(rf'\bname\s*=\s*"{name}"', source):
                continue
            block = model_record(source, "animation", name)
            filename = re.search(r'\bfile\s*=\s*"([^"]+)"', block)[1]
            relative = (Path(MODEL_DIR) / filename).as_posix()
            outputs[relative] = (SOURCE / relative).read_bytes()
            animation_ids.remove(name)
            animations.append(block)
    if animation_ids:
        raise ValueError(f"Unknown animations {animation_ids}")
    outputs[f"{MODEL_DIR}/owb_{family}_animations.asset"] = ("\n".join(animations) + "\n").encode()
    return outputs


def source_outputs():
    outputs = {}
    rel = "common/units/creatures.txt"
    raw = (SOURCE / rel).read_bytes()
    units = definitions(raw.decode("utf-8-sig"), "sub_units")
    _, equipment = equipment_outputs()
    outputs["common/units/owb_creatures.txt"] = raw
    categories, sprites = set(), set()
    for name, body in units.items():
        blocks = dict(direct_blocks(body))
        required = set(re.findall(r"(\w+)\s*=", blocks["need"]))
        required.update(re.findall(r"\btransport\s*=\s*(\w+)", body))
        required.update(blocks.get("essential", "").split())
        if unknown := required - equipment.keys():
            raise ValueError(f"{name} requires missing equipment {unknown}")
        categories.update(blocks["categories"].split())
        sprites.add(re.search(r"\bsprite\s*=\s*(\w+)", body)[1])
    outputs.update(model_outputs(sprites))
    # Register only categories absent from the inherited catalogue.
    registered = set()
    files = {}
    for layer in (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT):
        for path in (layer / "common/unit_tags").glob("*.txt"):
            if path.name != "owb_creature_categories.txt":
                files[path.name] = path
    for path in files.values():
        for key, body in direct_blocks(strip_comments(path.read_text("utf-8-sig"))):
            if key == "sub_unit_categories":
                registered.update(body.split())
    added = sorted(categories - registered)
    outputs["common/unit_tags/owb_creature_categories.txt"] = (
        "sub_unit_categories = {\n\t" + "\n\t".join(added) + "\n}\n").encode()
    terrain = definitions((SOURCE / "common/terrain/00_terrain.txt").read_text("utf-8-sig"), "categories")
    outputs["common/terrain/owb_creature_terrain.txt"] = (
        "categories = {\n\tradiation = {" + terrain["radiation"] + "}\n}\n").encode()
    tech = (SOURCE / "common/technologies/tech_creatures.txt").read_text("utf-8-sig")
    for ident, body in definitions(tech, "technologies").items():
        for field, targets in direct_blocks(body):
            if field in ("enable_subunits", "enable_equipments"):
                allowed = units if field == "enable_subunits" else equipment
                if missing := set(targets.split()) - allowed.keys():
                    raise ValueError(f"{ident} has unresolved {field}: {missing}")
    template_names = set(re.findall(r'\bload_oob\s*=\s*"([^"]+)"', strip_comments(tech)))
    for name in template_names:
        rel = f"history/units/{name}.txt"
        outputs[rel] = (SOURCE / rel).read_bytes()
        template = definitions(outputs[rel].decode("utf-8-sig"), "division_template")
        regiments = set(re.findall(r"(\w+)\s*=\s*\{", template["regiments"]))
        if not regiments or regiments - units.keys():
            raise ValueError(f"Invalid regiments in {name}: {regiments}")
    loc = (SOURCE / "localisation/replace/fallout_units_l_english.yml").read_text("utf-8-sig")
    keys = set(added) | {name + suffix for name in units for suffix in ("", "_short", "_desc")}
    lines = [line for line in loc.splitlines() if line.strip().split(":")[0] in keys]
    terrain_loc = (SOURCE / "localisation/replace/replace_terrain_l_english.yml").read_text("utf-8-sig")
    lines += [line for line in terrain_loc.splitlines() if line.strip().split(":")[0] in ("radiation", "radiation_desc")]
    outputs["localisation/english/owb_creature_units_l_english.yml"] = (
        "l_english:\n" + "\n".join(lines) + "\n").encode("utf-8-sig")

    gfx = (SOURCE / "interface/z_fallout_units.gfx").read_text("utf-8-sig")
    icons = []
    for unit in units:
        for name in re.findall(rf'name\s*=\s*"(GFX_unit_{unit}_icon_\w+)"', gfx):
            block = named_block(gfx, "spriteType", name)
            texture = re.search(r'texturefile\s*=\s*"([^"]+)"', block, re.I)[1]
            path = "gfx/interface/owb_baseline/" + texture.removeprefix("gfx/interface/")
            outputs[path] = (SOURCE / texture).read_bytes()
            icons.append(block.replace(texture, path))
    outputs["interface/owb_creature_counters.gfx"] = ("spriteTypes = {\n" + "\n".join(icons) + "\n}\n").encode()
    return outputs, units, template_names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs, units, templates = source_outputs()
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
        raise SystemExit("OWB creature files differ:\n" + "\n".join(changes))
    print(f"{len(units)} units, {len(templates)} template rewards, {len(outputs)} files, {len(changes)} differences.")


if __name__ == "__main__":
    main()
