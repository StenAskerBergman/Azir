"""Reproduce the installed OWB robot families, template rewards and map actors."""
import argparse
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions
from import_owb_creature_units import MODEL_DIR, model_outputs
from import_owb_support import equipment_links, localization, unit_categories
from import_owb_tech_levels import SOURCE, ROOT, GAME, ASSETS
from owb_research_ids import ROBOT_EQUIPMENT, inventory


def named_records(script, kind):
    for prop, body in direct_blocks(strip_comments(script)):
        if prop == kind:
            match = re.search(r'\bname\s*=\s*"?([\w.-]+)', body)
            if match:
                yield match[1], body


def robot_effects(outputs, actors, muzzle, family="robot"):
    particles = {s for s in re.findall(r'\bparticle\s*=\s*"([^"]+)"', strip_comments(actors))}
    directory = SOURCE / "gfx/particles/owb"
    _, registry = next(direct_blocks(strip_comments((directory / "owb_particles.gfx").read_text("utf-8-sig"))))
    selected = {name: body for name, body in named_records(registry, "pdxparticle") if name in particles}
    outputs[f"gfx/particles/owb_{family}_effects.gfx"] = ("objectTypes = {\n" + "\n".join(
        f"pdxparticle = {{{body}}}" for body in selected.values()) + "\n}\n").encode()
    types = {re.search(r'\btype\s*=\s*"([^"]+)"', b)[1] for b in selected.values()}
    effects = {}
    for path in sorted(directory.glob("*.asset")):
        raw = muzzle if path.name == "laser_muzzle.asset" else path.read_text("utf-8-sig")
        for name, body in named_records(raw, "particle"):
            if name not in types:
                continue
            for texture in re.findall(r'\bfile\s*=\s*"([^"]+)"', body):
                if (SOURCE / texture).is_file():
                    dest = "gfx/particles/owb_baseline/" + texture.removeprefix("gfx/particles/")
                    outputs[dest] = (SOURCE / texture).read_bytes()
                    body = body.replace(f'"{texture}"', f'"{dest}"')
                elif not (GAME / texture).is_file():
                    raise ValueError(f"{name}: missing particle texture {texture}")
            effects[name] = body
    if set(effects) != types:
        raise ValueError(f"Missing particle types {types - effects.keys()}")
    outputs[f"gfx/particles/owb_{family}_effects.asset"] = ("\n".join(
        f"particle = {{{body}}}" for body in effects.values()) + "\n").encode()

    def sound_records(layer, file, kind):
        return dict(named_records((layer / "sound" / file).read_text("utf-8-sig"), kind))

    audio = set(re.findall(r'\bsoundeffect\s*=\s*"?(\w+)', strip_comments(actors)))
    sounds = sound_records(SOURCE, "fallout_sound.asset", "sound")
    effects = sound_records(SOURCE, "fallout_soundeffects.asset", "soundeffect")
    imported = audio.intersection(effects)
    sample_ids = {k for effect in imported for k in re.findall(r'\bsound\s*=\s*"?(\w+)', effects[effect])}
    blocks = [f"soundeffect = {{{effects[key]}}}" for key in sorted(imported)]
    for key in sorted(sample_ids & sounds.keys()):
        body = sounds[key]
        filename = re.search(r'\bfile\s*=\s*"([^"]+)"', body)[1]
        dest = "owb_baseline/" + filename
        outputs["sound/" + dest] = (SOURCE / "sound" / filename).read_bytes()
        blocks.append("sound = {" + body.replace(f'"{filename}"', f'"{dest}"') + "}")
    native = "\n".join(path.read_text("utf-8-sig", errors="replace") for path in (GAME / "sound").glob("*.asset"))
    for key in (sample_ids - sounds.keys()) | (audio - imported):
        if not re.search(rf'\bname\s*=\s*"?{key}\b', native):
            raise ValueError(f"Unknown native sound {key}")
    outputs[f"sound/owb_{family}_audio.asset"] = ("\n".join(blocks) + "\n").encode()


