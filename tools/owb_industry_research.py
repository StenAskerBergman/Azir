"""Install source construction dependencies for the OWB research preview."""
import re
from io import BytesIO

from PIL import Image

from fit_rt_division_templates import fields, mask_comments
from import_owb_creature_equipment import definitions, inherited_file
from import_owb_support import localization
from import_owb_tech_levels import ROOT, SOURCE, named_block
from owb_doctrine_dependencies import wrapped
from validate_rt_research_tabs import LAYERS, effective_sprites, texture_path


BUILDINGS_PATH = "common/buildings/00_buildings.txt"
SOURCE_FIELDS = {
    "infrastructure": (("base_cost",), ("level_cap", "state_max")),
    "naval_base": (("base_cost",), ("per_level_extra_cost",)),
    "rail_way": (("base_cost",), ("per_level_extra_cost",), ("allied_build",)),
    "supply_node": (("base_cost",),),
    "bunker": (("base_cost",), ("per_level_extra_cost",), ("level_cap", "province_max")),
    "coastal_bunker": (("base_cost",), ("per_level_extra_cost",), ("level_cap", "province_max")),
    "anti_air_building": (("damage_factor",),),
    "radar_station": (("level_cap", "state_max"),),
    "rocket_site": (("base_cost",), ("damage_factor",), ("hide_if_missing_tech",)),
    "naval_supply_hub": (("building_prerequisite", "building_dependency", "level"),),
    "naval_headquarters": (("building_prerequisite", "building_dependency", "level"),),
}
FUEL_BUILDINGS = ("infrastructure", "industrial_complex", "arms_factory", "dockyard")
FUEL_FIELD = ("country_modifiers", "modifiers", "max_fuel_building")
CONSTRUCTION_FIELDS = SOURCE_FIELDS | {
    name: SOURCE_FIELDS.get(name, ()) + (("show_modifier",), FUEL_FIELD)
    for name in FUEL_BUILDINGS
}


def field_at(script, path, start=0, end=None):
    end = len(script) if end is None else end
    for key in path:
        entry = next((field for field in fields(script, start, end) if field.name == key), None)
        if entry is None:
            return None
        start, end = entry.start, entry.end
    return entry


def host_buildings_file():
    host = ROOT / BUILDINGS_PATH
    return host if host.is_file() else inherited_file(BUILDINGS_PATH)


def build_construction_dependencies(source, outputs):
    # Keep the host names, notes, artwork bindings and unrelated building rules.
    original = outputs.get(BUILDINGS_PATH, host_buildings_file().read_bytes()).decode("utf-8")
    clean = mask_comments(original)
    newline = "\r\n" if "\r\n" in original else "\n"
    edits = []

    def replace(name, path, additions):
        source_entry = field_at(source[name], path)
        host_entry = field_at(clean, ("buildings", name, *path))
        if source_entry is None or source_entry.value == "{":
            raise ValueError(f"Missing OWB scalar construction field {name}.{'.'.join(path)}")
        if host_entry is not None:
            if host_entry.value == "{":
                raise ValueError(f"Host construction field is no longer scalar: {name}.{'.'.join(path)}")
            edits.append((host_entry.start, host_entry.end, source_entry.value))
        elif len(path) == 1:
            additions.append(f"\t\t{path[0]} = {source_entry.value}")
        elif path == FUEL_FIELD:
            if field_at(clean, ("buildings", name, "country_modifiers")):
                raise ValueError(f"Review existing country modifiers for {name}")
            additions.extend(("\t\tcountry_modifiers = {", "\t\t\tmodifiers = {",
                              f"\t\t\t\tmax_fuel_building = {source_entry.value}",
                              "\t\t\t}", "\t\t}"))
        else:
            raise ValueError(f"Host construction dependency missing: {name}.{'.'.join(path)}")

    for name, paths in CONSTRUCTION_FIELDS.items():
        additions = []
        for path in paths:
            replace(name, path, additions)
        if additions:
            building = field_at(clean, ("buildings", name))
            closing_line = original.rfind("\n", 0, building.end) + 1
            edits.append((closing_line, closing_line, newline.join(additions) + newline))
    # Building tags are source metadata. Keep the original rocket tag without
    # introducing a specialization definition absent from the source.
    source_tags = field_at(source["rocket_site"], ("tags",))
    host_tags = field_at(clean, ("buildings", "rocket_site", "tags"))
    if source_tags is None or host_tags is None:
        raise ValueError("Missing source or host rocket building tags")
    edits.append((host_tags.start, host_tags.end,
                  source["rocket_site"][source_tags.start:source_tags.end]))
    for start, end, value in sorted(edits, reverse=True):
        original = original[:start] + value + original[end:]
    outputs[BUILDINGS_PATH] = original.encode("utf-8")


