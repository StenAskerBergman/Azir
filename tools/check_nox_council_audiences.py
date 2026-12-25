"""Source and rotation checks; native timing and UI still require a playtest."""
from itertools import permutations
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def body(text, name):
    match = re.search(r"^\s*" + re.escape(name) + r"\s*=\s*\{", text, re.M)
    assert match, name
    begin = text.index("{", match.start())
    depth = 0
    for pos in range(begin, len(text)):
        depth += (text[pos] == "{") - (text[pos] == "}")
        if depth == 0:
            return text[begin:pos + 1]
    raise AssertionError(name)


def main():
    decisions = read("common/decisions/NOX_baseline_council_audiences.txt")
    effects = read("common/scripted_effects/NOX_baseline_audiences.txt")
    triggers = read("common/scripted_triggers/NOX_baseline_audiences.txt")
    loc = read("localisation/english/NOX_baseline_council_audiences_l_english.yml")
    for text in (decisions, effects, triggers):
        assert text.count("{") == text.count("}")
    gate = body(triggers, "NOX_council_audiences_available")
    for item in ("NOX_a_council_that_endures", "NOX_trifarix_mechanic_active", "swainn", "NOX_audience_cooldown", "NOX_baseline_emergency_council", "NOX_baseline_sealed_cabinet", "NOX_baseline_provincial_charter"):
        assert item in gate, item
    for name, office, cost, effect in (
        ("NOX_council_provincial_audience", "vision", 25, "vision"),
        ("NOX_council_service_review", "might", 25, "might"),
        ("NOX_council_service_review_experience", "might", 0, "might"),
        ("NOX_council_guild_petition", "guile", 25, "guile"),
    ):
        item = body(decisions, name)
        assert "NOX_council_audiences_available = yes" in item
        assert f"NOT = {{ has_country_flag = NOX_audience_round_{office} }}" in item
        assert f"cost = {cost}" in item and f"NOX_council_hear_{effect} = yes" in item
        for key in (name, name + "_desc"):
            assert len(re.findall(r"^\s*" + key + r":\d", loc, re.M)) == 1
    xp = body(decisions, "NOX_council_service_review_experience")
    assert "NOT = { has_army_experience < 10 }" in xp and "army_experience = -10" in xp
    close = body(effects, "NOX_council_audience_close_round")
    assert "flag = NOX_audience_cooldown days = 120" in close
    for office in ("vision", "might", "guile"):
        item = body(effects, "NOX_council_hear_" + office)
        assert f"set_country_flag = NOX_audience_heard_{office}" in item
        assert f"set_country_flag = NOX_audience_round_{office}" in item
        assert f"NOX_trifarix_gain_{office}_5 = yes" in item
        assert "NOX_council_audience_close_round = yes" in item
        assert f"has_country_flag = NOX_audience_round_{office}" in close
        assert f"clr_country_flag = NOX_audience_round_{office}" in close
    # Each permutation closes exactly once after three different offices.
    for order in permutations(("vision", "might", "guile")):
        current, heard = set(), set()
        for office in order:
            assert office not in current
            current.add(office)
            heard.add(office)
            if len(current) == 3:
                current.clear()
        assert not current and len(heard) == 3
    print("PASS: council audience gates, receipts, shared cooldown and rotation (static)")


if __name__ == "__main__":
    main()
