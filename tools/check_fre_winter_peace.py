"""Read-only contract checks for both Winter Peace entry points and cleanup."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def script(path):
    text = re.sub(r"#.*", "", (ROOT / path).read_text(encoding="utf-8-sig"))
    assert text.count("{") == text.count("}"), path
    return " ".join(text.split())


def block(text, start):
    """First balanced block following a unique key."""
    assert text.count(start + " {") == 1, start
    begin = text.index("{", text.index(start) + len(start))
    depth = 1
    for i in range(begin + 1, len(text)):
        depth += (text[i] == "{") - (text[i] == "}")
        if not depth:
            return text[begin + 1:i].strip()
    raise AssertionError(start)


triggers = script("common/scripted_triggers/FRE_winter_peace.txt")
effects = script("common/scripted_effects/FRE_winter_peace.txt")
wars = script("common/on_actions/FRE_winter_peace.txt")
decisions = script("common/decisions/FRE_winter_peace.txt")
events = script("events/FRE_winter_peace.txt")
sign = block(effects, "FRE_winter_peace_sign =")
end = block(effects, "FRE_winter_peace_end =")
mature = block(effects, "FRE_winter_peace_mature =")
breach = block(effects, "FRE_winter_peace_betray =")
assert "NOT = { has_global_flag = FRE_winter_peace_signed }" in triggers
assert "set_global_flag = FRE_winter_peace_signed" in sign
assert "clr_global_flag = FRE_winter_peace_signed" not in effects
assert "FRE_winter_peace_active = yes NOT = { has_global_flag = FRE_winter_peace_proven }" in mature
assert mature.index("set_global_flag = FRE_winter_peace_proven") < mature.index("add_political_power = 50")
assert "add_stability = 0.05" in mature
assert "days_mission_timeout = 180" in decisions and "add_political_power" not in decisions
assert "days_remove = 30" in decisions and "has_global_flag = FRE_winter_peace_proven" in decisions
assert "FRE_winter_peace_exit_request days = 21" in decisions and "timeout_days = 22" in events
assert "FRE_winter_peace_active = yes has_global_flag = FRE_winter_peace_exit_request" in events
assert "on_war_relation_added =" in wars and "on_annex =" in wars
assert "add_political_power = -50 add_stability = -0.05" in breach
assert "limit = { tag = WIN } WIN_break_restraint = yes" in breach
assert "value = -75" in script("common/opinion_modifiers/FRE_winter_peace.txt")
assert "FRE_winter_peace_active = yes" in script("common/scripted_triggers/WIN_local_raids.txt")
fro = script("common/national_focus/FRO_freljord_focus.txt")
for tag, other, ns in [("WIN", "AVA", "WIN_winter"), ("AVA", "WIN", "ava_freljord")]:
    source = script(f"events/{tag}_freljord_events.txt")
    assert f"NOT = {{ has_country_flag = {tag}_peace_pending }}" in triggers
    assert f"set_country_flag = {tag}_peace_pending" in source
    assert "FRE_winter_peace_can_offer = yes" in source
    assert f"country_event = {{ id = {ns}.59 days = 21 }}" in source
    reply = source.split(f"id = {ns}.50 title", 1)[1].split("country_event = { id = " + ns + ".51 title", 1)[0]
    assert reply.count(f"has_country_flag = {tag}_peace_pending") == 3
    assert reply.count("FRE_winter_peace_parties_ready = yes") == 2
    assert reply.count("FRE_winter_peace_sign = yes") == 1
    assert f"country_event = {{ id = {ns}.53 days = 180 }}" in reply
    assert "immediate = { FRE_winter_peace_mature = yes }" in source
    assert f"tag = {tag} FROM = {{ tag = {other} }}" in wars
    assert f"add_opinion_modifier = {{ target = {other} modifier = FRE_hard_won_peace }}" in sign
    assert f"remove_opinion_modifier = {{ target = {other} modifier = FRE_hard_won_peace }}" in end
    for state in ("accepted", "kept"):
        flag = f"{tag}_peace_{state}"
        assert "set_country_flag = " + flag in sign + mature
        assert "clr_country_flag = " + flag in end
        assert "NOT = { has_country_flag = " + flag + " }" in fro
loc = (ROOT / "localisation/english/FRE_winter_peace_l_english.yml").read_text(encoding="utf-8-sig")
for key in re.findall(r"(?:name|title|desc) = (fre_winter_peace\.\d+\.\w+)", events):
    assert loc.count(" " + key + ":") == 1, key
print("PASS Winter Peace source contracts: reciprocal offers, one reward, two exits, breach, war, Frostguard and local raids")