def build():
    catalog = inventory()
    outputs, equipment = {}, {}
    for name in ROBOT_EQUIPMENT:
        raw = (SOURCE / f"{EQUIPMENT_DIR}/{name}.txt").read_bytes()
        equipment.update(definitions(raw.decode("utf-8-sig"), "equipments"))
        outputs[f"{EQUIPMENT_DIR}/owb_{name}.txt"] = raw
    raw = (SOURCE / "common/units/robots.txt").read_bytes()
    outputs["common/units/owb_robots.txt"] = raw
    units = definitions(raw.decode("utf-8-sig"), "sub_units")
    hq = definitions((SOURCE / "common/units/hq_units.txt").read_text("utf-8-sig"), "sub_units")["hq_robot"]
    outputs["common/units/owb_hq_robot.txt"] = f"sub_units = {{\n\thq_robot = {{{hq}}}\n}}\n".encode()
    units["hq_robot"] = hq
    for domain, records in [("equipments", equipment), ("sub_units", units)]:
        for ident in records:
            if catalog[domain][ident]["target"] != ident:
                raise ValueError(f"{domain}: collision importing {ident}")
    equipment_links(equipment, units)
    tech = (SOURCE / "common/technologies/tech_robotics.txt").read_text("utf-8-sig")
    for file in sorted(set(re.findall(r'\bload_oob\s*=\s*"([^"]+)"', strip_comments(tech)))):
        rel = f"history/units/{file}.txt"
        outputs[rel] = (SOURCE / rel).read_bytes()
        template = definitions(outputs[rel].decode("utf-8-sig"), "division_template")
        if set(re.findall(r"(\w+)\s*=\s*\{", template["regiments"])) - units.keys():
            raise ValueError(f"Unknown regiment in {file}")
    categories = unit_categories(units, "owb_robot_categories.txt")
    outputs["common/unit_tags/owb_robot_categories.txt"] = (
        "sub_unit_categories = {\n" + "\n".join("\t" + k for k in categories) + "\n}\n").encode()
    names = {k: k for k in units.keys() | equipment.keys()}
    loc_dir = SOURCE / "localisation/replace"
    loc, found = localization([loc_dir / "replace_equipment_l_english.yml", loc_dir / "fallout_equipment_l_english.yml",
                               loc_dir / "fallout_units_l_english.yml"], names, categories + ["group_robot_group_title"])
    if missing := names.keys() - found:
        raise ValueError(f"Missing equipment/unit labels {missing}")
    outputs["localisation/english/owb_robots_l_english.yml"] = loc
    art = (SOURCE / "interface/z_fallout_units.gfx").read_text("utf-8-sig")
    _, registry = next(direct_blocks(strip_comments(art)))
    icons = []
    for name, body in named_records(registry, "spriteType"):
        if name != "GFX_group_robot_group_icon" and not any(name.startswith(f"GFX_unit_{key}_icon_") for key in units):
            continue
        texture = re.search(r'\btexturefile\s*=\s*"([^"]+)"', body, re.I)[1]
        src = SOURCE / texture
        if not src.is_file():
            src = GAME / texture
        dest = ASSETS + "/" + texture.removeprefix("gfx/interface/")
        outputs[dest] = src.read_bytes()
        icons.append("spriteType = {" + body.replace(texture, dest) + "}")
    outputs["interface/owb_robot_counters.gfx"] = ("spriteTypes = {\n" + "\n".join(icons) + "\n}\n").encode()
    sprites = {re.search(r"\bsprite\s*=\s*(\w+)", body)[1] for body in units.values()}
    muzzle = (SOURCE / "gfx/particles/owb/laser_muzzle.asset").read_text("utf-8-sig")
    outputs.update(model_outputs(sprites, "robot", True, muzzle))
    robot_effects(outputs, outputs[f"{MODEL_DIR}/owb_robot_units.asset"].decode(), muzzle)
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
        raise SystemExit("OWB robots differ:\n" + "\n".join(changed))
    print(f"26 robot equipment definitions, 8 units and 4 templates across {len(outputs)} files, {len(changed)} differences.")


if __name__ == "__main__":
    main()
