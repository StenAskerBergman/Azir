"""Build the OWB caps and trade runtime from the frozen source scripts."""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path
import re
from typing import Mapping


RUNTIME_FILES = (
    "common/ai_strategy/_caps_div_limiter.txt",
    "common/dynamic_modifiers/caps_dynamic_modifier.txt",
    "common/ideas/caps_ideas.txt",
    "common/modifier_definitions/_caps_modifiers_definitions.txt",
    "common/opinion_modifiers/nodes_opinion_modifiers.txt",
    "common/on_actions/caps_on_actions.txt",
    "common/scripted_effects/caps_scripted_effects.txt",
    "common/scripted_effects/caps_scripted_ai.txt",
    "common/scripted_effects/caps_market_effects.txt",
    "common/scripted_effects/nodes_scripted_effects.txt",
    "common/scripted_effects/organization_scripted_effects.txt",
    "common/scripted_triggers/caps_scripted_triggers.txt",
    "common/scripted_triggers/_caps_scripted_ai.txt",
    "common/scripted_triggers/_organization_scripted_triggers.txt",
    "common/scripted_triggers/nodes_scripted_triggers.txt",
    "events/caps_bankrupt_events.txt",
    "events/caps_flavor_events.txt",
    "events/caps_help_events.txt",
    "events/caps_mechanical_events.txt",
    "events/caps_organization_flavor.txt",
    "events/caps_raider_events.txt",
    "events/trade_node_events.txt",
)
SYMBOL_DIRS = (
    "common/scripted_effects", "common/scripted_triggers",
    "common/modifier_definitions", "common/dynamic_modifiers", "common/opinion_modifiers",
    "common/static_modifiers", "common/ideas", "common/game_rules",
)
RULES = ("caps_system_toggle", "caps_debug_toggle", "org_cooldown_reminder_toggle", "OWB_wild_wasteland")
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\r\n]*|[{}=<>]|[^\s{}=<>"#]+', re.M)
STATE_FIELDS = {"state", "owns_state", "controls_state", "is_in_state", "state_id"}
TAG_FIELDS = {
    "tag", "original_tag", "is_owned_by", "is_controlled_by", "is_core_of",
    "has_war_with", "is_in_faction_with", "is_subject_of", "is_puppet_of",
    "country", "target", "target_country", "producer", "is_literally_same_as",
}
IDEA_CALLS = {"add_ideas", "remove_ideas", "has_idea", "add_idea", "remove_idea", "idea"}
OPINION_CALLS = {"add_opinion_modifier", "remove_opinion_modifier", "has_opinion_modifier"}
EVENT_CALLS = {"country_event", "state_event", "news_event", "unit_leader_event", "operative_leader_event"}
EQUIPMENT_VARIABLES = ("num_equipment@", "equipment_stockpile@", "num_target_equipment_in_armies@",
                       "num_target_equipment_in_armies_k@", "num_equipment_in_armies_k@")
SUBUNIT_MODIFIER = re.compile(r"(modifier_army_sub_unit_)(.+?)_(attack|speed|defence|max_org)_factor")
MARKET_OPERATIVES = {"operative_barter", "operative_lockpick"}
VENDOR_TAG = "OEV"
VENDOR_COUNTRY = "countries/Azir OWB Market Vendor.txt"
VENDOR_EFFECT = "common/scripted_effects/azir_owb_economy_vendor.txt"
AI_VENDOR_MODELS = {
    "ballistic_equipment_2", "melee_equipment_3", "heavy_motorized_equipment_1",
    "ballistic_fireteam_equipment_2", "explosive_demolitions_equipment_2",
    "support_equipment_1", "anti_tank_equipment_1",
}
OBSOLETE_NODE_HELPERS = {"setup_state_524", "setup_state_828"}
IDENTITY_PREFIX = "owb_coring_source_"
TRIGGER_BLOCKS = {"limit", "trigger", "visible", "available", "allowed", "hidden_trigger",
                  "custom_trigger_tooltip", "ai_check", "enable", "cancel"}
RESEARCH_REPLACEMENTS = {
    "common/scripted_effects/caps_scripted_effects.txt": "common/scripted_effects/owb_research_caps.txt",
    "common/scripted_triggers/caps_scripted_triggers.txt": "common/scripted_triggers/owb_research_caps.txt",
    "common/dynamic_modifiers/caps_dynamic_modifier.txt": "common/dynamic_modifiers/owb_research_caps.txt",
    "common/modifier_definitions/_caps_modifiers_definitions.txt": "common/modifier_definitions/owb_research_caps.txt",
    "common/ideas/caps_ideas.txt": "common/ideas/owb_research_caps.txt",
    "common/scripted_triggers/00_scripted_triggers.txt": "common/scripted_triggers/owb_impassable.txt",
    "common/scripted_triggers/country_triggers.txt": "common/scripted_triggers/owb_research_dependencies.txt",
    "events/caps_bankrupt_events.txt": "events/owb_research_bankruptcy.txt",
}
BASE_CAPS_TRIGGER_HELPERS = {
    "is_valid_state_for_civilian_factory_core",
    "is_valid_state_for_3_civilian_factories",
    "is_valid_state_for_3_arms_factories",
}
WAGE_REGISTRY = """idea_categories = {
    owb_caps_military_pay = {
        slot = army_wages_laws
        ledger = civilian
        cost = 100
        removal_cost = 0
    }
}
"""
NEW_COUNTRY_HOOKS = """
    on_liberate = { effect = { owb_caps_initialize_country = yes } }
    on_release_as_free = { effect = { owb_caps_initialize_country = yes } }
    on_release_as_puppet = { effect = { owb_caps_initialize_country = yes } }
    on_declare_war = {
        effect = {
            if = {
                limit = {
                    has_global_flag = caps_enabled_global_flag
                    original_tag = FROM
                }
                ROOT = { owb_caps_initialize_country = yes }
                for_each_scope_loop = {
                    array = state_controlled_nodes
                    if = {
                        limit = { has_state_flag = state_node_disabled }
                        ROOT = {
                            activate_targeted_decision = {
                                decision = state_node_disabled_mission
                                target = PREV
                            }
                        }
                    }
                }
            }
        }
    }
"""
COUNTRY_INITIALIZATION = """
# Economy-only part of OWB create_new_owb_country. The host owns focus/release mechanics.
owb_caps_initialize_country = {
    if = {
        limit = {
            has_global_flag = caps_enabled_global_flag
            NOT = { has_country_flag = caps_country_initalized_complete }
        }
        organization_country_initalize = yes
        caps_country_initialize = yes
    }
}
"""


@dataclass(frozen=True)
class Assignment:
    key: str
    start: int
    end: int
    value_start: int
    value_end: int
    value: str


def tokens(text: str):
    return [match for match in TOKEN.finditer(text) if not match[0].startswith("#")]


def assignments(text: str):
    """Yield direct assignments, including quoted strings and balanced blocks."""
    stream = tokens(text)
    cursor = 0
    while cursor < len(stream):
        if cursor + 2 >= len(stream) or stream[cursor + 1][0] != "=":
            cursor += 1
            continue
        key, value = stream[cursor], stream[cursor + 2]
        stop = cursor + 2
        if value[0] == "{":
            depth = 1
            stop += 1
            while stop < len(stream) and depth:
                depth += (stream[stop][0] == "{") - (stream[stop][0] == "}")
                if depth:
                    stop += 1
            if depth:
                raise ValueError(f"Unclosed block {key[0]}")
        end = stream[stop].end()
        yield Assignment(key[0], key.start(), end, value.start(), end, text[value.start():end])
        cursor = stop + 1


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="surrogateescape")


