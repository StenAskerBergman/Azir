"""Verify the live bilateral petition graph. No game launch or writes."""
import argparse
import re
from pathlib import Path
from build_navori_tree import blocks, names, root


def read(folder):
    return (root / folder / "ION_petitions.txt").read_text(encoding="utf-8-sig")


def members(source):
    keys = set(re.findall(r"\b(iop_\w+)\s*=\s*\{", source))
    pairs = list(blocks(source, keys))
    assert len(pairs) == len(dict(pairs)), "Repeated case"
    return dict(pairs)


def inside(s):
    return s[s.index("{") + 1:s.rindex("}")]


decisions = members(inside(read("common/decisions")))
effects = members(read("common/scripted_effects"))
triggers = members(read("common/scripted_triggers"))
ideas = members(inside(inside(read("common/ideas"))))
events = {}
for _, body in blocks(read("events"), {"country_event"}):
    number = int(re.search(r"id = ionpetition\.(\d+)", body)[1])
    assert number not in events
    events[number] = body
files = [read(folder) for folder in ("common/decisions", "common/decisions/categories",
         "common/scripted_triggers", "common/scripted_effects", "events", "common/ideas",
         "common/opinion_modifiers", "common/on_actions")]
for script in files:
    list(blocks(script, set()))
all_text = "\n".join(files)
# HOI4 rejected parameterized TAG calls here and then read decisions as categories.
# Keep these effects concrete and verify every scripted call resolves.
for script in files:
    code = re.sub(r"#[^\n]*", "", script)
    bad = re.search(r"\$TAG\$|\bTAG\s*=|\biop_(?:close|accept|decline)\s*=", code)
    assert not bad, f"Unsupported petition parameter or legacy call: {bad[0]}"
    for call in re.findall(r"\b(iop_\w+)\s*=\s*(?:yes|no)\b", code):
        assert call in effects or call in triggers, f"Unknown petition call: {call}"
loc = (root / "localisation/english/ION_petitions_l_english.yml").read_text(encoding="utf-8")
assert loc.startswith("\ufeffl_english:\n")
keys = [re.fullmatch(r' (\S+):0 "[^"]+"', line)[1] for line in loc.splitlines()[1:]]
assert len(keys) == len(set(keys))
needed = set(re.findall(r"\b(?:title|desc|name|tooltip|custom_effect_tooltip|modifier) = ((?:ionpetition\.|iop_)\S+)", all_text))
for key in [*decisions, *ideas, "ION_provincial_petitions"]:
    needed.update([key, key + "_desc"])
assert not needed - set(keys), needed - set(keys)
for key in re.findall(r"\b(?:add_ideas|remove_ideas|idea|has_idea) = (iop_\w+)", all_text):
    assert key in ideas, key
for event in re.findall(r"id = ionpetition\.(\d+)", all_text):
    assert int(event) in events
assert names["ION_convene_provincial_council"] == "Hear the People of Ionia"
assert names["ION_hear_the_provinces"] == "Give Bahrl the Floor"

