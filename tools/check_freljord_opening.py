"""Static regressions for the combined 990 opening in the local Azir playset."""
from pathlib import Path
import re
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
MINORS = "BKT DAV FOC FRT ICC LFR MGT NBC NTA RSW STP SWF VLR".split()
NORTH = MINORS + ["AVA", "WIN", "URS", "FRO"]
EXPECTED = {
    "AVA": [242, 246, 250, 272, 273, 313],
    "WIN": [253, 255, 256, 270],
    "FRO": [260, 263, 264, 265, 266, 267, 268, 269],
    "URS": list(range(235, 241)),
    "BKT": [257], "DAV": [241], "FOC": [276, 277, 278], "FRT": [258, 261],
    "ICC": [252, 254], "LFR": [244, 245, 247], "MGT": [271], "NBC": [259, 275],
    "NTA": [248, 249], "RSW": [262], "STP": [274], "SWF": [251], "VLR": [243],
    "HJO": [56, 58, 59], "ZHY": [60, 61, 62, 63, 64], "BHL": [65, 66, 67],
    "NIO": [68, 69, 70], "SXN": [78, 79],
}


def script(path):
    return re.sub(r"#.*", "", path.read_text(encoding="utf-8-sig"))


def check():
    descriptor = script(ROOT / "descriptor.mod")
    for folder in ("history/states", "common/national_focus"):
        assert f'replace_path="{folder}"' in descriptor, folder
    states = {}
    provinces = {}
    owned = defaultdict(list)
    files = sorted((ROOT / "history/states").glob("*.txt"))
    for path in files:
        text = script(path)
        if not text.strip():
            continue
        state = int(re.search(r"\bid\s*=\s*(\d+)", text)[1])
        assert state not in states, (path, states.get(state))
        owner, = re.findall(r"\bowner\s*=\s*(\w+)", text)
        if state in (245, 258, 275, 276):
            assert re.findall(r"\badd_core_of\s*=\s*(\w+)", text) == [owner], path
            assert all(tag == owner for tag in re.findall(r"\bcontroller\s*=\s*(\w+)", text)), path
        if state in (256, 270):
            assert sorted(re.findall(r"\badd_core_of\s*=\s*(\w+)", text)) == ["STT", "WIN"], path
        if state == 255:
            assert sorted(re.findall(r"\badd_core_of\s*=\s*(\w+)", text)) == ["AVA", "EBT"], path
            assert re.search(r"\badd_claim_by\s*=\s*WIN\b", text), path
        states[state] = owner
        owned[owner].append(state)
        for province in re.search(r"\bprovinces\s*=\s*{([^}]*)}", text)[1].split():
            assert province not in provinces, (path, province)
            provinces[province] = owner
    assert set(states) == set(range(1, 314))
    for tag, expected in EXPECTED.items():
        assert sorted(owned[tag]) == expected, (tag, owned[tag], expected)

    registry = script(ROOT / "common/country_tags/azir_freljord.txt")
    registered = dict(re.findall(r'(\w+)\s*=\s*"([^"]+)"', registry))
    assert set(registered) == set(MINORS + ["ICV", "EBT", "STT", "YET"])
    for tag, country in registered.items():
        assert (ROOT / "common" / country).is_file()
        for size in ("", "medium", "small"):
            assert (ROOT / "gfx/flags" / size / (tag + ".tga")).stat().st_size > 18
    armies = 0
    histories = {}
    for tag in NORTH:
        path, = (ROOT / "history/countries").glob(tag + " -*")
        history = histories[tag] = script(path)
        assert int(re.search(r"\bcapital\s*=\s*(\d+)", history)[1]) in owned[tag], tag
        oob = re.search(r'\boob\s*=\s*"?(\w+)', history)[1]
        army = script(ROOT / "history/units" / (oob + ".txt"))
        locations = re.findall(r"\blocation\s*=\s*(\d+)", army)
        assert locations, tag
        if tag == "WIN":
            assert len(locations) == len(set(locations)) == 16, locations
        for province in locations:
            assert provinces.get(province) == tag, (tag, province, provinces.get(province))
        armies += len(locations)
    for leader, members in {"AVA": "STP NBC MGT RSW", "WIN": "URS BKT FOC", "FRO": "ICC DAV FRT"}.items():
        assert re.findall(r"\badd_to_faction\s*=\s*(\w+)", histories[leader]) == members.split()
        name = "faction_template_" + leader + "_1"
        assert "create_faction_from_template = " + name in histories[leader]
        assert name + " = {" in script(ROOT / "common/factions/templates/azir_freljord.txt")
    for subject, overlord in {"BKT": "URS", "DAV": "FRO", "ICC": "FRO"}.items():
        assert re.search(rf"(?m)^{overlord}\s*=\s*{{\s*puppet\s*=\s*ROOT\s*}}", histories[subject]), subject
    autonomy_cases = {
        "NBC": ("AVA", "No Step Back", "autonomy_personal_union"),
        "FOC": ("WIN", "Together for Victory", "autonomy_integrated_puppet"),
    }
    for subject, (overlord, dlc, autonomy) in autonomy_cases.items():
        history = " ".join(histories[subject].split())
        expected = (
            f'{overlord} = {{ if = {{ limit = {{ has_dlc = "{dlc}" }} '
            f'set_autonomy = {{ target = ROOT autonomy_state = {autonomy} }} }} '
            'else = { puppet = ROOT } }'
        )
        assert expected in history, subject
    for independent in ("FRT", "NTA"):
        assert not re.search(r"\b(?:puppet|set_autonomy)\s*=", histories[independent]), independent
    for tag, person in [("NBC", "tryndamere"), ("FRT", "trundle"), ("FOC", "vrynna")]:
        recruited = re.findall(r"\brecruit_character\s*=\s*(\w+_" + person + r")\b", "\n".join(histories.values()))
        assert recruited == [tag + "_" + person], recruited
    for name, count in (("FRT_troll_kingdom", 39), ("NTA_focus", 27)):
        tree = script(ROOT / "common/national_focus" / (name + ".txt"))
        ids = re.findall(r"\bfocus\s*=\s*{\s*id\s*=\s*(\w+)", tree)
        assert len(set(ids)) == len(ids) == count
        assert set(re.findall(r"\bfocus\s*=\s*(\w+)", tree)) <= set(ids)
        for shared in re.findall(r"\bshared_focus\s*=\s*(\w+)", tree):
            source = "FRE_destiny.txt" if shared == "FRELJORD_destiny_of_freljord" else "generic-shared_focus.txt"
            assert re.search(r"\bid\s*=\s*" + shared + r"\b", script(ROOT / "common/national_focus" / source))
    focus_dir = ROOT / "common/national_focus"
    principal_trees = {
        tag: (f"{tag}_freljord_focus", f"{tag}_freljord_focus", 10, f"original_tag = {tag}")
        for tag in ("AVA", "WIN", "FRO", "URS")
    }
    principal_trees["FRT"] = ("FRT_troll_kingdom", "frt_focus", 20, "tag = FRT original_tag = FRT")
    principal_trees["NTA"] = ("NTA_focus", "NTA_focus", 10, "tag = NTA")
    destiny = script(focus_dir / "FRE_destiny.txt")
    paths = script(ROOT / "common/scripted_triggers/FRE_destiny.txt")
    assert destiny.count("FRE_destiny_path_complete = yes") == 2
    assert "is_in_faction_with = ROOT" in destiny and "size > 100000" in destiny
    assert "is_subject = no" in destiny and "has_civil_war = no" in destiny
    assert "add_political_power = 50" in destiny and "add_stability = 0.05" in destiny
    for tag, (filename, tree_id, weight, identity) in principal_trees.items():
        tree = " ".join(script(focus_dir / (filename + ".txt")).split())
        assert tree.startswith(f"focus_tree = {{ id = {tree_id} "), tag
        assert tree.count("shared_focus = FRELJORD_destiny_of_freljord") == 1
        gate = next(line for line in paths.splitlines() if f"has_focus_tree = {tree_id} " in line)
        choices = re.findall(r"has_completed_focus = (\w+)", gate)
        assert len(choices) == (3 if tag == "NTA" else 1)
        assert all(f"id = {choice} " in tree and choice.startswith(tag + "_") for choice in choices)
        offset = next(line for line in destiny.splitlines() if f"has_focus_tree = {tree_id} " in line)
        row = int(re.search(r"y = (\d+)", offset)[1])
        assert row > max(map(int, re.findall(r"\bfocus = \{ id = \w+ icon = \w+ x = \d+ y = (\d+)", tree)))
        assert f"country = {{ factor = 0 modifier = {{ add = {weight} {identity} }}" in tree, tag
    guard = " ".join(script(focus_dir / "freljord_no_generic_focus.txt").split())
    assert "add = 5 OR = {" in guard
    assert set(re.findall(r"original_tag = (\w+)", guard)) == {"AVA", "WIN", "FRO", "URS"}

    events = script(ROOT / "events/useful-events-quarior-anschluss.txt")
    annex_event = events.split("id = useful-events-quarior-anschluss.2", 1)[1]
    accept = annex_event.split("name = useful-events-quarior-anschluss.2.b", 1)[0]
    assert re.search(
        r"FROM\s*=\s*{\s*if\s*=\s*{\s*limit\s*=\s*{\s*tag = NTA"
        r"\s*ROOT = { has_country_flag = FRELJORD_UNIFIED }\s*}"
        r"\s*NTA_prepare_for_regional_annexation = yes",
        accept,
    )
    assert accept.index("NTA_prepare_for_regional_annexation") < accept.index("annex_country")
    assert re.search(r"transfer_navy\s*=\s*{\s*target = ROOT\s*}", accept)
    assert events.count("NTA_prepare_for_regional_annexation = yes") == 1
    cleanup = script(ROOT / "common/scripted_effects/NTA_diplomacy_effects.txt")
    assert cleanup.index("clr_country_flag = NTA_escort_pending") < cleanup.index("remove_mission = NTA_escort_deadline")
    decision = script(ROOT / "common/decisions/runeterra-formable_nation_decisions.txt")
    union = decision.split("unite_freljord = {", 1)[1].split("proclaim_new_demacia = {", 1)[0]
    assert set(re.findall(r"has_focus_tree = (\w+)", union)) == {t[1] for t in principal_trees.values()}
    assert "has_completed_focus = FRELJORD_destiny_of_freljord" in union
    required = re.findall(r"(\w+) = {\s*all_core_state = {\s*is_controlled_by = ROOT", union)
    assert set(required) == set(registered) | set(NORTH)
    triggers = script(ROOT / "common/scripted_triggers/runeterra-00_scripted_triggers.txt")
    eligibility = triggers.split("is_freljord_country = {", 1)[1].split("is_freljord_core = {", 1)[0]
    cores = triggers.split("is_freljord_core = {", 1)[1].split("is_central_valoran_country = {", 1)[0]
    assert set(re.findall(r"original_tag\s*=\s*(\w+)", eligibility)) == set(required)
    assert set(re.findall(r"is_core_of\s*=\s*(\w+)", cores)) == set(required)
    assert re.search(
        r"every_other_country\s*=\s*{\s*limit\s*=\s*{\s*is_freljord_country = yes\s*}"
        r"\s*country_event = useful-events-quarior-anschluss.1",
        union,
    )

    print(f"PASS {len(states)} states, {len(owned)} landed tags, {armies} northern deployments, 5 Ionian splinters, 21 unification checks, 6 dedicated selector definitions, 5 subject histories, NTA pre-annex cleanup")


if __name__ == "__main__":
    check()
