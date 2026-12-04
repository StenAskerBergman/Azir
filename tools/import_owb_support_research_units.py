"""Reproduce the battalions, HQ companies and railway guns used by OWB Support."""
import argparse
import re

from check_champion_formation_links import strip_comments, direct_blocks
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions
from import_owb_support import equipment_links, localization, map_support_types, rename_atoms, unit_categories
from import_owb_tech_levels import WORKSHOP, ROOT, SOURCE, GAME
from owb_research_ids import SUPPORT_EQUIPMENT, SUPPORT_UNITS, inventory


UNIT_FILES = {
    "hq_units": ("hq_engineer", "hq_recon", "hq_military_police", "hq_maintenance",
                 "hq_field_hospital", "hq_logistics", "hq_signal"),
    "infantry_specialists": ("anti_armor_infantry", "demolitions_infantry", "fireteam_infantry"),
    "infantry_special_forces": ("power_armour_fireteam_infantry", "power_armour_demolitions_infantry"),
    "unique_units": ("combat_engineer_unit",),
    "infantry": ("dog_infantry",),
    "railway_gun": ("railway_gun",),
}
DEFINE = "RAILWAY_GUN_POSSIBLE_RANGES"
RANGE_FIELD = r"(\brailway_gun_attack_range_index_in_define\s*=\s*)(\d+)"
DEFINE_FILE = "zz_owb_railway_ranges.lua"


def effective_ranges(layers, skip=None):
    files = {}
    for layer in layers:
        for path in (layer / "common/defines").glob("*.lua"):
            if path != skip:
                files[path.name] = path
    result = []
    for _, path in sorted(files.items()):
        code = re.sub(r"--[^\n]*", "", path.read_text("utf-8-sig"))
        for found in re.finditer(rf"\b{DEFINE}\s*=\s*\{{([\d,\s]+)\}}", code):
            result = [int(value) for value in re.findall(r"\d+", found[1])]
    if not result:
        raise ValueError(f"No {DEFINE} in {layers}")
    return result


def counters(unit_map):
    # Original counter definitions include single-line sprites and repeated vanilla bindings.
    sprites = {}
    outputs = {}
    files = [(GAME, "subuniticons"), (GAME, "texticons"), (SOURCE, "z_fallout_subuniticons"),
             (SOURCE, "z_fallout_units"), (SOURCE, "TON_units")]
    for layer, filename in files:
        script = strip_comments((layer / f"interface/{filename}.gfx").read_text("utf-8-sig"))
        for kind, body in direct_blocks(script):
            if kind.lower() != "spritetypes":
                continue
            for kind, sprite in direct_blocks(body):
                name = re.search(r'\bname\s*=\s*"GFX_unit_(\w+?)_(icon_\w+)"', sprite)
                if not name or name[1] not in unit_map:
                    continue
                target = f"GFX_unit_{unit_map[name[1]]}_{name[2]}"
                tex = re.search(r'\btexturefile\s*=\s*"([^"]+)"', sprite, re.I)
                if not tex:
                    raise ValueError(f"No texture for {target}")
                origin = SOURCE / tex[1]
                if not origin.is_file():
                    origin = GAME / tex[1]
                asset = "gfx/interface/owb_baseline/" + tex[1].removeprefix("gfx/interface/")
                sprites[target] = (kind, sprite.replace(f"GFX_unit_{name[1]}_{name[2]}", target)
                                   .replace(tex[1], asset), asset, origin)
    for target in unit_map.values():
        if f"GFX_unit_{target}_icon_medium" not in sprites:
            raise ValueError(f"Missing counter for {target}")
    blocks = []
    for kind, sprite, asset, origin in sprites.values():
        outputs[asset] = origin.read_bytes()
        blocks.append(f"\t{kind} = {{{sprite}}}")
    outputs["interface/owb_support_research_counters.gfx"] = (
        "spriteTypes = {\n" + "\n".join(blocks) + "\n}\n").encode()
    return outputs


