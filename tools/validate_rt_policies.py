"""Check generic and national political laws. Supply --game and --runeterra for installed checks."""
import argparse
from collections import Counter
from pathlib import Path
import re
import struct

from validate_hoi4_mod import matching_brace, nested_block, strip_comments

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def script(path):
    text = strip_comments(read(path))
    depth = 0
    for brace in re.findall(r"[{}]", text):
        depth += 1 if brace == "{" else -1
        assert depth >= 0, path
    assert depth == 0, path
    return text


def blocks(text):
    """Yield immediate children of a policy block, keeping duplicate keys visible."""
    cursor = 0
    pattern = re.compile(r"(\w+)\s*=\s*\{")
    while match := pattern.search(text, cursor):
        end = matching_brace(text, match.end() - 1)
        assert end is not None, match[1]
        yield match[1], text[match.end():end]
        cursor = end + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path)
    parser.add_argument("--runeterra", type=Path)
    parser.add_argument("--patch", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O so validation assertions are enabled.")
    tags = script("common/idea_tags/00_idea.txt")
    rows = list(blocks(nested_block(tags, "idea_categories")))
    slots = Counter(re.findall(r"\bslot\s*=\s*(\w+)", tags))
    assert all(slots[k] == 1 for k in ("economy", "trade_laws", "mobilization_laws"))
    assert [k for k, _ in rows[:8]] == [
        "hidden_ideas", "country", "military_staff", "rt_military_policies",
        "rt_economic_policies", "rt_cultural_policies", "research_production", "rt_legislation"]
    for key, row in rows[2:7]:
        assert len(re.findall(r"\b(?:character_)?slot\s*=", row)) == 6, key
        assert "is_debug" not in row and "politics_tab = no" not in row, key
    assert all("politics_tab = no" in row for _, row in rows[7:])
    assert len(re.findall(r"\bslot\s*=", rows[7][1])) == 30
    gui = read("interface/countrypoliticsview.gui")
    gfx = script("interface/rt_policy_categories.gfx")
    assert "GFX_rt_policy_categories" in gui and "GFX_rt_policy_categories" in gfx
    assert "noOfFrames = 7" in gfx
    dds = (ROOT / re.search(r'texturefile\s*=\s*"([^"]+)"', gfx)[1]).read_bytes()
    assert dds[:4] == b"DDS " and struct.unpack_from("<II", dds, 12) == (33, 336)
    assert len(dds) == 128 + 336 * 33 * 4
    art = script("interface/rt_law_badges.gfx")
    files = set()
    for kind, badge, path in re.findall(r'name = "GFX_(idea|decision)_rt_badge_(\w+)"\s*texturefile = "([^"]+)"', art):
        texture = (ROOT / path).read_bytes()
        width, height = (60, 68) if kind == "idea" else (32, 31)
        assert texture[:4] == b"DDS " and struct.unpack_from("<II", texture, 12) == (height, width), badge
        assert len(texture) == 128 + width * height * 4, badge
        assert min(texture[131::4]) == 0 and max(texture[131::4]) > 200, badge
        files.add(ROOT / path)
    assert files and files == set((ROOT / "gfx/interface/ideas/rt_laws").glob("*.dds"))
    from build_rt_legislation import build
    for path, lines in build().items():
        assert read(path) == "\n".join(lines) + "\n", path
    category = nested_block(script("common/decisions/categories/rt_legislation.txt"), "rt_legislation")
    assert " ".join(nested_block(category, "visible").split()) == "is_debug = yes is_ai = no"
    print("PASS: Laws and Ordinances requires debug mode and a human player")
    decisions = dict(blocks(nested_block(script("common/decisions/rt_legislation.txt"), "rt_legislation")))
    assert len([k for k in decisions if k.startswith("rt_read_")]) == 30
    print(f"PASS: five rows, {len(files)} DDS bindings, {len(decisions)} decision entries including navigation")
    keys = Counter()
    for stem in ("rt_policies", "rt_national_laws", "rt_institutions", "rt_settlements", "rt_markets", "rt_legislation"):
        loc = ROOT / f"localisation/english/{stem}_l_english.yml"
        assert loc.read_bytes().startswith(b"\xef\xbb\xbf")
        keys.update(re.findall(r'(?m)^ +(\w+):0 "[^"\n]+"$', read(loc)))
    assert all(keys[key] == 1 for key, _ in rows if key.startswith("rt_"))
    triggers = script("common/scripted_triggers/rt_policy_triggers.txt")
    triggers += "\n" + script("common/scripted_triggers/rt_national_law_triggers.txt")
    triggers += "\n" + script("common/scripted_triggers/rt_institution_triggers.txt")
    definitions = dict(blocks(triggers))
    modifiers = read("documentation/modifiers_documentation.md")
    # Building-specific keys are generated from the building database.
    for building in ("infrastructure", "industrial_complex", "arms_factory"):
        if args.game:
            assert any(re.search(rf"(?m)^\s*{building}\s*=\s*\{{", read(path))
                       for path in (args.game.resolve() / "common/buildings").glob("*.txt")), building
        modifiers += f"\n[production_speed_{building}_factor]"
    policies = {}
    groups = set()
    pictures = set()
    for path in sorted((ROOT / "common/ideas").glob("rt_policy_*.txt")):
        for slot, group in blocks(nested_block(script(path), "ideas")):
            assert slot not in groups and slots[slot] == keys[slot] == 1, slot
            groups.add(slot)
            assert "law = yes" in group and "use_list_view = no" in group
            assert group.count("default = yes") == 1, slot
            choices = list(blocks(group))
            assert len(choices) >= 3, slot
            for key, law in choices:
                assert key not in policies and keys[key] == keys[key + "_desc"] == 1, key
                policies[key] = law
                assert f"rt_use_generic_{slot} = yes" in nested_block(law, "allowed"), key
                assert "removal_cost = -1" in law and "cancel_if_invalid = no" in law
                assert re.search(r"\bcost = [1-9]\d*", law) and "ai_will_do" in law, key
                pictures.add(re.search(r"picture = (\w+)", law)[1])
                effects = nested_block(law, "modifier") or ""
                if "default = yes" in law:
                    assert not effects, key
                else:
                    assert effects or key in ("rt_subject_compact", "rt_subject_quota"), key
                    for name in re.findall(r"(\w+)\s*=", effects):
                        assert f"[{name}]" in modifiers, (key, name)
    panel_laws = {slot for _, row in rows[3:6] + [rows[7]] for slot in re.findall(r"\bslot\s*=\s*(\w+)", row)}
    for stem in ("rt_settlements", "rt_muster_and_markets"):
        for slot, group in blocks(nested_block(script(f"common/ideas/{stem}.txt"), "ideas")):
            assert slot in panel_laws and "use_list_view = no" in group
            if slot == "freedom_laws":
                assert group.count("default = yes") == keys[slot] == 1
                groups.add(slot)
            else:
                assert "default = yes" not in group
            for key, law in blocks(group):
                assert key not in policies and keys[key] == keys[key + "_desc"] == 1, key
                policies[key] = law
                pictures.add(re.search(r"picture = (\w+)", law)[1])
                if stem == "rt_settlements":
                    assert "allowed_to_remove = { always = no }" in law and "modifier" not in law
                else:
                    assert "cost = 150" in law and "available" in law
                    for name in re.findall(r"(\w+)\s*=", nested_block(law, "modifier")):
                        assert f"[{name}]" in modifiers, (key, name)
    assert groups == panel_laws - {"mobilization_laws", "trade_laws", "economy"}
    assert len(groups) == 42
    routes = Counter()
    for path in sorted((ROOT / "common/ideas").glob("rt_national_laws_*.txt")):
        for slot, group in blocks(nested_block(script(path), "ideas")):
            assert slot in groups and "default = yes" not in group, slot
            for key, law in blocks(group):
                assert key not in policies and keys[key] == keys[key + "_desc"] == 1, key
                policies[key] = law
                route = key.split("_")[2]
                routes[route] += 1
                for field in ("visible", "available"):
                    assert f"rt_law_set_{route} = yes" in nested_block(law, field), key
                cancel = "no" if key == "rt_nlaw_hearth_captives" else "yes"
                assert f"cancel_if_invalid = {cancel}" in law and "ai_will_do" in law, key
                pictures.add(re.search(r"picture = (\w+)", law)[1])
                for name in re.findall(r"(\w+)\s*=", nested_block(law, "modifier")):
                    assert f"[{name}]" in modifiers, (key, name)
    assert len(routes) == 18 and set(routes.values()) == {3}, routes
    definitions.update(dict(blocks(script("common/scripted_triggers/rt_generic_law_triggers.txt"))))
    source = triggers + "\n" + "\n".join(policies.values())
    for name in re.findall(r"\b(rt_\w+)\s*=\s*yes", source):
        assert name in definitions, name
    for name in re.findall(r"has_idea\s*=\s*(rt_\w+)", source):
        assert name in policies, name
    for key in re.findall(r"tooltip\s*=\s*(rt_\w+)", source):
        assert keys[key] == 1, key
    for law, required in {
        "rt_recruit_integrated_levies": ["rt_recruit_auxiliaries", "rt_has_common_drill"],
        "rt_training_professional": ["rt_training_drill", "rt_has_officer_school"],
        "rt_wages_retainer": ["rt_wages_regular", "rt_has_standing_guard"],
        "rt_supply_trains": ["rt_has_common_drill"],
    }.items():
        gate = nested_block(policies[law], "available")
        assert all(name in gate for name in required), law
    print(f"PASS: {len(groups)} slots, {len(policies)} policies, neutral defaults, gates, text and headers")
    if args.game and args.runeterra:
        roots = [p for p in (args.game, args.runeterra, args.patch, ROOT) if p]
        vanilla = script(args.game.resolve() / "common/idea_tags/00_idea.txt")
        for pattern in (r"\bcharacter_slot\s*=\s*(\w+)", r"\bslot\s*=\s*(\w+)"):
            old = Counter(re.findall(pattern, vanilla))
            new = Counter(re.findall(pattern, tags))
            assert all(new[k] == n for k, n in old.items()), old - new
        sprites = next(p / "interface/ideas.gfx" for p in reversed(roots)
                       if (p / "interface/ideas.gfx").exists())
        bindings = dict(re.findall(r'name\s*=\s*"GFX_idea_(\w+)"\s*texturefile\s*=\s*"([^"]+)"',
                                   sprites.read_text(encoding="utf-8-sig", errors="replace") + "\n" + art
                                   + "\n" + script("interface/rt_faction_art.gfx")))
        for pic in pictures:
            assert pic in bindings and any((p / bindings[pic]).is_file() for p in roots), pic
        print(f"PASS: all original slots retained, {len(pictures)} distinct law pictures resolved")
    else:
        print("Skipped installed slot and picture comparisons. Supply --game and --runeterra.")


if __name__ == "__main__":
    main()
