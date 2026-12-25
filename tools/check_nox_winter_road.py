"""Static source checks; native event and timing behavior remain unverified."""
from check_nox_baseline import read, focus, decision, event, block

tree = read("common/national_focus/NOX_noxus_focus.txt")
f = focus(tree, "NOX_lessons_of_the_freljord")
assert "set_country_flag = NOX_winter_road_open" in f
assert "add_ideas = NOX_lessons_of_the_freljord_idea" not in f
d = decision(read("common/decisions/NOX_winter_road.txt"), "NOX_winter_road_survey")
assert "cost = 25" in d and "days = 35" in d
assert "NOT = { has_idea = NOX_lessons_of_the_freljord_idea }" in d
e = read("events/NOX_winter_road.txt")
survey = event(e, "nox_winter_road.1")
assert "262 = { is_owned_and_controlled_by = ROOT }" in survey
assert "262 = { owner = { set_country_flag = NOX_winter_road_recipient" in survey
assert "NOT = { has_war_with = NOX }" in survey
assert "NOT = { tag = NOX }" in survey
assert "else = { NOX_winter_road_home = yes }" in survey
response = event(e, "nox_winter_road.2")
assert "262 = { is_owned_and_controlled_by = ROOT }" in response
assert "262 = { is_owned_and_controlled_by = PREV }" in survey
assert "flag = NOX_winter_road_pending days < 21" in response
assert "NOX_winter_road_full = yes" in response and "NOX_winter_road_home = yes" in response
assert "add_political_power" not in response
check = read("common/on_actions/NOX_winter_road.txt")
assert "days < 21" in check and "has_war_with = NOX" in check
assert "has_country_flag = NOX_winter_road_recipient" in check
assert "262 = { is_owned_and_controlled_by = PREV }" in check
effects = read("common/scripted_effects/NOX_winter_road.txt")
for name in ("NOX_winter_road_home", "NOX_winter_road_full"):
    effect = block(effects, rf"^{name}\s*=\s*\{{")
    assert "NOT = { has_country_flag = NOX_winter_road_paid }" in effect
    assert "set_country_flag = NOX_winter_road_paid" in effect
assert "winter_attrition_factor = -0.125" in read("common/ideas/NOX_winter_road.txt")
print("PASS: Winterspike survey static source checks")
