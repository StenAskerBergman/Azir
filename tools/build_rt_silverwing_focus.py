"""Migrate shared military rewards without replacing other local focus edits."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "DEM_MRE_shared_focus_tree.txt"
TARGET = ROOT / "common/national_focus" / NAME


def build() -> str:
    data = TARGET.read_text(encoding="utf-8-sig")
    for focus, old, new in (
        ("quality_over_quantity", "category = infantry_weapons", "category = infantry_weapons_tech_category"),
        ("naval_modernization", "category = dd_tech", "category = naval_light_hull_tech_category"),
        ("naval_modernization", "category = ca_tech", "category = naval_medium_hull_tech_category"),
        ("raptor_training", "category = light_fighter", "technology = rt_swiftwing_combat_drills"),
        ("silverwing_bonding", "air_experience = 25",
         "air_experience = 25\n\t\tset_technology = { rt_swiftwing_flight = 1 popup = no }"),
        ("develop_a_stockpile", "type = fighter_equipment_0", "type = rt_swiftwing_1"),
    ):
        start = data.index(f"\tid = DEM_{focus}\n")
        end = data.index("\n}", start)
        body = data[start:end]
        if new not in body:
            assert body.count(old) == 1, focus
            data = data[:start] + body.replace(old, new) + data[end:]
    return data


if __name__ == "__main__":
    result = build()
    if result != TARGET.read_text(encoding="utf-8-sig"):
        TARGET.write_bytes(result.replace("\n", "\r\n").encode("utf-8-sig"))
