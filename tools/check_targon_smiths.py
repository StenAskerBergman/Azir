"""Simulate the Targon industrial slot using its live trigger and transfer scripts."""
import re
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def parse(path):
    # Only the small equality/block subset used by the smith scripts.
    words = iter(re.findall(r"[^\s{}=]+|[{}=]", re.sub(r"#.*", "", read(path))))

    def block():
        result = []
        for key in words:
            if key == "}":
                return result
            if next(words) != "=":
                raise ValueError(f"Expected an assignment after {key} in {path}")
            value = next(words)
            result.append((key, block() if value == "{" else value))
        raise ValueError(f"Unclosed block in {path}")

    result = {}
    for key in words:
        if next(words) != "=" or next(words) != "{":
            raise ValueError(f"Expected a block after {key} in {path}")
        result[key] = block()
    return result


triggers = parse("common/scripted_triggers/TAR_smiths.txt")
split = parse("common/scripted_effects/TAR_smiths.txt")["TAR_settle_smith_contracts"]
ideas = dict(dict(parse("common/ideas/TAR_smiths.txt")["ideas"])["industrial_concern"])
solar, lunar, clan = ("TAR_" + name + "_smiths" for name in ("solari", "lunari", "rakkor"))


def check(items, country, home, combine=all):
    def test(key, value):
        if key == "TAR":
            return check(value, home, home)
        if key in ("AND", "OR", "NOT"):
            result = check(value, country, home, any if key == "OR" else all)
            return not result if key == "NOT" else result
        if key in ("original_tag", "has_country_flag", "has_completed_focus", "has_idea"):
            return value in country
        assert value in ("yes", "no")
        return check(triggers[key], country, home) == (value == "yes")

    return combine(test(k, v) for k, v in items)


def apply(items, country, home):
    taken = False
    for key, value in items:
        if key == "TAR":
            apply(value, home, home)
        elif key in ("if", "else_if", "else"):
            if key == "if":
                taken = False
            if not taken and (key == "else" or check(dict(value)["limit"], country, home)):
                apply(value, country, home)
                taken = True
        elif key == "remove_ideas":
            country.remove(value)
        elif key in ("set_country_flag", "add_ideas"):
            country.add(value)
        else:
            assert key == "limit"


def roster(country):
    return {name for name, body in ideas.items() if check(dict(body)["visible"], country, country)}


def main():
    assert set(ideas) == {solar, lunar, clan}
    generic = read("common/ideas/zzz_generic.txt")
    for gate in ("visible", "available"):
        assert generic.count(gate + " = { TAR_uses_smiths = no }") == 11
    for name, body in ideas.items():
        fields = dict(body)
        assert fields["visible"] == fields["available"]
        assert fields["cancel_if_invalid"] == "yes" and fields["cost"] == "150"
        assert fields["allowed_civil_war"] == [("always", "no")]
        assert f" {name}:" in read("localisation/english/TAR_smiths_l_english.yml")
        assert "has_dlc" not in str(body)
    assert not roster({"DEM", "TAR_into_the_shadows"})
    assert roster({"TAR"}) == {clan}
    for flag in ("TAR_rakkor_pledge_solari", "TAR_Sunforger"):
        assert roster({"TAR", flag}) == {clan, solar}
    assert roster({"TAR", "TAR_into_the_shadows"}) == {clan, lunar}
    for flag in ("balance_ratified", "accord_ratified", "rakkor_sovereignty_ratified", "moon_recognized"):
        assert roster({"TAR", "TAR_" + flag}) == set(ideas)

    copied = {"TAR_Sunforger", "TAR_into_the_shadows", "TAR_balance_ratified"}
    for sun_home, pledge, rally, paid in product((False, True), (False, True), (False, True), (solar, lunar, clan, None)):
        home, rebel = copied | {"TAR"}, copied.copy()
        sun, moon = (home, rebel) if sun_home else (rebel, home)
        sun.add("TAR_eclipse_solari_side")
        moon.add("TAR_eclipse_lunari_side")
        if pledge:
            home.add("TAR_rakkor_pledge_solari")
        if rally:
            home.add("TAR_eclipse_rakkor_support")
        if paid:
            home.add(paid)
        for side in (home, rebel):
            side.add("TAR_rakkor_tenacity")
        apply(split, rebel, home)
        for side, native in ((sun, solar), (moon, lunar)):
            backed = rally if side is moon else pledge and not rally
            expected = {native, clan} if backed else {native}
            assert roster(side) == expected
            assert side.intersection(ideas) == expected.intersection({paid})
            assert ("TAR_rakkor_tenacity" in side) == backed
    for base in (copied, copied | {"TAR"}):
        win = base | {"TAR_eclipse_solari_victory"}
        assert roster(win) == {solar, clan}
        assert roster(win | {"TAR_purge_success"}) == {solar, clan}
        assert roster(win | {"TAR_integrate_opposition"}) == set(ideas)
        assert roster(base | {"TAR_eclipse_lunari_victory"}) == {lunar, clan}
    print("Passed opening, peaceful routes, 32 Eclipse splits and both victory tags. Static simulation only.")


if __name__ == "__main__":
    main()
