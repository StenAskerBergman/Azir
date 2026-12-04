"""Resolve the unit, equipment and tactic references of the installed OWB land doctrines."""
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import EQUIPMENT_DIR, definitions, inherited_file
from import_owb_support import equipment_links, localization, map_support_types, rename_atoms, unit_categories
from import_owb_support_research_units import counters
from import_owb_tech_levels import GAME, ROOT, SOURCE, named_block


def wrapped(wrapper, records):
    return (wrapper + " = {\n" + "\n".join(f"\t{key} = {{{body}}}" for key, body in sorted(records.items())) + "\n}\n").encode()


def installed(folder, wrapper):
    return {key: body for path in (ROOT / folder).glob("owb_*.txt")
            for key, body in definitions(path.read_text("utf-8-sig"), wrapper).items()}


def order_equipment(records):
    """HOI4 resolves equipment archetypes and parents when it parses each record."""
    pending = dict(records)
    ordered = {}
    while pending:
        ready = {
            key: body for key, body in pending.items()
            if not (set(re.findall(r"\b(?:archetype|parent)\s*=\s*(\w+)", body)) & pending.keys())
        }
        if not ready:
            raise ValueError(f"Equipment inheritance cycle: {sorted(pending)}")
        ordered.update(ready)
        for key in ready:
            del pending[key]
    return ordered


def verify_combat_tactics(preview):
    def records(root):
        source = (root / "common/combat_tactics.txt").read_text("utf-8-sig")
        blocks = list(direct_blocks(strip_comments(source)))
        if len(dict(blocks)) != len(blocks):
            raise ValueError(f"Duplicate tactic or phase registration in {root}")
        return dict(blocks)

    original, built = records(SOURCE), records(preview)
    for key, body in original.items():
        if built.get(key, "").split() != body.split():
            raise ValueError(f"OWB tactic or phase differs in preview: {key}")
    for key in built.keys() - original.keys():
        triggers = re.findall(r"\btrigger\s*=\s*\{([^{}]*)\}", built[key])
        if len(triggers) != 1 or triggers[0].split() != ["always", "=", "no"]:
            raise ValueError(f"Host-only tactic can enter the OWB pool: {key}")
    print(f"{len(original) - 1} OWB tactics and the combat phase list match the preview.")


