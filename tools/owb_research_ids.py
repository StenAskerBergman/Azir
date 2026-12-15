"""Plan stable OWB IDs against all installed Azir, dependency and game variants."""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from itertools import zip_longest
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import WORKSHOP, SOURCE, ROOT, GAME
from import_owb_creature_equipment import EQUIPMENT_DIR, EQUIPMENT_FILES
from import_owb_creature_equipment import definitions


DOMAINS = {
    "common/technologies": "technologies",
    "common/units": "sub_units",
    "common/units/equipment": "equipments",
    "common/units/equipment/modules": "equipment_modules",
}
# The installed baseline is compared with OWB separately. It is not a pre-existing collision.
IMPORTED = {"common/technologies/owb_tech_access.txt", "common/technologies/owb_tech_tech_levels.txt"}
IMPORTED.update(f"{EQUIPMENT_DIR}/owb_{name}.txt" for name in EQUIPMENT_FILES)
IMPORTED.add("common/units/owb_creatures.txt")
SUPPORT_EQUIPMENT = (
    "inf_aa_eq", "inf_anti_tank_sp_eq", "inf_demolitions_eq", "inf_dog_sp_eq", "inf_fireteam_eq",
    "inf_implant_eq", "inf_infantry_eq", "inf_power_armour_eq", "inf_support_eq", "mot_eq",
)
SUPPORT_UNITS = ("support_combat_company", "support_non_combat_companies")
NAVAL_MODULE_FAMILIES = ("armour", "command", "communications", "detection", "engines",
                         "point_defense", "special", "storage", "subsurface", "weapons")
HULL_FAMILIES = ("light", "medium", "heavy", "super_heavy")
SHIP_UNITS = ("ship_light", "ship_medium_screen", "ship_heavy", "ship_super_heavy")
ROBOT_EQUIPMENT = ("arm_cnc_robot_eq", "arm_combat_robot_eq", "arm_security_robot_eq",
                   "arm_super_heavy_robot_eq", "arm_support_robot_eq")
IMPORTED.update(f"{EQUIPMENT_DIR}/owb_{name}.txt" for name in ROBOT_EQUIPMENT)
IMPORTED.update({"common/units/owb_robots.txt", "common/units/owb_hq_robot.txt"})
IMPORTED.update(f"{EQUIPMENT_DIR}/owb_ship_hull_{family}.txt" for family in HULL_FAMILIES)
IMPORTED.update(f"common/units/owb_{name}.txt" for name in SHIP_UNITS)
IMPORTED.update(f"{EQUIPMENT_DIR}/modules/owb_ship_modules_{family}.txt" for family in NAVAL_MODULE_FAMILIES)
IMPORTED.update(f"{EQUIPMENT_DIR}/owb_{name}.txt" for name in SUPPORT_EQUIPMENT)
IMPORTED.update(f"common/units/owb_{name}.txt" for name in SUPPORT_UNITS)
IMPORTED.update({f"{EQUIPMENT_DIR}/owb_inf_heavy_eq.txt", f"{EQUIPMENT_DIR}/owb_railway_gun_eq.txt",
                 "common/units/owb_support_research_units.txt"})
INTEGRATED_DOMAINS = {"common/technologies/enc_tech.txt", f"{EQUIPMENT_DIR}/convoys.txt"}


def register(index, relative, raw, owner):
    wrapper = DOMAINS.get(str(PurePosixPath(relative).parent))
    if not wrapper:
        return
    source = strip_comments(raw.decode("utf-8-sig"))
    for key, body in direct_blocks(source):
        if key == wrapper:
            for ident, _ in direct_blocks(body):
                index[wrapper][ident].append(f"{owner}/{relative}")


def scan(layers, include_archives=False):
    index = {wrapper: defaultdict(list) for wrapper in DOMAINS.values()}
    for layer in layers:
        for folder in DOMAINS:
            for file in sorted((layer / folder).glob("*.txt")):
                relative = file.relative_to(layer).as_posix()
                if layer == ROOT and (relative in IMPORTED or relative in INTEGRATED_DOMAINS
                                      or file.name.startswith("owb_")):
                    continue
                register(index, relative, file.read_bytes(), layer.name)
        if include_archives and layer.parent == GAME / "dlc":
            for archive in sorted(layer.glob("*.zip")):
                with ZipFile(archive) as pack:
                    for relative in pack.namelist():
                        if relative.endswith(".txt") and str(PurePosixPath(relative).parent) in DOMAINS:
                            register(index, relative, pack.read(relative), f"{layer.name}/{archive.name}")
    return index


