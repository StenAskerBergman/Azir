from pathlib import Path
from check_nox_baseline import focus, decision


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


crossing = focus(read("common/national_focus/NOX_noxus_focus.txt"), "NOX_the_ionian_crossing")
for term in ("add_ideas = NOX_ionian_crossing", "set_country_flag = NOX_ionian_crossing_study_recorded", "type = convoy_1 amount = 10"):
    assert term in crossing
assert "create_wargoal" not in crossing
legacy = decision(read("common/decisions/NOX_ionian_crossing_legacy.txt"), "NOX_record_ionian_crossing_study")
assert legacy.count("has_completed_focus = NOX_the_ionian_crossing") == 2
assert legacy.count("NOT = { has_country_flag = NOX_ionian_crossing_study_recorded }") == 2
assert "add_ideas = NOX_ionian_crossing" in legacy and "convoy_1" not in legacy
idea = read("common/ideas/NOX_focus_ideas.txt")
assert "amphibious_invasion = 0.25" in idea and "naval_invasion_capacity = 10" in idea
avenge = focus(read("common/national_focus/NOX_noxus_focus.txt"), "NOX_avenge_the_placidium")
assert "cancel_if_invalid = yes" in avenge
assert avenge.count("has_war_with = ION") == 2
assert "limit = { has_war_with = ION } add_timed_idea" in avenge
assert "NOT = { has_war_with = ION }" in read("common/on_actions/NOX_baseline_contracts.txt")
print("Ionian crossing source checks pass; idea display and migration require native verification.")