def destination(relative: str) -> str:
    if relative in RESEARCH_REPLACEMENTS:
        return RESEARCH_REPLACEMENTS[relative]
    path = Path(relative)
    return (path.parent / f"azir_owb_economy_{path.name.lstrip('_')}").as_posix()


def replace_spans(text, changes):
    for start, end, replacement in sorted(changes, reverse=True):
        text = text[:start] + replacement + text[end:]
    return text


def registrations(relative, text):
    """Identify definitions by their file schema, retaining wrappers for ideas."""
    folder = str(Path(relative).parent.as_posix())
    for item in assignments(text):
        if not item.value.startswith("{"):
            continue
        if folder == "common/ideas" and item.key == "ideas":
            for group in assignments(item.value[1:-1]):
                if group.value.startswith("{"):
                    for idea in assignments(group.value[1:-1]):
                        if idea.value.startswith("{"):
                            yield idea.key, group.key, f"{idea.key} = {idea.value}"
        elif folder == "common/opinion_modifiers" and item.key == "opinion_modifiers":
            for modifier in assignments(item.value[1:-1]):
                if modifier.value.startswith("{"):
                    yield modifier.key, item.key, f"{modifier.key} = {modifier.value}"
        elif folder == "events":
            fields = {field.key: field.value for field in assignments(item.value[1:-1])}
            if "id" in fields:
                yield fields["id"], None, text[item.start:item.end]
        else:
            yield item.key, None, text[item.start:item.end]


