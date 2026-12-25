"""Install the aircraft and wings used by the source aviation research tree."""
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions
from import_owb_creature_units import MODEL_DIR, model_outputs
from import_owb_support import equipment_links, localization, rename_atoms, unit_categories
from import_owb_tech_levels import GAME, SOURCE
from owb_doctrine_dependencies import installed, wrapped


def install_jet_particles(outputs):
    source = SOURCE / "gfx/particles/owb"
    definitions = (source / "owb_particles.gfx").read_text("utf-8-sig")
    exhaust = re.findall(
        r'(?ms)^\tpdxparticle = \{\n\t\tname = "(?:jet_(?:adv_)?exhaust_particle|minigun_jet_particle|box_rocket_particle)".*?^\t\}',
        definitions,
    )
    if len(exhaust) != 4:
        raise ValueError("Expected both OWB jet exhaust particles and aircraft minigun/rocket particles")
    outputs["gfx/particles/owb_air_effects.gfx"] = (
        "objectTypes = {\n" + "\n".join(exhaust) + "\n}\n"
    ).encode()
    outputs["gfx/particles/owb_air_effects.asset"] = (
        (source / "fighter_jet.asset").read_bytes() + b"\n"
        + (source / "jet_miningun.asset").read_bytes() + b"\n"
        + (source / "box_rocket_particle.asset").read_bytes().replace(
            b"gfx/particles/owb/box_rocket.dds", b"gfx/particles/owb_baseline/box_rocket.dds")
    )
    outputs["gfx/particles/owb_baseline/box_rocket.dds"] = (source / "box_rocket.dds").read_bytes()


def build_aircraft(catalog, outputs):
    files = sorted((SOURCE / EQUIPMENT_DIR).glob("air*.txt"))
    files.append(SOURCE / EQUIPMENT_DIR / "emplacement_gun_ammo_eq.txt")
    equipment = {key: body for path in files
                 for key, body in definitions(path.read_text("utf-8-sig"), "equipments").items()}
    eq_names = {key: catalog["equipments"][key]["target"] for key in equipment}
    upgrades = {key for body in equipment.values() for prop, group in direct_blocks(body)
                if prop == "upgrades" for key in group.split()}
    upgrade_names = {key: "owb_" + key for key in upgrades}
    upgrade_source = definitions((SOURCE / EQUIPMENT_DIR / "upgrades/air_upgrades.txt").read_text("utf-8-sig"), "upgrades")
    outputs[EQUIPMENT_DIR + "/upgrades/owb_air_upgrades.txt"] = wrapped(
        "upgrades", {target: upgrade_source[key] for key, target in upgrade_names.items()})

    original_units = definitions((SOURCE / "common/units/air.txt").read_text("utf-8-sig"), "sub_units")
    units, unit_names = {}, {}
    all_names = {key: item["target"] for key, item in catalog["equipments"].items()}
    for key, body in original_units.items():
        target = catalog["sub_units"][key]["target"]
        unit_names[key] = target
        units[target] = rename_atoms(body, all_names)
    available = installed(EQUIPMENT_DIR, "equipments")
    available.update(definitions(outputs[EQUIPMENT_DIR + "/owb_doctrine_equipment.txt"].decode(), "equipments"))
    available.update({target: rename_atoms(equipment[key], eq_names) for key, target in eq_names.items()})
    equipment_links(available, units)
    used = {name for body in (*equipment.values(), *units.values()) for name in re.findall(r'\bsprite\s*=\s*(\w+)', body)}
    actors = "\n".join(strip_comments((SOURCE / MODEL_DIR / file).read_text("utf-8-sig"))
                       for file in ("owb_base_entity.asset", "jango_owb_base_entity.asset"))
    owned = {name for name in used if f'"{name}_entity"' in actors}
    models = model_outputs(owned, "air")
    actor_file = f"{MODEL_DIR}/owb_air_units.asset"
    actor_text = models[actor_file].decode()
    actor_names = {name: "owb_" + name for name in re.findall(r'(?m)^\s*entity\s*=\s*\{\s*name\s*=\s*"(\w+)"', actor_text)}
    models[actor_file] = re.sub(r'"(\w+_entity)"', lambda m: '"' + actor_names.get(m[1], m[1]) + '"', actor_text).encode()
    outputs.update(models)
    install_jet_particles(outputs)

    def bind_models(text):
        return re.sub(r'(\bsprite\s*=\s*)(\w+)', lambda m: m[1] + ("owb_" if m[2] in owned else "") + m[2], text)

    for path in files:
        original = path.read_bytes().decode("utf-8")
        mapping = eq_names | upgrade_names
        mapped = rename_atoms(original, mapping)
        if rename_atoms(mapped, {target: key for key, target in mapping.items()}) != original:
            raise ValueError(f"Cannot restore source identifiers in {path.name}")
        outputs[f"{EQUIPMENT_DIR}/owb_{path.name}"] = bind_models(mapped).encode()
    outputs["common/units/owb_air_wings.txt"] = wrapped("sub_units", {key: bind_models(body) for key, body in units.items()})
    categories = set(unit_categories(units, "owb_air_categories.txt"))
    for path, data in outputs.items():
        if path.startswith("common/unit_tags/"):
            categories.difference_update(dict(direct_blocks(data.decode("utf-8-sig")))["sub_unit_categories"].split())
    outputs["common/unit_tags/owb_air_categories.txt"] = (
        "sub_unit_categories = {\n" + "\n".join("\t" + key for key in sorted(categories)) + "\n}\n").encode()
    loc = SOURCE / "localisation"
    paths = [GAME / "localisation/english/unit_l_english.yml", GAME / "localisation/english/equipment_l_english.yml",
             GAME / "localisation/english/equip_air_l_english.yml",
             *sorted((loc / "replace").glob("*_l_english.yml")), loc / "english/Technology_and_Equipment/equip_air_l_english.yml"]
    names = eq_names | upgrade_names | unit_names
    data, found = localization(paths, names, categories)
    # These are internal wing IDs with no English entry in the installed OWB release.
    missing = names.keys() - found
    if missing != {"air_blimp_bomber", "cheap_blimp_bomber", "hev_strat_bomber", "long_strat_bomber", "nav_strat_bomber", "mininuke"}:
        raise ValueError(f"Review source aircraft labels {sorted(missing)}")
    outputs["localisation/english/owb_air_wings_l_english.yml"] = data
