"""Use OWB fuel and transport equipment rules in the optional research preview."""
import argparse
from pathlib import Path
import re

from import_owb_creature_equipment import definitions
from import_owb_tech_levels import GAME, ROOT, SOURCE, WORKSHOP


RULES = {
    "NGame.FUEL_RESOURCE",
    *(f"NCountry.{key}" for key in (
        "STARTING_FUEL_RATIO", "BASE_FUEL_GAIN_PER_OIL", "BASE_FUEL_GAIN", "BASE_FUEL_CAPACITY",
    )),
    *(f"NMilitary.{key}" for key in (
        "FUEL_PENALTY_START_RATIO", "ARMY_FUEL_COST_MULT", "ARMY_COMBAT_FUEL_MULT",
        "ARMY_TRAINING_FUEL_MULT", "ARMY_MOVEMENT_FUEL_MULT", "ARMY_MAX_FUEL_FLOW_MULT",
        "OUT_OF_FUEL_EQUIPMENT_MULT", "OUT_OF_FUEL_SPEED_MULT", "OUT_OF_FUEL_TRAINING_XP_GAIN_MULT",
        "FUEL_CAPACITY_DEFAULT_HOURS",
    )),
    "NAir.FUEL_COST_MULT",
    "NAir.MISSION_EFFICIENCY_MULT_AT_LACK_OF_FUEL",
    *(f"NSupply.{key}" for key in (
        "SUPPLY_HUB_FULL_MOTORIZATION_BONUS", "SUPPLY_HUB_FULL_MOTORIZATION_TRUCK_COST",
        "SUPPLY_HUB_MOTORIZATION_MARGINAL_EFFECT_DECAY", "DEFAULT_STARTING_TRUCK_RATIO",
        "DEFAULT_STARTING_TRAIN_RATIO", "SUPPLY_POINTS_PER_TRAIN", "NUM_RAILWAYS_TRAIN_FACTOR",
        "TRUCK_ATTRITION", "TRUCK_ATTRITION_FACTOR", "BASE_TRUCK_HP", "TRUCK_HP_PER_ARMOR",
        "BASE_TRAIN_HP", "TRAIN_ARMOR_TARGETING_WEIGHT", "MIN_TRAIN_SUPPLY_FACTOR", "MIN_TRAIN_REQUIREMENT",
    )),
}
RULE_FILE = "common/defines/zzzzz_owb_logistics_rules.lua"
HOST_LAYERS = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT)
VALUE = r'(-?\d+(?:\.\d+)?|"[^"]+")'


def read_rules(layers, keys=RULES):
    files = {}
    for layer in layers:
        descriptor = layer / "descriptor.mod"
        if descriptor.is_file() and re.search(
            r'\breplace_path\s*=\s*"common/defines"', descriptor.read_text("utf-8-sig")
        ):
            files.clear()
        files.update({path.name.casefold(): path for path in (layer / "common/defines").glob("*.lua")})

    values = {}
    for _, path in sorted(files.items()):
        group = ""
        code = re.sub(r'--\[(=*)\[.*?\]\1\]', "", path.read_text("utf-8-sig"), flags=re.S)
        for line in code.splitlines():
            script = line.partition("--")[0].rstrip()
            if header := re.fullmatch(r'(N\w+)\s*=\s*\{', script):
                group = header[1]
            elif script.startswith("}"):
                group = ""
            elif assignment := re.fullmatch(rf'\s*NDefines\.(\w+\.\w+)\s*=\s*{VALUE},?', script):
                if assignment[1] in keys:
                    values[assignment[1]] = assignment[2]
            elif assignment := re.fullmatch(rf'\s*(\w+)\s*=\s*{VALUE},?', script):
                key = f"{group}.{assignment[1]}"
                if key in keys:
                    values[key] = assignment[2]
    return values


def build_logistics_rules(outputs):
    source = read_rules((SOURCE,))
    engine = read_rules((GAME,))
    if missing := RULES - (source.keys() & engine.keys()):
        raise ValueError(f"Fuel or transport defines absent from OWB or this HOI4 version: {sorted(missing)}")
    resources = definitions((ROOT / "common/resources/owb_production_resources.txt").read_text("utf-8-sig"),
                            "resources")
    fuel = source["NGame.FUEL_RESOURCE"].strip('"')
    if fuel not in resources:
        raise ValueError(f"Unresolved OWB fuel resource {fuel}")
    outputs[RULE_FILE] = "".join(f"NDefines.{key} = {source[key]}\n" for key in sorted(RULES)).encode()


def verify_logistics_rules(preview):
    outputs = {}
    build_logistics_rules(outputs)
    if (preview / RULE_FILE).read_bytes() != outputs[RULE_FILE]:
        raise ValueError(f"Preview logistics rule file differs: {preview / RULE_FILE}")
    source = read_rules((SOURCE,))
    effective = read_rules((*HOST_LAYERS, preview))
    for key in sorted(RULES):
        if effective.get(key) != source[key]:
            raise ValueError(f"{key}: expected {source[key]}, found {effective.get(key)}")
    print(f"{len(RULES)} source fuel and logistics rules match the preview.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, required=True, metavar="PREVIEW")
    verify_logistics_rules(parser.parse_args().check)