def verify_construction_dependencies(preview):
    source = definitions((SOURCE / BUILDINGS_PATH).read_text("utf-8-sig"), "buildings")
    host = definitions(host_buildings_file().read_text("utf-8-sig"), "buildings")
    actual = definitions((preview / BUILDINGS_PATH).read_text("utf-8-sig"), "buildings")
    if differences := host.keys() ^ actual.keys():
        raise ValueError(f"Preview construction building roster differs from host: {sorted(differences)}")
    for name, body in host.items():
        if name not in CONSTRUCTION_FIELDS:
            if body.split() != actual[name].split():
                raise ValueError(f"Unrelated host building changed in preview: {name}")
            continue
        if field_at(body, ("icon_frame",)).value != field_at(actual[name], ("icon_frame",)).value:
            raise ValueError(f"Host icon frame changed in preview: {name}")
        for path in CONSTRUCTION_FIELDS[name]:
            expected = field_at(source[name], path)
            installed = field_at(actual[name], path)
            if installed is None or installed.value != expected.value:
                raise ValueError(f"Preview construction field differs from OWB: {name}.{'.'.join(path)}")
    source_tags = field_at(source["rocket_site"], ("tags",))
    actual_tags = field_at(actual["rocket_site"], ("tags",))
    if source_tags is None or actual_tags is None or (
            source["rocket_site"][source_tags.start:source_tags.end].split()
            != actual["rocket_site"][actual_tags.start:actual_tags.end].split()):
        raise ValueError("Rocket building tags differ from the original source")
    print(f"{len(CONSTRUCTION_FIELDS)} OWB construction records and their host icon frames verified.")


def build_generators(industry, outputs):
    buildings = definitions((SOURCE / BUILDINGS_PATH).read_text("utf-8-sig"), "buildings")
    build_construction_dependencies(buildings, outputs)
    used = sorted({key for body in industry.values() for key in re.findall(r"\bbuilding\s*=\s*(\w+)", body)})
    material = definitions((ROOT / "common/resources/owb_production_resources.txt").read_text("utf-8-sig"), "resources")
    binding, = effective_sprites()["GFX_buildings_strip"]
    path, texture, frames = binding
    layer = next(layer for layer in reversed(LAYERS) if path.is_relative_to(layer))
    template = path.read_text("utf-8-sig")
    original = named_block(template, "spriteType", "GFX_buildings_strip")
    own = named_block((SOURCE / "interface/z_fallout_buildings.gfx").read_text("utf-8-sig"), "spriteType", "GFX_buildings_strip")
    owb_texture = re.search(r'textureFile\s*=\s*"([^"]+)"', own, re.I)[1]
    definitions_out = {}
    with Image.open(texture_path(texture)) as base, Image.open(SOURCE / owb_texture) as source:
        width, remainder = divmod(base.width, frames)
        owb_frames = int(re.search(r'noOfFrames\s*=\s*(\d+)', own, re.I)[1])
        if remainder or source.size != (width * owb_frames, base.height):
            raise ValueError("Incompatible construction icon sheets")
        sheet = Image.new("RGBA", (width * (frames + len(used)), base.height))
        sheet.paste(base.convert("RGBA"))
        for index, key in enumerate(used):
            body = buildings[key]
            resource = re.search(r'\blocal_resources_(\w+)\s*=', body)[1]
            if resource not in material:
                raise ValueError(f"{key} produces unknown resource {resource}")
            src_frame = int(re.search(r'\bicon_frame\s*=\s*(\d+)', body)[1])
            if not 1 <= src_frame <= owb_frames:
                raise ValueError(f"Unknown icon frame {src_frame} for {key}")
            icon = source.crop((width * (src_frame - 1), 0, width * src_frame, source.height)).convert("RGBA")
            sheet.paste(icon, (width * (frames + index), 0))
            definitions_out[key] = re.sub(r'(\bicon_frame\s*=\s*)\d+', lambda m: m[1] + str(frames + index + 1), body)
        dst = "gfx/interface/owb_baseline/building_icons.dds"
        data = BytesIO()
        sheet.save(data, format="DDS")
        outputs[dst] = data.getvalue()
    updated = re.sub(r'(noOfFrames\s*=\s*)\d+', lambda m: m[1] + str(frames + len(used)), original, flags=re.I)
    outputs[path.relative_to(layer).as_posix()] = template.replace(original, updated.replace(texture, dst)).encode()
    outputs["common/buildings/owb_research_generators.txt"] = wrapped("buildings", definitions_out)
    additional = {key + suffix for key in used for suffix in ("_plural", "_amount", "_resource")}
    additional.update("modifier_production_speed_" + key + "_factor" for key in used)
    data, found = localization([SOURCE / "localisation/replace/fallout_buildings_l_english.yml"],
                               {key: key for key in used}, additional)
    if set(used) - found:
        raise ValueError("Missing generator names")
    outputs["localisation/english/owb_research_buildings_l_english.yml"] = data
