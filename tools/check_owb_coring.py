"""Verify the imported coring graph and original identity predicates."""
import argparse
from copy import deepcopy
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import SOURCE
from owb_coring_identity import (PREFIX, build_coring_identity, country_registration,
                                 rewrite_game_identities, source_map, state_registration)


GEOGRAPHY = (
    "is_coastal_to_the_pacific_ocean", "is_texan_state", "is_red_river_economic_zone",
    "is_taming_the_wilds_target", "is_war_against_crime_target",
)


def expressions(script):
    tokens = re.findall(r"[^\s={}]+|[={}]", strip_comments(script))
    position = 0

    def parse():
        nonlocal position
        terms = []
        while position < len(tokens) and tokens[position] != "}":
            key, equals, value = tokens[position:position + 3]
            if equals != "=":
                raise ValueError(f"Unexpected coring predicate near {key}")
            position += 3
            if value == "{":
                value = parse()
                if position == len(tokens) or tokens[position] != "}":
                    raise ValueError(f"Unclosed coring predicate {key}")
                position += 1
            terms.append((key, value))
        return terms

    result = parse()
    if position != len(tokens):
        raise ValueError("Unexpected closing coring predicate")
    return result


def evaluate(terms, state=0, regions=(), coastal=False, flags=(), targets=()):
    values = []
    for key, value in terms:
        if key in {"AND", "OR", "NOT"}:
            children = [evaluate([term], state, regions, coastal, flags, targets) for term in value]
            if key == "NOT":
                if len(children) != 1:
                    raise ValueError("The coring proof requires an explicit single NOT predicate")
                result = not children[0]
            else:
                result = all(children) if key == "AND" else any(children)
        elif key == "state":
            result = state == int(value)
        elif key == "region":
            result = int(value) in regions
        elif key == "is_coastal":
            result = coastal == (value == "yes")
        elif key in {"has_state_flag", "has_country_flag"}:
            result = value in flags
        elif key == "has_event_target":
            result = value in targets
        else:
            raise ValueError(f"Unsupported predicate in source comparison: {key}")
        values.append(result)
    return all(values)


def verify_geography():
    source = dict(direct_blocks(strip_comments(
        (SOURCE / "common/scripted_triggers/state_triggers.txt").read_text("utf-8-sig"))))
    states, _ = source_map()
    counts = {}
    for key in GEOGRAPHY:
        original = expressions(source[key])
        rewritten = expressions(rewrite_game_identities(source[key], source_geography=True))
        matches = 0
        for state, (regions, coastal) in states.items():
            flags = {PREFIX + "state_registered", PREFIX + f"state_{state}"}
            flags.update(PREFIX + f"region_{region}" for region in regions)
            if coastal:
                flags.add(PREFIX + "coastal")
            expected = evaluate(original, state, regions, coastal)
            actual = evaluate(rewritten, state, regions, coastal, flags)
            if expected != actual:
                raise ValueError(f"{key}: original and registered state {state} differ")
            matches += actual
        # Host state 118 overlaps a Crime target in OWB. A bare ID conveys no source identity.
        if evaluate(rewritten, 118, {12}, True):
            raise ValueError(f"{key}: unregistered host geography receives an OWB role")
        counts[key] = matches
    print(f"Matched {len(GEOGRAPHY)} geographic predicates across {len(states)} source states: {counts}")


def verify_country_registration():
    outputs = {}
    build_coring_identity(outputs)
    body = dict(direct_blocks(outputs["common/scripted_effects/owb_coring_identity.txt"].decode()))[
        "owb_coring_register_source_country_ARM"]
    if expressions(body) != expressions(country_registration("ARM")):
        raise ValueError("Literal ARM helper differs from compiled country registration")
    countries = {"PLT": set(), "ARM": set()}
    targets = {}

    def apply(terms, country):
        for key, value in terms:
            if key == "if":
                conditions = [entry for entry in value if entry[0] == "limit"]
                if len(conditions) != 1:
                    raise ValueError("Registration needs one atomic guard")
                if evaluate(conditions[0][1], flags=countries[country], targets=targets):
                    apply([entry for entry in value if entry[0] != "limit"], country)
            elif key == "set_country_flag":
                countries[country].add(value)
            elif key == "save_global_event_target_as":
                targets[value] = country
            else:
                raise ValueError(f"Unexpected identity registration effect {key}")

    def register(country, tag, original):
        code = country_registration(tag, original)
        apply(expressions(code), country)

    if evaluate(expressions(rewrite_game_identities("tag = ARM")), flags=countries["ARM"]):
        raise ValueError("Unregistered Armenia receives the source ARM role")
    register("PLT", "ARM", "TLA")
    expected = {PREFIX + "country_registered", PREFIX + "tag_ARM", PREFIX + "original_tag_TLA"}
    if countries["PLT"] != expected or targets != {PREFIX + "country_ARM": "PLT"}:
        raise ValueError("Source current/original country registration differs")
    registered = deepcopy((countries, targets))
    for country, tag, original in (("ARM", "ARM", "ARM"), ("PLT", "ROS", "ROS"), ("PLT", "ARM", "TLA")):
        register(country, tag, original)
        if (countries, targets) != registered:
            raise ValueError("Rejected identity registration changed flags or saved targets")
    print("Country identities are isolated, one-to-one and atomic.")