def references(text, context=""):
    """Collect only references in a field that accepts their registry type."""
    for item in assignments(text):
        key, value = item.key, item.value
        yield "script", key
        yield "modifier_definitions", key
        if value.startswith("{"):
            if key in IDEA_CALLS:
                for token in tokens(value[1:-1]):
                    yield "ideas", token[0].strip('"')
            yield from references(value[1:-1], key)
            continue
        value = value.strip('"')
        if value.startswith("modifier:"):
            yield "modifier_definitions", value.removeprefix("modifier:").split("@", 1)[0]
        if match := re.search(r"(?:^|\.)modifier@(\w+)$", value):
            yield "modifier_definitions", match[1]
        if key in IDEA_CALLS:
            yield "ideas", value
        elif key in EVENT_CALLS or (key == "id" and context in EVENT_CALLS):
            yield "events", value
        elif key == "modifier":
            yield "opinion_modifiers" if context in OPINION_CALLS else "dynamic_modifiers", value
        elif key == "rule":
            yield "game_rules", value


def registry(relative):
    folder = Path(relative).parent.name
    return "script" if folder in {"scripted_effects", "scripted_triggers"} else folder


def dependency_files(source, roots, outputs):
    all_paths = [
        path for directory in SYMBOL_DIRS
        for path in sorted((source / directory).glob("*.txt"))
    ]
    all_paths.extend(sorted((source / "events").glob("*.txt")))
    index = defaultdict(list)
    for path in all_paths:
        relative = path.relative_to(source).as_posix()
        if relative in roots:
            continue
        script = read(path)
        # Restrict lookalike names to their registered script domains.
        for key, group, block in registrations(relative, script):
            index[registry(relative), key].append((relative, group, block))

    pending = deque(roots.values())
    pending.append("\n".join(f"{key} = yes" for key in BASE_CAPS_TRIGGER_HELPERS | {"is_tribal_nation"}))
    pending.extend(raw.decode("utf-8-sig", errors="surrogateescape")
                   for path, raw in outputs.items()
                   if path.endswith(".txt") and path.startswith(("common/", "events/")))
    dependencies = defaultdict(list)
    visited = set()
    while pending:
        for kind, reference in set(references(pending.popleft())) - visited:
            visited.add((kind, reference))
            if kind == "game_rules" and reference in RULES:
                continue
            for relative, group, block in index.get((kind, reference), ()):
                dependencies[relative].append((reference, group, block))
                pending.append(block)

    for relative, definitions in sorted(dependencies.items()):
        script = read(source / relative)
        prefix = [script[item.start:item.end] for item in assignments(script)
                  if item.key.startswith("@") or item.key == "add_namespace"]
        groups = defaultdict(list)
        for _, group, block in sorted(definitions):
            groups[group].append(block)
        if None in groups:
            prefix.extend(groups.pop(None))
        if groups and registry(relative) == "opinion_modifiers":
            prefix.append("opinion_modifiers = {\n" + "\n".join(groups["opinion_modifiers"]) + "\n}")
        elif groups:
            ideas = ["ideas = {"]
            for group, definitions in sorted(groups.items()):
                ideas.append(f"\t{group} = {{")
                ideas.extend("\t\t" + definition.replace("\n", "\n\t\t")
                             for definition in definitions)
                ideas.append("\t}")
            ideas.append("}")
            prefix.append("\n".join(ideas))
        yield relative, "\n\n".join(prefix) + "\n"


def guarded(target, expression, trigger):
    if trigger:
        return f"AND = {{ has_event_target = {target} {expression} }}"
    return f"if = {{ limit = {{ has_event_target = {target} }} {expression} }}"


