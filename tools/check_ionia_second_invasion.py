"""Static contract checks for the five provinces and the two Noxian participants."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TAGS = {"BHL", "HJO", "ION", "SXN", "ZHY"}


def main():
    files = [ROOT / folder / "ION_second_invasion.txt" for folder in (
        "common/decisions", "common/decisions/categories", "common/ideas",
        "common/on_actions", "common/scripted_effects", "common/scripted_triggers", "events")]
    bodies = []
    for path in files:
        body = re.sub(r"#.*", "", path.read_text("utf-8-sig"))
        depth = 0
        for brace in re.findall("[{}]", body):
            depth += 1 if brace == "{" else -1
            assert depth >= 0, path
        assert depth == 0, path
        bodies.append(body)
    decisions, categories, ideas, actions, effects, triggers, events = bodies
    script = "\n".join(bodies)
    names = re.findall(r"(?m)^\s*id = (ionia_bell\.\d+)$", events)
    calls = set(re.findall(r"country_event = \{ id = (ionia_bell\.\d+)", script))
    assert len(set(names)) == len(names) == 14 and calls == set(names), calls ^ set(names)
    assert set(re.findall(r"on_daily_(\w+)", actions)) == TAGS | {"NOX"}
    assert "on_weekly_NIO" in actions
    assert set(map(int, re.findall(r"\bstate = (\d+)", triggers))) == set(range(56, 91)) - {61, 81, 86, 87}
    for controller in ("NIO", "NOX"):
        assert f"is_controlled_by = {controller} ROOT = {{ has_war_with = {controller} }}" in effects
        assert f"has_state_flag = ION_bell_pending_{controller}@ROOT" in effects
    assert "is_controlled_by = ROOT" in effects and "every_owned_state" in effects
    assert "ION_bahrl_refuge_breached" in triggers
    assert "NIO = { exists = yes has_country_flag = NIO_manifest_managed_approval NIO_campaign_manifest_authority = yes }" in triggers
    assert "has_idea = NOX_undead_juggernaut" in effects
    assert "idea = NOX_undead_juggernaut" not in events
    assert not re.search(r"\b(declare_war_on|create_wargoal|add_to_faction|annex_country)\s*=", script)
    assert decisions.count("cost = 10\n") == decisions.count("cancel_effect = { add_political_power = 10 }") == 2
    focuses = set(re.findall(r"has_completed_focus = (\w+)", script))
    source = "\n".join(p.read_text("utf-8-sig", errors="replace")
                       for p in (ROOT / "common/national_focus").glob("*.txt"))
    missing = focuses - set(re.findall(r"\bid\s*=\s*(\w+)", source))
    assert not missing, missing
    spirits = set(re.findall(r"(?m)^\s*(ION_bell_\w+) = \{", ideas))
    used = set(re.findall(r"(?:add_ideas|idea|remove_ideas|has_idea) = (ION_bell_\w+)", script))
    assert spirits == used, spirits ^ used
    loc = (ROOT / "localisation/english/ION_second_invasion_l_english.yml").read_bytes()
    assert loc.startswith(b"\xef\xbb\xbf")
    keys = re.findall(r'(?m)^ (\S+):0 "[^"\n]*"$', loc.decode("utf-8-sig").replace("\r\n", "\n"))
    assert len(keys) == len(set(keys))
    needed = set(re.findall(r"(?:name|title|desc|custom_effect_tooltip) = ([\w.]+)", events))
    labels = spirits | set(re.findall(r"(?m)^\s*(ION_bell_\w+) = \{", decisions + categories))
    needed |= labels | {k + "_desc" for k in labels}
    assert not needed - set(keys), needed - set(keys)
    print(f"PASS: {len(names)} events, {len(spirits)} spirits, {len(keys)} English keys, 31 coastal states.")


if __name__ == "__main__":
    main()
