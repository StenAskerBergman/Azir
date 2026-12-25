"""Evaluate the Winterspike route conditions against local 990 state histories.
This is a narrow static simulation, not HOI4 event execution.
"""
import re
from check_freljord_opening import ROOT, script


def parse(text):
    tokens = iter(re.findall(r"[{}=]|[^\s{}=]+", text))

    def block(nested=False):
        result = []
        for key in tokens:
            if key == "}":
                assert nested
                return result
            assert next(tokens) == "="
            value = next(tokens)
            result.append((key, block(True) if value == "{" else value))
        assert not nested
        return result

    return block()


rules = dict(parse(script(ROOT / "common/scripted_triggers/WIN_winterspike.txt")))
owners = {}
for state in (178, 179, 180, 181, 248, 249, 262, 276):
    path, = (ROOT / "history/states").glob(f"{state}-*.txt")
    owners[state] = re.search(r"\bowner\s*=\s*(\w+)", script(path))[1]
assert owners == {178: "DEL", 179: "DEL", 180: "DEL", 181: "NOX",
                  248: "NTA", 249: "NTA", 262: "RSW", 276: "FOC"}
foc = script(next((ROOT / "history/countries").glob("FOC -*")))
assert "puppet = ROOT" in foc and "target = ROOT" in foc
assert "add_to_faction = FOC" in script(next((ROOT / "history/countries").glob("WIN -*")))


def route(changes=None, relations=(), absent=(), lose_foc=False):
    control = owners | (changes or {})
    facts = set(relations)
    if not lose_foc:
        facts.update([("FOC", "is_subject_of", "WIN"), ("FOC", "is_in_faction_with", "WIN")])

    def evaluate(key, value, tag="WIN", road=None):
        def test(body, scope=tag, param=road):
            return all(evaluate(k, v, scope, param) for k, v in body)

        if key in rules:
            return test(rules[key], tag, dict(value)["ROAD"] if isinstance(value, list) else road)
        if key in {"WIN", "FOC", "NTA", "DEL", "NOX"}:
            return key not in absent and test(value, key)
        if key in {"AND", "NOT"}:
            return test(value) == (key == "AND")
        if key in {"OR", "NOR"}:
            return any(evaluate(k, v, tag, road) for k, v in value) == (key == "OR")
        if key == "controls_state":
            return control[int(road if value == "$ROAD$" else value)] == tag
        if key == "exists":
            return tag not in absent
        if key == "is_subject":
            return any(t == tag and k == "is_subject_of" for t, k, v in facts) == (value == "yes")
        if key == "has_capitulated":
            return ((tag, key, "yes") in facts) == (value == "yes")
        assert key in {"is_in_faction_with", "is_subject_of", "has_war_with",
                       "has_military_access_to", "has_non_aggression_pact_with", "has_truce_with"}, key
        return (tag, key, value) in facts

    if evaluate("WIN_winterspike_open_route", "yes"):
        return "raid"
    return "ask" if evaluate("WIN_winterspike_can_ask", "yes") else "scout"


assert route() == "ask"
assert route(relations=[("DEL", "is_subject_of", "NOX")]) == "ask"
assert route(relations=[("WIN", "has_military_access_to", "NTA")]) == "raid"
assert route(relations=[("NTA", "has_military_access_to", "WIN")]) == "ask"
assert route(relations=[("WIN", "has_war_with", "NOX")]) == "ask"
assert route({276: "WIN"}, lose_foc=True) == "ask"
assert route({248: "WIN"}) == route({262: "WIN"}) == route({178: "WIN"}) == "raid"
assert route({181: "TOK", 180: "NOX"}) == "ask"
assert route({181: "TOK", 178: "NOX", 248: "TOK"}) == "scout"
assert route({276: "TOK"}) == route(lose_foc=True) == "scout"
assert route({181: "TOK"}) == route({248: "TOK", 249: "TOK"}) == "scout"
assert route(absent={"NOX"}) == route(absent={"NTA"}) == "scout"
for relation in ("is_in_faction_with", "has_truce_with", "has_non_aggression_pact_with", "is_subject_of"):
    assert route(relations=[("WIN", relation, "NOX")]) == "scout"
for relation in [("NTA", "has_war_with", "WIN"), ("NTA", "is_in_faction_with", "NOX"),
                 ("DEL", "has_war_with", "NOX"), ("NOX", "is_subject_of", "WIN")]:
    assert route(relations=[relation]) == "scout", relation

focus = script(ROOT / "common/national_focus/WIN_freljord_focus.txt")
focus = focus.split("id = WIN_blood_on_the_noxian_border", 1)[1].split("focus = {", 1)[0]
assert "is_neighbor_of" not in focus and focus.count("army_experience = 20") == 1
assert "id = win_winterspike.2 days = 14" in focus and "WIN_winterspike_open_route = yes" in focus
events = script(ROOT / "events/WIN_winterspike.txt")
effects = script(ROOT / "common/scripted_effects/WIN_winterspike.txt")
# Follow actual option and deadline effects in either order. The route
# eligibility sampled above can change between opening the offer and replying.
by_id = {dict(body)["id"]: body for key, body in parse(events) if key == "country_event"}
offer = by_id["win_winterspike.1"]
refuse, accept = [value for key, value in offer if key == "option"]
expire = dict(by_id["win_winterspike.2"])["immediate"]
assert dict(dict(accept)["ai_chance"])["base"] == "1"
assert dict(dict(refuse)["ai_chance"])["base"] == "0"


def replies(steps, valid=True):
    pending = True
    outcomes = []

    def execute(body):
        nonlocal pending
        passed = False
        for key, value in body:
            if key == "if":
                limit = dict(value)["limit"]
                if limit == [("WIN", [("has_country_flag", "WIN_winterspike_pending")])] or limit == [
                    ("has_country_flag", "WIN_winterspike_pending")
                ]:
                    passed = pending
                else:
                    assert limit == [("WIN_winterspike_can_ask", "yes")]
                    passed = valid
                if passed:
                    execute(value)
            elif key == "else":
                if not passed:
                    execute(value)
            elif key == "WIN":
                execute(value)
            elif key == "clr_country_flag":
                assert value == "WIN_winterspike_pending"
                pending = False
            elif key == "WIN_winterspike_ambush":
                outcomes.append("raid")
            elif key == "country_event":
                assert value == "win_winterspike.5"
                outcomes.append("scout")
            else:
                assert key in ("trigger", "name", "ai_chance", "limit"), key

    for step in steps:
        execute(step)
    assert not pending
    return outcomes


assert replies([accept, expire, accept]) == ["raid"]
assert replies([refuse, expire, accept]) == ["scout"]
assert replies([expire, accept, refuse]) == ["scout"]
assert replies([accept, expire], valid=False) == ["scout"]
parse(effects)
assert events.count("WIN_winterspike_ambush = yes") == focus.count("WIN_winterspike_ambush = yes") == 1
assert "give_military_access" not in events + effects + focus
assert "type = infantry_equipment_1 amount = 500" in effects
assert "target = WIN modifier = FRE_winter_raid" in effects
loc = (ROOT / "localisation/english/FRE_freljord_events_l_english.yml").read_text(encoding="utf-8-sig")
for key in re.findall(r"(?:title|desc|name) = (win_winterspike\.\d\.\w+)", events):
    assert loc.count(" " + key + ":") == 1, key
print("PASS Winterspike opening, access direction, changed control, diplomacy, reply guards and reward wiring")