def adapt_identity(text, source_tags, states, tags, deviations, relative, context="", trigger=False):
    """Remap direct source scopes and predicates without interpreting numeric weights."""
    changes = []
    for item in assignments(text):
        key = item.key
        value = item.value
        if value.startswith("{"):
            mapped_key = key
            target = None
            if key.isdigit() and context not in {"random_list", "random_events", "random_list_with_scope"}:
                mapped_key = str(states[key]) if key in states else None
                target = f"{IDENTITY_PREFIX}state_target_{key}"
            elif key in source_tags:
                mapped_key = tags.get(key)
                target = f"{IDENTITY_PREFIX}country_{key}"
            inner = adapt_identity(value[1:-1], source_tags, states, tags,
                                   deviations, relative, key, trigger or key in TRIGGER_BLOCKS)
            if mapped_key is None:
                deviations.add((relative, f"registered scope {key} via {target}"))
                replacement = guarded(target, f"event_target:{target} = {{{inner}}}", trigger)
                changes.append((item.start, item.end, replacement))
            elif mapped_key != key or inner != value[1:-1]:
                head = text[item.start:item.value_start]
                changes.append((item.start, item.end, mapped_key + head[len(key):] + "{" + inner + "}"))
            continue

        actual = value.strip('"')
        if key in STATE_FIELDS and actual.isdigit():
            replacement = states.get(actual)
        elif key in TAG_FIELDS and (actual in source_tags or (
                key in {"tag", "original_tag"} and re.fullmatch(r"[A-Z][A-Z0-9]{2}", actual))):
            replacement = tags.get(actual)
            if key == "producer" and actual == "USA":
                replacement = VENDOR_TAG
                deviations.add((relative, f"vendor stock producer {actual} uses {VENDOR_TAG}"))
            elif key == "producer" and replacement is None:
                replacement = "ROOT"
                deviations.add((relative, f"stock producer {actual} uses ROOT"))
        else:
            continue
        if replacement is None:
            deviations.add((relative, f"registered source {key} = {actual}"))
            if context == "targeted_modifier" and key == "tag":
                # This registry expects a country selector, outside trigger syntax.
                replacement = f"tag = event_target:{IDENTITY_PREFIX}country_{actual}"
            elif key in {"tag", "original_tag"}:
                kind = "original_tag" if key == "original_tag" else "tag"
                replacement = f"has_country_flag = {IDENTITY_PREFIX}{kind}_{actual}"
            elif key in {"state", "is_in_state", "state_id"}:
                replacement = f"has_state_flag = {IDENTITY_PREFIX}state_{actual}"
            else:
                kind = "state_target" if key in STATE_FIELDS else "country"
                target = f"{IDENTITY_PREFIX}{kind}_{actual}"
                replacement = guarded(target, f"{key} = event_target:{target}", trigger)
            changes.append((item.start, item.end, replacement))
        else:
            changes.append((item.value_start, item.value_end, str(replacement)))
    return replace_spans(text, changes)


def catalogue_target(catalogue, domain, ident):
    record = (catalogue or {}).get(domain, {}).get(ident)
    if isinstance(record, Mapping):
        return record["target"]
    return record or ident


def adapt_equipment(text, catalogue, resources):
    changes = []
    stream = tokens(text)
    equipment_fields = {"type", "equipment", "equipment_type", "archetype", "has_equipment"}
    scopes = []
    for index, match in enumerate(stream):
        token = match[0]
        value = token.strip('"')
        field = stream[index - 2][0] if index > 1 and stream[index - 1][0] == "=" else ""
        if token == "{":
            scopes.append(field)
            continue
        if token == "}":
            scopes.pop()
            continue
        if value.startswith("num_battalions_with_type@"):
            prefix, ident = value.split("@", 1)
            target = prefix + "@" + catalogue_target(catalogue, "sub_units", ident)
        elif value.startswith(("resource_imported@", "resource_exported@")):
            prefix, ident = value.split("@", 1)
            target = prefix + "@" + resources.get(ident, ident)
        elif value.startswith(EQUIPMENT_VARIABLES):
            prefix, ident = value.split("@", 1)
            target = prefix + "@" + catalogue_target(catalogue, "equipments", ident)
        elif field in equipment_fields or (
                stream[index + 1:index + 2] and stream[index + 1][0] in {"<", ">"}):
            target = catalogue_target(catalogue, "equipments", value)
        elif field == "resource":
            target = resources.get(value, value)
        elif field == "has_tech":
            target = catalogue_target(catalogue, "technologies", value)
        elif modifier := SUBUNIT_MODIFIER.fullmatch(value):
            unit = catalogue_target(catalogue, "sub_units", modifier[2])
            target = f"{modifier[1]}{unit}_{modifier[3]}_factor"
        elif scopes and scopes[-1] in {"regiments", "support"} and (
                stream[index + 1:index + 2] and stream[index + 1][0] == "="):
            target = catalogue_target(catalogue, "sub_units", value)
        else:
            continue
        if value != target:
            changes.append((match.start(), match.end(), f'"{target}"' if token.startswith('"') else target))
    return replace_spans(text, changes)


