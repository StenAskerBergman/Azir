"""Reproduce Enclave Reborn: Legacy Edition research rewards and starting grants."""
import argparse
from io import BytesIO
from pathlib import Path
import re

from PIL import Image

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from import_owb_support import localization, rename_atoms
from import_owb_tech_levels import GAME, ROOT, SOURCE, named_block
from owb_industry_research import build_generators
from owb_research_ids import inventory
from validate_rt_research_tabs import LAYERS, effective_sprites


LEGACY = SOURCE.with_name("Enclave-Reborn-Legacy-3718086118-baseline")
LEGACY_TECH_IDS = {"enc_civilian_power_grid_tech", "tlaloc_underwater_robots"}
TECH_FILE = "common/technologies/enc_tech.txt"
BUILDING_FILE = "common/buildings/enc_buildings.txt"
ENGLISH_FILE = "localisation/english/enc_reform_misc_l_english.yml"
BUILDING = "civilian_power_grid"
START_EVENT = "owb_enclave_research_test.1"
START_EVENT_FILE = "events/owb_enclave_research_test.txt"


def enclave_starting_research(catalog):
    history = LEGACY / "history/countries/ERB - Enclave.txt"
    script = strip_comments(history.read_text("utf-8-sig"))
    starting, = (body for key, body in direct_blocks(script) if key == "set_technology")
    grant = re.compile(r'\b(\w+)\s*=\s*1\b')
    names = grant.findall(starting)
    if not names or len(set(names)) != len(names) or grant.sub("", starting).strip():
        raise ValueError(f"Review the starting research in {history}")
    tech = catalog["technologies"]
    if missing := set(names) - tech.keys():
        raise ValueError(f"Missing Legacy starting technologies: {sorted(missing)}")
    ids = {key: tech[key]["target"] for key in names}

    # Legacy adds slots to the OWB engine default. Set the resulting total so the
    # comparison does not depend on the receiving country's slot count.
    define_files = {path.name.lower(): path for layer in (GAME, SOURCE, LEGACY)
                    for path in (layer / "common/defines").glob("*.lua")}
    base_slots = []
    for _, path in sorted(define_files.items()):
        base_slots.extend(re.findall(r'(?m)^\s*(?:NDefines\.NCountry\.)?BASE_RESEARCH_SLOTS\s*=\s*(\d+)\b',
                                     path.read_text("utf-8-sig")))
    added, = re.findall(r'(?m)^add_research_slot\s*=\s*(\d+)\s*$', script)
    if not base_slots or re.search(r'(?m)^set_research_slots\s*=', script):
        raise ValueError(f"Review the starting research slots in {history}")
    return int(base_slots[-1]) + int(added), starting, ids