def verify(preview):
    from build_owb_creature_research import build
    expected = build()
    coring_files = {relative for relative in expected
                    if "owb_coring_" in relative or "/coring/" in relative}
    if not coring_files:
        raise ValueError("No coring dependencies were generated")
    for relative, data in expected.items():
        path = preview / relative
        if not path.is_file() or path.read_bytes() != data:
            raise ValueError(f"Coring dependency differs: {path}")
    verify_geography()
    verify_country_registration()
    verify_state_registration()
    verify_imported_country_predicates(preview)
    verify_tooltip_labels(preview)
    verify_method_tooltips(preview)
    fixture = strip_comments((preview / "events/owb_coring_test.txt").read_text("utf-8-sig"))
    if re.search(r"\bowb_coring_register_source_(?:country|state)\s*=\s*\{", fixture) or "$" in fixture:
        raise ValueError("Coring fixtures contain unsupported runtime registration parameters")
    events = [body for kind, body in direct_blocks(fixture) if kind == "country_event"]
    if len(events) != 4 or any(len([key for key, _ in direct_blocks(body) if key == "option"]) != 1 for body in events):
        raise ValueError("All four console fixtures need one dismiss option")
    print(f"Regeneration matched {len(expected)} preview files, including {len(coring_files)} coring files.")


def verify_state_registration():
    outputs = {}
    build_coring_identity(outputs)
    body = dict(direct_blocks(outputs["common/scripted_effects/owb_coring_identity.txt"].decode()))[
        "owb_coring_register_source_state_429"]
    if expressions(body) != expressions(state_registration(429)):
        raise ValueError("Literal state helper differs from compiled registration")
    if b"$" in outputs["common/scripted_effects/owb_coring_identity.txt"]:
        raise ValueError("The coring identity adapter cannot use unsupported runtime parameters")
    source, _ = source_map()
    states = {"host_a": set(), "host_b": set()}
    targets = {}

    def apply(terms, state):
        for key, value in terms:
            if key == "if":
                conditions = [entry for entry in value if entry[0] == "limit"]
                if len(conditions) != 1:
                    raise ValueError("State registration requires one atomic guard")
                if evaluate(conditions[0][1], flags=states[state], targets=targets):
                    apply([entry for entry in value if entry[0] != "limit"], state)
            elif key == "set_state_flag":
                states[state].add(value)
            elif key == "clr_state_flag":
                states[state].discard(value)
            elif key == "save_global_event_target_as":
                targets[value] = state
            else:
                raise ValueError(f"Unexpected state registration effect {key}")

    def register(host, identity):
        regions, coastal = source[identity]
        if len(regions) != 1:
            raise ValueError(f"Ambiguous source region for {identity}")
        code = state_registration(identity)
        apply(expressions(code), host)
        return next(iter(regions)), coastal

    for identity in (429, next(key for key, (_, coastal) in source.items() if not coastal)):
        states = {"host_a": set(), "host_b": set()}
        targets = {}
        region, coastal = register("host_a", identity)
        expected = {PREFIX + "state_registered", PREFIX + f"state_{identity}", PREFIX + f"region_{region}"}
        if coastal:
            expected.add(PREFIX + "coastal")
        if states["host_a"] != expected or targets != {PREFIX + f"state_target_{identity}": "host_a"}:
            raise ValueError("Registered source state geography or temporary-flag cleanup differs")
        registered = deepcopy((states, targets))
        other = next(key for key in source if key != identity)
        for host, requested in (("host_b", identity), ("host_a", identity), ("host_a", other)):
            register(host, requested)
            if (states, targets) != registered:
                raise ValueError("Rejected state registration changed flags or saved targets")
    print("Coastal and inland state registration is isolated, one-to-one and atomic.")