for g, government in enumerate(("karma", "irelia", "shaito", "shadow")):
    for p, tag in enumerate(("BHL", "SXN", "HJO", "ZHY")):
        n = g * 4 + p + 1
        prefix = f"iop_{government}_{tag}_"
        request, local = decisions[prefix+"ask"], decisions[prefix+"home"]
        for choice in (request, local):
            assert f"NOT = {{ has_country_flag = iop_closed_{tag} }}" in choice
            assert "iop_open = yes" in choice and "iop_funded = yes" in choice
            assert "iop_reserve = yes" in choice
            assert ("ION_terms_of_union" if p else "ION_hear_the_provinces") in choice
        assert f"iop_close_{tag} = yes" in local
        assert f"{tag} = {{ country_event = {{ id = ionpetition.{n} }}" in request
        assert f"id = ionpetition.{40+n} days = 14" in request
        live = triggers[f"iop_live_{n}"]
        assert f"nv_partner_{tag} = yes" in live and f"iop_{government} = yes" in live
        assert f"has_country_flag = iop_wait_{n}\n" in live
        if g == 1:
            assert f"nv_signed_{tag}" in live
        if g == 2:
            assert "iop_warrant = yes" in local
        if g == 3:
            assert "iop_order = yes" in live
        opts = [s for _, s in blocks(inside(events[n]), {"option"})]
        assert len(opts) == (4 if n == 3 else 3)
        assert f"iop_end_{n} = yes" in opts[0] and f"iop_end_{n} = yes" in events[40+n]
        for opt in opts[:-1]:
            assert opt.count(f"tag = {tag} ION = {{ exists = yes iop_live_{n} = yes") >= 2
        assert all(f"iop_sign_{n} = yes" in opt for opt in opts[1:-1])
        assert "iop_stale" in opts[-1]
        for suffix, result in [("sign", "accept"), ("end", "decline")]:
            action = effects[f"iop_{suffix}_{n}"]
            assert f"iop_live_{n} = yes" in action
            assert f"clr_country_flag = iop_wait_{n}\n" in action
            assert f"iop_{result}_{tag} = yes" in action
        assert "iop_void = yes" in effects[f"iop_end_{n}"]
        if "idea = iop_service" in effects[f"iop_sign_{n}"]:
            assert f"iop_recall_{tag} = yes" in decisions["iop_return_"+tag]
            assert "remove_ideas = iop_service" in effects["iop_recall_"+tag]

for tag in ("BHL", "SXN", "HJO", "ZHY"):
    close = effects[f"iop_close_{tag}"]
    assert re.findall(r"set_country_flag = iop_closed_(\w+)", close) == [tag]
    assert close.count("iop_finish = yes") == 1
    assert f"has_country_flag = iop_closed_{tag}" in effects["iop_finish"]
    for key in [f"iop_emergency_{tag}"] + (["iop_withdraw_BHL"] if tag == "BHL" else []):
        assert f"iop_close_{tag} = yes" in decisions[key], key
    for result, flag, opinion in (("accept", "signed", "signed"), ("decline", "refused", "declined")):
        action = effects[f"iop_{result}_{tag}"]
        assert f"set_country_flag = iop_{flag}_{tag}" in action
        assert action.count(f"iop_close_{tag} = yes") == 1
        assert f"target = {tag} modifier = iop_{opinion}" in action
        partner, = [body for _, body in blocks(inside(action), {tag})]
        assert f"target = ION modifier = iop_{opinion}" in partner
        assert action.count("add_opinion_modifier") == 2
assert "add_political_power = -35" in effects["iop_reserve"]
assert "add_political_power = 35" in effects["iop_void"]
assert "add_political_power = 15" in effects["iop_end_11"]
for case in ("wards", "roads", "exile", "names"):
    for alternative in ("0", "1"):
        choice = decisions["iop_"+case+alternative]
        assert f"NOT = {{ has_country_flag = iop_{case}_heard }}" in choice
        assert f"set_country_flag = iop_{case}_heard" in choice
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--error-log", type=Path, help="Also check a fresh HOI4 error.log for petition diagnostics")
    log = parser.parse_args().error_log
    if log:
        lines = log.read_text(encoding="utf-8-sig", errors="replace").splitlines()
        failures = [(i, line) for i, line in enumerate(lines, 1)
                    if re.search(r"\b(?:ION_petitions\b|ION_provincial_petitions\b|ionpetition\.|iop_)", line, re.I)]
        if failures:
            first, message = failures[0]
            raise SystemExit(f"{log}:{first}: {message}\n{len(failures)} petition diagnostic lines")
        print(f"No petition diagnostics in {log}.")
print(f"PASS: 16 bilateral requests, 16 home remedies, 4 civil hearings, {len(events)} events, {len(keys)} English keys.")