def build_doctrine_dependencies(doctrine, catalog, outputs, sprites, equipment_trees):
    # Lazy import avoids the support/research inventory dependency cycle.
    from owb_coring_identity import add_coring_tokens, rewrite_game_identities

    source = "\n".join(doctrine.values())
    tactics = set(re.findall(r"\benable_tactic\s*=\s*(\w+)", source))
    tactic_rel = "common/combat_tactics.txt"
    original = dict(direct_blocks(strip_comments((SOURCE / tactic_rel).read_text("utf-8-sig"))))
    selected = {key: body for key, body in original.items() if key.startswith("tactic_")}
    if missing := tactics - selected.keys():
        raise ValueError(f"Missing research-granted tactics: {missing}")
    for body in selected.values():
        if missing := set(re.findall(r"\bcountered_by\s*=\s*(\w+)", body)) - selected.keys():
            raise ValueError(f"Unresolved doctrine countertactics {missing}")
    base = ROOT / tactic_rel
    if not base.is_file():
        base = inherited_file(tactic_rel)
    inherited = base.read_text("utf-8-sig")
    # Keep identifiers used by host scripts resolvable. Only OWB's own tactics
    # should be selectable when comparing its research and counters.
    compatibility = []
    for key, body in direct_blocks(strip_comments(inherited)):
        if key.startswith("tactic_") and key not in selected:
            side = re.search(r"\bis_attacker\s*=\s*(yes|no)", body)[1]
            picture = re.search(r"\bpicture\s*=\s*(\w+)", body)[1]
            compatibility.append(f"{key} = {{ is_attacker = {side} active = no picture = {picture} "
                                 "trigger = { always = no } base = { factor = 0 } }")
    outputs[tactic_rel] = ((SOURCE / tactic_rel).read_bytes() + b"\n" +
                          "\n".join(compatibility).encode() + b"\n")
    tactic_labels = "replace_tactics_l_english.yml"
    outputs[f"localisation/replace/{tactic_labels}"] = (
        SOURCE / "localisation/replace" / tactic_labels).read_bytes()
    traits = {key for body in selected.values() for key in re.findall(r"\bhas_trait\s*=\s*(\w+)", body)}
    original_traits = definitions((SOURCE / "common/unit_leader/00_traits.txt").read_text("utf-8-sig"), "leader_traits")
    pending = list(traits)
    while pending:
        body = original_traits[pending.pop()]
        for key in re.findall(r"\bmutually_exclusive\s*=\s*(\w+)", body):
            if key not in traits:
                traits.add(key)
                pending.append(key)
    trait_text = wrapped("leader_traits", {k: original_traits[k] for k in traits}).decode("utf-8")
    trait_text = rewrite_game_identities(trait_text, context="trigger")
    outputs["common/unit_leader/owb_doctrine_tactics.txt"] = trait_text.encode("utf-8")
    source_identity_tokens = set(re.findall(r"\bhas_country_flag\s*=\s*(owb_coring_source_(?:original_)?tag_\w+)", trait_text))
    add_coring_tokens(outputs, source_identity_tokens)
    trait_modifiers = {key for trait in traits for key in
                       re.findall(r"\bmodifier_army_sub_unit_[\w]+", original_traits[trait])}
    source_unit_modifiers = dict(direct_blocks(strip_comments(
        (SOURCE / "common/units/unit_modifiers/unit_modifiers.txt").read_text("utf-8-sig"))))
    source_modifiers = {line.strip() for line in source_unit_modifiers["sub_unit_modifiers"].splitlines()
                        if re.fullmatch(r"\s*modifier_army_sub_unit_[\w]+\s*", line)}
    if missing := trait_modifiers - source_modifiers:
        raise ValueError(f"Tactic trait modifiers absent from OWB's unit modifier registry: {sorted(missing)}")
    outputs["common/units/unit_modifiers/owb_doctrine_tactics.txt"] = (
        "sub_unit_modifiers = {\n" + "".join(f"\t{key}\n" for key in sorted(trait_modifiers)) + "}\n"
    ).encode()
    trait_art = (SOURCE / "interface/z_fallout_unitleader_traits.gfx").read_text("utf-8-sig")
    for key in traits:
        name = f"GFX_trait_{key}"
        sprites[name] = named_block(trait_art, "spriteType", name)

    fields = {key for body in (doctrine | equipment_trees).values() for key, _ in direct_blocks(body)}
    subunits = catalog["sub_units"]
    required = fields & subunits.keys()
    for filename in ("hq_units", "electorate_uniques"):
        required.update(definitions((SOURCE / f"common/units/{filename}.txt").read_text("utf-8-sig"), "sub_units"))
    needed_eq = {"radio_equipment", "forward_firebase_equipment"}
    for body in equipment_trees.values():
        for field, group in direct_blocks(body):
            ids = set(re.findall(r"\b\w+\b", group))
            if field == "enable_subunits":
                required.update(ids & subunits.keys())
            elif field == "enable_equipments":
                needed_eq.update(ids & catalog["equipments"].keys())
    for name in sorted({name for body in equipment_trees.values()
                        for name in re.findall(r'\bload_oob\s*=\s*"([^"]+)"', body)}):
        path = f"history/units/{name}.txt"
        raw = (SOURCE / path).read_bytes().decode("utf-8")
        template = definitions(raw.removeprefix("\ufeff"), "division_template")
        units = {unit for section in ("regiments", "support") for unit, _ in direct_blocks(template.get(section, ""))}
        required.update(units)
        converted = rename_atoms(raw, {unit: subunits[unit]["target"] for unit in units}).encode()
        if (ROOT / path).is_file() and (ROOT / path).read_bytes() != converted:
            raise ValueError(f"Existing template conflicts with OWB at {path}")
        if not (ROOT / path).is_file():
            outputs[path] = converted
    required.update(re.findall(r"num_battalions_with_type@(\w+)", source))
    modifier_targets = set(re.findall(r"\bunit_(\w+)_design_cost_factor\s*=", source))
    modifier_targets.update(re.findall(r"\bexperience_gain_(\w+)_combat_factor\s*=", source))
    required.update(modifier_targets & subunits.keys())
    trait_targets = {key for trait in traits for key in
                     re.findall(r"\bmodifier_army_sub_unit_(\w+)_(?:attack|defence|speed)_factor", original_traits[trait])}
    required.update(trait_targets & subunits.keys())
    live_units = installed("common/units", "sub_units")
    unit_names = {key: subunits[key]["target"] for key in sorted(required) if subunits[key]["target"] not in live_units}
    new_units = {}
    for key, target in unit_names.items():
        rel = subunits[key]["source"][0].split("/", 1)[1]
        body = definitions((SOURCE / rel).read_text("utf-8-sig"), "sub_units")[key]
        groups = dict(direct_blocks(body))
        needed_eq.update(re.findall(r"(\w+)\s*=", groups["need"]))
        needed_eq.update(groups.get("essential", "").split())
        needed_eq.update(re.findall(r"\btransport\s*=\s*(\w+)", body))
        new_units[target] = body
    eq_map = {key: item["target"] for key, item in catalog["equipments"].items()}
    live_eq = installed(EQUIPMENT_DIR, "equipments")
    source_files = {catalog["equipments"][key]["source"][0].split("/", 1)[1] for key in needed_eq if eq_map[key] not in live_eq}
    eq_names = {}
    new_eq = {}
    for rel in sorted(source_files):
        for key, body in definitions((SOURCE / rel).read_text("utf-8-sig"), "equipments").items():
            target = eq_map[key]
            if target not in live_eq:
                eq_names[key] = target
                new_eq[target] = rename_atoms(body, eq_map)
    new_units = {key: map_support_types(rename_atoms(body, eq_map), subunits) for key, body in new_units.items()}
    equipment_links(live_eq | new_eq, new_units)
    ordered = order_equipment(new_eq)
    outputs[EQUIPMENT_DIR + "/owb_doctrine_equipment.txt"] = (
        "equipments = {\n" + "\n".join(f"\t{key} = {{{body}}}" for key, body in ordered.items()) + "\n}\n"
    ).encode()
    outputs["common/units/owb_doctrine_units.txt"] = wrapped("sub_units", new_units)
    categories = unit_categories(new_units, "owb_doctrine_categories.txt",
                                 {key for key in fields | trait_targets if key.startswith("category_")})
    outputs["common/unit_tags/owb_doctrine_categories.txt"] = (
        "sub_unit_categories = {\n" + "\n".join("\t" + key for key in categories) + "\n}\n").encode()
    art = counters(unit_names)
    outputs["interface/owb_doctrine_counters.gfx"] = art.pop("interface/owb_support_research_counters.gfx")
    outputs.update(art)
    loc_dir = SOURCE / "localisation"
    paths = [GAME / "localisation/english/core_l_english.yml", GAME / "localisation/english/unit_l_english.yml",
             GAME / "localisation/english/equipment_l_english.yml",
             *sorted((loc_dir / "replace").glob("*_l_english.yml")), loc_dir / "english/fallout_traits_commander_l_english.yml",
             loc_dir / "english/Technology_and_Equipment/technology_infantry_l_english.yml",
             loc_dir / "english/Technology_and_Equipment/technology_vehicles_l_english.yml",
             loc_dir / "english/CAF/CAF_l_english.yml", loc_dir / "english/country_TON_l_english.yml"]
    names = unit_names | eq_names | {key: key for key in tactics | traits}
    data, found = localization(paths, names, categories)
    if missing := names.keys() - found:
        raise ValueError(f"Missing doctrine unit, equipment or tactic labels {missing}")
    outputs["localisation/english/owb_doctrine_dependencies_l_english.yml"] = data