def inventory():
    descriptor = (SOURCE / "descriptor.mod").read_text("utf-8-sig").splitlines()
    if not {'version="5.1.13"', 'remote_file_id="2265420196"'}.issubset(descriptor):
        raise ValueError(f"Expected the installed OWB 5.1.13 baseline at {SOURCE}")
    original = scan([SOURCE])
    layers = [GAME, *sorted((GAME / "dlc").iterdir()), WORKSHOP / "3032467701",
              WORKSHOP / "3297129305", ROOT]
    installed = scan(layers, include_archives=True)
    result = {}
    for domain, records in original.items():
        ids = {}
        for ident, locations in sorted(records.items()):
            conflicts = installed[domain].get(ident, [])
            # Share the infantry archetype, but keep the imported first model
            # distinct from Muster Arms, which histories and aid still grant.
            shared = domain == "equipments" and ident in {"convoy", "convoy_1", "infantry_equipment", "support_equipment"}
            target = "owb_" + ident if conflicts and not shared else ident
            if target != ident and (target in installed[domain] or target in records):
                raise ValueError(f"{domain}: proposed ID {target} already exists")
            ids[ident] = {"target": target, "source": locations, "existing": conflicts}
        result[domain] = ids
    return result


SCRIPT_TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|[\w.-]+|[^\s]')


def expected_technology_tokens(body, catalog):
    """Translate only references whose script position identifies their OWB domain."""
    tokens = SCRIPT_TOKEN.findall(body)
    parents = []
    list_types = {"enable_equipments": "equipments", "enable_subunits": "sub_units",
                  "enable_equipment_modules": "equipment_modules", "xor": "technologies",
                  "sub_technologies": "technologies"}
    for i, token in enumerate(tokens):
        parent = parents[-1] if parents else ""
        key = tokens[i - 2] if i >= 2 and tokens[i - 1] == "=" else ""
        is_field = tokens[i + 1:i + 2] == ["="]
        domain = list_types.get(parent.lower())
        if token == "{":
            parents.append(key)
        elif token == "}":
            parents.pop()
        elif parent == "need" and is_field:
            domain = "equipments"
            if token == "Implant_equipment":
                token = "implant_equipment"
        elif key in ("leads_to_tech", "has_tech", "is_researching_technology") or (
                parent == "dependencies" and is_field):
            domain = "technologies"
        elif (key == "has_template_containing_unit" or (not parent and is_field)
              or tokens[max(0, i - 2):i] == ["num_battalions_with_type", "@"]):
            domain = "sub_units"
        if is_field and parent in ("", "hidden_modifier"):
            for prefix, suffix in (("unit_", "_design_cost_factor"), ("experience_gain_", "_combat_factor")):
                if token.startswith(prefix) and token.endswith(suffix):
                    unit = token[len(prefix):-len(suffix)]
                    if unit in catalog["sub_units"]:
                        token = prefix + catalog["sub_units"][unit]["target"] + suffix
        if domain and token in catalog[domain]:
            token = catalog[domain][token]["target"]
        yield token


def equipment_reference_maps(preview):
    from import_owb_support_research_units import effective_ranges

    def records(path, wrapper):
        return definitions(path.read_text("utf-8-sig"), wrapper)

    def namespaced(names):
        return {name.removeprefix("owb_"): name for name in names if name.startswith("owb_")}

    parts = records(ROOT / "common/units/critical_parts/owb_ship_critical_parts.txt", "critical_parts")
    upgrades = records(preview / EQUIPMENT_DIR / "upgrades/owb_air_upgrades.txt", "upgrades")
    actors = (preview / "gfx/models/owbentity/owb_air_units.asset").read_text("utf-8-sig")
    sprites = {name.removesuffix("_entity") for name in re.findall(
        r'\bentity\s*=\s*\{\s*name\s*=\s*"(\w+_entity)"', strip_comments(actors))}
    source_ranges = effective_ranges([GAME, SOURCE])
    installed_ranges = effective_ranges([GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT, preview])
    return {"critical_parts": namespaced(parts), "upgrades": namespaced(upgrades), "sprite": namespaced(sprites),
            "railway_gun_attack_range_index_in_define": {
                str(i): str(installed_ranges.index(distance)) for i, distance in enumerate(source_ranges)}}