def fix_macro_booleans(text):
    """Compile literal boolean trigger parameters using OWB's meta trigger idiom."""
    return re.sub(
        r"\balways\s*=\s*(\$[A-Za-z0-9_]+\$)(?![^\n]*#)",
        lambda match: ("meta_trigger = { text = { always = [OWB_BOOLEAN] } "
                       f'OWB_BOOLEAN = "{match[1]}" }}'),
        text,
    )


def build_vendor(outputs, catalogue, vendor_equipment):
    models = {catalogue_target(catalogue, "equipments", name) for name in AI_VENDOR_MODELS}
    models.update(vendor_equipment or ())
    if any(not isinstance(model, str) or not re.fullmatch(r"[a-zA-Z0-9_]+", model) for model in models):
        raise ValueError("Invalid OWB market vendor equipment model")
    outputs["common/country_tags/azir_owb_economy_vendor.txt"] = (
        f'{VENDOR_TAG} = "{VENDOR_COUNTRY}"\n'
    ).encode()
    outputs["common/" + VENDOR_COUNTRY] = (
        "graphical_culture = western_european_gfx\n"
        "graphical_culture_2d = western_european_2d\n"
        "color = { 67 123 237 }\n"
    ).encode()
    outputs[f"history/countries/{VENDOR_TAG} - Azir OWB Market Vendor.txt"] = (
        b"# Off-map equipment producer. No capital, state ownership, or starting research.\n"
        b"set_country_flag = azir_owb_economy_vendor_identity\n"
    )
    variants = "\n".join(f"            create_equipment_variant = {{ type = {model} allow_without_tech = yes }}"
                         for model in sorted(models))
    outputs[VENDOR_EFFECT] = (
        "owb_economy_initialize_vendor = {\n"
        f"    {VENDOR_TAG} = {{\n"
        "        if = {\n"
        "            limit = { NOT = { has_country_flag = azir_owb_economy_vendor_initialized } }\n"
        f"{variants}\n"
        "            set_country_flag = azir_owb_economy_vendor_initialized\n"
        "        }\n"
        "    }\n"
        "}\n"
    ).encode()


