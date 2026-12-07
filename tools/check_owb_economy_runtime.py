"""Check source parity and registration safety of the OWB economy runtime."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re

from owb_economy_runtime import (
    RUNTIME_FILES,
    AI_VENDOR_MODELS,
    VENDOR_EFFECT,
    VENDOR_TAG,
    adapt_equipment,
    assignments,
    build_runtime,
    catalogue_target,
    destination,
    read,
    references,
    registrations,
    tokens,
)


PAYMENT = {
    "add_caps", "subtract_caps", "transaction_caps", "check_bankrupt",
    "update_caps_income", "update_caps_expense", "update_caps",
    "caps_update_military", "caps_update_resource", "caps_tax_subject",
    "caps_remove_tax_subject", "caps_update_taxed_amount",
}
NODE = {
    "update_node_progress", "update_node_level", "update_node_base_value",
    "update_node_value", "create_trade_route_between", "update_trade_route_value",
    "remove_all_trade_routes_between",
}
MARKET = {"organization_stock_initalize", "org_calculate_ai_desires",
          "org_calculate_ai_delta", "org_calculate_ai_decision", "org_ai_transact"}
SOURCE_GEOGRAPHY = re.compile(r"(?<![A-Za-z0-9_])(?:253|285|516|520|921|420)\s*=\s*\{")


def atoms(script):
    return [token[0] for token in tokens(script)]


def blocks(script):
    return {entry.key: entry.value for entry in assignments(script) if entry.value.startswith("{")}


def check_parity(source, outputs, relative, ids, catalogue):
    original = blocks(read(source / relative))
    emitted = blocks(outputs[destination(relative)].decode("utf-8-sig"))
    assert ids <= original.keys() & emitted.keys(), (relative, sorted(ids - emitted.keys()))
    for ident in sorted(ids):
        expected = adapt_equipment(original[ident], catalogue, {})
        if ident == "org_ai_transact":
            expected = re.sub(r"(\bproducer\s*=\s*)USA\b", rf"\g<1>{VENDOR_TAG}", expected)
        assert atoms(expected) == atoms(emitted[ident]), (relative, ident)


def runtime_registrations(scripts):
    definitions = defaultdict(list)
    for name, script in scripts.items():
        folder = Path(name).parent.name
        if folder in {"scripted_effects", "scripted_triggers", "ideas", "dynamic_modifiers",
                      "modifier_definitions", "opinion_modifiers", "events", "game_rules"}:
            for ident, _, _ in registrations(name, script):
                definitions[(folder, ident)].append(name)
    return definitions


def close_unclosed(script):
    """Close blocks left open at end of file, as the engine does (vanilla persia, SOV and switzerland ideas)."""
    depth = 0
    for line in script.splitlines():
        code = re.sub(r'"[^"]*"', "", line.split("#", 1)[0])
        depth += code.count("{") - code.count("}")
    return script + "\n}" * depth if depth > 0 else script


def check_runtime(source, outputs, *, scheduler=52, catalogue=None, base=None,
                  vendor_equipment=()):
    """Raise on divergent core formulas, source-ID leakage, or duplicate IDs."""
    for relative in RUNTIME_FILES:
        path = destination(relative)
        assert path in outputs, relative
        assert b"\xef\xbb\xbf" not in outputs[path], f"UTF-8 BOM in {path}"
    check_parity(source, outputs, "common/scripted_effects/caps_scripted_effects.txt", PAYMENT, catalogue)
    check_parity(source, outputs, "common/scripted_effects/nodes_scripted_effects.txt", NODE, catalogue)
    check_parity(source, outputs, "common/scripted_effects/organization_scripted_effects.txt", MARKET, catalogue)

    runtime = {name: raw.decode("utf-8-sig", errors="surrogateescape") for name, raw in outputs.items()
               if name.endswith(".txt") and name.startswith(("common/", "events/"))}
    registry = runtime_registrations(runtime)
    duplicates = {key: files for key, files in registry.items() if len(files) > 1}
    assert not duplicates, duplicates
    if base:
        replacements = set(runtime)
        for directory in {folder for folder, _ in registry}:
            parent = base / ("events" if directory == "events" else f"common/{directory}")
            existing = {path.relative_to(base).as_posix(): close_unclosed(read(path)) for path in parent.glob("*.txt")
                        if path.relative_to(base).as_posix() not in replacements}
            shadowed = registry.keys() & runtime_registrations(existing).keys()
            assert not shadowed, sorted(shadowed)

    for path in RUNTIME_FILES:
        script = runtime[destination(path)]
        syntax = " ".join(atoms(script))
        if path.endswith("organization_scripted_effects.txt"):
            assert not SOURCE_GEOGRAPHY.search(syntax)
            for identity in (253, 285, 516, 520, 921):
                name = f"owb_coring_source_state_target_{identity}"
                assert f"has_event_target = {name}" in syntax or f"event_target:{name}" in syntax
        assert not re.search(r"\balways\s*=\s*\$", syntax), path
        for kind, ident in references(script):
            if kind == "events" and re.fullmatch(r"[a-zA-Z_]\w*\.\d+", ident):
                assert ("events", ident) in registry, (path, ident)
    hooks = runtime[destination("common/on_actions/caps_on_actions.txt")]
    assert re.search(rf"\b{scheduler}\s*=\s*\{{\s*owb_economy_initialize_vendor = yes"
                     r"\s*owb_runeterra_initialize_trade_centres = yes\s*organization_stock_initalize = yes",
                     hooks)
    vendor = runtime[VENDOR_EFFECT]
    assert f"{VENDOR_TAG} = {{" in vendor
    expected_models = set(vendor_equipment)
    expected_models.update(catalogue_target(catalogue, "equipments", name) for name in AI_VENDOR_MODELS)
    variant_models = re.findall(r"create_equipment_variant\s*=\s*\{\s*type\s*=\s*(\w+)"
                                r"\s*allow_without_tech\s*=\s*yes\s*\}", vendor)
    assert len(variant_models) == len(set(variant_models))
    assert expected_models <= set(variant_models), expected_models - set(variant_models)
    assert "NOT = { has_country_flag = azir_owb_economy_vendor_initialized }" in vendor
    assert "set_country_flag = azir_owb_economy_vendor_initialized" in vendor
    assert "set_technology" not in vendor
    vendor_history = outputs[f"history/countries/{VENDOR_TAG} - Azir OWB Market Vendor.txt"]
    history_fields = list(assignments(vendor_history.decode("utf-8-sig")))
    assert [(item.key, item.value) for item in history_fields] == [
        ("set_country_flag", "azir_owb_economy_vendor_identity")]
    assert "owb_caps_initialize_country = yes" in hooks
    assert not re.search(r"\bowns_state\s*=\s*1\b", hooks)
    assert re.search(rf"\bowns_state\s*=\s*{scheduler}\b", hooks)
    assert ("events", "bankrupt_events.100") in registry
    assert ("ideas", "standard_military") in registry
    assert ("ideas", "caps_base_unit_balance") in registry
    assert ("modifier_definitions", "operative_lockpick_trait_chance_factor") in registry
    return len(runtime), len(registry)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="frozen OWB 5.1.13 mod directory")
    parser.add_argument("--research-base", type=Path, help="loaded OWB research integration directory")
    parser.add_argument("--catalogue", type=Path, help="research ID aliases JSON")
    parser.add_argument("--with-runeterra-map", action="store_true", help="include the trade centre initializer")
    parser.add_argument("--scheduler", type=int, default=52, help="host state replacing OWB scheduler state 1")
    options = parser.parse_args()
    outputs = {}
    if options.with_runeterra_map:
        from owb_economy_map import build_map

        build_map(outputs)
    catalogue = json.loads(read(options.catalogue)) if options.catalogue else None
    sample = [catalogue_target(catalogue, "equipments", "infantry_equipment_1")]
    deltas = build_runtime(options.source, outputs, catalogue, states={1: options.scheduler},
                           vendor_equipment=sample)
    files, definitions = check_runtime(options.source, outputs, scheduler=options.scheduler,
                                       catalogue=catalogue, base=options.research_base,
                                       vendor_equipment=sample)
    print(f"OWB economy runtime checked: {files} scripts, {definitions} registrations, "
          f"{len(deltas)} source-identity adjustments")


if __name__ == "__main__":
    main()