def expected_equipment_tokens(body, domain, catalog, references):
    tokens = SCRIPT_TOKEN.findall(body)
    parents = []
    for i, token in enumerate(tokens):
        parent = parents[-1] if parents else ""
        key = tokens[i - 2] if i >= 2 and tokens[i - 1] == "=" else ""
        if token == "{":
            parents.append(key)
        elif token == "}":
            parents.pop()
        elif parent in ("essential", "need") or key in ("transport", "archetype", "parent"):
            types = "equipment_modules" if domain == "equipment_modules" else "equipments"
            if token in catalog[types]:
                token = catalog[types][token]["target"]
        elif key == "same_support_type" and token in catalog["sub_units"]:
            token = catalog["sub_units"][token]["target"]
        elif parent == "allowed_module_categories" or (domain == "equipment_modules" and key == "category"):
            token = "owb_" + token
        elif parent in ("critical_parts", "upgrades"):
            token = references[parent].get(token, token)
        elif key in ("sprite", "railway_gun_attack_range_index_in_define"):
            token = references[key].get(token, token)
        yield token


def verify_bodies(folder, domain, owners, catalog, references):
    if domain == "technologies":
        # Lazy import avoids the support/research inventory dependency cycle.
        from owb_coring_identity import rewrite_game_identities
    installed = {}
    for path in set(owners.values()):
        installed.update(definitions(path.read_text("utf-8-sig"), domain))
    verified = set()
    for path in sorted((SOURCE / folder).glob("*.txt")):
        blocks = dict(direct_blocks(strip_comments(path.read_text("utf-8-sig"))))
        for key, body in direct_blocks(blocks.get(domain, "")):
            target = catalog[domain][key]["target"]
            if key in verified:
                raise ValueError(f"Duplicate source {domain} ID {key} in {path}")
            if domain == "technologies":
                # The preview retains original research behavior while source
                # tag/focus predicates resolve only through explicit OWB
                # identity flags. Apply that exact transformation to the
                # source side before the existing ordered full-body comparison.
                expected_body = rewrite_game_identities(body, context="effect")
                expected = expected_technology_tokens(expected_body, catalog)
            else:
                expected = expected_equipment_tokens(body, domain, catalog, references)
            actual = SCRIPT_TOKEN.findall(installed[target])
            if domain == "technologies" and path.name == "tech_implant.txt":
                guard = ["allow", "=", "{", "has_tech", "=",
                         catalog["technologies"]["implant_tech_visibility_tech"]["target"], "}"]
                if actual[:len(guard)] != guard:
                    raise ValueError(f"{target}: missing artifact visibility eligibility guard")
                actual = actual[len(guard):]
            for index, (old, new) in enumerate(zip_longest(expected, actual)):
                if old != new:
                    near = " ".join(actual[max(0, index - 6):index + 7])
                    raise ValueError(f"{owners[target]}: {target} differs from {path.name} at token {index}: "
                                     f"expected {old!r}, found {new!r} near {near}")
            verified.add(key)
    if verified != catalog[domain].keys():
        raise ValueError(f"Incomplete source comparison for {domain}")
    return len(verified)


CAMPAIGN_RENAMES = {
    "standard_weaponry_tech": ("slingshot_weaponry_tech", "owb_infantry_equipment_1"),
    "ballistic_weaponry_tech_1": ("bow_weaponry_tech", "ballistic_equipment_1"),
    "ballistic_weaponry_tech_2": ("longbow_weaponry_tech", "ballistic_equipment_2"),
    "energy_weaponry_tech_2": ("crossbow_weaponry_tech_2", "energy_equipment_2"),
}
# The campaign disables four Fallout-only grants and replaces the skating
# branch with the Frostguard awards. Strict source comparison stays separate.
CAMPAIGN_RETIRED = {
    "spec_ops_enclave_1", "power_armour_enclave_0", "texas_brotherhood_pa_tech",
    "midwest_pa_tech", "skater_tech", "rocket_skater_tech",
}