def verify_imported_country_predicates(preview):
    """Reject raw source tag predicates, including decision-category visibility."""
    files = [path for folder in ("common", "events")
             for path in (preview / folder).rglob("owb_*.txt")]
    for path in files:
        script = strip_comments(path.read_text("utf-8-sig"))
        if match := re.search(r"\b(?:tag|original_tag)\s*=\s*([A-Z][A-Z0-9]{2})\b", script):
            raise ValueError(f"Raw source country predicate {match[0]} in {path}")
    path = preview / "common/decisions/categories/owb_implant_assignments.txt"
    category = dict(direct_blocks(strip_comments(path.read_text("utf-8-sig"))))["implant_decisions"]
    visible = dict(direct_blocks(category))["visible"]
    # Isolate the country condition with its original research prerequisite met.
    visible, count = re.subn(r"\bhas_tech\s*=\s*implant_rejection_therapy_tech\b", "", visible)
    if count != 1:
        raise ValueError("Implant category prerequisite changed")
    terms = expressions(visible)
    if not evaluate(terms):
        raise ValueError("Unregistered host TVT is incorrectly excluded from implants")
    if evaluate(terms, flags={PREFIX + "original_tag_TVT"}):
        raise ValueError("Registered source TVT bypasses its original implant exclusion")
    if not evaluate(terms, flags={PREFIX + "original_tag_MET"}):
        raise ValueError("Other registered source countries are incorrectly excluded from implants")
    print(f"Country predicates isolated across {len(files)} imported scripts, including implant category visibility.")


def verify_tooltip_labels(preview):
    scripts = "\n".join(path.read_text("utf-8-sig")
                        for directory in ("common/scripted_triggers", "common/scripted_effects")
                        for path in (preview / directory).glob("owb_coring_*.txt"))
    requested = set(re.findall(
        r"\b(?:custom_trigger_tooltip|custom_effect_tooltip|tooltip)\s*=\s*([\w.]+)",
        strip_comments(scripts)))
    labels = set()
    for path in (preview / "localisation/english").glob("owb_*.yml"):
        labels.update(re.findall(r'(?m)^[ \t]*([\w.-]+):\d*[ \t]*"',
                                 path.read_text("utf-8-sig")))
    if missing := requested - labels:
        raise ValueError(f"Coring condition or effect tooltip text is missing: {sorted(missing)}")
    print(f"Resolved {len(requested)} condition and effect tooltip labels.")


def verify_method_tooltips(preview):
    source = (preview / "common/scripted_localisation/owb_coring_runtime.txt").read_text("utf-8-sig")
    bodies = [body for kind, body in direct_blocks(strip_comments(source))
              if kind == "defined_text" and re.search(
                  r"\bname\s*=\s*GetFalloutCoreCreationMapModeTooltipDelayed\b", body)]
    if len(bodies) != 1:
        raise ValueError("Expected one coring map-mode delayed tooltip selector")
    labels = dict(re.findall(
        r'(?m)^[ \t]*([\w.]+):\d*[ \t]*"(.*)"[ \t]*$',
        (preview / "localisation/english/owb_coring_tooltip_repairs_l_english.yml").read_text("utf-8-sig")))
    for method in ("res", "ton"):
        entries = [body for kind, body in direct_blocks(bodies[0])
                   if kind == "text" and re.search(
                       rf"\badd_core_{method}_visibility_trigger\s*=\s*yes\b", body)]
        if len(entries) != 1:
            raise ValueError(f"Expected one tooltip branch for {method}")
        key = f"fallout_core_creation_map_mode_tt_delayed_{method}"
        if not re.search(rf"\blocalization_key\s*=\s*{key}\b", entries[0]):
            raise ValueError(f"Wrong cost tooltip selected for {method}")
        expected = {f"ADD_CORE_{method.upper()}_TT", f"ADD_CORE_{method.upper()}_TT_DELAYED"}
        if set(re.findall(r"\$([\w.]+)\$", labels.get(key, ""))) != expected:
            raise ValueError(f"Tooltip {key} does not reuse its original cost breakdown")
    print("RES and food coring select their original method-specific tooltip text.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    verify(parser.parse_args().preview)
