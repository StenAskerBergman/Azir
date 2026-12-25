"""Verify mounted battalion costs and fresh-start mount coverage in effective OOBs."""
import re
from decimal import Decimal

from check_990_country_starts import (
    ROOT, block, definitions, demand, direct_blocks, field, files, grants, read,
)

MOUNTS = "rt_riding_beast_equipment"
MODEL = MOUNTS + "_1"


def main():
    units = definitions("common/units", "sub_units")
    tech = definitions("common/technologies", "technologies")
    equipment = definitions("common/units/equipment", "equipments")
    assert MODEL in block(tech["rt_creature_riding_beasts"], "enable_equipments").split()
    assert field(equipment[MODEL], "archetype") == MOUNTS
    expected = {
        "cavalry": MOUNTS, "camelry": MOUNTS, "rt_light_cavalry": MOUNTS,
        "rt_mounted_infantry": MOUNTS, "spec_ops_cavalry": "horse_equipment",
        "rt_barded_beast_riders": "rt_protected_mount_equipment",
        "rt_beastborne_infantry": "rt_carrier_beast_equipment",
        "rt_war_beast_battalion": "rt_war_beast_equipment",
        "rt_colossal_beast_battalion": "rt_colossal_beast_equipment",
        "rt_brackern_crystal_riders": "rt_brackern_equipment",
    }
    for key, body in units.items():
        if field(body, "cavalry") == "yes" and field(body, "regimental") != "no":
            assert key in expected, ("unreviewed mounted battalion", key)
    for key, family in expected.items():
        assert family in equipment and int(field(block(units[key], "need"), family, "0")) > 0, key
    for key, org, days, target in [("cavalry", 55, 90, 6), ("rt_light_cavalry", 65, 120, 8)]:
        body = units[key]
        assert field(body, "transport") == MOUNTS
        assert MOUNTS in block(body, "essential").split()
        assert int(field(body, "max_organisation")) == org and int(field(body, "training_time")) == days
        need = block(body, "need")
        assert field(need, MOUNTS) == "35" and field(need, "infantry_equipment") == "100"
        bonus = float(re.search(r"maximum_speed\s*=\s*([-\d.]+)", body)[1])
        assert abs(float(field(equipment[MOUNTS], "maximum_speed")) * (1 + bonus) - target) < .001

    orders = files("history/units")
    owners = {field(read(p), "owner") for p in (ROOT / "history/states").glob("*.txt")}
    totals = {}
    for p in sorted((ROOT / "history/countries").glob("*.txt")):
        src = read(p)
        order = field(src, "oob")
        if not order:
            continue
        army = read(orders[order.lower() + ".txt"])
        needed = demand(army, units, deployed=True)[MOUNTS]
        if not needed:
            continue
        tag = p.name[:3]
        assert {"rt_creature_domestication", "rt_creature_riding_beasts"} <= grants(src.split("oob =", 1)[0]), tag
        reserve = sum(int(field(gift, "amount")) for scope, body in direct_blocks(src) if scope == tag
                      for effect, gift in direct_blocks(body)
                      if effect == "add_equipment_to_stockpile" and field(gift, "type") == MODEL)
        templates = {re.search(r'\bname\s*=\s*"([^"]+)"', body)[1]:
                     len(re.findall(r"\bcavalry\s*=\s*\{", body))
                     for kind, body in direct_blocks(army) if kind == "division_template"}
        count = issued = divisions = 0
        for kind, body in direct_blocks(block(army, "units")):
            if kind != "division":
                continue
            n = templates[re.search(r'division_template\s*=\s*"([^"]+)"', body)[1]]
            if n:
                factor = Decimal(re.search(r"start_equipment_factor\s*=\s*([\d.]+)", body)[1])
                count += n
                divisions += 1
                # Conservative lower bound if the engine truncates per battalion.
                issued += n * int(factor * 35)
        assert count * 35 == needed and issued + reserve >= needed, (tag, issued, reserve, needed)
        totals[tag] = needed
        print(tag, "owner" if tag in owners else "history only", divisions, count, issued, reserve, needed)
    assert totals == dict(CRY=210, DEM=2205, KAL=280, NAS=280, RAI=210, WRL=70), totals
    print("PASS. Mount demand for state owners", sum(n for tag, n in totals.items() if tag in owners))


if __name__ == "__main__":
    main()
