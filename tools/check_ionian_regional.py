"""Check the shared Ionian Congress and its settlement paths."""
import re
from build_navori_tree import blocks, build, countries, root

for tag, spec in countries.items():
    nodes, _ = build(tag, *spec)
    congress = nodes["ION_reg_congress"]
    assert congress["needs"] == [
        ["ION_reg_empty_chairs"],
        ["ION_reg_market", "ION_reg_homecoming", "ION_reg_stand_down", "ION_reg_seasons"],
    ]
    assert set(nodes["ION_reg_own_seal"]["excludes"]) == {"ION_reg_league"}
    assert set(nodes["ION_reg_league"]["excludes"]) == {"ION_reg_own_seal"}
    for focus in ("ION_reg_federation", "ION_reg_union_vote"):
        n = nodes[focus]
        assert n["needs"] == [["ION_reg_league", "ION_reg_own_seal"], ["ION_pj_joint_field_exercises"]]
        for requirement in ("ION_reg_seated = yes", "ION_pj_joint_available = yes",
                            "has_country_flag = ION_reg_league_authorized"):
            assert requirement in n["script"], (tag, focus, requirement)
    assert nodes["ION_provinces_joint_root"]["needs"] == []
    print(tag, "Congress, charter and settlement paths verified")
decisions = (root / "common/decisions/ION_regional_990.txt").read_text(encoding="utf-8-sig")
reopen = decisions.split("ION_reg_reopen = {", 1)[1].split("\n\t}", 1)[0]
for item in ("cost = 15", "ION_reg_settlement_pause", "set_country_flag = ION_reg_league_authorized",
             "clr_country_flag = ION_reg_autonomy"):
    assert item in reopen, item
print("PASS: reopening can authorize the league after the settlement pause")

events_text = (root / "events/ION_regional_990.txt").read_text(encoding="utf-8-sig")
events = {}
for _, body in blocks(events_text, {"country_event"}):
    match = re.search(r"\bid = ion_reg\.(\d+)", body)
    assert match
    assert match[1] not in events
    events[match[1]] = body
for number, subject in enumerate(("clerk", "trade", "relief", "observers", "federal"), 1):
    event = events[str(number)]
    options = [body for _, body in blocks(event[event.index("{")+1:-1], {"option"})]
    assert len(options) >= 2 and "timeout_days = 14" in event
    assert f"ION_reg_{subject}_request@ROOT" in options[0]
    assert f"ION_reg_{subject}_request@ROOT" in options[1]
    assert f"ION_reg_{subject}_with@FROM" in options[1]
    assert f"ION_reg_{subject}_with@ROOT" in options[1]
    assert "ION_reg_seated = yes" in options[1] and "has_war_with = FROM" in options[1]
    assert f"id = ion_reg.{number}" in decisions
on_actions = (root / "common/on_actions/ION_regional_990.txt").read_text(encoding="utf-8-sig")
for tag in countries:
    assert f"on_weekly_{tag} = {{ effect = {{ ION_reg_review = yes }} }}" in on_actions
print("PASS: five offers have guarded bilateral replies and weekly review hooks")
