"""Static source checks for the focus 76 compact outcome."""
from check_nox_baseline import read, focus, event, block, decision

f = focus(read("common/national_focus/NOX_noxus_focus.txt"), "NOX_the_noxtoraa_over_shurima")
assert "army_experience = 10" in f
assert "NOX_noxtoraa_frontier_revised" in f
assert "NOX_noxtoraa_frontier_resolution = yes" in f
assert "add_compliance" not in f and "every_owned_state" not in f
offer = decision(read("common/decisions/NOX_baseline_diplomacy.txt"), "NOX_baseline_talks_shu_offer")
for party in ("NOX", "SHU"):
    assert f"capital_scope = {{ is_controlled_by = {party} }}" in offer
assert offer.count("has_capitulated = no") == 2
e = event(read("events/NOX_baseline_diplomacy.txt"), "nox_baseline_diplomacy.6")
assert e.count("set_country_flag = NOX_shuriman_compact_accepted") == 1
assert e.index("set_country_flag = NOX_shuriman_compact_accepted") < e.index("name = nox_baseline_diplomacy.decline")
accept = e[e.index("name = nox_baseline_diplomacy.accept"):e.index("name = nox_baseline_diplomacy.decline")]
assert accept.count("has_capitulated = no") == 2
for party in ("NOX", "SHU"):
    assert f"capital_scope = {{ is_controlled_by = {party} }}" in accept
assert "has_completed_focus = NOX_the_noxtoraa_over_shurima" in accept
assert "has_country_flag = NOX_noxtoraa_frontier_revised" in accept
assert "has_country_flag = NOX_noxtoraa_frontier_territorial_pending" in accept
assert "NOT = { has_country_flag = NOX_noxtoraa_frontier_resolved }" in accept
assert accept.index("set_country_flag = NOX_shuriman_compact_accepted") < accept.index("NOX_noxtoraa_frontier_resolution = yes")
assert accept.rindex("set_country_flag = { flag = NOX_baseline_restraint_shu days = 180 }") < accept.index("NOX_noxtoraa_frontier_resolution = yes")
s = read("common/scripted_effects/NOX_noxtoraa_frontier.txt")
assert "has_country_flag = NOX_shuriman_compact_accepted" in s
assert "has_country_flag = NOX_baseline_restraint_shu" in s
assert "SHU = { exists = yes has_capitulated = no capital_scope = { is_controlled_by = SHU } has_country_flag = NOX_baseline_restraint_shu }" in s
assert "capital_scope = { is_controlled_by = NOX }" in s
assert s.count("has_capitulated = no") == 2
assert "NOT = { has_war_with = SHU }" in s
assert "set_country_flag = NOX_noxtoraa_frontier_resolved" in s
assert "clr_country_flag = NOX_noxtoraa_frontier_territorial_pending" in s
assert "SHU = { add_political_power = 25 }" in s
assert "set_country_flag = NOX_noxtoraa_frontier_territorial_pending" in s
assert "custom_effect_tooltip = NOX_noxtoraa_frontier_territorial_pending_tt" in s
assert "add_compliance" not in s
c = read("common/on_actions/NOX_noxtoraa_frontier.txt")
assert "has_war_with = SHU" in c and "clr_country_flag = NOX_shuriman_compact_accepted" in c
assert "NOT = { SHU = { exists = yes has_country_flag = NOX_baseline_restraint_shu } }" in c
recovery = c[c.index("# A pending revised focus"): ]
for guard in ("has_completed_focus = NOX_the_noxtoraa_over_shurima", "has_country_flag = NOX_noxtoraa_frontier_revised", "has_country_flag = NOX_noxtoraa_frontier_territorial_pending", "NOT = { has_country_flag = NOX_noxtoraa_frontier_resolved }", "has_country_flag = NOX_shuriman_compact_accepted", "has_country_flag = NOX_baseline_restraint_shu", "NOT = { has_war_with = SHU }", "capital_scope = { is_controlled_by = NOX }", "capital_scope = { is_controlled_by = SHU }", "NOX_noxtoraa_frontier_resolution = yes"):
    assert guard in recovery
assert recovery.count("has_capitulated = no") == 2
assert c.index("clr_country_flag = NOX_shuriman_compact_accepted") < c.index("NOX_noxtoraa_frontier_resolution = yes")
timeouts = read("common/on_actions/NOX_baseline_conference_status.txt")
assert "NOT = { has_country_flag = NOX_baseline_talks_shu_pending }" in timeouts
assert "set_country_flag = NOX_baseline_talks_shu_failed" in timeouts
assert "flag = NOX_baseline_talks_shu_pending days = 30" in offer
print("PASS: Noxtoraa frontier static source checks")