def build_runtime(
    source: Path,
    outputs: dict[str, bytes],
    catalogue=None,
    *,
    states: Mapping[int, int] | None = None,
    tags: Mapping[str, str] | None = None,
    resources: Mapping[str, str] | None = None,
    vendor_equipment=None,
):
    """Append the frozen runtime and dependencies. Return recorded identity changes."""
    if not states or 1 not in states:
        raise ValueError("The caps scheduler needs a mapped Runeterra state for OWB state 1")
    source_tags = {item.key for path in (source / "common/country_tags").glob("*.txt")
                   for item in assignments(read(path))}
    source_tags.discard("dynamic_tags")
    state_ids = {str(key): value for key, value in states.items()}
    roots = {relative: read(source / relative) for relative in RUNTIME_FILES}
    operative_path = "common/unit_leader/00_operative_traits.txt"
    traits = next(item.value for item in assignments(read(source / operative_path))
                  if item.key == "leader_traits")
    market_traits = {item.key: item.value for item in assignments(traits[1:-1])
                     if item.key in MARKET_OPERATIVES}
    if market_traits.keys() != MARKET_OPERATIVES:
        raise ValueError(f"Missing operative traits from caps market: {MARKET_OPERATIVES - market_traits.keys()}")
    roots[operative_path] = "leader_traits = {\n" + "\n".join(
        f"{key} = {value}" for key, value in market_traits.items()) + "\n}\n"
    motorized = catalogue_target(catalogue, "sub_units", "motorized")
    roots["common/units/unit_modifiers/motorized_market.txt"] = (
        "sub_unit_modifiers = {\n"
        f"    modifier_army_sub_unit_{motorized}_attack_factor\n"
        f"    modifier_army_sub_unit_{motorized}_speed_factor\n"
        "}\n"
    )
    economic_ideas = "common/ideas/gov_economic.txt"
    original = read(source / economic_ideas)
    ideas = next(item.value for item in assignments(original) if item.key == "ideas")
    wage_and_currency = [
        f"{item.key} = {item.value}" for item in assignments(ideas[1:-1])
        if item.key in {"army_wages_laws", "hidden_ideas"}
    ]
    roots[economic_ideas] = (
        "\n".join(f"{item.key} = {item.value}" for item in assignments(original) if item.key.startswith("@")) +
        "\nideas = {\n" + "\n".join(wage_and_currency) + "\n}\n"
    )
    roots["common/idea_tags/army_wages_laws.txt"] = WAGE_REGISTRY
    roots["common/scripted_effects/caps_scripted_effects.txt"] += COUNTRY_INITIALIZATION
    node_effects = "common/scripted_effects/nodes_scripted_effects.txt"
    roots[node_effects] = replace_spans(roots[node_effects], [
        (item.start, item.end, f"# Uncalled OWB geographic helper: {item.key}")
        for item in assignments(roots[node_effects]) if item.key in OBSOLETE_NODE_HELPERS
    ])
    on_actions = "common/on_actions/caps_on_actions.txt"
    roots[on_actions] = roots[on_actions].replace(
        "on_startup = {\n\t\teffect = {",
        """on_startup = {
        effect = {
            if = {
                limit = { has_game_rule = { rule = caps_system_toggle option = ENABLED } }
                set_global_flag = caps_enabled_global_flag
            }""",
        1,
    ).replace(
        "\t\t\t\t1 = {",
        "\t\t\t\t1 = {\n\t\t\t\t\towb_economy_initialize_vendor = yes\n"
        "\t\t\t\t\towb_runeterra_initialize_trade_centres = yes",
        1,
    ).replace(
        "\t\t\t\tevery_country = { #Org AI.",
        "\t\t\t\tevery_country = {\n"
        "\t\t\t\t\towb_caps_initialize_country = yes\n"
        "\t\t\t\t}\n\t\t\t\tevery_country = { #Org AI.",
        1,
    )
    original = roots[on_actions].rstrip()
    roots[on_actions] = original[:-1] + NEW_COUNTRY_HOOKS + "}\n"
    startup_rules = read(source / "common/on_actions/__game_rule_on_actions.txt")
    _, wild_start = startup_rules.split("#Wild Wasteland Gamerule", 1)
    wild_start = next(assignments(wild_start))
    wild_body = wild_start.value[1:-1]
    wild_caps_actions = [
        f"{item.key} = {item.value}" for item in assignments(wild_body)
        if item.key in {"limit", "set_global_flag"} or "caps_flavor_events.20" in item.value
    ]
    roots[on_actions] = roots[on_actions].replace(
        "on_startup = {\n        effect = {",
        "on_startup = {\n        effect = {\n            if = {\n                " +
        "\n                ".join(wild_caps_actions) + "\n            }",
        1,
    )
    rule_path = "common/game_rules/00_game_rules.txt"
    roots[rule_path] = "\n\n".join(
        f"{item.key} = {item.value}" for item in assignments(read(source / rule_path))
        if item.key in RULES
    ) + "\n"
    dependencies = dict(dependency_files(source, roots, outputs))
    deviations = set()
    for relative, script in {**roots, **dependencies}.items():
        script = adapt_identity(script, source_tags, state_ids, tags or {}, deviations, relative,
                                trigger=relative.startswith("common/scripted_triggers/"))
        script = adapt_equipment(script, catalogue, resources or {})
        script = fix_macro_booleans(script)
        header = f"# OWB 5.1.13 economy source: {relative}\n"
        # The current game parser treats a UTF-8 signature as a script token.
        outputs[destination(relative)] = (header + script).encode("utf-8", errors="surrogateescape")
    build_vendor(outputs, catalogue, vendor_equipment)
    extra_tags = sorted({entry.split()[-1] for _, entry in deviations
                         if entry.startswith("registered source tag = ")} - source_tags)
    if extra_tags:
        script = "\n".join(f"{IDENTITY_PREFIX}tag_{tag}" for tag in extra_tags) + "\n"
        outputs["common/synchronized_dynamic_tokens/azir_owb_economy_tokens.txt"] = script.encode()
    return sorted(deviations)