def verify_integrated_unlocks(catalog, *, campaign=False):
    layers = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT,
              WORKSHOP / "3047627784")
    if campaign:
        layers = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT)
    installed = {}
    imported_technologies = {}
    installed_units = {}
    for folder, domain in DOMAINS.items():
        effective = {}
        for layer in layers:
            effective.update({path.name: path for path in (layer / folder).glob("*.txt")})
        all_ids = set()
        azir_ids = set()
        for path in effective.values():
            source = strip_comments(path.read_text("utf-8-sig", errors="replace"))
            for kind, body in direct_blocks(source):
                if kind != domain:
                    continue
                records = dict(direct_blocks(body))
                all_ids.update(records)
                if domain == "sub_units":
                    installed_units.update(records)
                if path.is_relative_to(ROOT) and (path.name.startswith("owb_") or path.name == "convoys.txt" or (domain == "equipments" and path.name == "infantry.txt")):
                    if duplicates := records.keys() & azir_ids:
                        raise ValueError(f"Duplicate Azir {domain}: {sorted(duplicates)}")
                    azir_ids.update(records)
                    if domain == "technologies":
                        imported_technologies.update(records)
        excluded = {entry["target"] for entry in catalog[domain].values()
                    if any(path.endswith("/tech_horse.txt") for path in entry["source"])}
        if unexpected := excluded & azir_ids:
            raise ValueError(f"Retired Equine Technologies remain active: {sorted(unexpected)}")
        targets = {entry["target"] for entry in catalog[domain].values()} - excluded
        if campaign and domain == "technologies":
            old = CAMPAIGN_RETIRED | CAMPAIGN_RENAMES.keys()
            if old - targets or old & all_ids:
                raise ValueError(f"Review campaign substitutions: {sorted((old - targets) | (old & all_ids))}")
            targets -= old
            targets.update({"rt_unique_true_ice", "rt_unique_dark_ice"})
            for new, model in CAMPAIGN_RENAMES.values():
                targets.add(new)
                if not any(k == "enable_equipments" and model in v.split()
                           for k, v in direct_blocks(imported_technologies.get(new, ""))):
                    raise ValueError(f"{new} must unlock {model}")
            print("Runeterra campaign: four renamed unlocks, six retired OWB studies, two ice awards.")
        if missing := targets - azir_ids:
            raise ValueError(f"Missing Azir {domain}: {sorted(missing)}")
        installed[domain] = all_ids
        print(f"{len(targets)} OWB {domain} resolve to files in the normal Azir playset.")

    unlock_kinds = {"enable_equipments": "equipments", "enable_subunits": "sub_units",
                    "enable_equipment_modules": "equipment_modules"}
    counts = defaultdict(int)
    research_links = defaultdict(int)
    for technology, body in imported_technologies.items():
        for field, targets in direct_blocks(body):
            if field == "dependencies":
                linked = re.findall(r'\b(\w+)\s*=', targets)
            elif field.upper() == "XOR":
                linked = targets.split()
            elif field == "path":
                linked = re.findall(r'\bleads_to_tech\s*=\s*(\w+)', targets)
                # Some source path blocks contain only a coefficient after
                # their destination was commented out.
                if len(linked) > 1:
                    raise ValueError(f"{technology}: multiple targets in one path block")
            else:
                linked = ()
            for target in linked:
                if target not in installed["technologies"]:
                    raise ValueError(f"{technology}: {field} has unresolved technology {target!r}")
                research_links[field] += 1
            if field not in unlock_kinds:
                continue
            # HQ unlocks may carry a single DLC condition inside the list.
            targets = re.sub(r'\blimit\s*=\s*\{\s*has_dlc\s*=\s*"[^"\n]+"\s*\}', '', targets)
            domain = unlock_kinds[field]
            for target in targets.split():
                if target not in installed[domain]:
                    raise ValueError(f"{technology}: {field} has unresolved target {target!r}")
                counts[domain] += 1
    print("Resolved unlocks: " + ", ".join(f"{count} {domain}" for domain, count in counts.items()))
    print("Resolved technology links: " + ", ".join(f"{count} {field}" for field, count in research_links.items()))

    reward_paths = set()
    for body in imported_technologies.values():
        reward_paths.update(re.findall(r'\bload_oob\s*=\s*"([^"\n]+)"', body))
    for reward in sorted(reward_paths):
        relative = f"history/units/{reward}.txt"
        effective = [layer / relative for layer in layers if (layer / relative).is_file()]
        if not effective or not effective[-1].is_relative_to(ROOT):
            raise ValueError(f"Research reward {reward} needs an effective Azir OOB")
        templates = [body for kind, body in direct_blocks(strip_comments(effective[-1].read_text("utf-8-sig")))
                     if kind == "division_template"]
        if not templates:
            raise ValueError(f"Research reward {reward} has no division template")
        for template in templates:
            for kind, formation in direct_blocks(template):
                if kind not in {"regiments", "support"}:
                    continue
                for unit, _ in direct_blocks(formation):
                    if unit not in installed_units:
                        raise ValueError(f"{reward} uses missing battalion or support company {unit}")
                    for field, equipment in direct_blocks(installed_units[unit]):
                        if field == "need":
                            needs = set(re.findall(r'\b(\w+)\s*=', equipment))
                            if missing := needs - installed["equipments"]:
                                raise ValueError(f"{reward}: {unit} needs missing equipment {sorted(missing)}")
    print(f"Resolved {len(reward_paths)} research-granted OOBs and their battalion equipment.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="write the typed source-to-target mapping")
    parser.add_argument("--coverage", type=Path, metavar="PREVIEW", help="compare built preview and live OWB records with source")
    parser.add_argument("--integrated", action="store_true", help="check installed OWB IDs and unlocks in the normal playset")
    parser.add_argument("--campaign", action="store_true", help="check Runeterra substitutions and campaign unlocks")
    args = parser.parse_args()
    result = inventory()
    for domain, ids in result.items():
        collisions = sum(bool(record["existing"]) for record in ids.values())
        print(f"{domain}: {len(ids)} source IDs, {collisions} shared with other content")
    if args.integrated:
        verify_integrated_unlocks(result)
    if args.campaign:
        verify_integrated_unlocks(result, campaign=True)
    if args.coverage:
        if not (args.coverage / "descriptor.mod").is_file() or args.coverage.resolve() == ROOT.resolve():
            parser.error("--coverage requires a built preview directory distinct from Azir")
        from owb_research_scenario import verify_research_rules
        from owb_doctrine_dependencies import verify_combat_tactics
        from owb_logistics_rules import verify_logistics_rules
        from owb_equipment_combat_rules import verify_equipment_combat_rules
        from owb_industry_research import verify_construction_dependencies
        verify_research_rules(args.coverage)
        verify_logistics_rules(args.coverage)
        verify_equipment_combat_rules(args.coverage)
        verify_construction_dependencies(args.coverage)
        verify_combat_tactics(args.coverage)
        references = equipment_reference_maps(args.coverage)
        for folder, domain in DOMAINS.items():
            owners = {}
            for root in (ROOT, args.coverage):
                files = sorted((root / folder).glob("owb_*.txt"))
                if root == args.coverage and domain == "equipments":
                    files.append(root / folder / "convoys.txt")
                for file in files:
                    for target in definitions(file.read_text("utf-8-sig"), domain):
                        if target in owners:
                            raise ValueError(f"{target} declared by both {file} and {owners[target]}")
                        owners[target] = file
            expected = {item["target"]: key for key, item in result[domain].items()}
            if unknown := owners.keys() - expected.keys():
                raise ValueError(f"{domain} contains unknown OWB targets {sorted(unknown)}")
            print(f"{domain}: {len(owners)}/{len(expected)} installed, {len(expected) - len(owners)} remaining")
            if missing := expected.keys() - owners.keys():
                raise ValueError(f"{domain} is missing {sorted(missing)}")
            count = verify_bodies(folder, domain, owners, result, references)
            print(f"{domain}: {count} complete definitions matched the full OWB baseline.")
    if args.json:
        args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