def check_unlocks(catalog, equipment, units):
    seen = {"enable_equipments": set(), "enable_subunits": set()}
    all_units = set(units)
    for filename in SUPPORT_UNITS:
        path = ROOT / f"common/units/owb_{filename}.txt"
        all_units.update(definitions(path.read_text("utf-8-sig"), "sub_units"))
    techs = definitions((SOURCE / "common/technologies/tech_support.txt").read_text("utf-8-sig"), "technologies")
    for tech, body in techs.items():
        for field, group in direct_blocks(body):
            if field not in seen:
                continue
            domain, available = ("equipments", equipment) if field == "enable_equipments" else ("sub_units", all_units)
            targets = re.sub(r'\blimit\s*=\s*\{\s*has_dlc\s*=\s*"Thunder at Our Gates"\s*\}', "", group).split()
            for key in targets:
                if key not in catalog[domain] or catalog[domain][key]["target"] not in available:
                    raise ValueError(f"{tech}: unresolved {field} target {key}")
            seen[field].update(targets)
    if len(techs) != 80 or [len(group) for group in seen.values()] != [29, 21]:
        raise ValueError("Review updated OWB Support research unlocks")


def build():
    catalog = inventory()
    host = [GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT]
    original = effective_ranges([GAME, SOURCE])
    define_rel = "common/defines/" + DEFINE_FILE
    inherited = effective_ranges(host, ROOT / define_rel)
    ranges = inherited + [value for value in original if value not in inherited]
    outputs = {define_rel: (f"NDefines.NRailwayGun.{DEFINE} = {{ " +
                             ", ".join(map(str, ranges)) + " }\n").encode()}
    equipment, eq_map, loc_map = {}, {}, {}
    for filename in (*SUPPORT_EQUIPMENT, "inf_heavy_eq", "railway_gun_eq"):
        src = (SOURCE / EQUIPMENT_DIR / (filename + ".txt")).read_text("utf-8-sig")
        records = definitions(src, "equipments")
        current = {key: catalog["equipments"][key]["target"] for key in records}
        eq_map.update(current)
        rel = f"{EQUIPMENT_DIR}/owb_{filename}.txt"
        if filename in SUPPORT_EQUIPMENT:
            data = (ROOT / rel).read_text("utf-8-sig")
        else:
            data = rename_atoms(src, current)
            if filename == "railway_gun_eq":
                data = re.sub(RANGE_FIELD, lambda m: m[1] + str(ranges.index(original[int(m[2])])), data)
                source_ranges = [original[int(i)] for _, i in re.findall(RANGE_FIELD, src)]
                target_ranges = [ranges[int(i)] for _, i in re.findall(RANGE_FIELD, data)]
                if target_ranges != source_ranges or len(target_ranges) != len(records):
                    raise ValueError("Railway gun ranges changed")
            loc_map.update(current)
            outputs[rel] = data.encode()
        equipment.update(definitions(data, "equipments"))
    units, unit_map = {}, {}
    for filename, selected in UNIT_FILES.items():
        records = definitions((SOURCE / f"common/units/{filename}.txt").read_text("utf-8-sig"), "sub_units")
        for key in selected:
            target = catalog["sub_units"][key]["target"]
            unit_map[key] = target
            units[target] = map_support_types(rename_atoms(records[key], eq_map), catalog["sub_units"])
            if filename == "hq_units":
                groups = dict(direct_blocks(units[target]))
                if groups["required_dlc"].strip() != '"Thunder at Our Gates"':
                    raise ValueError(f"Review HQ DLC requirement for {key}")
    equipment_links(equipment, units)
    check_unlocks(catalog, equipment, units)
    outputs["common/units/owb_support_research_units.txt"] = ("sub_units = {\n" + "\n".join(
        f"\t{target} = {{{body}}}" for target, body in units.items()) + "\n}\n").encode()
    category_file = "owb_support_research_categories.txt"
    categories = unit_categories(units, category_file)
    outputs["common/unit_tags/" + category_file] = (
        "sub_unit_categories = {\n" + "".join(f"\t{key}\n" for key in categories) + "}\n").encode()
    paths = [GAME / "localisation/english/research_l_english.yml", GAME / "localisation/english/unit_l_english.yml",
             GAME / "localisation/english/equipment_l_english.yml"]
    paths.extend(sorted((SOURCE / "localisation/replace").glob("*_l_english.yml")))
    loc_map.update(unit_map)
    loc, names = localization(paths, loc_map, categories)
    if missing := set(loc_map) - names:
        raise ValueError(f"Review missing source names: {missing}")
    outputs["localisation/english/owb_support_research_units_l_english.yml"] = loc
    outputs.update(counters(unit_map))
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
        raise SystemExit("OWB Support research differs:\n" + "\n".join(changed))
    print(f"15 unit definitions, 8 equipment definitions, {len(outputs)} files, {len(changed)} differences.")


if __name__ == "__main__":
    main()