def build_enclave_research(catalog, outputs):
    descriptor = (LEGACY / "descriptor.mod").read_text("utf-8-sig")
    if not re.search(r'(?m)^remote_file_id="3718086118"$', descriptor):
        raise ValueError(f"Expected frozen Enclave Reborn: Legacy Edition at {LEGACY}")

    script = (LEGACY / TECH_FILE).read_bytes().decode("utf-8")
    tech = definitions(script, "technologies")
    if tech.keys() != LEGACY_TECH_IDS or tech.keys() & catalog["technologies"].keys():
        raise ValueError("Review updated Legacy technology IDs")
    grid = dict(direct_blocks(tech["enc_civilian_power_grid_tech"]))
    if grid["allow"].split() != ["always", "=", "no"] or grid["enable_building"].split() != [
        "building", "=", BUILDING, "level", "=", "1",
    ]:
        raise ValueError("Review the original power grid technology grant")
    robot_units = {key for key, _ in direct_blocks(tech["tlaloc_underwater_robots"])}
    if robot_units != {"support_robot", "combat_robot"}:
        raise ValueError("Review the original underwater robot modifiers")
    unit_ids = {key: catalog["sub_units"][key]["target"] for key in robot_units}
    installed = definitions((ROOT / "common/units/owb_robots.txt").read_text("utf-8-sig"), "sub_units")
    if missing := set(unit_ids.values()) - installed.keys():
        raise ValueError(f"Unresolved Legacy robot unit IDs: {sorted(missing)}")
    outputs[TECH_FILE] = rename_atoms(script, unit_ids).encode()

    # Legacy does not supply a building strip. Its icon references frame 13 of OWB's.
    # Append that frame to the combined strip produced by the industry builder.
    building = (LEGACY / BUILDING_FILE).read_bytes().decode("utf-8")
    record, = definitions(building, "buildings").values()
    material = definitions((ROOT / "common/resources/owb_production_resources.txt").read_text("utf-8-sig"), "resources")
    energy = re.search(r'\blocal_resources_(\w+)\s*=\s*-8\b', record)
    if energy is None or energy[1] not in material:
        raise ValueError("Unresolved power grid Energy resource")
    (path, _, _), = effective_sprites()["GFX_buildings_strip"]
    layer = next(layer for layer in reversed(LAYERS) if path.is_relative_to(layer))
    binding_path = path.relative_to(layer).as_posix()
    binding_text = outputs[binding_path].decode("utf-8")
    binding = named_block(binding_text, "spriteType", "GFX_buildings_strip")
    source_binding = named_block((SOURCE / "interface/z_fallout_buildings.gfx").read_text("utf-8-sig"),
                                 "spriteType", "GFX_buildings_strip")
    texture_match = re.compile(r'textureFile\s*=\s*"([^"]+)"', re.I)
    frame_match = re.compile(r'(noOfFrames\s*=\s*)(\d+)', re.I)
    texture = texture_match.search(binding)[1]
    frames = int(frame_match.search(binding)[2])
    source_texture = texture_match.search(source_binding)[1]
    source_frames = int(frame_match.search(source_binding)[2])
    source_frame = int(re.search(r'\bicon_frame\s*=\s*(\d+)', record)[1])
    with Image.open(BytesIO(outputs[texture])) as base, Image.open(SOURCE / source_texture) as original:
        width, padding = divmod(base.width, frames)
        if padding or original.size != (width * source_frames, base.height) or not 1 <= source_frame <= source_frames:
            raise ValueError("Legacy source building icon does not match the preview strip")
        sheet = Image.new("RGBA", (base.width + width, base.height))
        sheet.paste(base.convert("RGBA"))
        start = (source_frame - 1) * width
        sheet.paste(original.crop((start, 0, start + width, original.height)).convert("RGBA"), (base.width, 0))
        data = BytesIO()
        sheet.save(data, format="DDS")
        outputs[texture] = data.getvalue()
    updated = frame_match.sub(lambda match: match[1] + str(frames + 1), binding, count=1)
    outputs[binding_path] = binding_text.replace(binding, updated).encode()
    outputs[BUILDING_FILE] = re.sub(r'(\bicon_frame\s*=\s*)\d+', lambda match: match[1] + str(frames + 1),
                                    building, count=1).encode()

    labels = LEGACY_TECH_IDS | {BUILDING}
    speed = "modifier_production_speed_civilian_power_grid"
    english, found = localization([LEGACY / ENGLISH_FILE], {key: key for key in labels},
                                  {speed, speed + "_desc", speed + "_factor", speed + "_factor_desc"})
    if missing := labels - found:
        raise ValueError(f"Missing Legacy names: {sorted(missing)}")
    outputs["localisation/english/enc_preview_research_l_english.yml"] = english

    slots, starting, ids = enclave_starting_research(catalog)
    outputs[START_EVENT_FILE] = f'''add_namespace = owb_enclave_research_test

country_event = {{
    id = {START_EVENT}
    hidden = yes
    is_triggered_only = yes
    immediate = {{
        set_research_slots = {slots}
        set_technology = {{{rename_atoms(starting, ids)}}}
    }}
}}
'''.encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, required=True, metavar="PREVIEW")
    preview = parser.parse_args().check
    industry = definitions((SOURCE / "common/technologies/tech_industry.txt").read_text("utf-8-sig"), "technologies")
    outputs = {}
    build_generators(industry, outputs)
    catalog = inventory()
    build_enclave_research(catalog, outputs)
    for relative, expected in outputs.items():
        actual = preview / relative
        if not actual.is_file() or actual.read_bytes() != expected:
            raise SystemExit(f"Legacy preview file differs: {actual}")
    print("Verified two Legacy reward technologies, the civilian power grid, source icon and labels.")
    slots, _, ids = enclave_starting_research(catalog)
    available = {name for layer in (ROOT, preview) for path in (layer / "common/technologies").glob("owb_*.txt")
                 for name in definitions(path.read_text("utf-8-sig"), "technologies")}
    if missing := set(ids.values()) - available:
        raise SystemExit(f"Starting technologies missing from the installed preview: {sorted(missing)}")
    print(f"Verified the triggered {START_EVENT} grants all {len(ids)} source technologies and {slots} research slots.")


if __name__ == "__main__":
    main()
