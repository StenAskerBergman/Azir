"""Verify the Delta art inventory, scripted adviser routing and live portrait bindings."""
from collections import Counter
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def check():
    shaders = {}
    for file in ("interface/rt_faction_art.gfx", "interface/ideologies_customicons.gfx"):
        for key, path in re.findall(r'name = "GFX_(\w+)"\s+texturefile = "([^"]+)"', read(file)):
            assert key not in shaders, key
            shaders[key] = path

    files = list((ROOT / "gfx/interface/ideas/rt_factions").glob("*.dds"))
    sets = Counter()
    for file in files:
        data = file.read_bytes()
        assert data[:4] == b"DDS " and file.relative_to(ROOT).as_posix() in shaders.values(), file
        h, w = struct.unpack_from("<II", data, 12)
        expected = (60, 68)
        if file.stem.startswith("portrait_"):
            expected = (156, 210)
        elif file.stem.startswith("pol_"):
            expected = (66, 68)
        else:
            sets[file.stem.split("_")[0]] += 1
        assert (w, h) == expected and len(data) == 128 + w*h*4, file
        alpha = data[131::4]
        assert min(alpha) < 10 and max(alpha) > 240, file
    assert len(sets) == 39 and set(sets.values()) == {10}
    for path in shaders.values():
        if "rt_factions" in path:
            assert (ROOT / path).is_file(), path

    politics = read("common/ideologies/000_runeterra-azir-00_ideologies.txt")
    groups = re.findall(r"^\t(\w+)\s*=\s*\{", politics, re.M)
    types = re.findall(r"^\t\t\t(\w+)\s*=\s*\{", politics, re.M)
    for name in [g + "_group" for g in groups] + types:
        if name != "hidden_modifier":
            assert "ideology_" + name in shaders, name

    history = read("history/general/generic_advisors.txt")
    script = read("common/scripted_effects/rt_faction_portraits.txt")
    assert re.findall(r"token_base = (\w+)", history) == re.findall(r"token_base = (\w+)", script)
    assert re.findall(r"\btraits = \{ (\w+)", history) == re.findall(r"\btraits = \{ (\w+)", script)
    for text in [history, script]:
        code = re.sub(r"#.*", "", text)
        assert code.count("{") == code.count("}")
    routings = {}
    for line in history.splitlines():
        if "rt_portrait_roll_" not in line:
            continue
        tags = re.findall(r"original_tag = (\w+)", line)
        roll, civil, army = re.search(r"roll_(\d) = \{ CIVIL = (\w+)(?: ARMY = (\w+))?", line).groups()
        for tag in tags:
            entries = routings.setdefault(tag, {})
            assert roll not in entries, tag
            entries[roll] = (civil, army)
    north = "FRO WIN AVA URS SKA VAR TOK TGC".split()
    assert len(routings) == 59 and len({routings[t]["5"][0] for t in north}) == len(north)
    for tag, rolls in routings.items():
        assert len(rolls) == 5
        civil, army = rolls["5"]
        assert all(pool == civil for pool, _ in rolls.values())
        expanded = script.replace("$CIVIL$", civil).replace("$ARMY$", army)
        pics = re.findall(r"small = GFX_(\w+)", expanded)
        assert len(pics) == 20 and len(set(pics[:7])) == 7 and set(pics) <= shaders.keys(), tag
        if tag == "FRO":
            assert civil == "FRC" and army == "FRO"
    hc = read("common/characters/azir_generic_high_command.txt")
    pairs = re.findall(r"large = GFX_portrait_rt_(\w+)\s+small = GFX_idea_rt_face_(\w+)", hc)
    assert len(pairs) == hc.count("small = GFX_idea_rt_face_") >= 188
    for a, b in pairs:
        assert a == b and "portrait_rt_" + a in shaders and "idea_rt_face_" + b in shaders
    ideas = []
    for path in (ROOT / "common/ideas").glob("*.txt"):
        ideas.extend(re.findall(rb"picture = (rt_face_\w+)", path.read_bytes()))
    assert all("idea_" + pic.decode() in shaders for pic in ideas)
    print(f"PASS {len(files)} DDS, {len(sets)} sets, {len(routings)} country routes, "
          f"{len(pairs)} officer pairs, {len(ideas)} idea pictures, {len(groups)} ideology groups")


if __name__ == "__main__":
    check()
