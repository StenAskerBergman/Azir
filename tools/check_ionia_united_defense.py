"""Static contract for Irelia's five independent governments. No game launch."""
from pathlib import Path
import re
from check_champion_formation_links import direct_blocks, strip_comments

ROOT = Path(__file__).resolve().parents[1]
SEATS = ("ION", "BHL", "SXN", "HJO", "ZHY")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def helpers(script):
    """Index the concrete top-level scripted effects and triggers by name."""
    blocks = {}
    for name, body in direct_blocks(strip_comments(script)):
        assert name.startswith('nvf_'), name
        assert name not in blocks, name
        blocks[name] = " ".join(body.split())
    return blocks


def main():
    bodies = []
    for folder in ("common/decisions", "common/decisions/categories", "common/ideas",
                   "common/on_actions", "common/scripted_effects", "common/scripted_triggers", "events"):
        body = re.sub(r"#.*", "", read(folder + "/ION_united_front.txt"))
        depth = 0
        for brace in re.findall("[{}]", body):
            depth += 1 if brace == "{" else -1
            assert depth >= 0, folder
        assert depth == 0, folder
        bodies.append(body)
    decisions, category, ideas, actions, fx, rules, events = bodies
    script = "\n".join(bodies)
    assert "has_completed_focus = ION_navori_provincial_charter" in category
    assert "has_completed_focus = ION_nv_united_defense" in rules
    assert "on_declare_war = {" in actions and "on_war_relation_added =" not in actions
    assert "set_country_flag = nvf_target@FROM" in actions
    assert not re.search(r"\$\w+\$", script), "Unexpanded scripted argument"
    effects, triggers = helpers(fx), helpers(rules)
    for name in re.findall(r"\b(nvf_\w+) = (?:yes|no)\b", script):
        assert name in effects or name in triggers, name
    for target in (*SEATS, "ROOT", "PREV"):
        invading = triggers[f"nvf_invading_{target}"]
        assert f"has_country_flag = nvf_target@{target}" in invading
        assert f"has_offensive_war_with = {target}" in invading
        for guard in ('exists = yes', 'has_capitulated = no', 'has_civil_war = no'):
            assert guard in invading, (target, guard)
        assert 'NOR = { ' + ' '.join(f'original_tag = {seat}' for seat in SEATS) + ' }' in invading
    assert 'has_defensive_war = yes' in triggers['nvf_attacked']
    assert 'any_enemy_country = { nvf_invading_PREV = yes }' in triggers['nvf_attacked']
    request = triggers["nvf_request_valid"]
    assert "has_defensive_war = yes" in request and "nvf_invading_ROOT = yes" in request
    assert "has_country_flag = nvf_called@ROOT" in request and "has_country_flag = nvf_recent@ROOT" in request
    assert "target_array = enemies" in decisions and "nvf_request_valid = yes" in decisions
    assert "nvf_recalled" in fx and "nvf_recalled" in read("common/decisions/ION_navori_politics.txt")
    assert script.count("add_to_war =") == len(SEATS)
    assert "clr_country_flag = nvf_recent" not in fx
    assert fx.count("clr_country_flag = nvf_called") == len(SEATS)
    assert fx.count("clr_country_flag = nvf_window_") == 2 * len(SEATS)
    sync = re.findall(r"^nvf_sync_(\w+_live)_(nv\w+) = \{", fx, re.M)
    assert len({flag for flag, _ in sync}) == len({idea for _, idea in sync}) == len(sync) == 8
    all_ideas = ideas + read("common/ideas/ION_navori_politics.txt")
    for flag, idea in sync:
        body = effects[f"nvf_sync_{flag}_{idea}"]
        assert f"has_country_flag = {flag}" in body and f"clr_country_flag = {flag}" in body
        assert f"add_ideas = {idea}" in body and f"remove_ideas = {idea}" in body
        assert f"{idea} = {{" in all_ideas
    assert not re.search(r"\b(?:declare_war_on|add_core_of|remove_core_of|transfer_state|annex_country|"
                         r"create_faction|add_to_faction|puppet|create_wargoal|transfer_units) =", script)
    assert set(re.findall(r"on_daily_(\w+)", actions)) == set(SEATS)
    parts = events.split("country_event = {")[1:]
    assert len(parts) == len(SEATS)
    for i, (tag, part) in enumerate(zip(SEATS, parts), 1):
        daily = actions.split(f"on_daily_{tag} = {{")[1].split("on_daily_")[0]
        assert f"nvf_review_{tag} = yes" in daily
        review = effects[f"nvf_review_{tag}"]
        assert f"nvf_index_{tag} = yes" in review
        for flag, idea in sync:
            assert f"set_country_flag = {flag}" in review
            assert f"nvf_sync_{flag}_{idea} = yes" in review
        call = f"nvf_call_{tag}_{i}"
        assert f"limit = {{ tag = {tag} }} {call} = yes" in decisions
        assert f"country_event = {{ id = nvfront.{i} }}" in effects[call]
        assert f"flag = nvf_window_{tag} days = 14" in effects[call]
        assert "flag = nvf_recent@ROOT days = 18" in effects[call]
        assert "set_country_flag = nvf_called@ROOT" in effects[call]
        valid = triggers[f"nvf_answer_valid_{tag}"]
        for guard in (f"nvf_invading_{tag} = yes", f"has_country_flag = nvf_window_{tag}",
                      f"has_country_flag = nvf_called@{tag}", f"has_country_flag = nvf_answer_{tag}@ROOT"):
            assert guard in valid, guard
        assert f"id = nvfront.{i}\n" in part and "timeout_days = 15" in part
        assert part.count("ai_chance =") == 3
        _, decline, aid, fight = part.split("option = {")
        assert "name = nvfront.decline" in decline and "nvf_fight" not in decline + aid
        assert "nvf_send_aid_" not in decline and f"nvf_answer_valid_{tag} = yes" in decline
        assert f"nvf_answer_{tag} = yes" in decline and f"nvf_send_aid_{tag} = yes" in aid
        assert f"set_country_flag = nvf_answer_{tag}@ROOT" in effects[f"nvf_answer_{tag}"]
        assert f"set_country_flag = nvf_aid_{tag}@ROOT" in effects[f"nvf_send_aid_{tag}"]
        for choice, option in (("aid", aid), ("fight", fight)):
            gate = f"nvf_can_{choice}_{tag}"
            assert option.count(f"{gate} = yes") == 2
            assert f"nvf_answer_valid_{tag} = yes" in triggers[gate]
        assert "nvf_recalled" in triggers[f"nvf_can_aid_{tag}"]
        fight_gate = triggers[f"nvf_can_fight_{tag}"]
        assert "has_truce_with = ROOT" in fight_gate and "has_non_aggression_pact_with = ROOT" in fight_gate
        for guard in ('has_war_with = ROOT', 'has_guaranteed = ROOT',
                      'is_guaranteed_by = ROOT', 'is_subject_of = ROOT'):
            assert guard in fight_gate, (tag, guard)
        assert f"nvf_fight_{tag} = yes" in fight
        assert script.count(f"nvf_fight_{tag} = yes") == 1
        war = effects[f"nvf_fight_{tag}"]
        # Aid and military entry must record the reply just as declining does.
        for response in ("send_aid", "fight"):
            effect = f"nvf_{response}_{tag}"
            assert effects[effect].startswith(f"nvf_answer_{tag} = yes "), effect
        assert "add_to_war = {" in war and "single_target_only = yes" in war
        assert "enemy = event_target:nvf_enemy" in war and f"targeted_alliance = {tag}" in war
        # A failed entry must not charge the low-support stability penalty.
        penalty = ("if = { limit = { has_war_with = event_target:nvf_enemy } "
                   "if = { limit = { has_war_support < 0.40 } add_stability = -0.03 } }")
        assert penalty in war.partition("add_to_war = {")[2] and war.count("add_stability =") == 1, tag
        index = effects[f"nvf_index_{tag}"]
        assert f"NOT = {{ has_war_with = {tag} }} }} nvf_clear_call_{tag} = yes" in index
        assert f"limit = {{ has_country_flag = nvf_target@{tag} }}" in index
        assert f"clr_country_flag = nvf_window_{tag}" in index
        assert fx.count(f"nvf_clear_call_{tag} = yes") == 1
        clear = effects[f"nvf_clear_call_{tag}"]
        for flag in (f"called@{tag}", f"window_{tag}", f"target@{tag}"):
            assert f"clr_country_flag = nvf_{flag}" in clear
        for other in SEATS:
            assert f"nvf_backer_{tag}_{other} = yes" in review
            assert f"nvf_aid_{tag}@{other}" in triggers[f"nvf_backer_{tag}_{other}"]
            for flag in ("answer", "aid"):
                assert f"clr_country_flag = nvf_{flag}_{tag}@{other}" in clear
    loc = ROOT / "localisation/english/ION_united_front_l_english.yml"
    assert loc.read_bytes().startswith(b"\xef\xbb\xbf")
    strings = read(loc)
    keys = dict(re.findall(r'^ ([\w.]+):0 "([^"]+)"$', strings, re.M))
    assert len(keys) == len(strings.splitlines()) - 1
    for key in re.findall(r"(?:name|title|desc|custom_effect_tooltip) = (nv[\w.]+)", script):
        assert key in keys, key
    assert "event_target:" not in strings and "[nvf_enemy.GetName]" in strings
    assert "4%" in keys["nvf_call_for_help_desc"] and "-4%" in keys["nvf_relief_cost_tt"]
    assert "production_factory_max_efficiency_factor = -0.04" in read("common/ideas/ION_navori_politics.txt")
    print(f"PASS: {len(parts)} independent calls, declaration and peace guards, voluntary responses, {len(keys)} English keys.")


if __name__ == "__main__":
    main()
