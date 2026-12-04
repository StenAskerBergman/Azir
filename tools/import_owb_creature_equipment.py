"""Reproduce OWB creature equipment costs, families and production resources in Azir."""
from __future__ import annotations

import argparse
from io import BytesIO
import re

from PIL import Image
from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import WORKSHOP, SOURCE, ROOT, GAME


EQUIPMENT_DIR = "common/units/equipment"
EQUIPMENT_FILES = (
    "cre_amphibious_eq", "cre_beast_eq", "cre_burrowing_eq", "cre_deathclaw_eq",
    "cre_deathclaw_special_eq", "cre_feral_eq", "cre_insect_eq",
)


def definitions(text, wrapper):
    groups = [body for key, body in direct_blocks(strip_comments(text)) if key == wrapper]
    if len(groups) != 1:
        raise ValueError(f"Expected one {wrapper} block")
    return dict(direct_blocks(groups[0]))


def inherited_file(relative):
    for layer in (WORKSHOP / "3297129305", WORKSHOP / "3032467701", GAME):
        if (layer / relative).is_file():
            return layer / relative
    raise FileNotFoundError(relative)


def combined_strip(original, extra, original_frames, extra_frames):
    with Image.open(original) as base, Image.open(extra) as addon:
        width, height = base.size
        if width % original_frames or addon.size != (width // original_frames * extra_frames, height):
            raise ValueError(f"Incompatible resource sheets: {base.size} and {addon.size}")
        sheet = Image.new("RGBA", (width + addon.width, height))
        sheet.paste(base.convert("RGBA"), (0, 0))
        sheet.paste(addon.convert("RGBA"), (width, 0))
    data = BytesIO()
    sheet.save(data, format="DDS")
    return data.getvalue()


def resource_outputs():
    rel = "common/resources/00_resources.txt"
    base = definitions(inherited_file(rel).read_text("utf-8-sig"), "resources")
    source = (SOURCE / rel).read_text("utf-8-sig")
    extra = definitions(source, "resources")
    if base.keys() & extra.keys():
        raise ValueError("A source material already exists in the inherited resource catalogue")

    def frames(records):
        return sorted(int(re.search(r"\bicon_frame\s*=\s*(\d+)", body)[1]) for body in records.values())

    if frames(base) != list(range(1, len(base) + 1)) or frames(extra) != list(range(1, len(extra) + 1)):
        raise ValueError("Resource frame numbering changed")
    source = re.sub(r"(icon_frame\s*=\s*)(\d+)", lambda m: m[1] + str(len(base) + int(m[2])), source)
    outputs = {"common/resources/owb_production_resources.txt": source.encode()}
    # Keep the effective general_stuff file's other sprite definitions and both native resource strips.
    # Use Azir's copy if present so unrelated local changes survive a generator rerun.
    gfx_rel = "interface/general_stuff.gfx"
    upstream = inherited_file(gfx_rel)
    live = ROOT / gfx_rel
    gfx = (live if live.is_file() else upstream).read_bytes()
    for name in ("resources_strip", "missing_resources_strip"):
        rel = f"gfx/interface/{name}.dds"
        image_path = f"gfx/interface/owb_baseline/{name}.dds"
        outputs[image_path] = combined_strip(inherited_file(rel), SOURCE / rel, len(base), len(extra))
        pattern = (rb'(name\s*=\s*"GFX_' + name.encode()
                   + rb'"\s+texturefile\s*=\s*")([^"]+)("\s+noOfFrames\s*=\s*)(\d+)')
        found = re.findall(pattern, gfx, re.I)
        if len(found) != 1 or found[0][1].decode() not in (rel, image_path):
            raise ValueError(f"Review current {name} resource binding")
        gfx = re.sub(pattern, lambda m: m[1] + image_path.encode() + m[3] + str(len(base) + len(extra)).encode(),
                     gfx, flags=re.I)
    outputs[gfx_rel] = gfx

    # A dedicated text icon preserves OWB's original 1-based frame references in its localization.
    outputs["interface/owb_material_texticon.gfx"] = (
        'spriteTypes = {\n\tspriteType = {\n\t\tname = "GFX_owb_material_texticon"\n'
        '\t\ttexturefile = "gfx/interface/owb_baseline/owb_materials.dds"\n\t\tlegacy_lazy_load = no\n'
        f'\t\tnoOfFrames = {len(extra)}\n\t}}\n}}\n').encode()
    outputs["gfx/interface/owb_baseline/owb_materials.dds"] = (SOURCE / "gfx/interface/resources_strip.dds").read_bytes()
    raw = (SOURCE / "localisation/english/fallout_resources_l_english.yml").read_text("utf-8-sig")
    outputs["localisation/english/owb_production_resources_l_english.yml"] = raw.replace(
        "£resources_strip_texticon", "£owb_material_texticon").encode("utf-8-sig")
    return outputs, extra


def source_outputs():
    outputs, materials = resource_outputs()
    equipment = {}
    for name in EQUIPMENT_FILES:
        raw = (SOURCE / EQUIPMENT_DIR / (name + ".txt")).read_bytes()
        records = definitions(raw.decode("utf-8-sig"), "equipments")
        if equipment.keys() & records.keys():
            raise ValueError(f"Duplicate creature equipment in {name}")
        equipment.update(records)
        outputs[f"{EQUIPMENT_DIR}/owb_{name}.txt"] = raw
    for ident, body in equipment.items():
        for parent in re.findall(r"\b(?:parent|archetype)\s*=\s*(\w+)", body):
            if parent not in equipment:
                raise ValueError(f"{ident} requires unknown equipment {parent}")
        for field, costs in direct_blocks(body):
            if field == "resources":
                unknown = set(re.findall(r"(\w+)\s*=", costs)) - materials.keys()
                if unknown:
                    raise ValueError(f"{ident} uses undeclared materials {unknown}")
    raw = (SOURCE / "localisation/replace/fallout_equipment_l_english.yml").read_text("utf-8-sig")
    keys = {ident + suffix for ident in equipment for suffix in ("", "_short", "_desc")}
    lines = [line for line in raw.splitlines() if line.strip().split(":")[0] in keys]
    found = {line.strip().split(":")[0] for line in lines}
    if missing := equipment.keys() - found:
        raise ValueError(f"Equipment without English names: {missing}")
    outputs["localisation/english/owb_creature_equipment_l_english.yml"] = (
        "l_english:\n" + "\n".join(lines) + "\n").encode("utf-8-sig")
    return outputs, equipment


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs, records = source_outputs()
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
        raise SystemExit("OWB creature equipment differs:\n" + "\n".join(changes))
    print(f"{len(records)} creature equipment definitions, {len(outputs)} files, {len(changes)} differences.")


if __name__ == "__main__":
    main()
