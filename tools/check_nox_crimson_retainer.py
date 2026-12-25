from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def block(text, pattern):
    match = re.search(pattern + r"\s*=\s*\{", text)
    assert match, pattern
    start = text.index("{", match.start())
    depth = 0
    for pos in range(start, len(text)):
        depth += (text[pos] == "{") - (text[pos] == "}")
        if depth == 0:
            return text[start:pos + 1]
    raise AssertionError(pattern)


def main():
    read = lambda name: (ROOT / name).read_text(encoding="utf-8-sig")
    tree = read("common/national_focus/NOX_noxus_focus.txt")
    tree_start = tree.index("id = NOX_the_crimson_circle")
    focus = tree[tree_start:tree.index("\n\t}\n", tree_start)]
    assert "set_country_flag = NOX_crimson_retainer_open" in focus
    assert "add_ideas = NOX_crimson_circle" not in focus
    dec = read("common/decisions/NOX_crimson_retainer.txt")
    offer = block(dec, r"NOX_crimson_retainer_offer")
    decline = block(dec, r"NOX_crimson_retainer_decline")
    for choice in (offer, decline):
        assert "NOX_crimson_retainer_decided" in choice
        assert "NOT = { has_idea = NOX_crimson_circle }" in choice
    assert "cost = 30" in offer and "has_character = vladimir" in offer
    assert "NOX_crimson_retainer_managed" in offer and "days = 120" in offer
    events = read("events/NOX_crimson_retainer.txt")
    renew = events.split("name = nox_crimson_retainer.1.renew", 1)[1].split("name = nox_crimson_retainer.1.withdraw", 1)[0]
    assert "NOT = { has_political_power < 25 }" in renew
    assert "add_political_power = -25" in renew
    assert "has_country_flag = NOX_crimson_retainer_managed" in renew
    assert "has_country_flag = NOX_crimson_retainer_demand_pending" in renew
    assert "clr_country_flag = NOX_crimson_retainer_managed" not in renew
    assert "nox_crimson_retainer.1.expired" in events
    cleanup = read("common/on_actions/NOX_crimson_retainer.txt")
    assert "has_country_flag = NOX_crimson_retainer_managed" in cleanup
    assert "NOT = { has_character = vladimir }" in cleanup
    assert "NOT = { NOX_trifarix_mechanic_active = yes }" in cleanup
    assert "remove_ideas = NOX_crimson_circle" in cleanup
    loc = read("localisation/english/NOX_crimson_retainer_l_english.yml")
    for key in re.findall(r"(?:title|desc|name)\s*=\s*(nox_crimson_retainer\.\S+)", events):
        assert re.search(r"^\s*" + re.escape(key) + r":\d", loc, re.M), key
    for text in (tree, dec, events, cleanup):
        assert text.count("{") == text.count("}")
    print("PASS: opt-in Crimson retainer, 120-day demand and managed cleanup (static)")


if __name__ == "__main__":
    main()
