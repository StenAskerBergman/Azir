"""Install OWB's generic mutant, power armour and chariot models in the comparison playset."""
import re
from pathlib import Path

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_units import MODEL_DIR, model_outputs
from import_owb_robots import robot_effects
from import_owb_tech_levels import ROOT, SOURCE


def registry_records(script):
    for kind, body in direct_blocks(strip_comments(script)):
        if kind == "objectTypes":
            yield from registry_records(body)
        else:
            name = re.search(r'\bname\s*=\s*"?([\w.-]+)', body)
            if not name:
                raise ValueError(f"Missing name in {kind} model registry record")
            yield (kind, name[1]), body


def build_land_models(outputs):
    railway_actors = "gfx/entities/units_railway_guns.asset"
    outputs[railway_actors] = (SOURCE / railway_actors).read_bytes()
    families = {"behemoth", "night_mutant_infantry", "super_mutant_infantry", "owb_chariot", "power_armour"}
    muzzle = (SOURCE / "gfx/particles/owb/laser_muzzle.asset").read_text("utf-8-sig")
    models = model_outputs(families, "land", True, muzzle)
    robot_effects(models, models[f"{MODEL_DIR}/owb_land_units.asset"].decode(), muzzle, "land")
    for relative, data in models.items():
        path = Path(relative)
        if path.suffix not in {".gfx", ".asset"}:
            installed = outputs.get(relative)
            if installed is None and (ROOT / path).is_file():
                installed = (ROOT / path).read_bytes()
            if installed is None:
                outputs[relative] = data
            elif installed != data:
                raise ValueError(f"Conflicting OWB model file {relative}")
            continue
        # A laser muzzle, for example, already belongs to the robot registry.
        registry_glob = "owb_*" + path.suffix
        files = {p.name: p.read_bytes() for p in (ROOT / path.parent).glob(registry_glob)}
        files.update({Path(p).name: v for p, v in outputs.items()
                      if Path(p).parent == path.parent and Path(p).match(registry_glob)})
        installed = {}
        for content in files.values():
            installed.update(registry_records(content.decode("utf-8-sig")))
        additions = []
        for key, body in registry_records(data.decode()):
            if key in installed:
                if installed[key].strip() != body.strip():
                    raise ValueError(f"Conflicting model registry entry {key} in {relative}")
            else:
                additions.append(f"{key[0]} = {{{body}}}")
        if additions:
            script = "\n".join(additions) + "\n"
            if path.suffix == ".gfx":
                script = "objectTypes = {\n" + script + "}\n"
            outputs[relative] = script.encode()
