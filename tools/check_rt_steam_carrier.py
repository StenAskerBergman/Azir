"""Verify pair 29 against the effective Runeterra, base game and Azir files."""

from check_rt_infantry_arms import direct_blocks, effective, field, records


INFANTRY = "mechanised_infantry"
HEAVY = "heavy_motorized_equipment_vehicle_tech_3"
LIGHT = "light_motorized_equipment_vehicle_tech_3"
FAMILY = "mechanized_equipment"
MODEL = FAMILY + "_1"


def block(body, key):
    value, = [v for k, v in direct_blocks(body) if k == key]
    return " ".join(value.split())


def verify(tech, models, units):
    providers = {}
    for key, body in tech.items():
        for kind, values in direct_blocks(body):
            if kind == "enable_equipments":
                for model in values.split():
                    providers.setdefault(model, set()).add(key)
    assert providers[MODEL] == {INFANTRY, HEAVY}
    assert "heavy_motorized_equipment_3" not in providers
    for key, peer in [(INFANTRY, HEAVY), (HEAVY, INFANTRY)]:
        assert block(tech[key], "allow") == f"NOT = {{ is_researching_technology = {peer} }}"
    assert block(tech[HEAVY], "dependencies") == "vehicles_tech_level_scientific = 1"
    assert block(tech[HEAVY], "XOR") == LIGHT and block(tech[LIGHT], "XOR") == HEAVY
    assert block(tech[HEAVY], "on_research_complete") == (
        "if = { limit = { NOT = { has_tech = mechanised_infantry } "
        "NOT = { is_researching_technology = mechanised_infantry } } "
        "set_technology = { mechanised_infantry = 1 popup = no } }"
    )
    assert "set_technology" not in tech[INFANTRY]
    assert "mechanized" in block(tech[INFANTRY], "enable_subunits").split()
    assert "tank_half_track_suspension" in block(tech[INFANTRY], "enable_equipment_modules")
    assert field(models[FAMILY], "is_archetype") == "yes"
    assert field(models[FAMILY], "supply_truck") == "no"
    assert field(models[MODEL], "picture") == INFANTRY
    for tier in (1, 2, 3):
        key = INFANTRY + (str(tier) if tier > 1 else "")
        model = f"{FAMILY}_{tier}"
        assert key in providers[model]
        assert field(models[model], "year") == field(tech[key], "start_year")
        if tier > 1:
            assert field(models[model], "parent") == f"{FAMILY}_{tier - 1}"
    legacy = models["heavy_motorized_equipment_3"]
    assert field(legacy, "active") == field(legacy, "is_buildable") == "no"
    assert field(models["heavy_motorized_equipment_4"], "parent") == MODEL
    for model in (MODEL, FAMILY + "_2", FAMILY + "_3", "heavy_motorized_equipment_3",
                  "heavy_motorized_equipment_4", "bubblefish_heavy_motorized_equipment"):
        family = field(models[model], "archetype")
        assert family == ("owb_motorized_equipment" if model.startswith("bubblefish") else FAMILY)
        parent = field(models[model], "parent")
        if parent:
            assert field(models[parent], "archetype") == family
    unit = units["mechanized"]
    assert field(unit, "transport") == FAMILY
    assert FAMILY in block(unit, "essential").split()
    needs = block(unit, "need")
    assert field(needs, FAMILY) == "40" and field(needs, "infantry_equipment") == "100"


if __name__ == "__main__":
    verify(dict(records(effective("common/technologies"), "technologies")),
           dict(records(effective("common/units/equipment"), "equipments")),
           dict(records(effective("common/units"), "sub_units")))
    print("Steam carrier PASS: two research routes, one model, protected family and exclusive vehicle choices.")
