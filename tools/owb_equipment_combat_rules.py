"""Use OWB's equipment-related combat rules in the optional research preview."""

import argparse
from pathlib import Path

from import_owb_tech_levels import GAME, SOURCE
from owb_logistics_rules import HOST_LAYERS, read_rules


RULES = {
    *(f"NMilitary.{key}" for key in (
        "SLOWEST_SPEED",
        "LAND_COMBAT_STR_ARMOR_ON_SOFT_DICE_SIZE", "LAND_COMBAT_ORG_ARMOR_ON_SOFT_DICE_SIZE",
        "LAND_COMBAT_STR_ARMOR_DEFLECTION_FACTOR", "LAND_COMBAT_ORG_ARMOR_DEFLECTION_FACTOR",
        "LAND_AIR_COMBAT_STR_DAMAGE_MODIFIER", "LAND_AIR_COMBAT_ORG_DAMAGE_MODIFIER",
        "LAND_AIR_COMBAT_MAX_PLANES_PER_ENEMY_WIDTH",
        "ANTI_AIR_TARGETTING_TO_CHANCE", "ANTI_AIR_ATTACK_TO_AMOUNT",
        "ENEMY_AIR_SUPERIORITY_DEFENSE", "ENEMY_AIR_SUPERIORITY_DEFENSE_STEEPNESS",
    )),
    "NNavy.SHORE_BOMBARDMENT_CAP",
    "NNavy.ANTI_AIR_TARGETTING_TO_CHANCE",
    *(f"NAir.{key}" for key in (
        "COMBAT_DAMAGE_STATS_MULTILPIER", "AIR_WING_BOMB_DAMAGE_FACTOR",
        "ANTI_AIR_MAXIMUM_DAMAGE_REDUCTION_FACTOR", "ANTI_AIR_ATTACK_TO_DAMAGE_REDUCTION_FACTOR",
        "ANTI_AIR_PLANE_DAMAGE_CHANCE", "ACE_WING_SIZE",
    )),
}
RULE_FILE = "common/defines/zzzzz_owb_equipment_combat_rules.lua"


def build_equipment_combat_rules(outputs):
    source = read_rules((SOURCE,), RULES)
    engine = read_rules((GAME,), RULES)
    if missing := RULES - (source.keys() & engine.keys()):
        raise ValueError(f"Equipment combat defines absent from OWB or this HOI4 version: {sorted(missing)}")
    outputs[RULE_FILE] = "".join(f"NDefines.{key} = {source[key]}\n" for key in sorted(RULES)).encode()


def verify_equipment_combat_rules(preview):
    outputs = {}
    build_equipment_combat_rules(outputs)
    installed = preview / RULE_FILE
    if not installed.is_file() or installed.read_bytes() != outputs[RULE_FILE]:
        raise ValueError(f"Preview equipment combat rules differ: {installed}")
    expected = read_rules((SOURCE,), RULES)
    effective = read_rules((*HOST_LAYERS, preview), RULES)
    if differences := {key: (expected[key], effective.get(key)) for key in sorted(RULES)
                       if effective.get(key) != expected[key]}:
        raise ValueError(f"Effective equipment combat rules differ: {differences}")
    print(f"{len(RULES)} source equipment combat rules match the preview.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, required=True, metavar="PREVIEW")
    verify_equipment_combat_rules(parser.parse_args().check)
